Source: index.html#validation [zh]

Book 3 · 我们测试了什么

## 三个模拟阶段

Book 3 v4.1 呈现完整的计算验证链：基线稳定性 → 压力脆弱性 → 敏感性路径。

139%

R-Pool 年增长

Phase 1 Baseline

Day 13

崩溃（极端测试）

CHI=40%, Prod=12%

33.3%

存活率

Phase 2 · 12 attacks

11.4%

ABM 存活率

Phase 3 · N=1,792

P1

### 第一阶段——基线验证

10K 公民 · 365 天 · 无攻击 · CHI=70%，产能=40%

验证 THOOTB 在合理参数下可自我维持。R-Pool 增长 +139%，G-Pool 稳定，FG-Pool 正值。极端测试（CHI=40%，产能=12%）在第 13 天崩溃——与 Gemini 的预测完全吻合。

R-Pool +139%
365 天稳定
极端：第 13 天崩溃
H1 确认 ✓

P2

### 第二阶段——压力测试（12 次攻击）

12 个攻击场景 + Sobol 采样 N=50 · 第 90 天开始攻击

揭示系统在对抗条件下的脆弱性。FG-Pool 确认为『致命池』——贸易逆差攻击在数日内使其崩溃。12 个场景中 8 个失败。Sobol 采样：50 个参数组合中存活率 24%。

4/12 存活（33.3%）
FG-Pool = 致命池
Sobol 24% 存活率
H2 确认 ✓

P3

### 第三阶段——敏感性分析（ABM + Sobol）

10K 异质公民代理 · N=128 Sobol · 共 1,792 次运行 · 6 个参数

识别最小干预路径。EXPORT_RATE 主导系统存活（S₁=0.345，ST=0.730）。EXPORT_RATE × import_dependency 的交互是最大二阶效应（S₂=0.496）。当公民习惯成为瓶颈时，CHI 变得无关紧要。

11.4% 存活率
EXPORT_RATE 主导
S₂[export×import]=0.496
H3–H5 确认 ✓

### 第三阶段 Sobol 敏感性指数（R-Pool 增长）

| Parameter | S₁ (direct) | ST (total) | ST visualization | Role |
| --- | --- | --- | --- | --- |
| EXPORT_RATE | 0.345 | 0.730 |  | Primary driver |
| import_dependency | 0.059 | 0.553 |  | Strong interaction |
| attack_prob | −0.005 | 0.036 |  | Minor |
| attack_amount | −0.016 | 0.010 |  | Minimal |
| CHI | −0.004 | 0.004 |  | Bottlenecked by habit |
| disaster_prob | −0.008 | 0.004 |  | Minimal |

Key second-order interaction: S₂[EXPORT_RATE × import_dependency] = 0.496 — the single largest interaction effect in the model.
