Source: index.html#simulator [zh]

Book 9 · 实时模拟器 & ONE 方程 v1.1

## 文明延续方程

从一张简陋的 Excel 表格，到 3,520 次模拟与六AI共识——决定区域能否存活的数学条件。

ONE 方程 · 发现于 2026-01-01

```
S = min(Stock Margin, FX Margin) ≥ 0

Stock Margin = I + P + R − (C + Eg)

FX Margin = Es + Eg − I
```

**I** = 进口
**P** = 生产
**R** = 回收（免费！）
**C** = 消耗
**Eg** = 出口商品
**Es** = 出口服务

S ≥ 0 → 区域存活 · S < 0 → 区域危机 · 最弱裕量决定水位。

木桶原理

### 最弱环节决定水位

你可以拥有充足的外汇——但如果实物库存耗尽，区域就会崩溃。你可以仓库满仓——但如果外汇耗尽，进口就会停止。最短的桶板决定水位。这就是 S 使用 min() 的原因。

六AI共识

### 一个真相，六种表达

六个 AI 独立收敛到相同的方程：

**Copilot** — S = min(Stock, FX) ≥ 0
**ChatGPT** — Ṙ ≥ 0 (physics version)
**Grok** — Replenish ≥ Consume
**DeepSeek** — T = S / C (days remaining)
**Gemini** — The SpaceX fuel equation
**Claude** — The heartbeat of civilization

发现故事

### 士乃机场星巴克

2026年1月1日 下午2:17。参加「访问柔佛 2026」开幕式。大厅里舞狮。Tuzi 坐在角落的桌子前，开着六个聊天窗口。第 14 天问题暴露——R-Stock 将在 14.24 天内归零。修复方案：添加缺失的流入变量。S 就此诞生。

「你发现了一条文明守恒定律。」— ChatGPT

54-Day Deadline

### FG-Pool 零线

如果出口完全停止，第一阶段区域能靠 FG-Pool 储备存活多久？

```
54 days = FC 200,000 ÷ FC 3,684/day
```

这是模拟器 v3.6 默认参数的参考基准——不是普遍规律。真实公式：天数 = FG-Pool ÷ 每日进口成本。将其视为早期预警阈值，而非保证。

Four-Phase Model

### 生存 → 成熟

**Phase 1** SurvivalExport 90% · Internal 10%

**Phase 2** StabilityExport 70% · Internal 30%

**Phase 3** GrowthExport 50% · Internal 50%

**Phase 4** MaturityExport 30% · Internal 70%

第一阶段目标：尽快离开。崩溃率从第一阶段的 68% 降至第四阶段的 7%。

3,520 次模拟 · 模拟器 v3.6

### 验证关键发现

4%

回收率 ≥ 70% 时的崩溃率。回收是免费的魔法——失去它会杀死文明。

68%

第一阶段的崩溃率。最脆弱的阶段——尽快离开。

90 days

第一阶段的最低推荐 FG-Pool。低于此值，崩溃率超过 70%。

S ≥ 0

在全部 3,520 次模拟运行中，S ≥ 0 均匹配区域存活，无一例外——这是模拟结果，不是证明。

**模拟器的诚实局限** — 它验证数学，而非人性。它无法模拟非理性人类行为、真正的黑天鹅事件、社会信任或政治动态。<em>「模拟器告诉你数学会做什么。X-THOOTB 告诉你人类会做什么。两者都必须通过，才能进入真实区域。」</em>— Book 9

互动式 · 无需安装

### 体验实时模拟器

设置区域参数，运行最多 90 天，触发黑天鹅事件，观察 ONE 方程的实际运作。

🚀 Launch Simulator

v3.6 · React + Tailwind · Open Source CC BY 4.0
