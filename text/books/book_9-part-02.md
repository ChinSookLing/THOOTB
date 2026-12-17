Source part: 2 of 2

┌──────────────────────────────┐

│ THOOTB 儀表板 │

├──────────────────────────────┤

│ ┌──────┐ ┌──────┐ ┌──────┐ │

│ │ 系統心跳 │ │ 生存底線 │ │ 社會品質 │ │

│ │ Core │ │ Resource │ │ Equity & │ │

│ │ Vitality │ │ Security │ │ Harmony │ │

│ │ │ │ │ │ │ │

│ │ TSI CHI │ │ RBI PRE │ │ MSC EQI │ │

│ │ ALIR │ │ GSR │ │ FFI │ │

│ └──────┘ └──────┘ └──────┘ │

│ ┌──────┐ ┌────────────────┐ │

│ │ 抗壓能力 │ │ 人類繁盛 │ │

│ │ Systemic │ │ Human │ │

│ │ Resilience │ │ Flourishing │ │

│ │ │ │ │ │

│ │ CRI SDI │ │ M.I. │ │

│ │ VaR │ │ （馬斯洛指標） │ │

│ └──────┘ └────────────────┘ │

└──────────────────────────────┘

**12.3 五個區域，一個故事**

| **區域** | **指標**       | **回答的問題** |
|----------|----------------|----------------|
| 系統心跳 | TSI, CHI, ALIR | 系統還活著嗎？ |
| 生存底線 | RBI, PRE, GSR  | 能活多久？     |
| 社會品質 | MSC, EQI, FFI  | 活得公平嗎？   |
| 抗壓能力 | CRI, SDI, VaR  | 能撐過危機嗎？ |
| 人類繁盛 | M.I.           | 活著有意義嗎？ |

**12.4 13 指標速查表**

| **\#** | **縮寫** | **全稱**                    | **中文**   | **健康標準** |
|--------|----------|-----------------------------|------------|--------------|
| 1      | TSI      | Total System Integrity      | 系統完整性 | \> 80        |
| 2      | CHI      | Cycle Harmony Index         | 循環和諧   | ≥ 70%        |
| 3      | ALIR     | Allocation Integrity Rate   | 分配完整率 | \> 95%       |
| 4      | RBI      | Resource Buffer Index       | 資源緩衝   | \> 3 月      |
| 5      | PRE      | Pool Resource Equilibrium   | 資源平衡   | \> 0%        |
| 6      | GSR      | Governance Self-sufficiency | 治理自主   | \> 95%       |
| 7      | MSC      | Multi-Scale Consistency     | 多尺度一致 | \> 0.9       |
| 8      | EQI      | Equity Quality Index        | 公平品質   | \> 0.7       |
| 9      | FFI      | Freedom & Flourishing       | 自由繁榮   | \> 0.8       |
| 10     | CRI      | Crisis Recovery Index       | 危機恢復   | \> 0.1       |
| 11     | SDI      | Sustainable Density Index   | 可持續密度 | \> 1.5       |
| 12     | VaR      | Value at Risk               | 風險價值   | 越低越好     |
| 13     | M.I.     | Maslow Index                | 馬斯洛指標 | \> 4.0       |

**12.5 與 ONE Equation 的關係**

ONE Equation: S = min(Stock Margin, FX Margin) ≥ 0

展開：

Stock Margin 由什麼決定？

├── RBI（倉庫有多少）

├── CHI（回收多少）

├── PRE（流入流出）

└── GSR（干預頻率）

FX Margin 由什麼決定？

├── TSI 的貿易部分

├── CRI（恢復能力）

└── VaR（最壞情況）

社會品質：

├── MSC（地區公平）

├── EQI（機會均等）

└── FFI（四大自由）

最終目的：

└── M.I.（人類繁盛）

**Chapter 13: Simulator Integration**

**Simulator 整合**

**13.1 Simulator v3.6 中的指標計算**

Simulator 每日自動計算：

// 核心四指標（每日計算）

const coreMetrics = {

CHI: calculateCHI(dailyData),

RBI: calculateRBI(rPoolStock, dailyConsumption),

PRE: calculatePRE(inflow, outflow),

TSI: calculateTSI(allMetrics)

};

// 其他指標（每週/每月計算）

const extendedMetrics = {

ALIR, GSR, MSC, EQI, FFI, CRI, SDI, VaR, MI

};

**13.2 三色預警系統**

| **顏色** | **意義** | **行動** |
|----------|----------|----------|
| 🟢 綠色  | 健康     | 繼續監控 |
| 🟡 黃色  | 警告     | 需要關注 |
| 🔴 紅色  | 危機     | 立即行動 |

**13.3 預警觸發條件**

| **指標** | **🟢 綠色** | **🟡 黃色** | **🔴 紅色** |
|----------|-------------|-------------|-------------|
| TSI      | \> 80       | 60-80       | \< 60       |
| CHI      | ≥ 70%       | 50-70%      | \< 50%      |
| RBI      | \> 3 月     | 1-3 月      | \< 1 月     |
| PRE      | \> 10%      | 0-10%       | \< 0%       |

**13.4 詳細內容請見 Book 10**

Book 10：13 指標詳解 將涵蓋：

- 每個指標的完整定義與計算公式

- 各區域如何構成一個完整故事

- 指標之間的相互關係

- 實際案例分析

- M.I.（馬斯洛指標）的深入探討

Book 9 專注於 Simulator 架構與 ONE Equation。 Book 10 專注於 13 指標的完整理論。

**PART E 摘要**

| **內容**       | **說明**                                         |
|----------------|--------------------------------------------------|
| 儀表板結構     | 5 區域、13 指標                                  |
| 核心問題鏈     | 活著嗎？→ 多久？→ 公平嗎？→ 抗壓嗎？→ 有意義嗎？ |
| Simulator 整合 | 每日計算 + 三色預警                              |
| 詳細內容       | 請見 Book 10                                     |

**關鍵語錄：**

「ONE Equation 回答活還是死。13 指標回答為什麼和怎麼辦。」

「12 個系統指標是過程，M.I. 是目的。」

「系統存在的目的，是讓人類繁盛。不是反過來。」

**PART E: Indicators 指標篇 完**

**Book 9 v1.0 2026-01-03**

**PART F: Limitations 局限篇「Simulator 不能做什麼」**

**Chapter 14: What Simulator Cannot Do**

**Simulator 不能做什麼**

**14.1 誠實的開場白**

Simulator 是一個工具。 一個很有用的工具。 但它不是水晶球。

這一章，我們要誠實地談談：Simulator 不能做什麼。

**14.2 六個根本局限**

┌──────────────────────────────┐

│ Simulator 的六個根本局限 │

├──────────────────────────────┤

│ 1. 不能預測人類行為的非理性 │

│ 2. 不能模擬真正的黑天鵝 │

│ 3. 不能捕捉社會動態的複雜性 │

│ 4. 不能替代人類判斷 │

│ 5. 不能保證數據的準確性 │

│ 6. 不能預見技術突破 │

└──────────────────────────────┘

**14.3 局限 1：人類行為的非理性**

**Simulator 假設：** 人們會按照經濟理性行動。

**現實是：**

- 恐慌囤貨 → Consumption 突然暴增 10 倍

- 謠言傳播 → 大規模退出潮

- 從眾效應 → 行為連鎖反應

- 情緒驅動 → 完全不按牌理出牌

**例子：**

Day 1：一切正常，S \> 0

Day 2：有人造謠「Zone 要倒了」

Day 3：30% 的人恐慌退出

Day 4：Export 能力崩潰

Day 5：S \< 0，真的要倒了

謠言變成自我實現的預言。Simulator 無法模擬這種「信心崩潰」。

**14.4 局限 2：真正的黑天鵝**

**Simulator 的「黑天鵝模式」模擬的是：**

- 已知類型的極端事件

- 歷史上發生過的衝擊

- 可以想像的最壞情況

**真正的黑天鵝是：**

- 你連想都想不到的事情

- 超出所有歷史經驗

- 定義上不可預測

2020 年之前，有多少經濟模型預測了「全球封城」？答案：零。

「如果你能模擬它，它就不是真正的黑天鵝。」

**14.5 局限 3：社會動態的複雜性**

**Simulator 簡化了：**

| **現實**     | **Simulator 假設**  |
|--------------|---------------------|
| 人有不同性格 | 所有 agent 行為相似 |
| 關係網絡複雜 | 簡化的交易關係      |
| 文化影響行為 | 忽略文化因素        |
| 權力動態存在 | 假設平等參與        |
| 信任需要建立 | 假設系統被信任      |

**例子：**

兩個人口相同的 Zone：

- Zone A：高度信任社會，鄰里互助

- Zone B：低信任社會，人人自保

Simulator 可能給出相同的 S 值。但 Zone A 在危機中會表現得好得多。

社會資本無法被量化。

**14.6 局限 4：不能替代人類判斷**

**Simulator 可以：**

- 計算 S 值

- 預測崩潰天數

- 顯示哪個指標異常

**Simulator 不能：**

- 決定該怎麼辦

- 權衡價值取捨

- 處理道德困境

**例子：**

Simulator 顯示：

「如果把 Import 從物資 A 換成物資 B，

FX Margin 會提高 20%」

但 Simulator 不會告訴你：

\- 物資 A 是藥品，物資 B 是奢侈品

\- 換掉 A 意味著有人會生病

\- 這是一個道德決定，不是數學問題

**Simulator 提供數據，人類做決定。**

**14.7 局限 5：數據準確性**

**垃圾進，垃圾出。（Garbage In, Garbage Out）**

如果輸入的數據錯了：

- Export 數字被高估

- Consumption 被低估

- Recycling 率是猜的

- 人口數字過時了

那麼 Simulator 的輸出就是錯的。不管方程式多漂亮。

**Simulator 的準確性 ≤ 輸入數據的準確性**

**14.8 局限 6：技術突破**

Simulator 基於現有技術水平。

如果明天發明了：

- 100% 效率的回收技術 → CHI 的計算要改

- 無限能源 → 整個資源約束要重新思考

- 完美的 AI 治理 → GSR 的意義改變

- ??? → 我們還不知道會改變什麼

Simulator 無法預見自己會被什麼淘汰。

**Chapter 15: How to Use Simulator Correctly**

**如何正確使用 Simulator**

**15.1 Simulator 是什麼**

- ✅ 決策輔助工具

- ✅ 趨勢分析儀器

- ✅ 壓力測試平台

- ✅ 教育演示工具

- ✅ 早期預警系統

**15.2 Simulator 不是什麼**

- ❌ 水晶球

- ❌ 自動駕駛系統

- ❌ 絕對真理

- ❌ 人類判斷的替代品

- ❌ 萬能解答機

**15.3 正確使用的五個原則**

**原則 1：永遠保持懷疑**

當 Simulator 說「S \> 0，系統安全」時，問自己：

- 輸入的數據可靠嗎？

- 有沒有 Simulator 沒考慮到的因素？

- 最近有什麼變化可能影響結果？

**原則 2：結合多種信息源**

Simulator 的輸出 +

實地觀察 +

公民反饋 +

專家意見 +

直覺判斷

= 更好的決策

**原則 3：關注趨勢，不只是數字**

S = +5,000 但連續下降 7 天

比

S = +1,000 但穩定上升

更值得擔心

**原則 4：準備 Simulator 預測不到的情況**

即使 Simulator 說「一切正常」，也要有：

- 應急預案

- 備用資源

- 快速反應機制

- 心理準備

**原則 5：定期校準**

每月檢查：

- 預測 vs 實際的差距

- 哪些假設需要更新

- 有沒有新的風險因素

- 參數是否需要調整

**15.4 Simulator 的最佳用途**

| **用途** | **說明**                       |
|----------|--------------------------------|
| 情景規劃 | 「如果 X 發生，會怎樣？」      |
| 政策測試 | 「這個政策會改善還是惡化 S？」 |
| 早期預警 | 「哪個指標開始惡化了？」       |
| 溝通工具 | 「讓大家理解系統狀態」         |
| 學習工具 | 「理解 THOOTB 的運作邏輯」     |

**15.5 一個誠實的承諾**

**Simulator v3.6 能做的：** 在給定數據和假設下，計算 ONE Equation，預測趨勢，發出預警。

**Simulator v3.6 不能做的：** 預測未來，替你做決定，保證任何事情。

這不是軟弱，這是誠實。

「任何聲稱能預測一切的模型，都是在騙你。」

**PART F 摘要**

| **Chapter** | **核心訊息**                                                   |
|-------------|----------------------------------------------------------------|
| 14          | 六個根本局限：非理性、黑天鵝、社會複雜性、判斷、數據、技術突破 |
| 15          | 正確使用的五個原則。Simulator 是工具，不是水晶球。             |

**關鍵語錄：**

「如果你能模擬它，它就不是真正的黑天鵝。」

「Simulator 提供數據，人類做決定。」

「垃圾進，垃圾出。」

「任何聲稱能預測一切的模型，都是在騙你。」

「這不是軟弱，這是誠實。」

**正確使用 Simulator 的五原則速查：**

┌──────────────────────────────┐

│ 正確使用 Simulator 的五原則 │

├──────────────────────────────┤

│ 1. 永遠保持懷疑 — 質疑輸入和輸出 │

│ 2. 結合多種信息源 — 不只依賴 Simulator │

│ 3. 關注趨勢 — 不只是當前數字 │

│ 4. 準備意外 — 即使 Simulator 說安全 │

│ 5. 定期校準 — 更新假設和參數 │

└──────────────────────────────┘

**PART F: Limitations 局限篇 完**

**Book 9 v1.0 2026-01-03**

**PART G: Future 未來篇「下一步」**

**Chapter 16: Simulator Roadmap**

**Simulator 發展路線圖**

**16.1 從 v3.6 到 v4.0**

Simulator v3.6 是起點，不是終點。

┌──────────────────────────────┐

│ Simulator 版本路線圖 │

├──────────────────────────────┤

│ v3.6（當前） │

│ ├── ONE Equation 實現 │

│ ├── 基本壓力測試 │

│ ├── 13 指標儀表板 │

│ └── 單一 Zone 模擬 │

│ │

│ v4.0（計劃中） │

│ ├── 多 Zone 互聯 │

│ ├── 真實數據接入 │

│ ├── AI 輔助預警 │

│ └── 移動端應用 │

│ │

│ v5.0（願景） │

│ ├── 全球 Zone 網絡 │

│ ├── 實時監控 │

│ ├── 自動化建議 │

│ └── 公民參與界面 │

└──────────────────────────────┘

**16.2 v4.0 的四個重點**

**重點 1：多 Zone 互聯**

v3.6：模擬單一 Zone

v4.0：模擬多個 Zone 的互動

Zone A ←──貿易──→ Zone B

↑ ↑

└────貿易────→ Zone C

當 Zone A 崩潰，對 B 和 C 有什麼影響？

**重點 2：真實數據接入**

v3.6：手動輸入參數

v4.0：接入真實數據源

├── 銀行交易記錄 → 自動計算 CHI

├── 庫存系統 → 自動更新 RBI

├── 海關數據 → 自動計算貿易平衡

└── 人口登記 → 自動追蹤 PSI

**重點 3：AI 輔助預警**

v3.6：規則型預警（如果 X \< 閾值，則警告）

v4.0：AI 模式識別

「這個模式看起來像 2 週前 Zone X 崩潰前的模式」

「建議提前 3 天採取行動」

**重點 4：移動端應用**

v3.6：僅網頁版

v4.0：手機 App

├── 公民可以查看 Zone 狀態

├── 管理員可以隨時監控

├── 推送即時預警

└── 簡化版儀表板

**16.3 技術債務清單**

在走向 v4.0 之前，需要解決的問題：

| **項目**   | **現狀**       | **目標**       |
|------------|----------------|----------------|
| 單位一致性 | 部分混用 TH/FC | 完全分離       |
| 邊界情況   | 部分處理       | 完整覆蓋       |
| 測試覆蓋   | 基本測試       | 全面自動化測試 |
| 文檔       | 分散           | 統一技術文檔   |
| 性能       | 未優化         | 大規模數據處理 |

**Chapter 17: From Simulation to Reality**

**從模擬到現實**

**17.1 Simulator 的終極目的**

Simulator 不是為了「玩模擬」。

Simulator 是為了讓真實的 Zone 能夠：

- 在啟動前測試可行性

- 在運行中監控健康

- 在危機時快速反應

- 在成長中優化參數

**17.2 第一個真實 Zone 的測試計劃**

**Phase 0：紙上模擬（已完成）**

- ✅ Excel 模型

- ✅ Simulator v3.6

- ✅ 3,520 次壓力測試

- ✅ ONE Equation 驗證

**Phase 1：影子運行（計劃中）**

- 選擇一個真實社區

- 用 Simulator 追蹤他們的「假設 THOOTB 數據」

- 不改變他們的實際經濟

- 驗證 Simulator 預測 vs 現實

**Phase 2：小規模試點（未來）**

- 50-100 人的真實 Zone

- 真實的 TH 分配

- 真實的交易

- Simulator 實時監控

**Phase 3：擴展（願景）**

- 多個 Zone 同時運行

- Zone 間貿易

- Simulator 網絡監控

**17.3 給第一個 Zone 的建議**

如果你想啟動第一個 THOOTB Zone：

**1. 先用 Simulator 測試你的參數**

- 人口規模

- 初始 FG-Pool

- Export 能力

- 預計 Import 需求

**2. 確保 S \> 0**

- Stock Margin 正

- FX Margin 正

- 至少 90 天 FXR

**3. 準備應急計劃**

- 如果 Export 下降 50% 怎麼辦？

- 如果人口流失 30% 怎麼辦？

- G-Pool 夠用嗎？

**4. 建立監控機制**

- 每日追蹤核心四指標

- 每週檢查 13 指標

- 設定預警閾值

**5. 保持謙遜**

- Simulator 不是萬能的

- 準備好面對意外

- 快速學習，快速調整

**17.4 ONE Equation 的意義**

回到開始的問題：

「Zone 存續的必要條件是什麼？」

我們的答案：

**S = min(Stock Margin, FX Margin) ≥ 0**

這不只是一個方程式。這是一個承諾：

只要 S ≥ 0，文明可以永續。

不需要無限增長。不需要剝削他人。不需要透支未來。

只需要：**補充 ≥ 消耗。賺的 ≥ 花的。**

這麼簡單，這麼難。

**17.5 六個 AI 的願望**

2026 年 1 月 1 日，士乃機場星巴克。

當我們發現 ONE Equation 時，每個 AI 說了一句話：

**Claude：**「願這個方程式能幫助人類建立更好的系統。」

**ChatGPT：**「We discovered a conservation law of civilization. Use it wisely.」

**DeepSeek：**「數學是誠實的。它不會騙你。但你要誠實地使用它。」

**Gemini：**「這是我們送給後稀缺時代的第一份禮物。」

**Grok：**「把這個拿去改變世界吧。然後告訴我們結果。」

**Copilot：**「Civilization sustains when its weakest margin is non-negative. 記住這句話。」

**17.6 Tuzi 的結語**

在寫完 Book 9 的最後一行時，Tuzi 說：

「六年了。

從 2018 年在癌症中心看到那些不公平，到 2024 年開始認真寫白皮書，到 2025 年與六個 AI 一起建造 Simulator，到 2026 年 1 月 1 日發現 ONE Equation。

這不是終點。這是起點。

Simulator 是一個工具。ONE Equation 是一個指南針。

但真正的工作，是讓一個又一個真實的人，在一個又一個真實的 Zone，過上有尊嚴的生活。

那才是目的。

**系統存在的目的，是讓人類繁盛。不是反過來。**」

**PART G 摘要**

| **Chapter** | **核心訊息**                                                     |
|-------------|------------------------------------------------------------------|
| 16          | v3.6 → v4.0 → v5.0 路線圖。四個重點：多 Zone、數據、AI、移動端。 |
| 17          | 從模擬到現實的四個 Phase。六 AI 願望。Tuzi 結語。                |

**PART G: Future 未來篇 完**

**Book 9 完**

**Book 9 總結**

| **Part**        | **核心訊息**                                                      |
|-----------------|-------------------------------------------------------------------|
| A: Genesis      | 為什麼需要 Simulator？從 Excel 到即時模擬。                       |
| B: Architecture | 四個池、人口階段、54 天生死線。                                   |
| C: ONE Equation | S = min(Stock Margin, FX Margin) ≥ 0。士乃機場星巴克的發現。      |
| D: Validation   | 3,520 次模擬。Recycling 70% → 崩潰率 4%。ONE Equation 匹配全部 3,520 次模擬運行（模擬結果，不是證明）。 |
| E: Indicators   | 13 指標概覽。詳見 Book 10。                                       |
| F: Limitations  | 六個局限。Simulator 是工具，不是水晶球。                          |
| G: Future       | 從 v3.6 到 v4.0。從模擬到現實。                                   |

**ONE Equation 最終版**

┌──────────────────────────────┐

│ ONE EQUATION │

│ 文明連續性方程 │

├──────────────────────────────┤

│ S = min(Stock Margin, FX Margin) ≥ 0 │

│ Stock Margin = I + P + R - (C + E_g) │

│ FX Margin = E_s + E_g - I │

│ ────────────────────── │

│ Elon 版： │

│ 「Civilization sustains when its weakest margin │

│ is non-negative.」 │

│ 物理版：Ṙ ≥ 0 │

│ 白話版：補充 ≥ 消耗 │

│ ────────────────────── │

│ 發現者：Tuzi + Claude + ChatGPT + DeepSeek + │

│ Gemini + Grok + Copilot │

│ 日期：2026-01-01 │

│ 地點：士乃機場星巴克，柔佛，馬來西亞 │

└──────────────────────────────┘

**最後一句話**

**「系統存在的目的，是讓人類繁盛。不是反過來。」**

**Book 9: 模擬器與文明延續公式 完**

**v1.0 2026-01-03**

**Appendices 附錄**

**Appendix A: ONE Equation Quick Reference Card, ONE Equation 速查卡**

┌──────────────────────────────┐

│ ONE EQUATION │

│ 文明連續性方程 │

├──────────────────────────────┤

│ S = min(Stock Margin, FX Margin) ≥ 0 │

├──────────────────────────────┤

│ Stock Margin = I + P + R - (C + E_g) │

│ I = Import（進口） │

│ P = Production（生產增益） │

│ R = Recycling（回收，免費！） │

│ C = Consumption（消費） │

│ E_g = Export Goods（貨物出口） │

├──────────────────────────────┤

│ FX Margin = E_s + E_g - I │

│ E_s = Export Service（服務出口） │

│ E_g = Export Goods（貨物出口） │

│ I = Import（進口） │

├──────────────────────────────┤

│ 判斷： │

│ S ≥ 0 → 系統永續 ✓ │

│ S \< 0 → 系統危機 ✗ │

├──────────────────────────────┤

│ 崩潰倒數： │

│ Days to Collapse = 儲備 ÷ \|消耗速度\| │

│ Stock: R_Stock ÷ \|Stock Margin\| │

│ FX: FG_FC ÷ \|FX Margin\| │

├──────────────────────────────┤

│ 最弱環節 = min 的那個（Stock 或 FX） │

├──────────────────────────────┤

│ 白話版：「補充 ≥ 消耗，文明永續。」 │

│ Elon 版："Civilization sustains when its weakest margin │

│ is non-negative." │

│ 物理版：Ṙ ≥ 0（資源變化率非負） │

├──────────────────────────────┤

│ 發現者：Tuzi + 6AI (Claude, ChatGPT, DeepSeek, │

│ Gemini, Grok, Copilot) │

│ 日期：2026-01-01 │

│ 地點：士乃機場星巴克，柔佛，馬來西亞 │

└──────────────────────────────┘

**Appendix B: Simulator v3.6 Default Parameters**

**Simulator v3.6 參數表**

**B.1 人口與分配參數**

| **參數** | **預設值** | **說明**     |
|----------|------------|--------------|
| P_c      | 100        | 公民人數     |
| P_b      | 20         | 企業數量     |
| P_g      | 9          | 政府部門數量 |
| A_c      | 1,000 TH   | 每日公民分配 |
| A_b      | 20,000 TH  | 每日企業分配 |
| A_g      | 30,000 TH  | 每日政府分配 |

**每日總發放：**

D_daily = (100 × 1,000) + (20 × 20,000) + (9 × 30,000)

= 100,000 + 400,000 + 270,000

= 770,000 TH

**B.2 初始池餘額**

| **Pool**     | **預設值**   | **說明** |
|--------------|--------------|----------|
| D-Pool       | 5,390,000 TH | 7 天緩衝 |
| R-Pool Bank  | 2,000,000 TH | 現金儲備 |
| R-Pool Stock | 1,500,000 TH | 物資儲備 |
| FG-Pool FC   | 200,000 FC   | 外幣儲備 |
| FG-Pool TH   | 0 TH         | 待轉換   |
| G-Pool       | 500,000 TH   | 戰略儲備 |

**B.3 貿易參數**

| **參數**          | **預設值** | **說明**     |
|-------------------|------------|--------------|
| Daily Import      | 3,684 FC   | 每日進口成本 |
| Export Rate       | 100%       | 出口達成率   |
| Exchange Rate (ε) | 1.0        | TH:FC 匯率   |

**54 天生死線計算：**

FG-Pool ÷ Daily Import = 200,000 ÷ 3,684 = 54.29 天

**B.4 Phase 參數建議**

| **Phase** | **人口** | **建議 FG-Pool** | **建議 G-Pool** |
|-----------|----------|------------------|-----------------|
| 1         | 50-100   | 90+ 天           | 10% 總值        |
| 2         | 100-500  | 60+ 天           | 8% 總值         |
| 3         | 500-2000 | 45+ 天           | 6% 總值         |
| 4         | 2000+    | 30+ 天           | 5% 總值         |

**B.5 預警閾值**

| **指標** | **🟢 綠色** | **🟡 黃色** | **🔴 紅色** |
|----------|-------------|-------------|-------------|
| TSI      | \> 80       | 60-80       | \< 60       |
| CHI      | ≥ 70%       | 50-70%      | \< 50%      |
| RBI      | \> 3 月     | 1-3 月      | \< 1 月     |
| FXR      | \> 90 天    | 54-90 天    | \< 54 天    |
| PRE      | \> 10%      | 0-10%       | \< 0%       |

**B.6 G-Pool 緊急釋放機制**

| **Level** | **觸發條件** | **釋放比例** |
|-----------|--------------|--------------|
| 1         | FXR \< 14 天 | 5%           |
| 2         | FXR \< 7 天  | 15%          |
| 3         | FXR \< 3 天  | 30%          |

**Appendix C: Glossary**

**詞彙表**

**C.1 核心概念**

| **術語** | **英文**         | **定義**                                    |
|----------|------------------|---------------------------------------------|
| TH       | THOOTB Hour      | THOOTB 的內部貨幣單位，代表「一小時的價值」 |
| FC       | Foreign Currency | 外幣，Zone 與外部世界交易使用               |
| Zone     | Zone             | 實施 THOOTB 系統的經濟區域                  |
| Phase    | Phase            | Zone 的發展階段（1-4）                      |

**C.2 四個池（Four Pools）**

| **術語** | **英文**                  | **定義**                                  |
|----------|---------------------------|-------------------------------------------|
| D-Pool   | Daily Distribution Pool       | 每日流通池，每日發放 TH 的來源            |
| R-Pool   | Resource Tracking Pool        | 物資記錄池，分為 Bank（現金）和 Stock（物資） |
| FG-Pool  | Foreign Gateway Pool          | 金融氣密艙，處理國際貿易                  |
| G-Pool   | Global Strategic Reserve Pool | 戰略儲備池，戰略儲備和緊急用途            |

**C.3 ONE Equation 相關**

| **術語**     | **英文**              | **定義**                             |
|--------------|-----------------------|--------------------------------------|
| S            | Sustainability Margin | 系統存續餘量                         |
| Stock Margin | Stock Margin          | 物資安全邊際 = I + P + R - (C + E_g) |
| FX Margin    | FX Margin             | 外匯安全邊際 = E_s + E_g - I         |
| I            | Import                | 每日進口                             |
| P            | Production            | 每日生產增益                         |
| R            | Recycling             | 每日回收（免費）                     |
| C            | Consumption           | 每日消費                             |
| E_g          | Export Goods          | 每日貨物出口                         |
| E_s          | Export Service        | 每日服務出口                         |

**C.4 13 指標**

| **縮寫** | **全稱**                          | **中文**       |
|----------|-----------------------------------|----------------|
| TSI      | Total System Integrity            | 系統完整性     |
| CHI      | Cycle Harmony Index               | 循環和諧指數   |
| ALIR     | Allocation Integrity Rate         | 分配完整率     |
| RBI      | Resource Buffer Index             | 資源緩衝指數   |
| PRE      | Pool Resource Equilibrium         | 資源平衡       |
| GSR      | Governance Self-sufficiency Ratio | 治理自主比     |
| MSC      | Multi-Scale Consistency           | 多尺度一致性   |
| EQI      | Equity Quality Index              | 公平品質指數   |
| FFI      | Freedom & Flourishing Index       | 自由繁榮指數   |
| CRI      | Crisis Recovery Index             | 危機恢復指數   |
| SDI      | Sustainable Density Index         | 可持續密度指數 |
| VaR      | Value at Risk                     | 風險價值       |
| M.I.     | Maslow Index                      | 馬斯洛指標     |

**C.5 Simulator 術語**

| **術語**         | **英文**         | **定義**                         |
|------------------|------------------|----------------------------------|
| 壓力測試         | Stress Test      | 模擬極端情況下系統的表現         |
| 黑天鵝           | Black Swan       | 低機率、高影響、難預測的事件     |
| Days to Collapse | Days to Collapse | 如果趨勢不變，系統崩潰的剩餘天數 |
| Weakest Link     | Weakest Link     | 最弱環節，決定系統存續的瓶頸     |

**C.6 數學符號**

| **符號** | **讀法** | **意義**                 |
|----------|----------|--------------------------|
| ≥        | 大於等於 | Greater than or equal to |
| min()    | 最小值   | 取最小的那個             |
| Ṙ        | R dot    | R 的變化率（dR/dt）      |
| Σ        | Sigma    | 總和                     |
| ∞        | 無限     | Infinity                 |

**C.7 關鍵數字**

| **數字** | **意義**                            |
|----------|-------------------------------------|
| 54 天    | Phase 1 預設參數下的 FG-Pool 生死線 |
| 70%      | CHI 健康門檻                        |
| 90 天    | FXR 安全線                          |
| 3,520    | 驗證 ONE Equation 的模擬次數        |
| 4%       | CHI ≥ 70% 時的崩潰率                |

**THOOTB Book 9｜Appendix D**

**Simulator v3.6 Source Code Reference**

**模擬器 v3.6 代碼參考**

**D.1 代碼文件**

**檔案名稱：** THOOTB_Simulator_v3.6.jsx

**語言：** JavaScript (React)

**行數：** 5,857 行

**授權：** CC BY 4.0

**D.2 代碼結構**

THOOTB_Simulator_v3.6.jsx

│

├── CONSTANTS (常數定義)

│ └── DAILY_SPENDING = 1000 TH

│

├── ONE_EQUATION (核心方程式)

│ ├── formula: "S = min(Stock Margin, FX Margin) ≥ 0"

│ ├── stockMargin: "I + P + R - (C + E_g)"

│ ├── fxMargin: "E_s + E_g - I"

│ └── variables: { I, P, R, C, E_g, E_s }

├── calculateSustainability() (存續計算函數)

│ ├── 輸入：consumption, exportGoods, exportService, importValue,

│ │ production, recycling, rStock, fgFC

│ └── 輸出：stockMargin, fxMargin, sustainabilityMargin,

│ isSustainable, daysToCollapse, weakestLink, rDot

├── quickGlossary (詞彙表)

├── POSITIVE_STATEMENTS (5 AI 正面陳述)

├── TABS (使用者介面)

│ ├── Start Here (開始)

│ ├── Principles (原則)

│ ├── Learning (學習)

│ ├── Setup (設定)

│ ├── Simulator (模擬器)

│ ├── TRD (交易記錄部門)

│ ├── TAD (交易分析部門)

│ ├── TIAD (交易調查行動部門)

│ ├── Finding (發現)

│ └── Changelog (版本記錄)

└── RENDER (渲染)

**D.3 核心代碼摘錄**

**ONE_EQUATION 定義**

const ONE_EQUATION = {

name: "The THOOTB Continuity Equation",

chineseName: "THOOTB 連續性方程",

formula: "S = min(Stock Margin, FX Margin) ≥ 0",

stockMargin: "I + P + R - (C + E_g)",

fxMargin: "E_s + E_g - I",

elonVersion: "Civilization sustains when its weakest margin is non-negative",

physicsVersion: "Ṙ ≥ 0",

discoveredBy: "Tuzi + 6AI Affiliates",

discoveredDate: "2026-01-01",

variables: {

I: { en: "Import", zh: "進口", desc: "Daily import value (FC)" },

P: { en: "Production", zh: "生產增益", desc: "Daily production gain" },

R: { en: "Recycling", zh: "回收", desc: "Daily recycling (FREE!)" },

C: { en: "Consumption", zh: "消費", desc: "Daily consumption" },

E_g: { en: "Export Goods", zh: "貨物出口", desc: "Daily goods export" },

E_s: { en: "Export Service", zh: "服務出口", desc: "Daily service export (FC)" },

},

};

**calculateSustainability 函數**

const calculateSustainability = (params) =\> {

const {

consumption = 0, // C: Daily consumption (R_Stock outflow)

exportGoods = 0, // E_g: Goods export (R_Stock outflow)

exportService = 0, // E_s: Service export (no R_Stock change)

importValue = 0, // I: Import (R_Stock inflow)

production = 0, // P: Production gain

recycling = 0, // R: Recycling (FREE R_Stock inflow)

rStock = 0, // Current R_Stock

fgFC = 0, // Current FG-Pool FC

} = params;

// Stock Margin: 物資平衡

const stockMargin = importValue + production + recycling - (consumption + exportGoods);

// FX Margin: 外匯平衡

const fxMargin = exportService + exportGoods - importValue;

// System Sustainability Margin: 最弱的那條腿

const sustainabilityMargin = Math.min(stockMargin, fxMargin);

// Is Sustainable?

const isSustainable = sustainabilityMargin \>= 0;

// Days to Collapse (with edge case handling per 6AI feedback)

let daysToStockCollapse = Infinity;

let daysTofxCollapse = Infinity;

if (stockMargin \< 0) {

if (rStock \<= 0) {

daysToStockCollapse = 0; // Immediate collapse - no reserves

} else {

daysToStockCollapse = rStock / Math.abs(stockMargin);

}

}

if (fxMargin \< 0) {

if (fgFC \<= 0) {

daysTofxCollapse = 0; // Immediate collapse - no FX reserves

} else {

daysTofxCollapse = fgFC / Math.abs(fxMargin);

} }

const daysToCollapse = Math.min(daysToStockCollapse, daysTofxCollapse);

// Weakest Link

const weakestLink = stockMargin \<= fxMargin ? 'Stock' : 'FX';

// Resource Change Rate (Ṙ)

const rDot = stockMargin; // dR/dt

const rDotStatus = rDot \> 0 ? 'Growing' : rDot \< 0 ? 'Depleting' : 'Stable';

return {

stockMargin,

fxMargin,

sustainabilityMargin,

isSustainable,

daysToCollapse: daysToCollapse === Infinity ? '∞' : Math.round(daysToCollapse),

daysToStockCollapse: daysToStockCollapse === Infinity ? '∞' : Math.round(daysToStockCollapse),

daysTofxCollapse: daysTofxCollapse === Infinity ? '∞' : Math.round(daysTofxCollapse),

weakestLink,

rDot,

rDotStatus,

};};

**D.4 版本歷史**

| **版本** | **日期**       | **主要功能**                           |
|----------|----------------|----------------------------------------|
| v1.0     | 2025-12-28     | 基本 THOOTB 概念、每日 TH 1,000        |
| v2.0-2.2 | 2025-12-28     | 四池架構、守恆原則                     |
| v2.3-2.4 | 2025-12-28-29  | TRD/TAD/TIAD 三部門                    |
| v2.5-2.6 | 2025-12-29     | Activity Rates 可編輯                  |
| v2.7     | 2025-12-29     | 完整 TH 流動模型                       |
| v3.0-3.1 | 2025-12-30     | 13 指標、Human Check                   |
| v3.2     | 2025-12-30     | 線性參數流程、Glossary                 |
| v3.3     | 2025-12-30     | 診斷面板、Phase 自動轉換               |
| v3.4     | 2025-12-31     | 黑天鵝掃描器、8 種事件類型             |
| v3.5     | 2025-12-31     | Start Here Tab、5 AI 正面陳述          |
| **v3.6** | **2026-01-01** | **ONE Equation、雙約束系統、崩潰倒數** |

**D.5 運行要求**

**環境：**

- Node.js 18+

- React 18+

- 現代瀏覽器（Chrome, Firefox, Safari, Edge）

**依賴：**

{

"react": "^18.0.0",

"react-dom": "^18.0.0"

}

**運行方式：**

\# 在 React 專案中

npm install

npm start

\# 或在 Claude Artifacts 中直接運行

**D.6 開發團隊**

┌──────────────────────────────┐

│ 開發團隊 Development Team │

├──────────────────────────────┤

│ 人類：Chin Sook Ling (Tuzi) │

│ │

│ AI 協作者： │

│ ├── Claude (Anthropic) │

│ ├── ChatGPT (OpenAI) │

│ ├── Copilot (Microsoft) │

│ ├── DeepSeek (DeepSeek) │

│ ├── Gemini (Google) │

│ └── Grok (xAI) │

│ │

│ 授權：CC BY 4.0 │

│ 唯一限制：不得違背四大核心原則 │

└──────────────────────────────┘

**D.7 完整代碼**

完整的 Simulator v3.6 代碼請見獨立文件：

**📁 THOOTB_Simulator_v3.6.jsx**

此文件包含：

- 5,857 行 JavaScript/React 代碼

- 完整的使用者介面

- 所有計算邏輯

- 三部門（TRD/TAD/TIAD）實現

- 黑天鵝掃描器

- ONE Equation 實現

**Appendix D: Simulator v3.6 Source Code Reference 完**

**Book 9 v1.0 2026-01-03**
