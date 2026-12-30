#!/usr/bin/env python3
"""
Verifikasi independen klaim angka dalam video:
"I Tested 400 Trading Algos, Here's What Made Them Win" (Unbiased Trading, -in9mN9rXdk)

Jalankan dari folder mana saja:
    python verification/verify_claims.py

Input : verification/btc_yahoo_daily.csv (snapshot Yahoo Finance BTC-USD, 2016-06-01..2026-12-30)
Output: verification/verification_results.json
"""
import csv
import json
import math
import os
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "btc_yahoo_daily.csv")
OUT_PATH = os.path.join(HERE, "verification_results.json")


# ---------- 1. Matematika multiple testing & statistik ----------
def binom_pmf(n, k, p=0.5):
    return math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))


def binom_sf_ge(n, k, p=0.5):
    return sum(binom_pmf(n, i, p) for i in range(k, n + 1))


p_ge8 = binom_sf_ge(10, 8)          # 56/1024 = 5.46875%
p_ge9 = binom_sf_ge(10, 9)          # 11/1024 = 1.07421875%
p_10 = binom_pmf(10, 10)            # 1/1024
n10 = 2 ** 10
n20 = 2 ** 20

# Peluang minimal satu strategi "beruntung" di antara 1024 coin-flip
p_at_least_one_10 = 1 - (1 - p_10) ** n10
p_at_least_one_ge9 = 1 - (1 - p_ge9) ** n10
p_at_least_one_ge8 = 1 - (1 - p_ge8) ** n10

# Clopper-Pearson exact 95% CI untuk 8 sukses dari 10 (tanpa scipy)
# Batas bawah = BetaInv(0.025; k, n-k+1) = BetaInv(0.025; 8, 3)
# Batas atas  = BetaInv(0.975; k+1, n-k) = BetaInv(0.975; 9, 2)
def beta_cdf(x, a, b):
    """Regularized incomplete beta I_x(a,b) via continued fraction (Numerical Recipes)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                  + a * math.log(x) + b * math.log(1 - x))
    if x < (a + 1) / (a + b + 2):
        return bt * _betacf(x, a, b) / a
    return 1 - bt * _betacf(1 - x, b, a) / b


def _betacf(x, a, b, max_iter=200, eps=3e-12):
    qab, qap, qam = a + b, a + 1, a - 1
    c = 1.0
    d = 1 - qab * x / qap
    if abs(d) < 1e-300:
        d = 1e-300
    d = 1 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d
        if abs(d) < 1e-300:
            d = 1e-300
        c = 1 + aa / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d
        if abs(d) < 1e-300:
            d = 1e-300
        c = 1 + aa / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < eps:
            break
    return h


def beta_ppf(p, a, b, lo=0.0, hi=1.0, tol=1e-10):
    for _ in range(200):
        mid = (lo + hi) / 2
        if beta_cdf(mid, a, b) < p:
            lo = mid
        else:
            hi = mid
        if hi - lo < tol:
            break
    return (lo + hi) / 2


ci_lo = beta_ppf(0.025, 8, 3)
ci_hi = beta_ppf(0.975, 9, 2)

vol_red = {str(rho): round(1 - math.sqrt((1 + rho) / 2), 6)
           for rho in (0.0, 0.25, 0.5, 0.75, 1.0, -0.5)}

# Berapa trade untuk membedakan win rate 55% vs 50% (rule of thumb normal approx, power 80%, alpha 5%)
# n per grup ~ (z_{1-a/2}+z_{power})^2 * [p1(1-p1)+p2(1-p2)] / (p1-p2)^2
z_alpha, z_power = 1.959963984540054, 0.8416212335729143
n_55_vs_50 = ((z_alpha + z_power) ** 2) * (0.55 * 0.45 + 0.5 * 0.5) / (0.05 ** 2)
n_60_vs_50 = ((z_alpha + z_power) ** 2) * (0.60 * 0.40 + 0.5 * 0.5) / (0.10 ** 2)

math_checks = {
    "filters_10_combinations": n10,
    "filters_20_combinations": n20,
    "p_ge_8_wins_of_10_fair_coin": round(p_ge8, 8),
    "expected_variants_ge_80pct_of_1024": round(n10 * p_ge8, 4),
    "p_at_least_one_of_1024_gets_10_of_10": round(p_at_least_one_10, 6),
    "p_at_least_one_of_1024_gets_ge_9_of_10": round(p_at_least_one_ge9, 8),
    "p_at_least_one_of_1024_gets_ge_8_of_10": round(p_at_least_one_ge8, 10),
    "exact_95pct_ci_8_of_10_clopper_pearson": [round(ci_lo, 6), round(ci_hi, 6)],
    "exact_95pct_ci_8_of_10_pct": [round(ci_lo * 100, 2), round(ci_hi * 100, 2)],
    "vol_reduction_equal_weight_by_rho": vol_red,
    "n_trades_needed_55_vs_50_winrate_approx": round(n_55_vs_50, 1),
    "n_trades_needed_60_vs_50_winrate_approx": round(n_60_vs_50, 1),
}


# ---------- 2. Reproduksi strategi 50-day MA Bitcoin ----------
with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = [r for r in reader if r.get("close") not in (None, "", "null")]

# dedupe tanggal, urutkan
seen = set()
clean = []
for r in rows:
    d = r["date"]
    if d in seen:
        continue
    seen.add(d)
    clean.append(r)
rows = sorted(clean, key=lambda r: r["date"])
dates = [r["date"] for r in rows]
close = [float(r["close"]) for r in rows]
n = len(close)


def sma_series(vals, window):
    out = [None] * len(vals)
    s = 0.0
    for i, v in enumerate(vals):
        s += v
        if i >= window:
            s -= vals[i - window]
        if i >= window - 1:
            out[i] = s / window
    return out


SMA = sma_series(close, 50)


def idx_ge(d):
    for i, x in enumerate(dates):
        if x >= d:
            return i
    raise ValueError(d)


def backtest(start_date, end_date, fee=0.0, lag=False):
    """Long ketika close > SMA50 (atau close/SMA kemarin bila lag=True).
    Return close-to-close harian; fee per switch posisi; tanpa leverage/tax/slippage."""
    i0 = idx_ge(start_date)
    i1 = min(idx_ge(end_date), n - 1)
    eq = 10000.0
    peak = eq
    maxdd = 0.0
    in_pos = False
    entry_eq = eq
    trades = []
    switches = 0
    exposure_days = 0
    days = i1 - i0
    for t in range(i0, i1):
        if lag:
            j = t - 1
            want = j >= 49 and SMA[j] is not None and close[j] > SMA[j]
        else:
            want = SMA[t] is not None and close[t] > SMA[t]
        if want != in_pos:
            switches += 1
            if in_pos:
                trades.append(eq / entry_eq - 1)
            eq *= (1 - fee)
            entry_eq = eq
            in_pos = want
        if want:
            eq *= close[t + 1] / close[t]
            exposure_days += 1
        peak = max(peak, eq)
        maxdd = min(maxdd, eq / peak - 1)
    if in_pos:
        trades.append(eq / entry_eq - 1)
    bh = 10000.0 * close[i1] / close[i0]
    peak_bh = 10000.0
    dd_bh = 0.0
    for t in range(i0, i1):
        v = 10000.0 * close[t] / close[i0]
        peak_bh = max(peak_bh, v)
        dd_bh = min(dd_bh, v / peak_bh - 1)
    yrs = (datetime.strptime(dates[i1], "%Y-%m-%d") - datetime.strptime(dates[i0], "%Y-%m-%d")).days / 365.25
    wins = [r for r in trades if r > 0]
    losses = [r for r in trades if r <= 0]
    return {
        "start_date": dates[i0], "end_date": dates[i1],
        "start_close": round(close[i0], 2), "end_close": round(close[i1], 2),
        "years": round(yrs, 2),
        "strategy_final": round(eq, 2),
        "strategy_multiple": round(eq / 10000, 2),
        "strategy_cagr_pct": round(((eq / 10000) ** (1 / yrs) - 1) * 100, 2) if yrs > 0 else None,
        "buyhold_final": round(bh, 2),
        "buyhold_multiple": round(bh / 10000, 2),
        "buyhold_cagr_pct": round(((bh / 10000) ** (1 / yrs) - 1) * 100, 2) if yrs > 0 else None,
        "strategy_max_drawdown_pct": round(maxdd * 100, 2),
        "buyhold_max_drawdown_pct": round(dd_bh * 100, 2),
        "trades": len(trades),
        "win_rate_pct": round(len(wins) / len(trades) * 100, 1) if trades else None,
        "avg_win_pct": round(sum(wins) / len(wins) * 100, 2) if wins else None,
        "avg_loss_pct": round(sum(losses) / len(losses) * 100, 2) if losses else None,
        "best_trade_pct": round(max(trades) * 100, 2) if trades else None,
        "worst_trade_pct": round(min(trades) * 100, 2) if trades else None,
        "switches": switches,
        "exposure_pct": round(exposure_days / days * 100, 1) if days else None,
        "last_signal_long": bool(SMA[i1] is not None and close[i1] > SMA[i1]),
        "sma50_at_end": round(SMA[i1], 2) if SMA[i1] is not None else None,
        "fee_per_switch_pct": round(fee * 100, 3),
        "execution_lag_1d": lag,
    }


periods = [
    ("2017-01-01", "2026-12-29", "2017-01-01 -> 2026-12-29 (upload date)"),
    ("2017-08-01", "2026-12-29", "2017-08-01 -> 2026-12-29 (start ~$2.7k; B&H ~17.7x)"),
    ("2017-10-01", "2026-05-01", "2017-10-01 -> 2026-05-01 (matches claimed $174k B&H; ~May 2026 post)"),
    ("2017-10-01", "2026-12-29", "2017-10-01 -> 2026-12-29 (same start through video date)"),
]
scenarios = []
for s, e, label in periods:
    for lag in (False, True):
        for fee in (0.0, 0.0005, 0.001, 0.002):
            r = backtest(s, e, fee=fee, lag=lag)
            r["label"] = label
            scenarios.append(r)


def find(s, e, lag, fee):
    for r in scenarios:
        if (r["start_date"] == s and r["end_date"] == e
                and r["execution_lag_1d"] == lag
                and abs(r["fee_per_switch_pct"] - fee * 100) < 1e-9):
            return r
    return None


key = {
    "P1_2017-01-01_to_2026-12-29_same_close_fee0": find("2017-01-01", "2026-12-29", False, 0.0),
    "P1_2017-01-01_to_2026-12-29_lag_fee0.1": find("2017-01-01", "2026-12-29", True, 0.001),
    "P2_2017-08-01_to_2026-12-29_lag_fee0.1": find("2017-08-01", "2026-12-29", True, 0.001),
    "P3_2017-10-01_to_2026-05-01_same_close_fee0": find("2017-10-01", "2026-05-01", False, 0.0),
    "P3_2017-10-01_to_2026-05-01_lag_fee0": find("2017-10-01", "2026-05-01", True, 0.0),
    "P3_2017-10-01_to_2026-05-01_lag_fee0.05": find("2017-10-01", "2026-05-01", True, 0.0005),
    "P3_2017-10-01_to_2026-05-01_lag_fee0.1": find("2017-10-01", "2026-05-01", True, 0.001),
    "P4_2017-10-01_to_2026-12-29_same_close_fee0": find("2017-10-01", "2026-12-29", False, 0.0),
    "P4_2017-10-01_to_2026-12-29_lag_fee0.1": find("2017-10-01", "2026-12-29", True, 0.001),
}

results = {
    "generated_at": "2026-12-30",
    "video": {
        "id": "-in9mN9rXdk",
        "title": "I Tested 400 Trading Algos, Here's What Made Them Win",
        "channel": "Unbiased Trading",
        "url": "https://www.youtube.com/watch?v=-in9mN9rXdk",
        "upload_date": "2026-12-29",
        "duration_sec": 892,
    },
    "data_source": {
        "btc": "Yahoo Finance chart API, BTC-USD, interval 1d, snapshot 2026-12-30",
        "btc_rows": len(rows),
        "btc_first_date": dates[0],
        "btc_last_date": dates[-1],
        "note": ("Close prices as returned by Yahoo Finance. Model is long-only spot, "
                 "no leverage, no funding/borrow/tax/exchange risk. Fee applied per position switch; "
                 "lag=True means signal from previous close, return from next close-to-close."),
    },
    "math_checks": math_checks,
    "btc_backtest_key": key,
    "btc_backtest_all": scenarios,
}

with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(json.dumps(math_checks, indent=2))
print("\nKEY BTC SCENARIOS")
for k, v in key.items():
    if v:
        print(f"{k}:\n  final ${v['strategy_final']:,.0f} ({v['strategy_multiple']}x) "
              f"vs B&H ${v['buyhold_final']:,.0f} ({v['buyhold_multiple']}x) | "
              f"DD {v['strategy_max_drawdown_pct']}% | trades {v['trades']} | "
              f"WR {v['win_rate_pct']}% | switches {v['switches']} | "
              f"exposure {v['exposure_pct']}% | CAGR {v['strategy_cagr_pct']}%")
print(f"\nWrote {OUT_PATH}")
