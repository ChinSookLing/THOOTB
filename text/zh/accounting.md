Source: index.html#accounting [zh]

Book 10 · THOOTB 区域会计系统 v1.1

## 会计先于权力

区域会计系统建立在一个原则上：记录先于权威。无利润，无积累，只有诚实的流动。

📒

记录优先

发生了什么？在谁负责之前。

⚖️

无利润动机

各池如器官，各司其职，不积累。

🕊️

关怀而非管控

系统的存在是为了让没有人需要恐慌。

### 四池账本架构

区域会计系统建立在一个原则上：记录先于权威。无利润，无积累，只有诚实的流动。

D-Pool · 心臟

### 每日流通池

在 00:00 向所有实体发放 TH，在 23:59 回收未花余额。每天都是新的心跳，新的账户 ID。

Account: D + ZoneCode + YYMMDD

e.g. DE0001260103

R-Pool · 倉庫

### 物資記錄池

存储和转移资源。无加价，无利润。实体以诚实成本从 R-Pool 购买——实际成本，仅此而已。

Bank (TH) · Stock

仅转账——无收入

FG-Pool · 肺

### 金融氣密艙

区域与外部世界的接口。处理进出口。双货币：TH（本地）+ FC（外币）。缓冲区，非盈利中心。

CPV-Import · CPA-Export

托管状态，非失败

G-Pool · 腎臟

### 戰略儲備池

区域的安全储备。收取保费。仅在紧急情况下释放资金——需要至少 3 个部门的人工授权。

Reserve · Premium · Emergency

唯一有收入的资源池

文明守恒定律

D-Pool Net = R-Pool + FG-Pool (TH) + G-Pool

如果左边 ≠ 右边，货币消失或凭空出现——两者都是系统漏洞。平衡方程是 THOOTB 的能量守恒定律。每日重置时自动验证。

双数据库设计

### 实体门户 vs 控制台

每个实体拥有自己的数据——其他人无法查看。控制台（区域创始人视图）只能看到资源池级别的汇总，而非个人交易。

控制台 = 天文台，非控制面板。 · 「谁午餐吃了什么」不是系统的事。

自我审计机制

### 周期成本吸收

没有利润。任何盈余或亏损都被吸收回库存成本——使商品在下一周期变便宜或变贵。价格就是审计报告。

超支 → 价格上涨 → 公民立即察觉。 · 每个公民都是审计员。

四凭证系统

### PV · RV · JV · SV

每笔交易都会产生一张不可变凭证。一旦创建——不可删除，不可修改。更正需要新凭证。

PV — Payment (Bank Out)

RV — Receipt (Bank In)

JV — Journal (Non-cash)

SV — System (Auto only)

3T 权力分立

### TRD · TAD · TIAD

三个部门。三种不同权力。没有部门能做另一个部门的工作。

TRD — Transaction RecordWrite Only

TAD — Transaction AnalysisAggregate Only

TIAD — InvestigationAuth Required

每日心跳

🌙

12:00am

D-Pool 向所有实体 · 发放 TH

→

☀️

白天

实体之间通过 · PV/RV/JV 自由流通

→

🌆

23:59pm

未花 TH 返还 · 至 D-Pool

→

✅

Reset

平衡方程 · 验证。新的一天。

互动式 · 无需安装

### 体验区域会计软件

完整四池账本、公民和企业门户、实时平衡方程验证——全在浏览器中。

📒 Launch Accounting Software

v2.0 · React + Tailwind · Open Source CC BY 4.0
