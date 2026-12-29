---
title: 另类数据分析
description: 用施工、电量、海关、月营收、设备价格、许可和卫星图，核对工程和拉货到底走到哪一层。事实带来源，判断和未知分开。不构成投资建议。
---

# 另类数据分析

<p class="brief-meta">更新 2026-12-28</p>

这一栏不看新闻标题，也不看口头 CapEx。它只问一件事：物理世界有没有跟上市场正在讲的进度。

施工账本看壳子有没有在盖。电表看机器有没有在转。海关金额和实报单价，看货从哪来、还在不在拉。台湾法定月营收，看供应链近两个月有没有掉头。变压器、开关设备、PCB 和 PCBA 的出厂价，看瓶颈件还紧不紧。许可和电网队列，看电从哪来、什么时候能接上。卫星图只证明动土和封顶，不证明投产。

<!--@include: @/snippets/alt-data-note.md-->

和另外几栏分开：

- [产业链情报中心](/briefs/) 按篇写公开信号，最新一篇是 [德州 180GW](/briefs/texas-180gw)。
- [用财报看周期](/columns/cycle/) 看公司账本。
- 这一栏按物理链条核对：审批 → 动土 → 土建 → 电网闸门 → 电气设备 → 实际用电；也按贸易和出货链条核对：海关金额与单价 → 产地份额 → 台湾月营收 → 上游材料和光芯片价格。

## 已经发布

### [壳子在加速，电还没跟上：用免费物理数据核对全美数据中心和 Terafab](./us-dc-terafab-physical-check)

<p class="brief-meta">第 1 期 · 发布 2026-12-22 · 数据收到 Census 2026-10p、EIA 2026-09、FRED 2026-11、Sentinel-2 2026-12-16 · 补充 2026-12-28</p>

「数据中心已经停工」和「Terafab 还没动土」这两句，都被物理数据证伪。真正的剪刀差在另一层：机房壳子和厂区土方走得很快，电网接入、变压器开关设备、燃气电站和废水许可还卡着。采购要盯的是通电和瓶颈件，不是工地上的土方速度。

2026-12-28 补充：美国 HS 848620 半导体设备进口在 2026 年 8 月以后明显抬升。这只说明设备在进美国。补充写在第 1 期正文末尾。

[下载 Census C30](/columns/alt-data/census_c30_monthly_saar.csv) · [EIA 各州商业用电](/columns/alt-data/eia_commercial_sales_ytd_sep2026.csv) · [变压器 PPI](/columns/alt-data/fred_ppi_transformers.csv) · [开关设备 PPI](/columns/alt-data/fred_ppi_switchgear.csv) · [HS 848620](/columns/alt-data/us_imports_848620_monthly.csv)

### [拉货没见顶，瓶颈在上游：用海关、月营收和 PPI 核对光模块与高端 PCB](./optical-pcb-ai-demand-check)

<p class="brief-meta">第 2 期 · 发布 2026-12-22 · 数据收到 UN Comtrade 2026-09、台湾月营收 2026-11、BLS PPI 2026-11</p>

「北美 AI 拉货已经见顶」「中国对美光通信出口暴跌等于需求塌了」「泰国 PCB 已经替代中国直供美国」这三句，都被免费数据证伪。光模块和交换设备的中国直供份额已经掉下去，货迁到泰国、越南和台湾；裸板 PCB 仍是中国大陆第一、泰国只有 7.1%。真正卡住交期的，是上游 T-glass、HVLP4 铜箔和激光芯片，不是下游组装人手。

[下载 HS 851762](/columns/alt-data/us_imports_851762_monthly.csv) · [HS 853400](/columns/alt-data/us_imports_853400_monthly.csv) · [HS 854149](/columns/alt-data/us_imports_854149_monthly.csv) · [台湾月营收](/columns/alt-data/tw_supplychain_monthly_revenue.csv)
