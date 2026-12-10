export const meta = {
  name: 'rebal-review',
  description: 'India rebalance stages 6-9: sub-sector views, stock cards with checker, shortlist, candidate cards, portfolio briefs',
  whenToUse: 'Only from the /rebal-review skill, with args = {plan (cycles/<c>/review/plan.json), mode: wave1 | wave2 | brief, ...}',
  phases: [
    { title: 'Sub-sector views', detail: 'Part A per review group (agents/subsector_view.md)' },
    { title: 'Holding cards', detail: 'one card per held stock (agents/stock_card.md), after its group view' },
    { title: 'Check', detail: 'checker on HOLD-REVIEW / EXIT / ADD / override / failed-check cards; one fix round' },
    { title: 'Rank and shortlist', detail: 'Part B per review group, after its holding cards' },
    { title: 'Candidate cards', detail: 'wave 2: shortlisted candidates vs the weakest holding' },
    { title: 'Portfolio briefs', detail: 'decision-first report set per portfolio (agents/portfolio_brief.md)' },
  ],
}

// ---- inputs ----------------------------------------------------------------------------------------------------
// args.plan        the JSON of cycles/<c>/review/plan.json (rebal.py review-plan)
// args.mode        'wave1' (views, holding cards, checks, rank + shortlist) | 'wave2' (candidate cards + briefs) | 'brief'
// args.portfolios  optional subset of plan.portfolios keys
// args.tickers     optional subset of stocks (trial); groups are limited to those the subset touches
// args.shortlist   wave2: [{ticker, portfolio, subsector, review_group, vs_weakest}] from stage6/<p>/<g>_shortlist.json
// args.card_model  model for card agents: 'sonnet' (default, design 2026-12-08) or 'inherit'
// args.skip_views  wave1: true when the stage-6 views already exist (re-run of cards only)
const A = args || {}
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
    shortlist: { type: 'array', items: { type: 'object', properties: { ticker: { type: 'string' }, subsector: { type: 'string' }, status: { type: 'string' }, vs_weakest: { type: 'string' }, reason: { type: 'string' } }, required: ['ticker', 'subsector', 'vs_weakest'] } },
  },
  required: ['portfolio', 'group', 'shortlist'],
}

const viewPath = (p, g) => `cycles/${C}/stage6/${p}/${g}_view.md`
const lensText = (l) => `${l.portfolio}: ${l.role}, sub-sector ${l.subsector || 'none'}, review group ${l.review_group}; ` +
  `sub-sector view ${viewPath(l.portfolio, l.review_group)}` +
  (l.vs_weakest ? `; head-to-head vs the weakest holding ${l.vs_weakest} (card cycles/${C}/cards/${l.vs_weakest}.md)` : '')

function cardPrompt(s, lenses) {
  return `${BASE}\nBrief: agents/stock_card.md.\nStock: ${s.ticker}. Evidence pack: ${s.pack}.\n` +
    `Lenses, in this order: ${lenses.map(lensText).join(' | ')}.\n` +
    `Write ${s.card_md} and ${s.card_json}. If the card already exists with another portfolio's lens, keep its shared ` +
    `section and that lens unchanged and add yours. Return the summary object.`
}
function checkPrompt(t, second) {
  return `${BASE}\nBrief: agents/checker.md.\nCard: cycles/${C}/cards/${t}.md and .json; pack cycles/${C}/stocks/${t}/pack.md.\n` +
    `Write cycles/${C}/checks/${t}.json.${second ? ' This is the second check, after the card writer fixed the first one\'s issues.' : ''} ` +
    `Return verdict, issue count and a one-line summary.`
}
function fixPrompt(t) {
  return `${BASE}\nBrief: agents/stock_card.md.\nThe checker failed the card for ${t}. Read cycles/${C}/checks/${t}.json and fix ` +
    `every listed issue in cycles/${C}/cards/${t}.md and .json, changing nothing else. Return the summary object.`
}

async function cardAndCheck(s, lenses, phase) {
  const card = await agent(cardPrompt(s, lenses), { label: `card:${s.ticker}`, phase, schema: SUMMARY, model: CARD_MODEL })
  if (!card) return { ticker: s.ticker, card: null, check: null }
  let check = null
  if (card.needs_check) {
    check = await agent(checkPrompt(s.ticker, false), { label: `check:${s.ticker}`, phase: 'Check', schema: CHECK })
    if (check && check.verdict === 'fail') {
      await agent(fixPrompt(s.ticker), { label: `fix:${s.ticker}`, phase: 'Check', schema: SUMMARY, model: CARD_MODEL })
      check = await agent(checkPrompt(s.ticker, true), { label: `recheck:${s.ticker}`, phase: 'Check', schema: CHECK })
    }
  }
  return { ticker: s.ticker, card, check }
}

// ---- wave 1: views -> holding cards (+check) -> rank + shortlist, pipelined per review group -----------------------
if (MODE === 'wave1') {
  let stocks = plan.stocks.filter(s => s.lenses.some(l => PS.includes(l.portfolio)))
  if (A.tickers && A.tickers.length) stocks = stocks.filter(s => A.tickers.includes(s.ticker))
  const touched = new Set(stocks.flatMap(s => s.lenses.filter(l => PS.includes(l.portfolio)).map(l => `${l.portfolio}/${l.review_group}`)))
  const groups = []
  for (const p of PS) for (const [g, spec] of Object.entries(plan.portfolios[p].groups)) if (touched.has(`${p}/${g}`)) groups.push({ p, g, spec })
  log(`wave 1: ${stocks.length} holding cards, ${groups.length} review groups (${PS.join(', ')})`)

  const viewP = {}
  for (const x of groups) {
    viewP[`${x.p}/${x.g}`] = A.skip_views ? Promise.resolve('skipped') : agent(
      `${BASE}\nBrief: agents/subsector_view.md, Part A.\nPortfolio ${x.p} (${plan.portfolios[x.p].scid}), review group ${x.g}: ` +
      `sub-sectors ${x.spec.subsectors.join(', ') || '(segments)'}; holdings ${x.spec.holdings.join(', ') || 'none'}; ` +
      `universe ${x.spec.universe.length} names (in cycles/${C}/review/plan.json). Write ${viewPath(x.p, x.g)}.`,
      { label: `view:${x.p}/${x.g}`, phase: 'Sub-sector views' })
  }
  const cardP = {}
  for (const s of stocks) {
    const lenses = s.lenses.filter(l => PS.includes(l.portfolio))
    cardP[s.ticker] = Promise.all(lenses.map(l => viewP[`${l.portfolio}/${l.review_group}`])).then(() => cardAndCheck(s, lenses, 'Holding cards'))
  }
  const rankP = groups.map(x => Promise.all(x.spec.holdings.filter(t => cardP[t]).map(t => cardP[t])).then(() => agent(
    `${BASE}\nBrief: agents/subsector_view.md, Part B.\nPortfolio ${x.p}, review group ${x.g}: sub-sectors ${x.spec.subsectors.join(', ')}; ` +
    `holdings ${x.spec.holdings.join(', ') || 'none'} (rank only those with a card in cycles/${C}/cards/). Funnel cycles/${C}/stage8/${x.p}/funnel.csv. ` +
    `Write cycles/${C}/stage6/${x.p}/${x.g}_rank.md and ${x.g}_shortlist.json. Return the shortlist object.`,
    { label: `rank:${x.p}/${x.g}`, phase: 'Rank and shortlist', schema: RANK })))
  const cards = (await Promise.all(Object.values(cardP))).filter(Boolean)
  const ranks = (await Promise.all(rankP)).filter(Boolean)
  const failedChecks = cards.filter(c => c.check && c.check.verdict === 'fail').map(c => c.ticker)
  if (failedChecks.length) log(`still failing after one fix: ${failedChecks.join(', ')}`)
  return {
    mode: MODE, cycle: C,
    cards: cards.map(c => ({ ticker: c.ticker, calls: c.card ? c.card.calls : null, check: c.check ? c.check.verdict : 'not run', flags: c.card ? c.card.flags : ['card agent failed'] })),
    shortlist: ranks.flatMap(r => r.shortlist.map(x => ({ ...x, portfolio: r.portfolio, review_group: r.group }))),
    weakest: ranks.map(r => ({ portfolio: r.portfolio, group: r.group, weakest: r.weakest })),
    failed_checks: failedChecks,
  }
}

// ---- wave 2: candidate cards (+check), then the portfolio briefs (barrier: a brief needs every card) -----------------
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
