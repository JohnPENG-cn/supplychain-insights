#!/usr/bin/env python3
"""Publication charts for 另类数据分析 Issue #1. Numbers come only from attached CSVs."""
from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import MultipleLocator

HERE = Path(__file__).resolve().parent
C30_CSV = HERE / "census_c30_monthly_saar.csv"
EIA_CSV = HERE / "eia_commercial_sales_ytd_sep2026.csv"
PPI_TR_CSV = HERE / "fred_ppi_transformers.csv"
PPI_SW_CSV = HERE / "fred_ppi_switchgear.csv"
HS848620_CSV = HERE / "us_imports_848620_monthly.csv"
OUT = HERE
OUT.mkdir(parents=True, exist_ok=True)

FONT = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"
font_manager.fontManager.addfont(FONT)
plt.rcParams.update(
    {
        "font.family": "WenQuanYi Micro Hei",
        "axes.unicode_minus": False,
        "figure.facecolor": "#fffdf8",
        "axes.facecolor": "#fffdf8",
        "savefig.facecolor": "#fffdf8",
        "axes.edgecolor": "#c9c1b4",
        "axes.labelcolor": "#24312f",
        "xtick.color": "#4d5c59",
        "ytick.color": "#4d5c59",
        "text.color": "#24312f",
        "axes.titleweight": "medium",
        "axes.titlesize": 13,
        "axes.labelsize": 10.5,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
        "figure.dpi": 120,
        "savefig.dpi": 180,
        "axes.grid": True,
        "grid.color": "#e6dfd3",
        "grid.linewidth": 0.7,
        "axes.axisbelow": True,
    }
)

TEAL = "#0f6b63"
AMBER = "#b45309"
BLUE = "#1d4ed8"
SLATE = "#66716f"
CRIMSON = "#9f1239"
US_GRAY = "#3f4a48"


def parse_date(value: str) -> datetime:
    return datetime.strptime(value[:10], "%Y-%m-%d")


def save(fig: plt.Figure, name: str) -> None:
    path = OUT / name
    fig.savefig(path, bbox_inches="tight", pad_inches=0.28)
    plt.close(fig)
    print(f"wrote {path} ({path.stat().st_size} bytes)")


def chart_c30() -> None:
    rows = []
    with open(C30_CSV, newline="") as fh:
        for row in csv.DictReader(fh):
            if row["date"] < "2022-01-01" or not row["data_center"]:
                continue
            rows.append(row)

    dates = [parse_date(r["date"]) for r in rows]
    dc = [float(r["data_center"]) / 1000 for r in rows]
    elec = [float(r["power_electric"]) / 1000 for r in rows]
    chip = [float(r["mfg_comp_elec"]) / 1000 for r in rows]
    office = [float(r["office_general"]) / 1000 for r in rows]
    ratio = [float(r["data_center"]) / float(r["power_electric"]) * 100 for r in rows]

    fig, (ax1, ax2) = plt.subplots(
        2,
        1,
        figsize=(11.2, 8.4),
        sharex=True,
        gridspec_kw={"height_ratios": [2.15, 1.0], "hspace": 0.08},
    )

    ax1.plot(dates, dc, color=TEAL, lw=2.4, label="数据中心 Data Center")
    ax1.plot(dates, elec, color=AMBER, lw=2.0, label="电力设施 Electric Power")
    ax1.plot(dates, chip, color=BLUE, lw=1.8, label="计算机/电子厂房 Computer/Electronic Mfg")
    ax1.plot(dates, office, color=SLATE, lw=1.6, ls="--", label="普通办公楼 General Office")
    ax1.set_ylabel("私人施工支出 SAAR（十亿美元）")
    ax1.set_ylim(0, 170)
    ax1.yaxis.set_major_locator(MultipleLocator(20))
    ax1.legend(loc="upper left", frameon=False, ncol=2)
    ax1.set_title("美国私人施工：数据中心壳子在加速，电力设施跟不上（Census C30，2022-01 至 2026-10p）")
    ax1.annotate(
        "2026-10p 数据中心 $105.186B",
        xy=(dates[-1], dc[-1]),
        xytext=(-168, -22),
        textcoords="offset points",
        color=TEAL,
        fontsize=8.5,
        arrowprops={"arrowstyle": "-", "color": TEAL, "lw": 0.8},
    )
    ax1.annotate(
        "电子厂房 2024-06 见顶 $126.353B",
        xy=(datetime(2024, 6, 1), 126.353),
        xytext=(-168, 16),
        textcoords="offset points",
        color=BLUE,
        fontsize=8.5,
        arrowprops={"arrowstyle": "-", "color": BLUE, "lw": 0.8},
    )

    ax2.plot(dates, ratio, color=CRIMSON, lw=2.2)
    ax2.fill_between(dates, ratio, color=CRIMSON, alpha=0.10)
    ax2.set_ylabel("数据中心 / 电力施工（%，自算）")
    ax2.set_xlabel("月份")
    ax2.set_ylim(0, 85)
    ax2.yaxis.set_major_locator(MultipleLocator(10))
    ax2.annotate(
        "2022-01：12.5%",
        xy=(dates[0], ratio[0]),
        xytext=(12, 16),
        textcoords="offset points",
        color=CRIMSON,
        fontsize=8.5,
    )
    ax2.annotate(
        "2026-10p：70.4%",
        xy=(dates[-1], ratio[-1]),
        xytext=(-108, -18),
        textcoords="offset points",
        color=CRIMSON,
        fontsize=8.5,
        arrowprops={"arrowstyle": "-", "color": CRIMSON, "lw": 0.8},
    )
    ax2.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    fig.autofmt_xdate(rotation=0, ha="center")
    fig.text(
        0.01,
        0.01,
        "数据：US Census Bureau C30 privsatime，单位百万美元 SAAR，图中除以 1,000。2026-10 为初值 p。比值自算。",
        fontsize=8,
        color="#66716f",
    )
    save(fig, "chart1_c30_dc_vs_power.png")


def chart_eia() -> None:
    wanted = [
        ("Nebraska", "内布拉斯加 NE", TEAL),
        ("Ohio", "俄亥俄 OH", TEAL),
        ("Indiana", "印第安纳 IN", TEAL),
        ("Arizona", "亚利桑那 AZ", TEAL),
        ("Texas", "得克萨斯 TX", TEAL),
        ("Georgia", "佐治亚 GA", TEAL),
        ("U.S. Total", "全美平均 US", US_GRAY),
        ("Virginia", "弗吉尼亚 VA", AMBER),
        ("New York", "纽约 NY", SLATE),
        ("California", "加州 CA", SLATE),
    ]
    by_state = {}
    with open(EIA_CSV, newline="") as fh:
        for row in csv.DictReader(fh):
            by_state[row["state"]] = row

    labels = [item[1] for item in wanted][::-1]
    values = [float(by_state[item[0]]["comm_yoy_pct"]) for item in wanted][::-1]
    colors = [item[2] for item in wanted][::-1]
    diffs = [float(by_state[item[0]]["comm_diff_mwh_k"]) / 1000 for item in wanted][::-1]

    fig, ax = plt.subplots(figsize=(11.2, 6.6))
    bars = ax.barh(labels, values, color=colors, height=0.68)
    ax.axvline(float(by_state["U.S. Total"]["comm_yoy_pct"]), color=US_GRAY, lw=1.0, ls=":")
    ax.set_xlabel("商业用电同比（%，2026 年 1–9 月 vs 2025 年 1–9 月）")
    ax.set_title("数据中心热区在用电，老牌核心和沿海大州几乎没动（EIA 商业部门）")
    ax.set_xlim(0, 32)
    for bar, value, diff in zip(bars, values, diffs):
        ax.text(
            value + 0.25,
            bar.get_y() + bar.get_height() / 2,
            f"+{value:.2f}%   增量 {diff:.2f} TWh",
            va="center",
            ha="left",
            fontsize=8.5,
            color="#24312f",
        )
    fig.text(
        0.01,
        0.01,
        "数据：EIA Electric Power Monthly Table 5.04.B。商业部门含数据中心，也含写字楼商场。同比与增量为表内原值；TWh = 百万千瓦时 / 1,000。",
        fontsize=8,
        color="#66716f",
    )
    save(fig, "chart2_eia_commercial_yoy.png")


def chart_ppi() -> None:
    def load(path: Path, col: str) -> tuple[list[datetime], list[float]]:
        dates, values = [], []
        with open(path, newline="") as fh:
            for row in csv.DictReader(fh):
                if row[col] in ("", "."):
                    continue
                dt = parse_date(row["observation_date"])
                if dt < datetime(2020, 1, 1):
                    continue
                dates.append(dt)
                values.append(float(row[col]))
        return dates, values

    t_dates, t_raw = load(PPI_TR_CSV, "PCU335311335311")
    s_dates, s_raw = load(PPI_SW_CSV, "PCU335313335313")
    t_base = t_raw[0]
    s_base = s_raw[0]
    t_idx = [v / t_base * 100 for v in t_raw]
    s_idx = [v / s_base * 100 for v in s_raw]

    fig, ax = plt.subplots(figsize=(11.2, 6.4))
    ax.axvspan(datetime(2026, 7, 1), datetime(2026, 11, 30), color="#f3d7b0", alpha=0.45, zorder=0)
    ax.plot(t_dates, t_idx, color=TEAL, lw=2.3, label="电力变压器 PPI  PCU335311335311")
    ax.plot(s_dates, s_idx, color=AMBER, lw=2.1, label="开关设备 PPI  PCU335313335313")
    ax.set_ylabel("定基指数（2020-01 = 100，自算）")
    ax.set_xlabel("月份")
    ax.set_ylim(90, 210)
    ax.set_title("变压器和开关设备出厂价：2026 年下半年再度抬头")
    ax.legend(loc="upper left", frameon=False)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    fig.autofmt_xdate(rotation=0, ha="center")
    ax.annotate(
        "变压器 2026-06→11 +5.7%（自算）",
        xy=(datetime(2026, 8, 1), t_idx[-4]),
        xytext=(-210, -28),
        textcoords="offset points",
        color=TEAL,
        fontsize=8.5,
        arrowprops={"arrowstyle": "-", "color": TEAL, "lw": 0.8},
    )
    ax.annotate(
        "开关设备 2026-11 同比 +13.87%（自算）",
        xy=(datetime(2026, 11, 1), s_idx[-1]),
        xytext=(-250, 18),
        textcoords="offset points",
        color=AMBER,
        fontsize=8.5,
        arrowprops={"arrowstyle": "-", "color": AMBER, "lw": 0.8},
    )
    fig.text(
        0.01,
        0.01,
        "数据：FRED / BLS PPI，截至 2026-11。指数以 2020-01 为 100 自算。阴影为 2026 年下半年。",
        fontsize=8,
        color="#66716f",
    )
    save(fig, "chart3_ppi_transformers_switchgear.png")


def chart_hs848620() -> None:
    dates, values = [], []
    with open(HS848620_CSV, newline="") as fh:
        for row in csv.DictReader(fh):
            if row["partner_code"] != "0":
                continue
            dates.append(datetime.strptime(row["period"] + "-01", "%Y-%m-%d"))
            values.append(float(row["value_usd"]) / 1_000_000)

    fig, ax = plt.subplots(figsize=(11.2, 6.2))
    ax.axvspan(datetime(2026, 8, 1), datetime(2026, 10, 31), color="#f3d7b0", alpha=0.45, zorder=0)
    ax.plot(dates, values, color=TEAL, lw=2.4, marker="o", ms=4.5)
    ax.set_ylabel("美国进口金额（百万美元）")
    ax.set_xlabel("月份")
    ax.set_ylim(0, 1800)
    ax.yaxis.set_major_locator(MultipleLocator(200))
    ax.set_title("美国半导体设备进口：2026 年 8 月起明显抬升（HS 848620）")
    ax.annotate(
        "2026-10  $1,558.7M",
        xy=(dates[-1], values[-1]),
        xytext=(-128, -28),
        textcoords="offset points",
        color=TEAL,
        fontsize=8.5,
        arrowprops={"arrowstyle": "-", "color": TEAL, "lw": 0.8},
    )
    ax.annotate(
        "2025-10  $351.4M",
        xy=(datetime(2025, 10, 1), 351.4),
        xytext=(-28, -42),
        textcoords="offset points",
        color=SLATE,
        fontsize=8.5,
        arrowprops={"arrowstyle": "-", "color": SLATE, "lw": 0.8},
    )
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    fig.autofmt_xdate(rotation=0, ha="center")
    fig.text(
        0.01,
        0.01,
        "数据：UN Comtrade 美国 HS 848620 月度进口，partner = World。阴影为 2026 年 8–10 月。2026 年 11 月尚未公布。",
        fontsize=8,
        color="#66716f",
    )
    save(fig, "chart_hs848620_us_imports.png")


if __name__ == "__main__":
    chart_c30()
    chart_eia()
    chart_ppi()
    chart_hs848620()
