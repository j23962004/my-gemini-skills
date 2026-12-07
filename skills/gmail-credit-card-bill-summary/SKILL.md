---
name: gmail-credit-card-bill-summary
description: Consolidate Gmail credit card e-statements and bank consolidated statements (ATM cash withdrawals, external outgoing transfers, and non-dividend inflow reimbursements) across all historical years and months into an interactive HTML dashboard and YoY delta analysis. Covers PDF decryption, proxy/savings-insurance exclusion, strict self-transfer exclusion, reimbursement/ATM-deposit offsetting, bank-coverage audits, Top 20 by-month filtering, and source-linked driver attribution. Use when summarizing credit card bills, checking all-channel monthly/annual spending, or analyzing YoY spending deltas.
allowed-tools: gmail execute_bash google_finance write_to_file google
---
# gmail-credit-card-bill-summary

Retrieve, unlock (when authorized with a user-provided password), and consolidate credit card e-statements, bank consolidated statements (ATM withdrawals, external transfers, and non-dividend reimbursements), payment notices, and real-time spending alerts from Gmail across **every year and every month** into an accurate, itemized, source-linked interactive HTML summary webpage and multi-year YoY delta analysis.

## When to Use

- User asks to summarize or consolidate credit card bills or bank statements in Gmail (single month, full year, or all historical years/months).
- User asks how much they spent across credit cards, ATM cash withdrawals, and bank transfers in a given month, year, or across all years.
- User asks why spending jumped or changed between years (consecutive YoY delta analysis and spending-driver attribution).
- User wants to list latest statement totals, due dates, and auto-debit status across multiple banks.
- User provides passwords to unlock encrypted bank statement PDFs attached to Gmail messages.

## Steps

1. **Prompt for Statement Passwords Upfront (Before Decrypting)**

   - Because statement passwords and government IDs are never stored across sessions, **always remind the user before running a full decryption/analysis** to provide the required statement PDF password details (10-character National ID for most Taiwanese banks, plus Taishin Bank's 6-digit password) if not already provided in the current conversation.
   - You may still scan Gmail subjects/unencrypted bodies and E.SUN PDFs in parallel, then decrypt all locked PDFs once the user supplies the password(s).

2. **Discover Statement Labels and Search Gmail Across All Years & Months**

   - Call `gmail:list_labels` to check if the user has a dedicated billing label.
   - **Use flexible credit-card-statement subject queries**: Search with `subject:(信用卡 (電子帳單 OR 帳單 OR 對帳單)) -category:promotions has:attachment` rather than contiguous phrases like `信用卡電子帳單` alone—banks such as Cathay United (`國泰世華銀行信用卡2025年12月電子帳單`) and SinoPac (`永豐銀行信用卡2025年12月份電子帳單通知`) place the year/month between `信用卡` and `電子帳單`.
   - **Also include bank consolidated deposit statements (`綜合對帳單`)** when capturing non-card cash/transfer spending: search `subject:(綜合對帳單 OR 銀行對帳單 OR 電子綜合對帳單) -category:promotions has:attachment`. Note: for Taishin Bank from `2021/06` onward, do **not** use `-信用卡` in the Gmail query because Taishin's deposit statement email bodies mention `信用卡` in promotional footers.
   - **Multi-year historical scope**: Split Gmail searches by year (`after:YYYY/01/01 before:(YYYY+1)/01/01`) and paginate via `nextPageToken` until the earliest statement year is reached. For multi-year runs, delegate per-year/per-bank extraction to parallel subagents.
   - Only use real-time spending alerts (`消費通知` / `消費彙整通知`) for **unbilled** post-closing transactions in the current cycle.

3. **Batch-Read Email Bodies & Filter Non-Self Statements**

   - Use `gmail:batch_get_threads` with `messageFormat: "PLAIN_TEXT"` on relevant threads to inspect unencrypted statement summaries, payment due dates, auto-debit confirmations, and transfer notifications.
   - Exclude forwarded or third-party statements addressed to a different cardholder name (note them separately if relevant) so they do not inflate the user's personal totals.

4. **Handle Encrypted and Unencrypted PDFs Safely**

   - **Try reading without a password first**: Some banks (such as E.SUN Bank / 玉山銀行 and pre-2025 Taishin consolidated statements) attach PDFs that require no user password or use an empty user password. Always attempt text extraction directly (or decrypt with `""`) before treating a PDF as password-locked.
   - **Account for bank-specific & historical password rules**:
     - Most Taiwanese banks default to the 10-character National ID (uppercase letter).
     - **Taishin Bank (台新銀行)** changed its password rule in **Dec 2024 (113年12月)** for credit cards and **Jan 2025 (114年1月)** for consolidated statements: encrypted statements use a 6-digit password (`ID last 2 digits + birthday MMDD`), whereas earlier statements use the 10-character National ID or are unencrypted.
   - Never store plaintext passwords or government IDs in memory or repeat them in the final response.

5. **Download and Parse Every Year & Month into Itemized Raw Data (Credit Card + Bank Cash/Transfers)**

   - Download the relevant PDF attachments using `gmail:download_attachment`.
   - Use `execute_bash` with Python (`pypdf`) or `pdftotext` to extract **every individual transaction row** for **every year, every month, and every bank** into itemized raw data—do **not** leave lumped summaries when underlying PDFs are available.
   - **Reconcile every statement & check wrapped lines**: Verify each parsed credit card statement's transaction sum against its official statement total (`本期新增款項` / `正卡本期消費`) with 0 diff, and inspect any blank merchant names caused by multi-line wrapped text in `pdftotext -layout` (common on long SinoPac overseas merchant names).
   - **Filter bank deposit outflows strictly to `tx_date[:7] == stmt_ym`** (Taishin consolidated PDFs often include the first 4–5 days of the next month) and classify into:
     - `CASH_ATM`: ATM cash withdrawals (`CD提款`, `ATM提款`, `外幣提款`).
     - `EXT_TRANSFER`: True external spending transfers (red envelopes, medical, rent, car/scooter repair, family/friends).
     - `CARD_PAYMENT` *(exclude)*: Credit card auto-debits (`北富信卡`, `台新卡費`, `008-00007772****8732`, `822-00002045****1494`, `803-00008885****9082`).
     - `INTERNAL_TRANSFER` *(exclude)*: Transfers to the user's own accounts across all known banks: 台新 (`0052`/`2628`/`1394`/`3496`), 永豐大戶 (`1786`), 玉山 (`9074`/`0947`), 國泰 KOKO (`9250`), 華南 (`8732`), 台北富邦 (`8882`), 中信 (`1494`), 聯邦 NNB (`9082`), 第一 iLEO (`4907`), 中華郵政 (`775`), 渣打 (`052`), and mainland China RMB UnionPay (`4307` via Fubon 速匯通). Cross-check `2020–2021` unlabelled `CD轉出` against Gmail `約定/非約定轉帳結果通知`.
     - `INVEST_FX` *(exclude)*: Stock settlements, ETFs (`006208`, `00878`), overseas brokerage wires (`BMO HARRIS`), and FX conversions.
   - **Parse bank inflows (`存入金額`) for reimbursement & ATM-deposit offsetting (`回補與回存沖銷`)**:
     - Offset personal spending with external friend/family reimbursements, insurance claims, and ATM cash re-deposits (`CD存款` / `現金存入`).
     - **Strictly exclude from reimbursement offsets**: **stock dividends (`股利` / `配息`)**, Micron salary/bonuses, interest/cashback, tax refunds, and internal self-transfers.
   - **Preserve foreign-currency fields**: Store original currency code and amount (`currency`, `origAmount`) alongside converted TWD (`amount_twd`) via `google_finance:get_currency_info`.

6. **Reconcile Proxy Spending, Savings Insurance, and Totals**

   - **Known proxy & non-consumption credit card items to exclude**:
     - Entertainment ticketing platforms: **寬宏藝術 (Kham)**, **KKTIX**, **拓元 (tixCraft)**, **全網行銷**, **udn售票網**.
     - Forwarded **Trip.com concert tour packages**, **找到了旅行社 (E.SUN)**, and confirmed family purchases (**2022–2023 全國電子** & **2024/11 PX Pay 隔日達 iPhone 16 Plus** for parents).
     - **Fubon Life Savings Insurance (`儲蓄險`)**: 台北富邦 card `富邦人壽` NT$10,212/month (2018–2024, 68 installments) is asset accumulation, not consumption.
   - **Mandatory Confirmation Before Filtering Newly Suspected Items**: Always confirm newly detected suspected proxy items with the user before excluding them.
   - Avoid double counting transactions that appear in both a daily spending alert and a monthly statement, and net out any refunds or return credits.

7. **Generate a Multi-Year Interactive Summary HTML Webpage & Grounded Overview**

   - By default (unless the user explicitly asks for text-only), generate a self-contained **interactive HTML summary webpage** in `artifacts/file_generation/ttl=63d/output/` and present it via `google:show_file`:
     - **Channel Switcher Pills**: `全部通路淨額（含回補／回存沖銷）` + `僅信用卡` + `僅銀行 ATM 提領` + `僅銀行實質對外轉帳` + `僅外部回補與 ATM 回存沖銷`.
     - **Year Switcher Pills**: `全部年度` overview + individual year buttons (e.g., `2018`–`2026`).
     - **Dynamic KPI Summary Cards**: Gross billed total, proxy/savings-insurance deductions, net personal spending, and monthly average for the selected scope.
     - **Interactive Trend Chart & Top 20 Large Expenses**: Clickable yearly/monthly bars, plus **重點大額消費（Top 20）** with a **month filter dropdown (`全部月份` / `1月`–`12月`)**.
     - **Paginated Itemized Raw Data Table**: Supports year, month, bank, currency (`USD` / `JPY` / `CNY` / `TWD`), personal/proxy, sort order, and keyword search filters, with clickable Gmail thread source links (`viewUrl`) on each row.
   - Verify the generated HTML with `check_web_app.py` before presenting it, and keep the chat reply concise with key totals.

8. **Multi-Year YoY Delta & Spending-Driver Analysis (When Comparing Years or Explaining Trends)**

   - **Audit Bank Coverage First**: Build a **year × bank coverage matrix** to spot newly added/activated cards or potentially missed historical statements before attributing YoY jumps.
   - **Consecutive YoY Delta Overview Table** & **Unified-Taxonomy Category Delta Table**: Re-classify all years into a consistent taxonomy and attach clickable Gmail source links (`viewUrl`) to key drivers.

## Gotchas

- **Unencrypted or empty-password PDFs (E.SUN)**: Calling `decrypt(id_password)` on an E.SUN PDF may return `0` even though pages are readable without a password. Always test `page.extract_text()` or `decrypt("")` first.
- **Taishin `-信用卡` query trap**: From `2021/06` onward, Taishin consolidated statement emails mention `信用卡` in footer ads—do **not** use `-信用卡` when searching for Taishin deposit statements.
- **Taishin cross-month overlap**: Taishin consolidated statements include the first 4–5 days of the following month; always filter `tx_date[:7] == stmt_ym` to avoid duplicate rows.
- **No stock dividends in reimbursement offsets**: Never subtract `股利` / `配息` inflows from personal spending.
- **Sensitive data**: Never echo the user's passwords, National ID, or full unmasked account numbers in your response or save them to memory.
