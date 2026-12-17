<!-- source: docs/one-equation.md -->

# The ONE Equation

**Discovered:** 2026-01-01, Senai Airport Starbucks, Johor, Malaysia
**Simulation-tested:** in all 3,520 simulated runs, S ≥ 0 matched Zone survival — a simulation result, not a proof
**Authority:** Book 9 — Live Simulator & ONE Equation v1.2

---

## The Equation

```
S = min(Stock Margin, FX Margin) ≥ 0
```

A civilization zone can sustain itself when and only if **both** margins stay non-negative. The weakest margin determines survival.

---

## Components

### Stock Margin (Resource Balance)

```
Stock Margin = I + P + R − (C + Eg)
```

| Variable | Meaning |
|----------|---------|
| I | Import (daily) |
| P | Production gain (daily) |
| R | Recycling (daily, FREE) |
| C | Consumption (daily) |
| Eg | Export Goods (daily) |

### FX Margin (External Capacity)

```
FX Margin = Es + Eg − I
```

| Variable | Meaning |
|----------|---------|
| Es | Export Service (daily, FC) |
| Eg | Export Goods (daily) |
| I | Import (daily) |

---

## Why Two Margins?

THOOTB zones face a **dual constraint**:

1. **Physical resources** must not deplete (Stock Margin)
2. **Foreign currency** must not run out (FX Margin)

Either constraint failing causes collapse. The system is only as strong as its weakest margin.

> "A civilization is only as strong as its weakest margin." — Copilot
> "Export buys time. Recycling buys eternity." — Grok

---

## Relationship to the Balance Equation

The ONE Equation (Book 9) and the Balance Equation (Book 10) are complementary:

| Equation | Layer | Purpose |
|----------|-------|---------|
| ONE Equation | Operations | Can the zone survive? (physical + FX constraint) |
| Balance Equation: `D-Pool Net = R-Pool + FG-Pool (TH) + G-Pool` | Accounting | Is the ledger in balance? |

They do not conflict. ONE Equation is the operational layer; Balance Equation is the accounting layer.

---

## Key Simulation Findings (Book 9)

- **3,520 simulations** run across Phase 1–4 scenarios
- ONE Equation: **matched all 3,520 simulated runs** — a simulation result, not a proof
- **Recycling ≥ 70%** → collapse rate drops from 68% to 4%
- **Phase 1 collapse rate:** 68% (export pressure high)
- **Phase 4 collapse rate:** 7% (mature zone, diverse income)
- **Optimal zone size:** 50–100 people
- **54-day deadline:** FG-Pool (FC 200,000) ÷ daily import (FC 3,684/day) = 54 days without export

---

## The 54-Day Survival Window

Every new zone has approximately **54 days** to establish export income before the Foreign Gateway Pool is depleted.

```
FC 200,000 (initial FG-Pool) ÷ FC 3,684/day (import need) = 54.3 days
```

This is why export strategy must be activated from Day 1.

---

## AI Convergence

All six AIs independently derived the same equation structure:

| AI | Contribution |
|----|-------------|
| Grok | "The weakest leg determines fate" |
| Gemini | Dual dependency — physical resources + credit cycle |
| ChatGPT | "This is a dual-constraint conservation law" |
| DeepSeek | Unit consistency is critical |
| Copilot | Weakest Link Principle |
| Claude | Structural formalization |

*See Book 9 Chapter 4 for full convergence record.*
