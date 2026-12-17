Source: index.html#chi [zh]

核心指标

## CHI — 循环和谐指数

最重要的系统健康指标。CHI 衡量区域将消耗的物质循环回资源池的效率。

```
# CHI Formula (Book 4)

CHI = recycled / (recycled + landfilled + incinerated)

# Barrel Principle (weakest link determines the water level)

actual_recycled = min(citizen_potential, system_capacity)

# citizen habit sets the floor; infrastructure sets the ceiling
```

< 0.60

危机

崩溃风险

0.60–0.70

警告

需要干预

≥ 0.70

地球最低标准

自我修复

≥ 0.80

火星标准

最优

### 第三阶段关键发现（Book 3）

在含 10,000 名异质公民的代理基础模型中，CHI 显示出近乎为零的 Sobol 敏感性（S₁ ≈ 0，ST ≈ 0.004）。这是因为个人 `recycle_habit` 方差成为约束瓶颈——低回收行为的公民制约了整个系统。**政策含义：在基础设施建设之前先投资公民教育。**
