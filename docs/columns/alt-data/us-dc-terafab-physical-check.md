---
title: 壳子在加速，电还没跟上：用免费物理数据核对全美数据中心和 Terafab
description: Census 施工、EIA 电量、FRED 电气 PPI、ERCOT 队列和 Sentinel-2 卫星图交叉核对。停工和纯 PPT 被证伪；真正的剪刀差在电网、变压器开关设备和投产许可。不构成投资建议。
---

# 壳子在加速，电还没跟上：用免费物理数据核对全美数据中心和 Terafab

<p class="brief-meta">另类数据分析 · 第 1 期 · 发布 2026-12-22 · 数据收到 2026-12-22 · 补充 2026-12-28</p>

<!--@include: @/snippets/alt-data-note.md-->

市场这半年反复讲两句话。一句是全美数据中心已经停工待产。另一句是 Terafab 还停在发布会。这两句都能被免费物理数据直接核对。核对完，结论很干脆：**极端停工和纯 PPT 都不成立；真正拉开差距的，是壳子和土方的速度，对不上电网、电气设备和投产许可的速度。**

采购如果只看工地热不热闹，会把「壳子在盖」读成「货和电已经到位」。这篇按物理链条往下拆：土建 → 电网闸门 → 变压器和开关设备 → 电表上的千瓦时。Terafab 同样拆开：清表和进场道路 → 雨水、大气、废水许可 → 765kV 变电站和资本开支上修。

数据截止日期：Census C30 到 2026 年 10 月初值，EIA 到 2026 年 1–9 月，FRED PPI 到 2026 年 11 月，Sentinel-2 到 2026 年 12 月 16 日。原始表可以下载：[C30](/columns/alt-data/census_c30_monthly_saar.csv)、[EIA](/columns/alt-data/eia_commercial_sales_ytd_sep2026.csv)、[变压器 PPI](/columns/alt-data/fred_ppi_transformers.csv)、[开关设备 PPI](/columns/alt-data/fred_ppi_switchgear.csv)。

## 先给结论

::: judgment
四条检验里，两条市场叙事被证伪，两条硬约束被证实。

- 「全美数据中心已经停工」：证伪。2026 年 10 月数据中心私人施工 SAAR 为 105,186（百万美元），同比 +93.86%（自算）。俄亥俄、印第安纳、亚利桑那 2026 年 1–9 月商业用电同比分别是 +14.73%、+14.33%、+13.89%。电已经进了一部分新热区。
- 「建得出壳、接不上电」：证实。同期电力设施施工同比只有 +16.14%（自算）。数据中心施工相对电力施工的比值，从 2022 年 1 月的 12.50% 升到 2026 年 10 月的 70.41%（自算）。ERCOT 大型负载申请约 474 GW，获批通电 9,456 MW。变压器 PPI 在 2026 年 6 月到 11 月再涨 +5.72%（自算）。
- 「Terafab 还没动土」：证伪。Sentinel-2 显示 Grimes County 生产厂核心区 2026 年 7 月到 12 月清表 952.6 英亩（自算），并出现南接 SH 30 的进场道路。奥斯汀 Giga Texas 东侧同期出现大型新建筑。
- 「土方快，所以 2028 年量产按期」：目前站不住。生产厂公开记录里能查到的是雨水施工许可；自建燃气电站大气许可和废水许可截至 2026 年 12 月仍未查到。765kV 变电站要到 2027 年 1 月 14 日才进 ERCOT 区域规划审议。奥斯汀研发厂披露投资从约 30 亿美元升到 80 亿美元。
:::

对采购，这句话可以先记住：**壳子和土方已经不是瓶颈。瓶颈在电、在变压器和开关设备、在投产许可。** 交期、锁量和付款节点，要按这三层来排，不要按发布会日期来排。

## 假设和物理判定

| 检验假设 | 物理侧证据 | 判定 |
| --- | --- | --- |
| 全美数据中心实际已停工，进度不及预期 | [Census C30](https://www.census.gov/construction/c30/historical_data.html)：数据中心施工从 2026 年 1 月 56,211 升到 10 月初值 105,186（百万美元 SAAR），年内 +87.13%（自算）。[EIA](https://www.eia.gov/electricity/monthly/)：OH / IN / AZ 商业用电同比 +14.73% / +14.33% / +13.89%。 | 证伪。土建和部分州的用电都在走。 |
| 数据中心正面临建得出壳、接不上电 | 电力施工 2026 年 10 月同比 +16.14%，远低于数据中心 +93.86%（自算）。[ERCOT 队列汇总](https://dchub.cloud/grid/ercot)：约 474 GW 申请，9,456 MW 获批通电。[FRED 变压器 PPI](https://fred.stlouisfed.org/series/PCU335311335311) 2026 年下半年再抬头。 | 证实。错配在电网和电气交付。 |
| Terafab 是纯嘴炮，还没真正动土 | [Sentinel-2 L2A](https://earth-search.aws.element84.com/v1/search) 10 米影像：生产厂 7–12 月核心区清表 952.6 英亩（自算）；Giga Texas 东侧出现大型新建筑。[KBTX](https://www.kbtx.com/2026/12/17/new-satellite-images-reveal-terafab-development-amid-new-gibbons-creek-transmission-station-plans/) 报道两条通往 30 号公路的进场道路。 | 证伪。土方和外壳已经发生。 |
| 土方快，等于 2028 年量产按期兑现 | [Grimes Growth Watch](https://grimesgrowthwatch.beehiiv.com/p/terafab-s-paper-trail-is-thin-spacex-is-in-court-to-keep-some-of-it-private) 与 [TexasDataCenter](https://texasdatacenter.org/facility/spacex-terafab-anderson/)：生产厂目前能核对到雨水施工许可；大气、废水许可未见。765kV 站尚未批复动工。[CloudNews](https://cloudnews.tech/tesla-terafab-research-fab-austin-8-billion-cost/)：奥斯汀研发厂投资披露升至 80 亿美元。 | 高度存疑。投产约束还没解开。 |

## 场景一：全美数据中心——土建没停，卡在电网和电气交付

物理链条分四层。第一层看壳子有没有在盖。第二层看电表有没有在转。第三层看变压器和开关设备贵不贵。第四层看电网让不让接。四层对不上，才是这篇要抓的剪刀差。

### 第一层：Census C30 施工账本

::: fact
[美国普查局 C30 建筑施工支出历史表](https://www.census.gov/construction/c30/historical_data.html)统计的是实际完成工作量（Value Put in Place），按年率折成 SAAR，单位是百万美元。它记的是工地上已经做完的量，不是新闻稿里的投资计划。2026 年 10 月是初值，表内标记为 `Oct-26p`。

| 月份 | 数据中心 | 电力设施 | 计算机/电子厂房 | 普通办公楼 |
| --- | ---: | ---: | ---: | ---: |
| 2022-01 | 10,959 | 87,706 | 26,223 | 64,558 |
| 2024-06 | 35,304 | 122,184 | 126,353 | 53,776 |
| 2025-10 | 54,260 | 128,630 | 84,387 | 51,064 |
| 2026-01 | 56,211 | 129,880 | 66,997 | 46,552 |
| 2026-04 | 61,859 | 131,606 | 57,885 | 45,412 |
| 2026-06 | 72,695 | 138,550 | 52,134 | 45,667 |
| 2026-07 | 80,718 | 142,825 | 52,458 | 45,999 |
| 2026-10p | 105,186 | 149,390 | 51,906 | 45,895 |

2024 年 6 月计算机/电子厂房施工 126,353，是 2022 年以来这条序列的高点。到 2026 年 10 月回落到 51,906，同比 −38.49%（自算）。同一时点，数据中心施工 105,186，是电子厂房的 2.03 倍（自算）。普通办公楼从 2022 年 1 月的 64,558 降到 2026 年 10 月的 45,895。
:::

![美国私人施工 SAAR：数据中心、电力设施、计算机/电子厂房、普通办公楼，以及数据中心相对电力施工的比值。2022-01 至 2026-10p。比值自算。](/columns/alt-data/chart1_c30_dc_vs_power.png)

::: fact
自算，底数全部来自上表和下载的 C30 月序列：

- 数据中心施工 2026 年 10 月同比：105,186 / 54,260 − 1 = **+93.86%**。
- 电力设施施工同期同比：149,390 / 128,630 − 1 = **+16.14%**。
- 数据中心 / 电力设施：2022 年 1 月 10,959 / 87,706 = **12.50%**；2026 年 10 月 105,186 / 149,390 = **70.41%**。
- 2026 年 1 月到 10 月，数据中心施工从 56,211 升到 105,186，年内 **+87.13%**。
:::

如果全美数据中心真的大面积停工，C30 这条线会走平或掉头。2026 年 4 月以后，它走的是反方向：4 月 61,859，6 月 72,695，7 月 80,718，10 月初值 105,186。土建队伍在赶壳子。电力设施也在涨，但斜率完全不是一个量级。

::: judgment
采购读这张图，不要读成「数据中心资本开支已经全部变成可交付机柜」。C30 证明的是壳子和现场工作量还在加速。它证明不了这些壳子都已经拿到并网许可，也证明不了变压器和开关设备已经排进交付。电子厂房施工从 2024 年高点回落，说明上一轮芯片厂房潮已经过了施工高峰；这一轮工地热度转到了数据中心。两类厂房不要并成一句「制造业都在扩」。
:::

### 第二层：EIA 电表

壳子盖完，机器要转，电表才会动。美国统计里，数据中心用电记在商业部门。商业部门也包含写字楼和商场，所以不能把某一州的全部增量都记到数据中心头上。能做的，是把新热区和老牌核心、沿海大州放在一起比。

::: fact
[EIA Electric Power Monthly](https://www.eia.gov/electricity/monthly/) Table 5.04.B 给出各州商业售电量。下表是 2026 年 1–9 月累计相对 2025 年同期。原表单位是百万千瓦时；文中 TWh 按 1 TWh = 1,000 百万千瓦时换算。

| 地区 | 2026 年 1–9 月 | 2025 年 1–9 月 | 同比 | 增量 |
| --- | ---: | ---: | ---: | ---: |
| 内布拉斯加 NE | 13,326 | 11,122 | +19.82% | 2,204 |
| 俄亥俄 OH | 49,199 | 42,882 | +14.73% | 6,317 |
| 印第安纳 IN | 21,871 | 19,129 | +14.33% | 2,742 |
| 亚利桑那 AZ | 32,638 | 28,657 | +13.89% | 3,981 |
| 得克萨斯 TX | 142,669 | 131,616 | +8.40% | 11,053 |
| 佐治亚 GA | 46,709 | 43,481 | +7.42% | 3,228 |
| 全美 US | 1,184,250 | 1,138,239 | +4.04% | 46,011 |
| 弗吉尼亚 VA | 67,871 | 65,442 | +3.71% | 2,429 |
| 纽约 NY | 55,100 | 54,951 | +0.27% | 149 |
| 加州 CA | 85,293 | 85,206 | +0.10% | 87 |

NE、OH、IN、AZ、TX、GA 六州增量合计 29,525 百万千瓦时，占全美商业用电增量 46,011 的 **64.17%**（自算）。
:::

![EIA 2026 年 1–9 月商业用电同比：数据中心新热区、全美平均、弗吉尼亚，以及加州和纽约。](/columns/alt-data/chart2_eia_commercial_yoy.png)

电已经在流。而且流向很清楚：中西部和西南几个新热区的商业用电增速，明显高于全美 +4.04%。北弗吉尼亚仍是大体量市场，1–9 月商业用电 67,871，但同比只有 +3.71%，低于全国。加州 +0.10%、纽约 +0.27%，几乎走平。

::: judgment
「机房停工、算力没上架」和这组电表对不上。至少在这六个州，2026 年前九个月的商业用电已经明显高于上年。采购如果给这些州的数据中心项目供配电、冷却或机电配套，需求侧不是空的。同时，EIA 最新只到 2026 年 9 月，看不见得州 8 月停审之后第四季度的通电变化。电表能证伪「完全没上电」，还不能给第四季度的并网延期定量。
:::

### 第三层：变压器和开关设备 PPI

机房要通电，瓶颈件通常先体现在出厂价和交期上。交期没有全国免费月序列。出厂价有。

::: fact
[FRED：电力变压器 PPI，PCU335311335311](https://fred.stlouisfed.org/series/PCU335311335311) 与 [FRED：开关设备 PPI，PCU335313335313](https://fred.stlouisfed.org/series/PCU335313335313)，原始指数如下。

| 月份 | 变压器 PPI | 开关设备 PPI |
| --- | ---: | ---: |
| 2020-01 | 255.500 | 217.200 |
| 2025-11 | 455.803 | 364.347 |
| 2026-01 | 455.931 | 376.630 |
| 2026-06 | 456.602 | 394.815 |
| 2026-07 | 474.831 | 397.287 |
| 2026-11 | 482.724 | 414.894 |

自算：

- 变压器 2026 年 1 月到 6 月：456.602 / 455.931 − 1 = **+0.15%**，上半年几乎走平。
- 变压器 2026 年 6 月到 11 月：482.724 / 456.602 − 1 = **+5.72%**。其中 7 月一个月：474.831 / 456.602 − 1 = **+3.99%**。
- 变压器 2026 年 11 月同比：482.724 / 455.803 − 1 = **+5.91%**。相对 2020 年 1 月：**+88.93%**。
- 开关设备 2026 年 11 月同比：414.894 / 364.347 − 1 = **+13.87%**。相对 2020 年 1 月：**+91.02%**。
- 开关设备 2026 年 6 月到 11 月：414.894 / 394.815 − 1 = **+5.09%**。
:::

![变压器与开关设备 PPI，2020-01 至 2026-11。指数以 2020-01 为 100，自算。阴影为 2026 年下半年。](/columns/alt-data/chart3_ppi_transformers_switchgear.png)

2025 年底到 2026 年 6 月，变压器价格横了大约半年。市场容易把横盘读成交期缓解。7 月开始，变压器 PPI 离开平台，和数据中心月度施工从 6 月 72,695 冲到 10 月 105,186 落在同一段时间。开关设备没有横盘那么久，11 月同比仍有 +13.87%。

::: judgment
对采购，这是比土建新闻更近的信号。变压器和开关设备是数据中心和电厂都要抢的长交期件。价格在 2026 年下半年重新抬头，说明瓶颈件没有进入宽松段。已经锁到产能和交期的项目，比只锁了土地和总包的项目更接近可通电。没锁电气设备的二线项目，后面更可能面对溢价和排队，而不是「行业一起停工」。PPI 是出厂价，不是成交交期；具体周数仍要问供应商，不能从指数反推。
:::

### 第四层：电网闸门

土建、电表、设备价格之后，最后一道门是电网批不批通电。

::: fact
- [DC Hub 汇总的 ERCOT 披露](https://dchub.cloud/grid/ercot)：2026 年 6 月大型负载并网申请约 474 GW，约 90% 为数据中心；实际获批通电 9,456 MW。按 9.456 / 474 自算，转化率约 **2.0%**。
- [Utility Dive 引述 BNEF](https://www.utilitydive.com/news/texas-data-center-pause-puts-us-pipeline-risk-of-delay-bnef/827185/)：2026 年 8 月 3 日得州方面暂停 ERCOT 数据中心并网审批并启动核查，直接影响 49.8 GW 项目，约占全美在途管线 20%。
- [Texas Politics 2026-12-21](https://texaspolitics.com/2026/12/21/ercot-reopens-power-approvals-for-cleared-data-centers/)：ERCOT 对 Batch Zero 审核通过的 208 个基础负荷项目、合计 72.8 GW 重新放行；同批次仍有 136 个项目、合计 107.3 GW 留在二次系统研究。
- [Utility Dive 2026-09-30](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)：FERC 驳回 PJM 数据中心兜底电力采购方案的部分条款，PJM 推迟原定 9 月 30 日启动的拍卖。
:::

得州这一侧，门后来重新开了一条缝，但只对一部分项目开。本站产业链情报中心另有一篇按 ERCOT 原件核对的记录：[德州 180GW：解冻只开了一半门](/briefs/texas-180gw)。那一篇用的是 ERCOT 原表兆瓦数。本篇电网数字只采用本期附件报告里已经核过的口径，两套数字不要混加。

::: judgment
电网闸门解释了为什么 C30 和 EIA 可以同时为真：一部分项目已经通电，所以电表在涨；更大一截申请还停在队列里，所以「接不上电」也不是空话。对供应商，风险更像交付节奏被拉长、电气设备继续紧、没锁到电力的项目往后滑，而不是全国数据中心工地一起停。
:::

### 场景一：事实、判断、未知

::: fact
2026 年 10 月美国数据中心私人施工 105,186（百万美元 SAAR），同比 +93.86%（自算）。电力设施同期 149,390，同比 +16.14%（自算）。2026 年 1–9 月，俄亥俄、印第安纳、亚利桑那商业用电同比 +14.73%、+14.33%、+13.89%；弗吉尼亚 +3.71%；加州 +0.10%；纽约 +0.27%。2026 年 11 月变压器、开关设备 PPI 相对 2020 年 1 月分别上涨 88.93%、91.02%（自算）。ERCOT 8 月停审后，12 月对 Batch Zero 中 72.8 GW 基础负荷放行，107.3 GW 仍需继续研究。出处见上文各条链接。
:::

::: judgment
做空「数据中心土建崩盘」，目前没有物理依据。工地在加速，电也在往新热区走。更站得住的风险是错配：2026 年铺开的壳子，要在 2027–2028 年变成可通电机房，但并网审批、输电和高压变压器开关设备已经是硬约束。结果更可能是通电延期、电气设备溢价拉长、没锁住电力和设备的项目承压。这是判断，不是已经发生的全行业停工。
:::

::: unknown
Census C30 拆不开「已经拿到电网批文的项目」和「先建壳、再赌通电的项目」各占多少。EIA 商业用电目前只到 2026 年 9 月，测不到 8 月得州停审对第四季度新增通电的滞后影响。PPI 看不到分电压等级的变压器交期，也看不到开关设备的实际排产周数。
:::

## 场景二：Terafab——卫星确认土方很快，批文和电力仍是硬坎

Terafab 最容易被讲混的，是把两个厂址当成一个工地。奥斯汀 Giga Texas 旁边是研发试产厂。Grimes County、旧 Gibbons Creek 一带是生产级厂。卫星、许可和投资口径，必须分开读。

### 先把两个厂址拆开

::: fact
下表数字来自本期核对过的公开报道和县级、州级披露汇编，出处见各行。

| 维度 | 奥斯汀研发试产厂（Giga Texas 旁） | Grimes County 生产厂（Gibbons Creek） |
| --- | --- | --- |
| 定位 | Tesla 主导的研发与试产学习厂，覆盖设计、工艺开发和测试验证。[CloudNews](https://cloudnews.tech/tesla-terafab-research-fab-austin-8-billion-cost/) | SpaceX / TeraFab AI, LLC 主导的多期量产厂，口径含逻辑、存储、封装测试。[TexasDataCenter](https://texasdatacenter.org/facility/spacex-terafab-anderson/) |
| 投资披露 | 2026 年 4 月约 30 亿美元；2026 年 12 月 18 日得州方面披露升至 80 亿美元，并有 4,000 万美元州半导体基金补贴。[CloudNews](https://cloudnews.tech/tesla-terafab-research-fab-austin-8-billion-cost/) | 2026 年 8 月披露一期超过 168 亿美元、3,000 个岗位，并有 3,000 万美元企业基金；县级听证和 JETI 申请里出现过 550 亿到 1,190 亿美元的更高口径。[TexasDataCenter](https://texasdatacenter.org/facility/spacex-terafab-anderson/) |
| 对外时间表 | 2027 年上半年设备调试，2027 年 5–6 月流片测试，2028 年底目标量产。[CloudNews](https://cloudnews.tech/tesla-terafab-research-fab-austin-8-billion-cost/) | 县级税收安排要求 2030 年前至少投入 50 亿美元、2035 年前提供 1,800 个岗位。[TexasDataCenter](https://texasdatacenter.org/facility/spacex-terafab-anderson/) |
| 本期卫星看到的 | 2026 年 1 月到 12 月，Giga Texas 东侧扩建区出现大型新建工业建筑。影像来自 [Element84 Earth Search](https://earth-search.aws.element84.com/v1/search)。 | 2026 年 7 月到 12 月，核心区清表平整，并修通南接 SH 30 的道路。对照报道见 [KBTX](https://www.kbtx.com/2026/12/17/new-satellite-images-reveal-terafab-development-amid-new-gibbons-creek-transmission-station-plans/)。 |
:::

奥斯汀那一笔，80 / 30 − 1 = **+166.67%**（自算）。8 个月里披露口径上修了这么多，采购不能再按 4 月的 30 亿美元去理解设备盘子。上修原因官方没有拆开，见后文未知。

### 卫星：生产厂 5 个月清表 952.6 英亩

影像全部来自免费的 [Element84 Earth Search STAC](https://earth-search.aws.element84.com/v1/search)，传感器是欧空局 Sentinel-2 L2A，分辨率 10 米。生产厂场景编号：`S2A_14RQU_20260102_0_L2A`、`S2C_14RQU_20260709_0_L2A`、`S2C_14RQU_20261216_0_L2A`。1 月 2 日和 12 月 16 日元数据云量接近 0；7 月 9 日元数据云量 0.782%。清表面积用 NDVI 和亮度变化自算，阈值是 ΔNDVI < −0.18 且亮度增幅 > 25。

![Sentinel-2 L2A 10 米四联图：Terafab Grimes County 生产厂 2026-01-02、07-09、12-16，以及 1 月到 12 月的清表检测。](/columns/alt-data/terafab_gibbons_creek_full_2026.webp)

::: fact
[gibbons_creek_stats.json](/columns/alt-data/gibbons_creek_stats.json) 记录的核心区清表：2026 年 7 月 122.8 英亩；2026 年 12 月 952.6 英亩、385.5 公顷。图上标注约 953 英亩、386 公顷，和这组自算一致。同一文件里，更大范围合计清表 1,021.2 英亩、413.3 公顷。正文主口径用核心区 952.6 英亩，因为四联图标注的是核心厂区。

[KBTX 2026-12-16 报道](https://www.kbtx.com/2026/12/17/new-satellite-images-reveal-terafab-development-amid-new-gibbons-creek-transmission-station-plans/)写到两条通往 30 号公路的进场道路，以及现场已出现混凝土结构。卫星图和这篇地方报道对得上。

本期报告还记录了对外口径：控制面积约 13,000 英亩，厂区约 3,000 英亩。按 952.6 / 3,000 自算，核心区清表大约相当于厂区口径的 **31.75%**。13,000 和 3,000 是披露口径，不是卫星测出来的产权面积。
:::

1 月 2 日，这块地还是林地和旧电厂周边。7 月 9 日，雨水施工许可生效后不久，只看得到细长清表带，核心区 122.8 英亩。12 月 16 日，中部出现大块平整场地，南侧道路接到 SH 30。土方速度是真的。

![Sentinel-2 L2A 10 米三联图：Tesla Giga Texas 及东侧 Terafab 研发扩建区，2026-01-02、07-09、12-16。](/columns/alt-data/terafab_giga_texas_2026.webp)

::: fact
奥斯汀场景边界见 [satellite_metadata.json](/columns/alt-data/satellite_metadata.json)：西经 97.632–97.604，北纬 30.208–30.236。三期真彩色来源分别是 `S2A_14RPU_20260102_0_L2A`、`S2C_14RPU_20260709_1_L2A`、`S2C_14RPU_20261216_0_L2A`。对比 1 月 2 日和 12 月 16 日，主厂房正东侧原先的裸土或停车场位置，出现一座大型矩形工业建筑；SH 130 西北侧也新增了成片灰色场地。10 米分辨率能确认大型屋面和场地变化，测不出洁净室内部进度。
:::

### 许可和电力：土方之后才是晶圆厂的门槛

只看卫星，容易把推土机速度写成量产进度。晶圆厂要投产，还要电、水、大气和废水许可，以及洁净室机电。生产厂目前公开能核对到的，主要还停在施工雨水这一层。

| 节点 | Grimes County 生产厂 | 奥斯汀 Giga Texas 研发厂 | 状态 |
| --- | --- | --- | --- |
| 土地和土方 | 核心区清表 952.6 英亩（自算），进场道路已出现 | 东侧大型新建筑已出现 | 卫星证实 |
| 地方激励 | 2026-06-03 县级税收安排投票 4 比 1 通过；口径为 35 年每年固定缴 2,000 万美元，另加 1,000 万美元前期款。[TexasDataCenter](https://texasdatacenter.org/facility/spacex-terafab-anderson/) | 2026-12-18 披露 4,000 万美元州半导体基金补贴，对应 80 亿美元投资口径。[CloudNews](https://cloudnews.tech/tesla-terafab-research-fab-austin-8-billion-cost/) | 已发生 |
| 施工许可 | TCEQ 雨水施工许可 TXR1535YT，运营方 SpaceX，2026-07-05 生效，覆盖清表与土方。[Grimes Growth Watch](https://grimesgrowthwatch.beehiiv.com/p/terafab-s-paper-trail-is-thin-spacex-is-in-court-to-keep-some-of-it-private) | 本期附件未给出奥斯汀厂单独的施工许可编号 | 生产厂已生效 |
| 大气许可 | 自建燃气电站大气排放许可，截至 2026-12 公开记录未查到。[Grimes Growth Watch](https://grimesgrowthwatch.beehiiv.com/p/terafab-s-paper-trail-is-thin-spacex-is-in-court-to-keep-some-of-it-private) | 本期附件未给出研发厂单独的大气许可状态 | 生产厂仍缺 |
| 废水许可 | 自建废水处理排放许可，截至 2026-12 公开记录未查到。[TexasDataCenter](https://texasdatacenter.org/facility/spacex-terafab-anderson/) | 本期附件未给出研发厂单独的废水许可状态 | 生产厂仍缺 |
| 输电 | TMPA 拟建 Gibbons Creek 765kV 变电站，投资 5.713 亿美元，输电能力增加 2,700 MW；2027-01-14 才进入 ERCOT 区域规划组审议。[KBTX](https://www.kbtx.com/2026/12/17/new-satellite-images-reveal-terafab-development-amid-new-gibbons-creek-transmission-station-plans/) | 研发厂用电接入细节，本期附件没有单独的并网批复 | 尚未批复动工 |
| 资本开支 | 一期披露超过 168 亿美元；更高口径到 550 亿–1,190 亿美元，来源层级不同，不能加成一个总数 | 30 亿美元上修到 80 亿美元，+166.67%（自算） | 口径仍在变 |
| 公开档案 | SpaceX 在 2026 年 7 月后起诉得州总检察长与县政府，试图阻止公开税收减免申请与购地档案。[Grimes Growth Watch](https://grimesgrowthwatch.beehiiv.com/p/terafab-s-paper-trail-is-thin-spacex-is-in-court-to-keep-some-of-it-private) | 投资上修见 12 月州级披露 | 部分文件不可见 |

雨水许可只覆盖清表和土方。它能解释卫星上为什么 7 月以后工地突然加快，不能解释 2028 年能不能量产。燃气电站没有大气许可，生产厂就还没有一条已经获批的自备电源路径。废水许可没有落地，晶圆厂的水和排放也还没过门。765kV 站要到 2027 年 1 月才进入规划审议，说明外部大电网也还没走到开工批复。

::: judgment
Terafab 已经不是发布会项目。土方、道路和奥斯汀东侧新建筑，都是物理事实。当前进度证明的是土建执行力，不是工艺投产。接下来更硬的观察点有两个。一是奥斯汀研发厂能不能在 2027 年 5–6 月做出测试流片，同时把 30 亿到 80 亿美元的上修解释清楚。二是 Grimes County 能不能在 2027 年上半年前后，把燃气电站大气许可、废水许可和 765kV 变电站往前推。在这些节点出现之前，只凭卫星上的清表速度去外推 2028 年量产，依据不够。
:::

### 场景二：事实、判断、未知

::: fact
卫星自算显示，Grimes County 核心区 2026 年 7 月清表 122.8 英亩，12 月清表 952.6 英亩。奥斯汀 Giga Texas 东侧 2026 年内出现大型新建筑。生产厂已有县级税收安排和 TCEQ 雨水施工许可 TXR1535YT；大气许可、废水许可截至 2026 年 12 月未见公开记录。765kV 变电站披露投资 5.713 亿美元，2027 年 1 月 14 日才进入 ERCOT 区域规划审议。奥斯汀研发厂投资披露从约 30 亿美元升至 80 亿美元。出处见上文链接。
:::

::: judgment
把 Terafab 写成空壳，和卫星、许可对不上。把土方速度写成量产倒计时，和大气、废水、765kV 也对不上。对供应链，近端能看见的是土建、钢构、场地机电和施工临电；前道设备、超纯水、工艺排气和稳定高压电源，还没有同等强度的公开证据。
:::

::: unknown
奥斯汀研发厂投资从 30 亿美元升到 80 亿美元，是设备涨价、工艺范围变化，还是统计口径合并，公开材料没有拆开。Grimes County 光刻、刻蚀等前道设备的下单和交期，没有公开数据。被诉讼牵涉的税收和土地文件细节，目前不可见。10 米卫星也看不见洁净室内部安装。
:::

## 可复用的免费物理数据工具箱

卫星图最容易传播，也最容易被误读。只看到清表，会把「动土」写成「投产」。比较稳的做法，是按物理链条把审批、动土、土建、电网、瓶颈件和电表串起来。下面这些源，都是本期实际用过、可以免费打开的。

| 物理环节 | 免费数据源 | 更新和滞后 | 采购和周期上怎么读 |
| --- | --- | --- | --- |
| 1. 审批与拿地 | 州环保许可库，例如 TCEQ 雨水、大气、废水；县议会记录；州级税收安排。入口汇编见 [TexasDataCenter](https://texasdatacenter.org/facility/spacex-terafab-anderson/) 与 [Grimes Growth Watch](https://grimesgrowthwatch.beehiiv.com/p/terafab-s-paper-trail-is-thin-spacex-is-in-court-to-keep-some-of-it-private) | 周更，接近同步 | 只批雨水许可，通常只说明可以动土。大气和废水许可还没出现，就还没走到投产门槛。 |
| 2. 动土与清表 | [Sentinel-2 L2A，Element84 Earth Search](https://earth-search.aws.element84.com/v1/search)，10 米 | 大约 5 天重访，滞后 1–2 天 | 用近红外和红光看植被下降，能量清表、道路和大型屋面。量不出机柜上架，也量不出光刻机进场。 |
| 3. 土建工作量 | [Census C30](https://www.census.gov/construction/c30/historical_data.html)，数据中心和电力设施分开列 | 月更，大约滞后 1 个月；最新月常为初值 p | 核对方口头 CapEx 有没有变成现场工作量。用数据中心 / 电力施工比值，看壳子和电源基建是否错位。比值自算。 |
| 4. 电网闸门 | [ERCOT 大型负载与 Batch Zero 汇总](https://dchub.cloud/grid/ercot)；[PJM / FERC 相关报道](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/) | 月更或事件驱动 | 把排队容量和获批通电容量分开。政策停审会先打在通电节奏上，不一定先打在土建支出上。 |
| 5. 瓶颈件价格 | [变压器 PPI](https://fred.stlouisfed.org/series/PCU335311335311)、[开关设备 PPI](https://fred.stlouisfed.org/series/PCU335313335313) | 月更，大约滞后 2–3 周 | 价格横盘不等于交期已经松。价格重新抬头，通常说明电气设备仍紧。具体周数仍要问供应商。 |
| 6. 实际用电 | [EIA Electric Power Monthly Table 5.04.B](https://www.eia.gov/electricity/monthly/) | 月更，大约滞后 2 个月 | 空壳不耗电。州一级商业用电如果持续两位数增长，说明至少有一部分负荷已经在转。商业部门不是纯数据中心口径。 |

::: judgment
一条能落地的核对顺序是：先看许可允许做到哪一步，再看卫星上有没有动土，再看 C30 或现场合同有没有工作量，再看电网批文和变压器开关设备，最后用电表确认。跳过中间几层、只拿卫星图做结论，会把土方公司的进度，误读成晶圆厂或数据中心的投产进度。
:::

## 方法和局限

- Sentinel-2 一个像素大约 10 米 × 10 米。百英亩级清表、道路和大型屋面能看清。洁净室内部、设备搬入和机柜上架率，这套免费影像看不见。
- EIA 各州商业用电滞后大约 2 个月，本期只到 2026 年 9 月。商业部门包含大型楼宇，所以要用州际对比，不能把增量全部记到数据中心。
- Census C30 的 2026 年 10 月是初值，后面可能修订。
- 生产厂清表主口径采用核心区 952.6 英亩。附件 `satellite_metadata.json` 另有一组较小裁剪框的清表统计 245.0 英亩，和四联图不是同一范围，正文不把它当成核心厂区结果。
- 文中同比、比值、占比、单位换算和卫星清表面积，凡属本期计算的，都标了「自算」。原始 CSV 和 JSON 可从本栏目录下载。
- 本篇不构成投资建议，也不构成采购下单指令。下单前仍要核对具体项目的并网文件、设备交期和自身库存。

## 出处

1. [US Census Bureau, Construction Spending C30 Historical Data](https://www.census.gov/construction/c30/historical_data.html)，2026-10p。
2. [EIA Electric Power Monthly, Table 5.04.B](https://www.eia.gov/electricity/monthly/)，2026 年 1–9 月累计。
3. [FRED PCU335311335311，电力变压器 PPI](https://fred.stlouisfed.org/series/PCU335311335311)，至 2026-11。
4. [FRED PCU335313335313，开关设备 PPI](https://fred.stlouisfed.org/series/PCU335313335313)，至 2026-11。
5. [ERCOT 大型负载队列汇总](https://dchub.cloud/grid/ercot)，约 474 GW 申请与 9,456 MW 获批通电。
6. [Utility Dive：Texas data center pause](https://www.utilitydive.com/news/texas-data-center-pause-puts-us-pipeline-risk-of-delay-bnef/827185/)，2026-08-06。
7. [Texas Politics：ERCOT reopens power approvals](https://texaspolitics.com/2026/12/21/ercot-reopens-power-approvals-for-cleared-data-centers/)，2026-12-21。
8. [Utility Dive：PJM delays backstop procurement](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)，2026-09-30。
9. [Element84 Earth Search STAC](https://earth-search.aws.element84.com/v1/search)，Sentinel-2 L2A，2026-12-16。
10. [KBTX：Terafab satellite images and Gibbons Creek transmission plans](https://www.kbtx.com/2026/12/17/new-satellite-images-reveal-terafab-development-amid-new-gibbons-creek-transmission-station-plans/)，2026-12-17。
11. [TexasDataCenter：SpaceX Terafab Anderson / Grimes County](https://texasdatacenter.org/facility/spacex-terafab-anderson/)，2026-12-11。
12. [Grimes Growth Watch：Terafab paper trail](https://grimesgrowthwatch.beehiiv.com/p/terafab-s-paper-trail-is-thin-spacex-is-in-court-to-keep-some-of-it-private)，2026-10-07。
13. [CloudNews：Austin Terafab research fab rises to $8 billion](https://cloudnews.tech/tesla-terafab-research-fab-austin-8-billion-cost/)，2026-12-20。

## 补充：美国半导体设备进口（2026-12-28）

第 1 期已经写过：计算机 / 电子厂房施工从 2024 年高点回落。那一组施工数字沿用第 1 期已经发布的结果。这次只补一条海关账：美国进口的半导体器件或集成电路制造设备，税号 HS 848620。

数据收到 [UN Comtrade](https://comtradeplus.un.org/) 2026 年 10 月。2026 年 11 月尚未公布。原始表可以下载：[HS 848620](/columns/alt-data/us_imports_848620_monthly.csv)。

::: fact
[UN Comtrade](https://comtradeplus.un.org/) 美国 HS 848620 月度进口，金额单位为美元。下文亿美元按 1 亿美元 = 100,000,000 美元换算。同比为自算，底数用原始美元。

| 口径 | 金额 |
| --- | ---: |
| 2025 年 10 月 | 3.51 亿美元 |
| 2026 年 10 月 | 15.59 亿美元 |
| 2025 年 1–10 月 | 63.51 亿美元 |
| 2026 年 1–10 月 | 87.96 亿美元 |
| 2025 年 1–7 月 | 49.94 亿美元 |
| 2026 年 1–7 月 | 44.50 亿美元 |
| 2025 年 8–10 月 | 13.57 亿美元 |
| 2026 年 8–10 月 | 43.45 亿美元 |

表内亿美元按原始美元四舍五入到小数点后两位。同比用原始美元计算。

自算：

- 2026 年 10 月同比：1,558,694,850 / 351,367,954 − 1 = **+343.6%**。
- 2026 年 1–10 月同比：8,795,531,893 / 6,350,973,655 − 1 = **+38.5%**。
- 2026 年 1–7 月同比：4,450,178,201 / 4,994,258,666 − 1 = **−10.9%**。
- 2026 年 8–10 月同比：4,345,353,692 / 1,356,714,989 − 1 = **+220.3%**。

拆开看，前 7 个月进口比上年同期少，8 月以后三个月明显抬升。全年累计同比被后三个月拉上去。
:::

![美国 HS 848620 半导体设备月度进口金额，2025-01 至 2026-10。阴影为 2026 年 8–10 月。](/columns/alt-data/chart_hs848620_us_imports.png)

::: fact
同一来源按原产国拆开。[UN Comtrade](https://comtradeplus.un.org/) 2026 年 10 月美国 HS 848620 进口里，金额靠前的三处是：荷兰 359,857,888 美元，约 3.60 亿美元；中国大陆 330,227,450 美元，约 3.30 亿美元；日本 219,121,966 美元，约 2.19 亿美元。2025 年 10 月中国大陆只有 19,416,589 美元，约 0.19 亿美元。
:::

::: judgment
设备进口跳升，只说明设备在进美国。它不说明新宣布的晶圆厂已经开工，也不说明已经投产。

和第 1 期已经写过的施工回落放在一起，一种读得通的判断是：厂房土建高峰已经过去，最近三个月进来的是设备。这是判断，不是事实。海关金额证明不了设备进了哪一座厂，也证明不了洁净室已经装机。
:::

::: unknown
HS 848620 记的是进口金额，不是装机台数，也分不出进了哪座厂、是前道还是封装。价格上涨也会抬高金额。中国大陆来源从 2025 年 10 月约 0.19 亿美元升到 2026 年 10 月约 3.30 亿美元，原因这次没有核对。第 1 期用的 C30「计算机 / 电子 / 电气」私人施工，口径宽过晶圆厂，所以当时的同比下降不能写成只属于晶圆厂的施工下降。2026 年 11 月海关还没有进入 Comtrade。
:::

补充出处：[UN Comtrade](https://comtradeplus.un.org/)，美国海关月度进口 HS 848620，2025-01 至 2026-10。
