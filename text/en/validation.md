Source: index.html#validation [en]

Book 3 · What We Tested

## Three Simulation Phases

Book 3 v4.1 presents the complete computational validation chain: baseline stability → stress vulnerability → sensitivity pathways.

139%

R-Pool Annual Growth

Phase 1 Baseline

Day 13

Collapse (Extreme Test)

CHI=40%, Prod=12%

33.3%

Survival Rate

Phase 2 · 12 attacks

11.4%

ABM Survival Rate

Phase 3 · N=1,792

P1

### Phase 1 — Baseline Validation

10K citizens · 365 days · No attacks · CHI=70%, Production=40%

Establishes that THOOTB can sustain itself under reasonable parameters. R-Pool grew +139%, G-Pool stable, FG-Pool positive. Extreme test (CHI=40%, Prod=12%) collapsed on Day 13 — exactly matching Gemini's prediction.

R-Pool +139%
365 days stable
Extreme: Day 13 collapse
H1 confirmed ✓

P2

### Phase 2 — Stress Testing (12 Attacks)

12 attack scenarios + Sobol sampling N=50 · Day 90 attack start

Reveals system vulnerabilities under adversarial conditions. FG-Pool confirmed as the "fatal pool" — trade deficit attacks collapse it within days. 8 of 12 scenarios failed. Sobol sampling: 24% survival rate across 50 parameter combinations.

4/12 survived (33.3%)
FG-Pool = fatal pool
Sobol 24% survival
H2 confirmed ✓

P3

### Phase 3 — Sensitivity Analysis (ABM + Sobol)

10K heterogeneous citizen agents · N=128 Sobol · Total 1,792 runs · 6 parameters

Identifies the minimum intervention pathways. EXPORT_RATE dominates system survival (S₁=0.345, ST=0.730). Interaction between EXPORT_RATE × import_dependency is the single largest second-order effect (S₂=0.496). CHI becomes irrelevant when citizen habits are the bottleneck.

11.4% survival
EXPORT_RATE dominates
S₂[export×import]=0.496
H3–H5 confirmed ✓

### Phase 3 Sobol Sensitivity Indices (R-Pool Growth)

| Parameter | S₁ (direct) | ST (total) | ST visualization | Role |
| --- | --- | --- | --- | --- |
| EXPORT_RATE | 0.345 | 0.730 |  | Primary driver |
| import_dependency | 0.059 | 0.553 |  | Strong interaction |
| attack_prob | −0.005 | 0.036 |  | Minor |
| attack_amount | −0.016 | 0.010 |  | Minimal |
| CHI | −0.004 | 0.004 |  | Bottlenecked by habit |
| disaster_prob | −0.008 | 0.004 |  | Minimal |

Key second-order interaction: S₂[EXPORT_RATE × import_dependency] = 0.496 — the single largest interaction effect in the model.
