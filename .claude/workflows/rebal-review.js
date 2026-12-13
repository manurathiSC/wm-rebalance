export const meta = {
  name: 'rebal-review',
  description: 'India rebalance stages 6-9 (stock-first order): holding cards with checker, sub-sector agent per review group, candidate cards, portfolio briefs',
  whenToUse: 'Only from the /rebal-review skill, with args = {plan (cycles/<c>/review/plan.json), mode: wave1 | wave2 | brief, ...}',
  phases: [
    { title: 'Holding cards', detail: 'wave 1: one card per held stock (agents/stock_card.md); numbers come from the pack (profile + kpi_values.csv), no extraction' },
    { title: 'Check', detail: 'checker on every card (args.check_all, default true); one fix round' },
    { title: 'Sub-sector agents', detail: 'wave 1: one per review group (agents/subsector_view.md), started as soon as that group\'s cards and checks are done' },
    { title: 'Candidate cards', detail: 'wave 2: shortlisted candidates vs the weakest holding' },
    { title: 'Portfolio briefs', detail: 'decision-first report set per portfolio (agents/portfolio_brief.md)' },
  ],
}

// ---- inputs ----------------------------------------------------------------------------------------------------
// args.plan        the JSON of cycles/<c>/review/plan.json (rebal.py review-plan)
// args.mode        'wave1' (holding cards -> checks -> one sub-sector agent per review group; no global barrier) |
//                  'wave2' (candidate cards vs the weakest holding -> briefs) | 'brief'
// args.portfolios  optional subset of plan.portfolios keys
// args.tickers     optional subset of stocks (trial); groups are limited to those the subset touches
// args.shortlist   wave2: [{ticker, portfolio, subsector, review_group, vs_weakest}] from stage6/<p>/<g>_shortlist.json
// args.card_model  model for the card, fix, check and sub-sector agents: 'sonnet' (default, design 2026-12-08) or 'inherit'
//                  (the session's model). No Haiku for judging. Brief agents always use the session model.
// args.skip_subsector  wave1: true to stop after cards + checks (no sub-sector agents)
// args.check_all   default true (manager, S2, 11-Dec-2026): run the checker on EVERY card. false = only cards with needs_check.
// args.reuse_cards wave1, optional [tickers]: start no card agent for these; the card on disk (cycles/<c>/cards/<T>.md + .json) is
//                  treated as done. A script has no file access, so the CALLER must check both files exist before starting
//                  (the /rebal-review skill does); here a ticker not in the plan throws, and a checker that finds no card fails it.
// args.skip_checks wave1, optional true: start no checker / fix / recheck agents (e.g. a run that only needs the sub-sector agents).
//                  Absent: the old behaviour (check_all decides).
// args.check_note  optional text appended to every checker prompt (e.g. "the 'valuation method proposed' line is not an issue:
//                  the valuation blocks were approved after these cards were written").
// args.fix_only    wave1, optional [tickers], each also in reuse_cards: the first-pass check already FAILED and its file
//                  (cycles/<c>/checks/<T>.json) is on disk; start no checker, go straight to one fix + one recheck.
//                  For a run stopped by the spend limit during the fix rounds (R3, 12-Dec-2026). The caller checks the files.
// args.fix_note    optional object {TICKER: "text"}: added to that ticker's fix prompt (e.g. a manager decision the fix must carry).
// Order (map steps 11-13, 10-Dec): packs and kpi_values.csv exist BEFORE this runs (rebal.py card-pack / kpi-fetch). Cards do not
// read a sub-sector view; the sub-sector agent reads the workbook + note + its group's cards (it builds its own pack first).
const A = args || {}
const CHECK_ALL = A.check_all !== false
const SKIP_CHECKS = A.skip_checks === true
const REUSE = new Set(A.reuse_cards || [])
const FIX_ONLY = new Set(A.fix_only || [])
for (const t of FIX_ONLY) if (!REUSE.has(t)) throw new Error(`fix_only ticker ${t} must also be in reuse_cards`)
const plan = A.plan
if (!plan || !plan.cycle) throw new Error('args.plan is missing: pass the JSON of cycles/<c>/review/plan.json')
const C = plan.cycle, Q = plan.results_quarter, ROOT = plan.root
const MODE = A.mode || 'wave1'
const PS = (A.portfolios && A.portfolios.length) ? A.portfolios : Object.keys(plan.portfolios)
const CARD_MODEL = A.card_model === 'inherit' ? undefined : (A.card_model || 'sonnet')
const BASE = `Working directory: ${ROOT}. Cycle ${C}, results quarter ${Q}. Read your brief first and follow it exactly; ` +
  `it defines your inputs, rules and output files. Every number needs a source and date. Never suggest a weight. ` +
  `The DB is read-only; never print credentials. Run Python as \`python -I\`.`

const SUMMARY = {
  type: 'object',
  properties: {
    ticker: { type: 'string' },
    calls: { type: 'array', items: { type: 'object', properties: { portfolio: { type: 'string' }, call: { type: 'string' } }, required: ['portfolio', 'call'] } },
    needs_check: { type: 'boolean', description: 'true if any call is HOLD-REVIEW, EXIT or ADD, a hard check fails, or an override banner applies' },
    red_marks: { type: 'number' },
    flags: { type: 'array', items: { type: 'string' } },
  },
  required: ['ticker', 'calls', 'needs_check'],
}
const CHECK = {
  type: 'object',
  properties: { verdict: { type: 'string', enum: ['pass', 'fail'] }, issues: { type: 'number' }, summary: { type: 'string' } },
  required: ['verdict', 'issues'],
}
const RANK = {
  type: 'object',
  properties: {
    portfolio: { type: 'string' }, group: { type: 'string' },
    weakest: { type: 'object', additionalProperties: { type: 'string' } },
    d_items: { type: 'number', description: 'number of D-items written to the group shortlist json' },
    labels: { type: 'string', description: 'count of sector-wide / company-specific / mixed / cannot-label marks' },
    shortlist: { type: 'array', items: { type: 'object', properties: { ticker: { type: 'string' }, subsector: { type: 'string' }, status: { type: 'string' }, vs_weakest: { type: 'string' }, reason: { type: 'string' } }, required: ['ticker', 'subsector', 'vs_weakest'] } },
  },
  required: ['portfolio', 'group', 'shortlist'],
}

const lensText = (l) => `${l.portfolio}: ${l.role}, sub-sector ${l.subsector || 'none'}, review group ${l.review_group}` +
  (l.vs_weakest ? `; head-to-head vs the weakest holding ${l.vs_weakest} (card cycles/${C}/cards/${l.vs_weakest}.md; ranking cycles/${C}/stage6/${l.portfolio}/${l.review_group}_rank.md)` : '')

function cardPrompt(s, lenses) {
  return `${BASE}\nBrief: agents/stock_card.md.\nStock: ${s.ticker}. Evidence pack: ${s.pack} (it holds the stock profile, the fetched KPI values and the valuation block; do not extract or fetch numbers).\n` +
    `Lenses, in this order: ${lenses.map(lensText).join(' | ')}.\n` +
    `Write ${s.card_md} and ${s.card_json}. If the card already exists with another portfolio's lens, keep its shared ` +
    `section and that lens unchanged and add yours. Return the summary object.`
}
function checkPrompt(t, second) {
  return `${BASE}\nBrief: agents/checker.md.\nCard: cycles/${C}/cards/${t}.md and .json; pack cycles/${C}/stocks/${t}/pack.md.\n` +
    `If either card file is missing, write nothing and return verdict fail, 1 issue, summary "CARD MISSING".\n` +
    `Write cycles/${C}/checks/${t}.json.${second ? ' This is the second check, after the card writer fixed the first one\'s issues.' : ''} ` +
    `Return verdict, issue count and a one-line summary (valuation points are flags, never a fail).` +
    (A.check_note ? `\nNote from the manager for this run: ${A.check_note}` : '')
}
function fixPrompt(t) {
  return `${BASE}\nBrief: agents/stock_card.md.\nThe checker failed the card for ${t}. Read cycles/${C}/checks/${t}.json and fix ` +
    `every listed issue in cycles/${C}/cards/${t}.md and .json, changing nothing else. Return the summary object.` +
    ((A.fix_note && A.fix_note[t]) ? `\nManager decision to carry in the card: ${A.fix_note[t]}` : '')
}

async function cardAndCheck(s, lenses, phase) {
  const reused = REUSE.has(s.ticker)
  const card = reused
    ? { ticker: s.ticker, calls: null, needs_check: true, flags: [`card reused from disk (${s.card_md}); not re-written in this run`] }
    : await agent(cardPrompt(s, lenses), { label: `card:${s.ticker}`, phase, schema: SUMMARY, model: CARD_MODEL })
  if (!card) return { ticker: s.ticker, card: null, check: null }
  let check = null
  if (!SKIP_CHECKS && (CHECK_ALL || card.needs_check)) {
    // fix_only: the first-pass check already failed and is on disk (checks/<T>.json); go straight to fix + recheck
    check = FIX_ONLY.has(s.ticker)
      ? { verdict: 'fail', from_disk: true }
      : await agent(checkPrompt(s.ticker, false), { label: `check:${s.ticker}`, phase: 'Check', schema: CHECK, model: CARD_MODEL })
    if (check && check.verdict === 'fail') {
      await agent(fixPrompt(s.ticker), { label: `fix:${s.ticker}`, phase: 'Check', schema: SUMMARY, model: CARD_MODEL })
      check = await agent(checkPrompt(s.ticker, true), { label: `recheck:${s.ticker}`, phase: 'Check', schema: CHECK, model: CARD_MODEL })
    }
  }
  return { ticker: s.ticker, card, check }
}

// ---- wave 1: holding cards -> checks -> sub-sector agent per review group (no global barrier) -----------------------
// A group's agent starts when every holding card of that group (and its check / fix round) is done, whatever the other groups are doing.
if (MODE === 'wave1') {
  let stocks = plan.stocks.filter(s => s.lenses.some(l => PS.includes(l.portfolio)))
  if (A.tickers && A.tickers.length) stocks = stocks.filter(s => A.tickers.includes(s.ticker))
  const badReuse = [...REUSE].filter(t => !stocks.some(s => s.ticker === t))
  if (badReuse.length) throw new Error(`reuse_cards not among this run's stocks (plan / portfolios / tickers): ${badReuse.join(', ')}`)
  const touched = new Set(stocks.flatMap(s => s.lenses.filter(l => PS.includes(l.portfolio)).map(l => `${l.portfolio}/${l.review_group}`)))
  const groups = []
  for (const p of PS) for (const [g, spec] of Object.entries(plan.portfolios[p].groups)) if (touched.has(`${p}/${g}`)) groups.push({ p, g, spec })
  const nReuse = stocks.filter(s => REUSE.has(s.ticker)).length
  log(`wave 1: ${stocks.length} holding cards (${stocks.length - nReuse} to write, ${nReuse} reused from disk), ` +
    `checks ${SKIP_CHECKS ? 'skipped' : 'on'}, ${A.skip_subsector ? 0 : groups.length} sub-sector agents (${PS.join(', ')}), card model ${CARD_MODEL || 'inherit'}`)

  const cardP = {}
  for (const s of stocks) {
    const lenses = s.lenses.filter(l => PS.includes(l.portfolio))
    cardP[s.ticker] = cardAndCheck(s, lenses, 'Holding cards')
  }
  const subP = A.skip_subsector ? [] : groups.map(x => Promise.all(x.spec.holdings.filter(t => cardP[t]).map(t => cardP[t])).then(() => agent(
    `${BASE}\nBrief: agents/subsector_view.md.\nPortfolio ${x.p} (${plan.portfolios[x.p].scid}), review group ${x.g}: ` +
    `sub-sectors ${x.spec.subsectors.join(', ') || '(segments)'}; holdings ${x.spec.holdings.join(', ') || 'none'} ` +
    `(their cards are in cycles/${C}/cards/ and are done and checked; a holding with no card is left out of the ranking). ` +
    `Step 0: run \`python -I rebal.py subsector-pack --cycle ${C} --portfolio ${x.p} --group ${x.g}\` and read the pack ` +
    `cycles/${C}/review/packs/${x.p}/${x.g}.md (workbook + note + cards; read nothing else). Funnel: ${plan.portfolios[x.p].funnel}. ` +
    `Write cycles/${C}/stage6/${x.p}/${x.g}_view.md, ${x.g}_rank.md and ${x.g}_shortlist.json. Return the shortlist object.`,
    { label: `subsector:${x.p}/${x.g}`, phase: 'Sub-sector agents', schema: RANK, model: CARD_MODEL })))
  const cards = (await Promise.all(Object.values(cardP))).filter(Boolean)
  const ranks = (await Promise.all(subP)).filter(Boolean)
  const failedChecks = cards.filter(c => c.check && c.check.verdict === 'fail').map(c => c.ticker)
  if (failedChecks.length) log(`still failing after one fix: ${failedChecks.join(', ')}`)
  return {
    mode: MODE, cycle: C,
    cards: cards.map(c => ({ ticker: c.ticker, calls: c.card ? c.card.calls : null, check: c.check ? c.check.verdict : 'not run', flags: c.card ? c.card.flags : ['card agent failed'] })),
    shortlist: ranks.flatMap(r => r.shortlist.map(x => ({ ...x, portfolio: r.portfolio, review_group: r.group }))),
    weakest: ranks.map(r => ({ portfolio: r.portfolio, group: r.group, weakest: r.weakest, d_items: r.d_items, labels: r.labels })),
    failed_checks: failedChecks,
  }
}

// ---- wave 2: candidate cards vs the weakest holding (+check), then the portfolio briefs (barrier: a brief needs every card) ----
let candResults = []
if (MODE === 'wave2') {
  const sl = (A.shortlist || []).filter(x => PS.includes(x.portfolio))
  const byT = {}
  for (const x of sl) {
    byT[x.ticker] = byT[x.ticker] || []
    byT[x.ticker].push({ portfolio: x.portfolio, role: 'candidate', subsector: x.subsector, review_group: x.review_group, vs_weakest: x.vs_weakest })
  }
  log(`wave 2: ${Object.keys(byT).length} candidate cards`)
  candResults = (await parallel(Object.entries(byT).map(([t, lenses]) => () => cardAndCheck(
    { ticker: t, pack: `cycles/${C}/stocks/${t}/pack.md`, card_md: `cycles/${C}/cards/${t}.md`, card_json: `cycles/${C}/cards/${t}.json` },
    lenses, 'Candidate cards')))).filter(Boolean)
}
if (MODE === 'wave2' || MODE === 'brief') {
  phase('Portfolio briefs')
  const briefs = await parallel(PS.map(p => () => agent(
    `${BASE}\nBrief: agents/portfolio_brief.md.\nPortfolio ${p} (${plan.portfolios[p].scid}, ${plan.portfolios[p].name}); ` +
    `report folder ${plan.portfolios[p].report_dir}. Return the one-line summary.`,
    { label: `brief:${p}`, phase: 'Portfolio briefs' })))
  return {
    mode: MODE, cycle: C,
    candidates: candResults.map(c => ({ ticker: c.ticker, calls: c.card ? c.card.calls : null, check: c.check ? c.check.verdict : 'not run' })),
    briefs: briefs.map((b, i) => ({ portfolio: PS[i], summary: b })),
  }
}
throw new Error(`unknown mode ${MODE}`)
