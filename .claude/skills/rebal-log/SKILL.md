---
name: rebal-log
description: Stage 10 of an India rebalance cycle in wm-rebalance - record the manager's final decisions in decision_log.csv and update the thesis register, after gate G3. Use when the user says "/rebal-log <portfolio>", "log my decisions", or gives final add/hold/exit decisions for a rebalance.
---

# /rebal-log <portfolio> [cycle]

1. Ask the manager for the **actual rebalance date** first (REBALANCE_SYSTEM.md 5.9). It is used in no calculation.
2. Write `<folder>/rebalance_<c>/decisions_input.csv` with columns `ticker, your_decision, your_reason`: one row per
   holding and per shortlisted candidate, from what the manager said (decision = HOLD / HOLD-REVIEW / EXIT / ADD /
   WATCH / REJECT; reason in their words). Show it back and let them correct it.
3. The manager signs G3 in `cycles/<c>/approvals.yaml` (`G3_decisions: {signed_by, date}`). Do not sign it yourself.
4. `python -I rebal.py log-decisions --cycle <c> --portfolio <p> --rebalance-date YYYY-MM-DD`. It writes the date to
   `inputs.yaml`, replaces this cycle's rows in `<folder>/decision_log.csv`
   (`cycle, scid, rebalance_date, ticker, our_call, your_decision, agreed, your_reason, triggers_next, logged_on`) and
   updates `<folder>/thesis_register.csv` (exits retired; new holdings get version 1 from the card's thesis; kept
   holdings get this cycle's status and triggers as next watch items).
5. Report: how many decisions agreed with our call, and the disagreements in one line each. The rationale CSV goes to
   Drive only if the manager agrees; never overwrite there.
