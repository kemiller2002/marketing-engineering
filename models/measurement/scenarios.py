"""Deterministic planning numbers for experiments EX-ME-2026-001..012.

All inputs are HYPOTHETICAL planning assumptions (not observed Echelon data).
Outputs are MODEL OUTPUTS. Run: python3 models/measurement/scenarios.py
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measurement as m  # noqa: E402


def r(x, d=4):
    return round(x, d)


def scenarios() -> dict:
    out = {}
    # Generic: peeking inflation and OBF schedule
    out["peeking_fpr_5_looks"] = m.peeking_false_positive_rate(5, 200)
    out["peeking_fpr_20_looks"] = m.peeking_false_positive_rate(20, 50)
    out["obf_spend_4_looks"] = m.spending_schedule((0.25, 0.5, 0.75, 1.0))
    out["obf_bounds_4_looks"] = m.obf_boundaries_mc((0.25, 0.5, 0.75, 1.0))
    # Type S/M for an underpowered small test: true lift 1pp at 5% base, n=1000/arm
    se = math.sqrt(2 * 0.05 * 0.95 / 1000)
    out["type_sm_small_test"] = m.type_s_m(0.01, se)

    # EX-001 zero-audience newsletter: compare 2 acquisition tactics on 30-day activation
    out["ex001_mde_activation_150_each"] = m.mde_proportions(0.5, 150, 150)
    out["ex001_mde_activation_300_each"] = m.mde_proportions(0.5, 300, 300)

    # EX-002 atomization: slot-level log(qualified actions per 1k impressions), SD 0.8
    out["ex002_mde_log_24_slots_each"] = m.mde_means(0.8, 24, 24)
    out["ex002_ratio_mde_24"] = math.exp(m.mde_means(0.8, 24, 24))
    out["ex002_ratio_mde_48"] = math.exp(m.mde_means(0.8, 48, 48))

    # EX-003 AI vs human: blinded paired preference and paired rubric difference
    out["ex003_pairs_pref_60"] = m.one_sample_proportion_n(0.5, 0.6)
    out["ex003_pairs_pref_65"] = m.one_sample_proportion_n(0.5, 0.65)
    # paired rubric score difference: SD of within-pair diff 1.2 (7-pt scale); TOST margin 0.5
    # TOST per-side one-sided alpha .05, power .8 assuming true diff 0: n = ((z.95+z.90)*sd/margin)^2
    out["ex003_tost_pairs_margin0.5"] = math.ceil(((m.z(0.95) + m.z(0.90)) * 1.2 / 0.5) ** 2)
    out["ex003_email_ctr_mde_1500_each"] = m.mde_proportions(0.04, 1500, 1500)

    # EX-004 demand ladder: waitlist-vs-deposit ask, visitors per arm
    out["ex004_n_deposit_1v3pct"] = m.n_per_arm_proportions(0.01, 0.03)
    out["ex004_mde_deposit_600_each"] = m.mde_proportions(0.02, 600, 600)
    out["ex004_mde_waitlist_600_each"] = m.mde_proportions(0.10, 600, 600)

    # EX-005 email holdout: list 5000, 80/20, 8-week purchase rate 2%
    out["ex005_mde_purchase_4000v1000"] = m.mde_proportions(0.02, 1000, 4000)
    out["ex005_mde_purchase_2500v2500"] = m.mde_proportions(0.02, 2500, 2500)
    out["ex005_n_for_2_to_2.5pct_50_50"] = m.n_per_arm_proportions(0.02, 0.025)
    # Test & Roll alternative: revenue/subscriber s=$15, prior SD of arm means $0.50, N=5000
    out["ex005_test_and_roll_n"] = m.test_and_roll_n(5000, 15.0, 0.5)
    # EVPI/EVSI: incremental margin per subscriber over 8 weeks ~ N(0.10, 0.30) USD, scale 5000*6.5 (52 wks)
    out["ex005_evpi_usd_year"] = m.evpi_normal(0.10, 0.30, 5000 * 6.5)
    out["ex005_evsi_usd_year_se0.45"] = m.evsi_normal(0.10, 0.30, 0.45, 5000 * 6.5)

    # EX-006 hook testing: 4 hooks, ~$150 each, CPC $1 -> 150 clicks; CTR on 15k impressions
    out["ex006_ctr_mde_15k_each"] = m.mde_proportions(0.01, 15000, 15000, alpha=0.05 / 3)
    out["ex006_lp_conv_mde_150_each"] = m.mde_proportions(0.10, 150, 150, alpha=0.05 / 3)
    # always-valid p sequence example: true signup lift 10% -> 16%, pooled after k*50 clicks
    ns = [50 * k for k in range(1, 9)]
    diffs = [0.06] * len(ns)
    sig2 = 0.10 * 0.90 + 0.16 * 0.84
    out["ex006_always_valid_p_if_diff_6pp"] = m.always_valid_pvalues(diffs, ns, sig2, tau2=0.05 ** 2)

    # EX-007 knowledge transfer: predicted winners accuracy vs 50%
    out["ex007_pairs_acc_65"] = m.one_sample_proportion_n(0.5, 0.65, two_sided=False)
    out["ex007_pairs_acc_70"] = m.one_sample_proportion_n(0.5, 0.70, two_sided=False)

    # EX-008 SRA: question format randomization; share naming 'newsletter swap' 30% vs 40%
    out["ex008_n_format_30v40"] = m.n_per_arm_proportions(0.30, 0.40)

    # EX-009 commercialization load: 3 arms x 1000, cumulative 12-week unsub 6% vs 9%
    out["ex009_mde_unsub_1000_each_holm"] = m.mde_proportions(0.06, 1000, 1000, alpha=0.025)
    out["ex009_mde_active_1000_each"] = m.mde_proportions(0.45, 1000, 1000, alpha=0.025)

    # EX-010 B2B: account-level randomization, 100 v 100, meetings in 90d 4% baseline
    out["ex010_mde_meeting_100_each"] = m.mde_proportions(0.04, 100, 100)
    out["ex010_mde_meeting_250_each"] = m.mde_proportions(0.04, 250, 250)
    out["ex010_design_effect_m3_icc0.1"] = m.design_effect(3, 0.1)

    # EX-011 cross-promo: A list 4000 split; B signup 0.3% control (organic leakage)
    out["ex011_mde_bsignup_2000_each"] = m.mde_proportions(0.003, 2000, 2000)
    # Guardrail non-inferiority on A unsub per send 0.4%, margin +0.3pp, one-sided .05, power .8
    p = 0.004
    out["ex011_ni_n_per_arm_margin0.3pp"] = math.ceil(
        (m.z(0.95) + m.z(0.8)) ** 2 * 2 * p * (1 - p) / 0.003 ** 2)

    # EX-012 partner swap: baseline 6 organic signups/day; 28 pre-days, 7 placement days
    out["ex012_rr_detectable_28v7"] = m.poisson_rate_ratio_detectable(6, 28, 7)
    out["ex012_rr_detectable_28v7_base2"] = m.poisson_rate_ratio_detectable(2, 28, 7)

    # Hierarchical pooling demo: 5 hypothetical experiment lifts (log-ratio) and SEs
    out["pooling_demo"] = m.empirical_bayes_shrink([0.30, -0.05, 0.12, 0.45, 0.02],
                                                   [0.20, 0.15, 0.10, 0.25, 0.12])
    out["normal_update_demo"] = m.normal_update(0.0, 0.2, 0.30, 0.20)
    return out


if __name__ == "__main__":
    for k, v in scenarios().items():
        if isinstance(v, float):
            v = r(v)
        elif isinstance(v, dict):
            v = {kk: (r(vv) if isinstance(vv, float) else vv) for kk, vv in v.items()}
        elif isinstance(v, tuple) and v and isinstance(v[0], float):
            v = tuple(r(x) for x in v)
        print(f"{k}: {v}")
