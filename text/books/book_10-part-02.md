Source part: 2 of 2

| Emergency Payable | 緊急釋放的待償還金額 |

**5. Citizen 公民帳戶**

帳號格式：P + 10位數字 (例：P8500000001)

| **科目**             | **說明**                  |
|----------------------|---------------------------|
| Bank (TH)            | 當日可用餘額              |
| Trailer              | 分期購買的資產            |
| Creditor-Installment | 分期付款的負債            |
| Net Worth            | Bank + Trailer - Creditor |

**6. Business 商家帳戶**

帳號格式：B + 10位數字 (例：B1234567890)

**6.1 Balance Sheet 資產負債表**

**Assets 資產**

- Car, Furniture, Equipment

- Stock (local/foreign/goods)

- 循環成本吸收調整

- Bank (local/foreign)

- Debtor-installment

**Liabilities 負債**

- Creditor-installment

**Fund 資金**

- D-Pool

**6.2 Trading Account 損益表**

**Sales 銷售收入**

- Sales (credit) - local/foreign

- Service Sales (R-Pool)

**COGS 銷貨成本**

- Opening/Closing Stock

- Purchase from R-Pool

- Factory Overhead

**Expenses 費用**

- Admin, Living, Medical, Utility

**循環成本吸收調整**

**7. Government 政府帳戶**

帳號格式：GOV-XX (例：GOV-RD, GOV-TRD)

**7.1 Six Human Departments**

| **部門** | **額度**   |
|----------|------------|
| GOV-RD   | TH 50,000  |
| GOV-GD   | TH 80,000  |
| GOV-OD   | TH 120,000 |
| GOV-SD   | TH 60,000  |
| GOV-StD  | TH 40,000  |
| GOV-ID   | TH 70,000  |

**7.2 3T Transparent Departments**

| **部門** | **額度**  |
|----------|-----------|
| GOV-TRD  | TH 30,000 |
| GOV-TAD  | TH 25,000 |
| GOV-TIAD | TH 25,000 |

**8. Summary 總結**

| **類別**         | **科目數** |
|------------------|------------|
| D-Pool           | 4          |
| R-Pool           | 2          |
| FG-Pool          | 4          |
| G-Pool           | 3          |
| Citizen          | 4          |
| Business B/S     | ~15        |
| Business Trading | ~15        |
| Government       | 9          |
| **Total**        | **~56**    |

**9. Notes 備註**

- **Reference Only** — 此科目表僅供參考，實際實施時可能調整

- **Code Format** — 科目代碼格式可依 Zone 需求調整

- **Custody Accounts** — CPA/CPV 是特殊的託管狀態帳戶

- **循環成本吸收調整** — 同時出現在 B/S 和 Trading Account

- **Fund vs Equity** — THOOTB 使用 Fund (D-Pool)，不使用 Equity

**Appendix B: Screenshots**

**系統截圖**

**Version:** v1.0 **Date:** 2026-01-03

系統介面截圖請參考 v2.0 實際運行畫面。

主要介面包括：

1.  Console - 4-Pool Summary

2.  Console - System Voucher Controls

3.  Console - Balance Equation Verification

4.  Citizen Portal - Personal Account

5.  Citizen Portal - Data Entry

6.  Business Portal - Balance Sheet

7.  Business Portal - Trading Account

8.  Government Portal - Department Selector

9.  3T Portal - TRD / TAD / TIAD

**Appendix C: Complete Source Code (v2.0)**

**完整源代碼**

**請參考獨立文件：** THOOTB_Zone_Accounting_v2.0_Final.jsx

源代碼包含：

- 所有 Portal 介面

- 4-Pool 邏輯

- Voucher 系統

- Balance Equation 驗證

- 6AI 共識原則頁面

**Part 3 完**

*THOOTB Book 10 Part 3 v1.0* *Part E + Part F (Chapter 13-20) + Appendix A-B* *2026-01-25*
