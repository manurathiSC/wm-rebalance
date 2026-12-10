import sys, csv, openpyxl
wbp, out_dd, out_mv = sys.argv[1:4]
wb = openpyxl.load_workbook(wbp, read_only=True, data_only=True)
# data_dump_model: identity + all eligibility/check columns + descriptions
ws = wb["data_dump_model"]; it = ws.iter_rows(values_only=True)
for _ in range(8): next(it)
hdr = [str(c) if c is not None else "" for c in next(it)]
want = ["Ticker Symbol", "Full Name", "GICS Sector", "GICS Sub industry_eikon", "Smallcase Prop Indicator", "Business Description", "Business Description_eikon",
        "mcap_rank", "mcap_rank_trading_universe", "trading_on_2026-12-02", "is_active", "ptt_fail", "ptt_fail_comment", "asm_flag", "gsm_flag", "asm_gsm_comment",
        "liquidity_check_pass", "liquidity_fail_comment", "liq_perc_days_rpt", "liq_one_mil_perc_rpt", "liq_max_rpt", "avg_liq_in_cr",
        "promoter_pledge_flag", "promoter_pledge_fail_comment", "mf_sdp_check_all_cap", "mf_sdp_all_cap_fail_comment", "mf_sdp_check_smallcap", "mf_sdp_small_fail_comment",
        "not_in_psu", "summary_data_check_pass", "summary_data_check_fail_comment", "count_of_all_checks_failing", "fail_comment_merged", "scores_bottom_comment",
        "scores_bottom_quintile_count", "q_bottom_10_perc_flag_count", "g_bottom_10_perc_flag_count", "v_bottom_10_perc_flag_count", "p_bottom_10_perc_flag_count", "model_scase"]
idx = {w: hdr.index(w) for w in want if w in hdr}
print("missing in data_dump_model:", [w for w in want if w not in idx])
with open(out_dd, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(list(idx))
    n = 0
    for r in it:
        if r[idx["Ticker Symbol"]] is None: continue
        n += 1; w.writerow(["" if r[j] is None else str(r[j]) for j in idx.values()])
print("data_dump_model rows", n)
# model_values: band rows + header + per-row ric / pass, to explain the 1552 vs 1213 difference
ws = wb["model_values"]; rows = ws.iter_rows(values_only=True)
pre = [next(rows) for _ in range(5)]
hdr = [str(c) if c is not None else "" for c in pre[4]]
with open(out_mv, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["row_type"] + hdr)
    for k, lab in zip(range(4), ["col_no", "passing_cases", "cutoffs", "band"]):
        w.writerow([lab] + ["" if c is None else str(c) for c in pre[k]])
    n = blank = 0
    for r in rows:
        if all(c is None for c in r[:20]): blank += 1; continue
        n += 1; w.writerow(["data"] + ["" if c is None else str(c)[:200] for c in r])
print("model_values data rows", n, "blank rows", blank)
