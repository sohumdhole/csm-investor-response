# Does Customer Success Management Pay?
## An Empirical Pilot Event Study and Proposed Causal Panel Framework

**Sohum Vivek Dhole**  
Independent Research Working Paper / PhD Application Writing Sample  
Target Position Reference: BAP-2026-416 (PhD position in Marketing Strategy)  
Research Project: "Does Customer Success Management Generate Success for Organizations? Understanding the Impact of Customer Success Management on Firm Performance"  
Target institution: KU Leuven, Faculty of Economics and Business  
Proposed Supervisor: Prof. Yves Van Vaerenbergh  
Date: July 18, 2026  
Contact: dholesohum@gmail.com  

---

### Abstract
Customer Success Management (CSM) has emerged as a key organizational capability in subscription-based and service-oriented industries, specifically B2B Software-as-a-Service (SaaS). Despite widespread industry interest, empirical evidence of its financial returns remains scarce. This paper presents a dual-method causal framework to evaluate CSM value creation. First, we execute a pilot event study analyzing short-term investor responses to verified CSM-related strategic leadership announcements (C-level CCO and VP appointments) across publicly listed SaaS firms (N=15 verified events, N=11 with daily returns). Second, we present a fully specified staggered Difference-in-Differences (DiD) panel methodology on nearest-neighbour matched control peers to identify long-term impacts on growth and operating efficiency, highlighting the data requirements (e.g., Compustat/CRSP) needed to overcome free API data truncation limitations. We report the pilot event study results honestly, finding that the pilot provides no statistically significant evidence of an average investor reaction to the examined CSM-related strategic leadership announcements. For the clean, non-confounded sample (N=9), the Mean Cumulative Abnormal Return (CAR) over the primary [-3, +3] trading day window is 0.0193% (p > 0.10), and the Median CAR is 1.8212% (p > 0.10). We discuss statistical power limitations, indicating that the pilot's Minimum Detectable Effect (MDE) is approximately 4.71%, leaving realistic reactions of 1.0%--2.0% unlikely to be detected reliably due to small sample sizes. We outline extensions for a proposed future PhD dissertation.

**Keywords:** Customer Success Management, Marketing strategy, Event study, Investor response, Customer retention, Difference-in-differences, Marketing–finance interface.

---

## 1. Introduction

### 1.1 Relational Shift in Subscription Economics
The commercial landscape has undergone a profound paradigm shift over the past two decades. Driven by the rapid expansion of cloud computing, platform-as-a-service (PaaS), and enterprise software, business models have transitioned from one-off transactional sales to relational, recurring-subscription structures. In a traditional product-based economy, corporate revenue was primarily secured upfront through perpetual software licenses. Under this model, the vendor transferred the risk of product utility and value realization directly to the buyer; once the purchase was finalized, the post-sale customer relationship was largely treated as an administrative expense or a minor tech support function.

Conversely, in modern subscription-based markets, firms derive their enterprise value from the long-term compounding of monthly or annual recurring revenues (ARR). Firm growth and valuation are increasingly determined by customer lifetime value, retention, and expansion rather than initial customer acquisition. In B2B SaaS markets, the initial contract value is rarely sufficient to recover the high Customer Acquisition Cost (CAC) which includes sales commissions, marketing campaigns, and onboarding setup. A customer must remain active and renew their contract over multiple cycles (frequently 12 to 24 months) before the firm achieves breakeven on its acquisition investment. 

From a marketing standpoint, customer retention is no longer merely a defensive tactic to protect market share; it is the primary engine of top-line and bottom-line growth. Net Revenue Retention (NRR) and Gross Revenue Retention (GRR) have emerged as the standard metrics of operational health. A high NRR (frequently exceeding 110% in leading SaaS firms) indicates that the firm is successfully expanding revenues within its existing customer base through upselling and cross-selling, effectively compensating for any churn. In this relational paradigm, customer attrition is extremely punitive, as it represents not only a loss of current revenue but also the destruction of future cash flow streams that have already been discounted by the market.

### 1.2 Emergence of Customer Success Management
To protect and expand customer equity, firms have developed Customer Success Management (CSM) as a dedicated, proactive organizational capability. While traditional customer support departments operate reactively, waiting for customer complaints or system failures to trigger a ticket resolution process, CSM teams proactively monitor customer health, guide product onboarding, drive feature adoption, and facilitate value realization. CSM managers analyze product-usage telemetry in real-time to detect early signs of customer friction or low engagement, intervening to ensure that customer accounts realize the business outcomes promised during the sales cycle.

By acting as a strategic consultant, the CSM department directly manages renewals and identifies expansion paths, bridging the gap between sales and post-sale product utilization. In the corporate landscape, the growth of this function has been massive. Leading SaaS companies like Salesforce, ServiceNow, Twilio, and Workday have established massive customer success divisions and appointed C-level executive leaders, most notably Chief Customer Officers (CCOs) and Chief Customer Success Officers (CCSOs), to represent the customer success function within the top management team (TMT).

This institutional restructuring reflects a growing awareness that customer relationships must be managed with the same operational rigor as physical or financial assets. The CCO is tasked with breaking down traditional organizational silos, ensuring that product development, marketing, and sales departments align their incentives with customer value creation. Rather than treating customer retention as a decentralized operational responsibility, CSM formalizes accountability at the level of TMT, signaling to internal and external stakeholders that customer equity is a core strategic priority.

### 1.3 The Academic Literature Gap
Despite its widespread industry adoption, scholarly research in marketing strategy has largely overlooked Customer Success Management. The existing literature on the marketing-finance interface has examined how general marketing resources (such as brand equity, customer satisfaction (ACSI), R&D expenditures, and Chief Marketing Officer (CMO) appointments) influence firm stock returns and long-term financial performance (Srivastava et al., 1998; Boyd et al., 2010; Nath & Mahajan, 2008). However, it remains empirically unverified whether the establishment of a customer success organization translates into superior financial metrics or stock market gains.

The strategic management and relationship marketing literatures lack empirical validation of whether CSM adoption represents a value-enhancing strategic investment or a managerial fad. Investors and TMT members frequently debate whether the high overhead costs of staffing large CSM departments are justified by a corresponding reduction in churn and improvements in operating efficiency. Proponents argue that CSM creates sticky customer relationships that lower long-term costs, while critics suggest that CSM is merely support with a more expensive executive title.

Furthermore, existing marketing-finance research has rarely addressed the unique structural features of B2B subscription models. Most empirical studies linking customer satisfaction to firm value rely on consumer-packaged goods or retail banking datasets. Because B2B SaaS firms operate under contract-based, telemetry-driven relational structures, the mechanisms through which customer assets influence corporate valuation require a distinct conceptual and empirical approach. This research addresses this fundamental gap in the literature.

### 1.4 Research Objectives and Roadmap
This research addresses this gap by presenting a rigorous econometric framework to evaluate the financial returns of Customer Success Management. Our study proceeds in two distinct stages:
1. **Short-Term Investor Response (Completed Pilot Study):** We analyze how stock market investors respond to public announcements of CSM-related strategic leadership appointments (CCO and VP appointments). Using a sample of 15 verified announcements from public US software firms (2019-2025), we run a standard financial event study to evaluate short-term abnormal returns.
2. **Long-Term Performance (Proposed PhD Research Extensions):** We outline a complete econometric and text-mining methodology to evaluate the causal impact of CSM adoption on long-term performance. Specifically, we propose a 1-to-1 nearest-neighbor matching procedure on pre-treatment financial characteristics, followed by a staggered Difference-in-Differences (DiD) estimation (Callaway & Sant'Anna, 2021) and natural language processing (NLP) of annual 10-K disclosures to capture CSM intensity.

We emphasize that this paper presents completed empirical results only for the short-term pilot event study. The long-term causal panel regressions, matching procedures, and SEC disclosure scrapers are presented entirely as proposed future work for a PhD dissertation at KU Leuven (Reference: BAP-2026-416). We report our pilot findings honestly, discussing the severe statistical power limitations that arise when analyzing small event samples, and we outline a clear path to expand this exploratory pilot into a comprehensive dissertation.

### 1.5 Conceptualizing CSM Value Channels
To justify the transition from a pilot event study to a comprehensive longitudinal panel, it is necessary to outline the operational channels through which CSM is theorized to influence firm performance. In relationship marketing, the customer asset is not static. The value of a customer contract changes dynamically based on onboarding quality, feature utilization, and ongoing relationship management. CSM acts as a structured management process that addresses three core value channels: (1) contract renewal protection, (2) customer account expansion, and (3) operational efficiency.

The first channel, renewal protection, is critical in software-as-a-service markets where annual churn rates can severely limit growth. By tracking early indicators of low usage or technical friction, CSM teams can intervene before a customer reaches the end of their contract cycle, preventing attrition. The second channel, expansion, leverages product telemetry to identify opportunities for upselling (moving customers to higher tiers) and cross-selling (selling adjacent modules). The third channel, operational efficiency, arises because CSM reduces the organizational resources spent on reactive issue resolution. A proactive customer requires fewer support tickets and less technical intervention, lowering the firm's cost-to-serve.


## 2. Conceptual Background and Theory

### 2.1 The Theoretical Foundation of Customer Success Management
Customer Success Management is grounded in the principles of relationship marketing (Morgan & Hunt, 1994), customer orientation (Narver & Slater, 1990; Kohli & Jaworski, 1990), and customer lifetime value optimization (Rust et al., 2004). Relationship marketing posits that firms achieve long-term profitability by developing, maintaining, and expanding cooperative relationships with their buyers, rather than focusing on discrete transactions. Customer orientation refers to the organizational culture that prioritizes the creation of superior value for customers based on a deep understanding of their needs (Kohli & Jaworski, 1990; Narver & Slater, 1990). Scholars have shown that developing customer-centric capabilities is especially valuable during turbulent market cycles, protecting firm value and stabilizing relationships (Homburg et al., 2015).

CSM operationalizes relationship marketing and customer orientation in digital, data-rich environments. In software markets, the continuous stream of user telemetry allows firms to observe product utilization directly. CSM represents the organizational routine that translates this telemetry into proactive relationship-building behaviors. By managing the customer onboarding and value realization stages, CSM directly prevents customer attrition, ensuring that the firm's customer equity asset is protected.

Unlike traditional account management, which often focuses on commercial renegotiations during the renewal period, CSM is operationalized throughout the customer lifecycle. It integrates technical support, product training, and business consulting into a single, cohesive customer journey. By systematically guiding the customer toward feature adoption and process integration, the CSM function increases the switching costs of the buyer, effectively locking them into the vendor's ecosystem.

### 2.2 The Marketing-Finance Interface
The marketing-finance interface explores how marketing assets and strategic decisions translate into firm value and stock market performance (Srivastava et al., 1998). A firm's customer base is an intangible, off-balance-sheet asset that represents customer equity. According to Srivastava et al. (1998), marketing capabilities increase shareholder value by expanding revenue growth, accelerating cash flows, reducing volatility, and mitigating residual risk. CSM is directly aimed at protecting and expanding customer equity. By systematically improving product adoption and customer satisfaction, CSM translates customer-level behaviors into stable, recurring corporate cash flows.

Because customer equity is intangible and not reported on standard corporate balance sheets, external investors face substantial information asymmetry. Capital markets rely on corporate disclosures and organizational restructuring announcements to update their expectations regarding future cash flows and volatility.

Sorescu et al. (2017) emphasize that the stock market reacts to marketing activities that have a material, long-term impact on the firm's cash flow distribution. By formalizing customer retention under an executive CCO role, a firm signals its intent to stabilize recurring cash flows and lower its risk profile. If the market believes this capability is authentic, the discount rate applied to the firm's future earnings will decrease, resulting in an immediate upward adjustment in share price.

### 2.3 Signaling Theory and CSM Strategic Leadership Announcements
Under conditions of asymmetric information, Signaling Theory (Spence, 1973) explains how firms can communicate unobservable qualities or intentions to the market. A signal is credible only if it is visible and costly to execute, preventing lower-quality firms from fabricating the signal. We argue that the public appointment of a C-level Chief Customer Officer (CCO) or a dedicated VP of Customer Success constitutes a credible organizational signal.

Appointing an executive to the Top Management Team (TMT) represents a substantial and visible commitment of corporate resources. It involves structural restructuring, the creation of a new division, and the relocation of executive authority, making it difficult and expensive to reverse. Investors interpret this signal as a commitment to protect the firm's customer assets and secure recurring subscription revenues. According to signaling theory, a credible signal reduces information asymmetry, leading to a positive revision of future cash flow expectations and a decrease in risk premium, which should manifest as an immediate increase in stock price.

Furthermore, signaling theory suggests that the strength of the market's response depends on the clarity and strength of the signal. A firm that appoints its first-ever CCO sends a stronger signal of organizational transformation than a firm that merely replaces an outgoing executive. Similarly, announcements that detail explicit CSM and retention responsibilities are expected to generate more positive investor reactions than generic customer-experience announcements that lack operational substance.

### 2.4 The Resource-Based View and CSM as a Dynamic Capability
To evaluate long-term financial performance, we ground our proposed methodology in the Resource-Based View (RBV) (Barney, 1991) and the Dynamic Capabilities framework (Teece et al., 1997). RBV posits that firms achieve sustained competitive advantage by developing resources that are valuable, rare, inimitable, and non-substitutable (VRIN). Kozlenkova et al. (2014) highlights that marketing organization structures can be treated as VRIN resources when they embed unique relational routines.

We conceptualize CSM as a firm-specific capability that coordinates customer interactions, monitors product usage, and ensures customer value realization. Rather than a static resource, CSM acts as a dynamic capability that allows the firm to continuously sense customer dissatisfaction, adapt the service delivery, and configure upsell and cross-sell paths. By integrating product telemetry with relational management, CSM helps the firm sense customer friction (sensing), deploy proactive customer adoption plans (seizing), and realign sales, product development, and customer service teams around customer value (transforming). This capability is highly firm-specific, embedded in organizational culture and product telemetry systems, making it difficult for competitors to copy.

Dynamic capabilities are particularly critical in high-velocity markets like B2B software, where technology lifecycles are short and customer switching costs are low. By institutionalizing customer telemetry tracking and proactive account reviews, CSM enables software firms to continuously adapt their product offerings to changing customer needs. The customer success department serves as a feedback loop that informs the product team of feature deficiencies, ensuring that the software remains aligned with market demands. This dynamic alignment is what ultimately drives long-term competitive advantage.

### 2.5 Credibility and Cost of Organizational Signals
Under signaling theory, the efficacy of a signal in reducing information asymmetry is dependent on its credibility, which is directly tied to the cost of signaling. In the context of Customer Success Management, appointing a CCO or establishing a customer success department constitutes a costly signal rather than cheap talk. First, TMT appointments require structural restructuring, the creation of a new division, and the relocation of executive authority, making it difficult and expensive to reverse. Second, reorganizing the firm to integrate CSM involves substantial organizational restructuring, which can create internal friction and disrupt existing sales and service workflows.

Furthermore, public executive appointments carry high reputational risk. If a firm publicly announces the appointment of a Chief Customer Officer to signal a commitment to customer equity but subsequently suffers from severe churn, its market reputation is severely damaged. This reputational cost ensures that only firms that are genuinely committed to developing customer retention capabilities are likely to send such signals. Therefore, investors are justified in treating these announcements as credible strategic actions, making them suitable events for empirical analysis.


## 3. Hypothesis Development

### 3.1 Short-Term Market Response (Tested in the Pilot)
When a firm publicly announces a CSM-related strategic leadership appointment, it signals to the market that it is taking a proactive stance on customer retention and value extraction. Under signaling theory, investors interpret this TMT commitment as an indicator of lower future revenue volatility and higher customer equity value (Srivastava et al., 1998; Spence, 1973). Assuming capital market efficiency (Fama, 1970), this revised expectation should immediately be reflected in the stock price as abnormal returns upon disclosure. Thus:

*   **Hypothesis 1 (H1):** *CSM-related strategic leadership announcements are associated with positive Cumulative Abnormal Returns (CARs) around the event date.*

### 3.2 Long-Term Operational and Financial Performance (Proposed for Future PhD Research)
While leadership appointments send immediate short-term signals, the actual creation of economic value occurs over time through the development of organizational capabilities. We formulate five proposed hypotheses to be tested using the staggered DiD matched panel design during the PhD program.

#### 3.2.1 Proposed Hypothesis 2a (H2a)
CSM adopting firms exhibit higher long-term revenue growth in post-adoption periods compared to matched non-adopting peers. This growth is driven by the proactive engagement of customer success teams, who systematically drive feature adoption and customer satisfaction, expanding the recurring revenue base and minimizing customer churn.

#### 3.2.2 Proposed Hypothesis 2b (H2b)
CSM adopting firms exhibit superior operating margins in post-adoption periods compared to matched non-adopting peers. By stabilizing customer relationships and reducing the frequency of customer support escalations, CSM lowers the operational cost-to-serve, which directly enhances the firm's profitability margins.

#### 3.2.3 Proposed Hypothesis 3 (H3)
CSM adoption leads to an improvement in sales efficiency (revenue growth relative to S&M expenses) in post-adoption periods compared to matched non-adopters. When growth is driven by organic renewals and account expansions, the firm relies less on expensive customer acquisition campaigns, improving sales and marketing resource allocation.

#### 3.2.4 Proposed Hypothesis 4 (H4)
CSM adoption leads to higher long-term firm valuation (Tobin's Q) in post-adoption periods compared to matched non-adopters. As investors observe lower cash flow volatility and improved operating efficiency, the market applies a lower discount rate to the firm's future earnings, driving up relative enterprise value.

#### 3.2.5 Proposed Hypothesis 5 (H5)
CSM adopting firms exhibit an increase in Customer Success Disclosure Intensity in their Form 10-K filings in post-adoption periods compared to pre-adoption periods. As firms institutionalize customer success routines, they are more likely to disclose metrics like Net Revenue Retention (NRR) and churn rates to signal their capability to the capital markets.

### 3.3 The Interplay of Short-Term and Long-Term Causal Paths
The relationship between short-term market signaling (H1) and long-term operational performance (H2–H5) represents the dual-method core of our research design. In an efficient market, the immediate stock return upon the announcement of a CSM leadership appointment reflects the discounted value of the expected future cash flows generated by the new dynamic capability. However, if the stock market fails to react in the short term, this does not imply that CSM is value-neutral. 

It is possible that investors cannot accurately assess the future effectiveness of a newly announced CSM function, or that they treat standalone appointments with skepticism until concrete financial results are reported in quarterly statements. By proposing a matched-panel Difference-in-Differences design, we bypass the limitations of investor expectations, directly measuring the long-term operational consequences of CSM adoption. This combined design allows us to reconcile investor perceptions with actual financial performance, offering a comprehensive evaluation of the customer success function.


## 4. Pilot Dataset and Event Coding

### 4.1 Sample Selection and Verification Procedures
We established a pilot sample of **15 verified strategic announcements** spanning the period 2019–2025. The target pool consisted of public software companies listed on NASDAQ or NYSE. To prevent fabrication and ensure data provenance, every event was manually audited using public disclosure sources (PR Newswire, Business Wire, SEC filings) and assigned an audit trail in the provenance ledger (docs/provenance_ledger.md).

For each candidate event, we verified:
1.  **Public Listing Status:** The firm must be publicly traded on NASDAQ or NYSE on the announcement date.
2.  **Earliest Disclosure Date:** The announcement date must reflect the earliest date on which the strategic leadership appointment was public.
3.  **Timestamp Classification:** The announcement timing was classified as `BEFORE_CLOSE` (publication before 16:00 EST), `AFTER_CLOSE` (publication after 16:00 EST), or `UNKNOWN` (source is silent on publication time).
4.  **Confounding Screening:** We screened for major confounding events (quarterly earnings announcements, mergers/acquisitions, CEO departures, or product recalls) within a ±5 trading day window relative to the announcement date.

### 4.2 Exclusions
Of the 15 verified announcements, **4 events were excluded** from the return estimation for the following reasons:
*   **Delisted Tickers:** Splunk (SPLK), Zendesk (ZEN), and Zuora (ZUO) are delisted today. Because public APIs do not retain returns for delisted tickers, they are excluded from return calculations.
*   **Insufficient Estimation History:** Amplitude (AMPL) failed to meet the minimum estimation threshold of 150 trading days, possessing only 147 trading days in the estimation window.
*   **Private Status:** Smartsheet was removed from the initial event candidate list because it was private at the time of its announcement.

This leaves a final sample of **11 included events with usable returns**, of which **9 events are clean and non-confounded**. 

### 4.3 Coding Strength and Novelty
We classified each announcement's adoption strength into three tiers:
*   `STRONG`: The source explicitly states the appointment is the firm's "first-ever" CCO or VP of Customer Success, or outlines direct ownership of retention/renewals.
*   `MODERATE`: The source mentions customer success leadership responsibilities but does not state that it is a first-time role or mention direct renewal ownership.
*   `WEAK`: Generic customer experience CCO, with no explicit customer success responsibilities.

HubSpot (`evt_001`) was classified as `STRONG` because it appointed its "first-ever Chief Customer Officer" responsible for customer success. Zendesk (`evt_005`) was classified as `WEAK` because its CCO appointment made no mention of customer success. All other 13 events were coded as `MODERATE`.

Table 1 summarizes the 15 verified events in the pilot database.

### 4.4 Data Collection and Archival Auditing
The construction of the pilot database required a multi-step search and verification protocol to ensure complete archival integrity. First, we conducted a keyword search across major corporate press release databases (PR Newswire, Business Wire, GlobeNewswire) using terms like "Chief Customer Officer", "Chief Customer Success Officer", "VP Customer Success", and "VP Customer Experience". The initial target population was restricted to publicly traded US firms operating in the application software sector (GICS Code 451030) between 2019 and 2025. This search yielded a preliminary pool of 24 candidate announcements.

Second, each candidate event was subjected to a strict audit. We checked the SEC EDGAR database to verify that the firm was publicly traded on NASDAQ or NYSE on the date of the announcement. If the firm was private or had been acquired prior to the event, it was removed. Third, we retrieved the exact publication timestamp from the wire source to classify its timing. Events with timestamps after 16:00 EST were classified as `AFTER_CLOSE` and shifted to the next trading day. Fourth, we audited historical stock price charts and SEC filings to screen for major confounding events within ±5 trading days. This systematic auditing process ensured that our final pilot dataset is free from fabrication and provides a transparent audit trail for replication.


#### Table 1: Verified Event Sample and Coding

| Event ID   | Ticker   | Company Name   | Announcement Date   | Timing       | Strength   | Confounded   | Inclusion Status   |
|:-----------|:---------|:---------------|:--------------------|:-------------|:-----------|:-------------|:-------------------|
| evt_001    | HUBS     | HubSpot        | 2019-12-17          | BEFORE_CLOSE | STRONG     | False        | INCLUDED           |
| evt_002    | TWLO     | Twilio         | 2020-03-04          | UNKNOWN      | MODERATE   | False        | INCLUDED           |
| evt_003    | SPLK     | Splunk         | 2020-09-24          | UNKNOWN      | MODERATE   | False        | EXCLUDED           |
| evt_004    | WDAY     | Workday        | 2022-01-13          | UNKNOWN      | MODERATE   | False        | INCLUDED           |
| evt_005    | ZEN      | Zendesk        | 2019-02-14          | UNKNOWN      | WEAK       | False        | EXCLUDED           |
| evt_006    | PD       | PagerDuty      | 2025-03-10          | BEFORE_CLOSE | MODERATE   | True         | INCLUDED           |
| evt_007    | CXM      | Sprinklr       | 2024-02-05          | UNKNOWN      | MODERATE   | False        | INCLUDED           |
| evt_008    | PATH     | UiPath         | 2023-05-03          | UNKNOWN      | MODERATE   | False        | INCLUDED           |
| evt_009    | AMPL     | Amplitude      | 2022-04-14          | UNKNOWN      | MODERATE   | False        | EXCLUDED           |
| evt_010    | PTC      | PTC            | 2019-11-18          | UNKNOWN      | MODERATE   | False        | INCLUDED           |
| evt_011    | DT       | Dynatrace      | 2025-04-22          | UNKNOWN      | MODERATE   | False        | INCLUDED           |
| evt_012    | BL       | BlackLine      | 2024-05-06          | UNKNOWN      | MODERATE   | True         | INCLUDED           |
| evt_013    | ZS       | Zscaler        | 2024-01-31          | UNKNOWN      | MODERATE   | False        | INCLUDED           |
| evt_014    | ZUO      | Zuora          | 2019-08-20          | UNKNOWN      | MODERATE   | True         | EXCLUDED           |
| evt_016    | TDC      | Teradata       | 2022-01-11          | UNKNOWN      | MODERATE   | False        | INCLUDED           |

## 5. Event-Study Methodology

We evaluate the short-term investor response using the standard financial event study framework (MacKinlay, 1997). The event date is defined as the public announcement date. 

### 5.1 Event Alignment and Timing Adjustments
To prevent look-ahead bias and capture immediate market reactions, we implement timing adjustments:
1.  **After-Close announcements (`AFTER_CLOSE`):** The effective event day t=0 is shifted to the next trading day. If the announcement occurred on a Friday after close, t=0 is shifted to the following Monday.
2.  **Before-Close announcements (`BEFORE_CLOSE`):** The announcement calendar date is used as the trading day t=0.
3.  **Unknown timing (`UNKNOWN`):** The announcement calendar date is used as t=0 in the main analysis, but we execute a timing sensitivity check shifting t=0 forward by +1 trading day to evaluate robustness.
4.  **Holidays:** Announcements on market holidays resolve to the next open trading session.

### 5.2 Market Model Estimation
We define the parameter estimation window as [-250, -30] trading days relative to the event date. The expected daily return of stock i on day t is modeled using the OLS Market Model:
R_it = alpha_i + beta_i * R_mt + epsilon_it
where R_mt is the daily return of the S&P 500 index. The OLS parameters alpha_i and beta_i are estimated over the valid trading days in the window (requiring a minimum of 150 valid days). The parameter estimates are derived via OLS:
beta_i = Cov(R_it, R_mt) / Var(R_mt)
alpha_i = mean(R_it) - beta_i * mean(R_mt)
Daily Abnormal Returns (AR_it) are calculated as:
AR_it = R_it - (alpha_i + beta_i * R_mt)
We compute Cumulative Abnormal Returns (CAR_i) over windows [-1, +1], [-3, +3], and [-5, +5] trading days:
CAR_i(t1, t2) = sum(AR_it) from t=t1 to t=t2

### 5.3 Statistical Significance Tests
To ensure robustness against event-induced variance and non-normality, we report three significance tests:
1.  **Parametric Patell's Z-test:** Standardizes daily abnormal returns by the estimation-period standard error, adjusting for forecasting errors. The daily standardized abnormal return S_it scales AR_it by its standard error adjusted for forecast error. The Z-statistic is calculated by aggregating S_it across events and standardizing by the degrees of freedom.
2.  **Parametric Boehmer-Musumeci-Poulsen (BMP) Test:** Controls for event-induced variance (variance inflation during the event window) by scaling the standardized CAR by its cross-sectional standard deviation.
3.  **Non-Parametric Wilcoxon Signed-Rank Test:** Evaluates whether the median CAR is significantly different from zero, making no assumptions about the normality of abnormal returns.

### 5.4 Theoretical Strengths of BMP and Patell Adjustments
Standard event studies often suffer from two major statistical challenges: forecasting error in expected returns and event-induced variance inflation. The OLS market model assumes that the variance of abnormal returns is constant across the estimation and event windows. However, empirical financial research shows that corporate strategic announcements are frequently accompanied by an increase in stock price volatility around the event date (event-induced variance). 

To address these limitations, we implement two standardized tests. Patell's Z-test standardizes each abnormal return by the residual standard deviation estimated from the estimation window, adjusting for the forecast error that arises because the market model parameters are estimated with uncertainty. The Boehmer-Musumeci-Poulsen (BMP, 1991) test goes a step further by dividing the standardized abnormal returns by their cross-sectional standard deviation in the event window. This adjustment ensures that any volatility inflation during the event window does not bias the Z-statistic upward, preventing false-positive discoveries. By reporting both tests alongside the non-parametric Wilcoxon test, we ensure that our statistical inferences are highly conservative and methodologically robust.


## 6. Empirical Results

### 6.1 Event-Level Analysis
Individual event-level CARs vary widely. HubSpot (`evt_001`), the single `STRONG` event, exhibited a positive seven-day CAR of 3.0058% ([-3, +3]). Conversely, UiPath (`evt_008`) showed a negative seven-day CAR of -6.5282% ([-3, +3]). Detailed event-level records are saved in results/tables/event_level_results.csv.

This high heterogeneity is typical of corporate strategic announcements. For HubSpot, the positive stock return suggests that investors reacted favorably to the formalization of customer success responsibilities under Yamini Rangan's appointment. For UiPath, the negative return might indicate that the strategic appointment was interpreted as a signal of a hidden churn issue or a reactive restructuring measure, or that it was overshadowed by contemporaneous industry pressures.

### 6.2 Aggregate Results
Table 2 presents the aggregate results for the Complete Usable-Return Sample (N=11) and the Clean Non-Confounded Sample (N=9).

The pilot provides no statistically significant evidence of an average investor reaction to the examined CSM-related strategic leadership announcements. For the clean, non-confounded sample (N=9) over the primary [-3, +3] event window, the Mean CAR is 0.0193% (p > 0.10) and the Median CAR is 1.8212% (p > 0.10). Under both the parametric Patell and BMP tests, as well as the non-parametric Wilcoxon test, we fail to reject the null hypothesis of zero abnormal stock returns. This result remains consistent across all event windows ([-1, +1], [-3, +3], and [-5, +5]). 

Therefore, **Hypothesis 1 (H1) is not supported in the current pilot.**


#### Table 2: Complete and Clean Event-Study Results

| Sample                        | Window   |   N | Mean CAR   | Median CAR   | % Positive   |   Patell Z |   Patell p-val |   BMP Z |   BMP p-val |   Wilcoxon p-val |
|:------------------------------|:---------|----:|:-----------|:-------------|:-------------|-----------:|---------------:|--------:|------------:|-----------------:|
| Complete Usable-Return Sample | [-1,1]   |  11 | -0.8291%   | -0.8219%     | 36.4%        |     -0.503 |         0.6146 |  -0.979 |      0.3274 |           0.3652 |
| Complete Usable-Return Sample | [-3,3]   |  11 | -0.7196%   | -1.4983%     | 45.5%        |     -0.051 |         0.9594 |  -0.07  |      0.9439 |           0.5771 |
| Complete Usable-Return Sample | [-5,5]   |  11 | 0.3079%    | -1.2758%     | 36.4%        |      0.551 |         0.5816 |   0.579 |      0.5624 |           0.9658 |
| Clean Non-Confounded Sample   | [-1,1]   |   9 | -0.6484%   | -0.8219%     | 44.4%        |     -0.261 |         0.7941 |  -0.51  |      0.6101 |           0.5703 |
| Clean Non-Confounded Sample   | [-3,3]   |   9 | 0.0193%    | 1.8212%      | 55.6%        |      0.42  |         0.6747 |   0.59  |      0.5552 |           1      |
| Clean Non-Confounded Sample   | [-5,5]   |   9 | -0.0641%   | -1.2758%     | 33.3%        |      0.434 |         0.6646 |   0.549 |      0.583  |           0.8203 |

## 7. Robustness and Sensitivity Analysis

### 7.1 Confounding and Strength Subsamples
To verify whether confounding events or adoption strength drove the results, we evaluated subsamples. PagerDuty (`evt_006`) and BlackLine (`evt_012`) were identified as confounded due to earnings releases occurring within the event window. Excluding these two events yields the Clean Non-Confounded Sample (N=9). As shown in Table 3, the results remain statistically insignificant. Similarly, running the analysis strictly on the Strong/Moderate sample yields identical results because the single excluded weak event (Zendesk, `evt_005`) was already excluded due to its delisted status.

These results indicate that the absence of a statistically significant abnormal return is not an artifact of confounding news. When we isolate the cleanest, non-confounded observations, the mean and median CARs remain statistically indistinguishable from zero.

### 7.2 Timing Sensitivity Shift
Most announcements lack precise timestamps in public sources, meaning their timing is classified as `UNKNOWN`. In the primary analysis, we assumed `UNKNOWN` events were published before market close (t=0). To test the sensitivity of this assumption, we executed a check shifting t=0 forward by +1 trading day for all `UNKNOWN` events.
As shown in Table 3, shifting the event day yields a Mean CAR of -1.1610% and a Median CAR of 0.6938% for the [-3, +3] window. Both remain statistically insignificant (p > 0.10). The shifted-date sensitivity specification also produces statistically insignificant results; given the small sample, this does not rule out economically meaningful positive or negative effects.


#### Table 3: Strength and Timing-Sensitivity Results

| Sample                               | Window   |   N | Mean CAR   | Median CAR   | % Positive   |   Patell Z |   Patell p-val |   BMP Z |   BMP p-val |   Wilcoxon p-val |
|:-------------------------------------|:---------|----:|:-----------|:-------------|:-------------|-----------:|---------------:|--------:|------------:|-----------------:|
| Strong/Moderate Usable-Return Sample | [-1,1]   |  11 | -0.8291%   | -0.8219%     | 36.4%        |     -0.503 |         0.6146 |  -0.979 |      0.3274 |           0.3652 |
| Strong/Moderate Usable-Return Sample | [-3,3]   |  11 | -0.7196%   | -1.4983%     | 45.5%        |     -0.051 |         0.9594 |  -0.07  |      0.9439 |           0.5771 |
| Strong/Moderate Usable-Return Sample | [-5,5]   |  11 | 0.3079%    | -1.2758%     | 36.4%        |      0.551 |         0.5816 |   0.579 |      0.5624 |           0.9658 |
| Clean Strong/Moderate Sample         | [-1,1]   |   9 | -0.6484%   | -0.8219%     | 44.4%        |     -0.261 |         0.7941 |  -0.51  |      0.6101 |           0.5703 |
| Clean Strong/Moderate Sample         | [-3,3]   |   9 | 0.0193%    | 1.8212%      | 55.6%        |      0.42  |         0.6747 |   0.59  |      0.5552 |           1      |
| Clean Strong/Moderate Sample         | [-5,5]   |   9 | -0.0641%   | -1.2758%     | 33.3%        |      0.434 |         0.6646 |   0.549 |      0.583  |           0.8203 |
| Sensitivity (Shift UNKNOWN +1 Day)   | [-1,1]   |  11 | -1.0326%   | -0.5481%     | 36.4%        |     -0.323 |         0.7468 |  -0.443 |      0.6578 |           0.3652 |
| Sensitivity (Shift UNKNOWN +1 Day)   | [-3,3]   |  11 | -1.1610%   | 0.6938%      | 63.6%        |     -0.438 |         0.6612 |  -0.421 |      0.6741 |           0.8311 |
| Sensitivity (Shift UNKNOWN +1 Day)   | [-5,5]   |  11 | 0.9739%    | -1.2758%     | 45.5%        |      0.728 |         0.4665 |   0.834 |      0.4043 |           0.7002 |

## 8. Statistical Power and MDE Analysis

### 8.1 The Risk of Underpowered Event Studies
A critical limitation of the pilot empirical work is the small sample size (N=9 clean events). In finance and marketing-finance literature, stock market reactions to executive appointments or strategic announcements are often small and highly variable, typically requiring larger samples to distinguish them from baseline volatility (Sorescu et al., 2017). With a small sample and high background market noise, the statistical power to detect such effects is low. Low statistical power limits our ability to interpret the null finding as evidence of no reaction, but it does not establish the cause of the observed result.

### 8.2 Minimum Detectable Effect (MDE) Derivation
The Minimum Detectable Effect (MDE) represents the smallest true effect size that an experiment or study has a high probability (typically 80%) of detecting at a given significance level (typically alpha=0.05, two-sided).
Using a standard analytical t-distribution approximation, the MDE is calculated as:
MDE = (t_crit + t_beta) * sigma / sqrt(N)
where:
*   t_crit is the critical value of the t-distribution for a two-sided test at alpha = 0.05 with N-1 degrees of freedom. For the clean sample (N=9, d.o.f. = 8), t_crit = 2.306.
*   t_beta is the critical value corresponding to a Type II error rate of beta = 0.20 (power of 80%) for a one-sided alternative. For 8 degrees of freedom, t_beta = 0.889.
*   sigma is the cross-sectional standard deviation of CARs across the sample. From the audited clean sample over the [-3, +3] window, sigma is approximately 4.4214%.
*   N is the sample size (N=9).

Substituting these values, the analytical MDE is programmatically calculated to be approximately **4.71%**.

### 8.3 Exact Power and Sample Size Requirements
To supplement the analytical approximation, we perform an exact power calculation using the noncentral t-distribution. Under the alternative hypothesis, the test statistic follows a noncentral t-distribution with N-1 degrees of freedom and a noncentrality parameter ncp = delta / (sigma / sqrt(N)). 
For a true effect size of 1.5% (delta = 1.5%), with N=9, sigma = 4.4214%, and a two-sided alpha = 0.05, the exact power is programmatically calculated to be approximately **14.67%** (labeled as the exact power for a 1.5% effect, N=9, two-sided alpha=0.05). This indicates that a true market response of 1.5% is unlikely to be detected reliably in the pilot.

To design a study capable of detecting a 1.5% effect with at least 80% power, we programmatically search for the smallest integer N that satisfies the target power. This search yields a required sample size of exactly **N = 71** clean, non-confounded events (which yields an exact power of **80.49%**).

### 8.4 Determinants of Power in Financial Event Studies
Statistical power is defined as the probability of correctly rejecting a false null hypothesis ($1 - \beta$). In event studies, power is determined by four key factors: the significance level (alpha), the true magnitude of the abnormal return (the effect size), the cross-sectional standard deviation of returns (sigma), and the sample size (N). The pilot event study represents a classical case of a study that is underpowered due to small sample size. While the significance level is fixed at 0.05 and the market noise is determined by the historical returns of the software sector, the sample size of N=9 clean events creates a severe constraint.

To illustrate this, we can plot the power curve as a function of the true effect size. For an effect size of 1.0% (a common market reaction to TMT announcements), the statistical power of our N=9 clean sample is less than 15%. This means that even if CSM announcements generate a true, positive abnormal return of 1.0%, the pilot has an 85% chance of failing to detect it, reporting an insignificant result instead. To achieve a standard power of 80% for a realistic 1.5% effect size, the smallest sample size required is N = 71 clean, non-confounded events. This calculation underlines why we must interpret the pilot's null findings as exploratory and inconclusive, highlighting the critical need to expand the sample size in the proposed PhD dissertation.


## 9. Discussion of Pilot Findings

### 9.1 Theoretical Interpretation
The lack of a statistically significant stock return in the pilot study offers several theoretical insights:
1.  **Signal Ambiguity:** While signaling theory suggests executive appointments represent positive commitments, they can also signal underlying crises (Spence, 1973). If investors interpret a new Chief Customer Officer appointment as a reactive response to a severe, hidden customer churn crisis, the positive signaling value is neutralized by negative revisions of customer equity health. This is a possible interpretation requiring future examination.
2.  **Investor Anticipation:** Public announcements are often preceded by rumors, job postings, or organizational leaks, allowing investors to price in the change before the official announcement date. This represents a possible interpretation requiring future validation.
3.  **Low Signal Cost:** A standalone C-level appointment, while visible, has relatively low immediate cash flows compared to a full-scale operational rollout, making it a weaker signal. This is a possible interpretation requiring future empirical test.

### 9.2 Shift to Long-Term Operational Analysis
These findings highlight a core limitation of short-term event studies: they only capture investor expectations at a single point in time, not actual value creation. Whether Customer Success Management pays must ultimately be determined by examining long-term operational metrics (retention, revenue growth, sales efficiency) over multiple quarters, using a rigorous causal panel design.


## 10. Proposed PhD Research Extensions

To identify the causal, long-term impact of CSM on firm performance, the full PhD research project will implement three major extensions.

### 10.1 Historical Matched Panel Design
We propose to construct a quarterly panel dataset matching CSM adopters with control peers. Standard free APIs (such as Yahoo Finance) truncate quarterly historical financials to the last 4–5 quarters, making it impossible to reconstruct pre-treatment trends for events in 2019-2022. The full dissertation will access Wharton Research Data Services (WRDS) to retrieve complete, historical quarterly statements from Compustat and CRSP databases back to 2018.

This panel dataset will integrate standard quarterly accounting variables:
*   `REVTQ` (Total Revenue) to capture firm growth.
*   `OIBDPQ` (Operating Income Before Depreciation) to measure margins.
*   `XSGAQ` (Selling, General, and Administrative Expenses) as a proxy for sales and marketing overheads.
*   `ATQ` (Total Assets) and `LTQ` (Total Liabilities) to compute control variables (size, leverage).
*   `PRCCQ` and `CSHOQ` (Closing Price and Shares Outstanding) to compute market value and Tobin's Q.

### 10.2 Nearest-Neighbor Matching
To resolve selection bias (firms with specific characteristics may be more likely to adopt CSM), we propose a 1-to-1 Nearest-Neighbor Matching design:
*   **Matching Covariates:** Control pool matching must be performed strictly on pre-treatment characteristics averaged over the 4-8 quarters prior to the adoption date, ensuring no post-treatment data or fallbacks are used. These include firm size (measured as log of Total Assets), operating margin, revenue growth, and leverage.
*   **Distance Metric & Standardization:** Standardized Mahalanobis distance on pre-treatment covariates. We fit all scaling parameters on the combined eligible treated-and-control matching sample to avoid scaling bias.
*   **Default-Value Imputations:** No default-value imputations will be used. Observations with essential missing covariates will be excluded from matching.
*   **Caliper Rule:** We define a distance caliper rule in terms of the Mahalanobis distance metric (e.g., Mahalanobis distance of 1.5 units, treated as a sensitivity parameter to control match quality).
*   **Balance Diagnostics:** Report balance using standardized mean differences (SMD) and variance ratios.
*   **Common Support:** The matching design requires common support and prohibits the use of post-treatment covariates.

### 10.3 Staggered Difference-in-Differences (DiD)
Because firms adopt CSM at different points in time, standard Two-Way Fixed Effects (TWFE) regressions suffer from forbidden comparison biases (Callaway & Sant'Anna, 2021). The primary model will implement the Callaway and Sant'Anna (2021) staggered DiD estimator to estimate cohort-specific Average Treatment Effects on the Treated (ATT(g,t)) and dynamic event-time effects. TWFE will be reported only as a benchmark, not the primary estimator. The benchmark TWFE model is specified as:
Y_it = alpha_i + lambda_t + beta * CSM_Adopted_it + X_it * gamma + epsilon_it
where Y_it is the outcome of interest, alpha_i and lambda_t represent firm and year-quarter fixed effects, CSM_Adopted_it is a binary treatment indicator, and X_it is a vector of time-varying controls.
Pre-trend tests are diagnostic evidence, not proof that parallel trends holds. Insignificant pre-trends support but do not validate causal identification.

### 10.4 SEC NLP Disclosure Analysis
To measure the intensity and operational focus of CSM adoption, we propose to scrape annual Form 10-K filings from SEC EDGAR. We will construct a Customer Success Orientation (CSO) index based on term frequencies of customer success, retention, renewals, churn, and value realization. 
The proposed CSM-orientation measure will require:
1. A prespecified dictionary or supervised classifier.
2. Manually annotated validation data.
3. Inter-coder reliability where human coding is used (e.g., Cohen's Kappa).
4. Precision, recall, and F1 reporting.
5. Negation and contextual disambiguation.
6. Safeguards against boilerplate and document-length effects.
7. Temporal validation.
8. Separation between CSM language and generic customer-service language.
No NLP findings are reported because this component has not been executed.

### 10.5 Econometric Identification Strategy and Common Support
In the proposed Difference-in-Differences panel design, achieving clean causal identification requires addressing the "common support" condition and validating parallel trends. In matching, the common support assumption ensures that treated firms and control pool firms have a similar probability of treatment given their pre-treatment covariates. If a treated software firm has exceptionally large assets or high growth, it may be impossible to find a suitable match in the control pool. We propose to address this by implementing a caliper matching rule, where control candidates with distance scores exceeding a specific Mahalanobis distance threshold (e.g., 1.5 units, which can be treated as a sensitivity parameter to control match quality) are discarded, ensuring that matches are genuinely comparable.

Once a matched control group is established, we will estimate the staggered DiD model. The parallel trends assumption requires that in the absence of treatment, the average outcomes of the treated and control groups would have followed parallel paths over time. While this assumption is unobservable post-treatment, we will examine the plausibility of parallel trends using pre-treatment event-time estimates. These tests provide limited diagnostic evidence and cannot validate the identifying assumption. We will do this by plotting quarterly event-time coefficients for t in [-8, -1] and checking if they are statistically indistinguishable from zero.


#### Table 4: Proposed Long-Term Variables and Data Sources

| Variable Name    | Metric Type   | Formula / Proxy                                                   | Data Source                              |
|:-----------------|:--------------|:------------------------------------------------------------------|:-----------------------------------------|
| revenue_growth   | Outcome       | Quarter-over-quarter percentage change in total revenue           | Compustat Quarterly (REVTQ)              |
| operating_margin | Outcome       | Operating Income Before Depreciation / Total Revenue              | Compustat Quarterly (OIBDPQ / REVTQ)     |
| sales_efficiency | Outcome       | Total Revenue / Sales & Marketing Expenses                        | Compustat Quarterly (REVTQ / XSGAQ)      |
| tobins_q         | Outcome       | (Market Cap + Total Liabilities) / Total Assets                   | Compustat/CRSP (PRCCQ*CSHOQ + LTQ / ATQ) |
| csm_adopted      | Treatment     | Binary indicator: 1 for adopter post-announcement, 0 otherwise    | Verified Strategic Announcements         |
| firm_size        | Covariate     | Natural logarithm of Total Assets                                 | Compustat Quarterly (ATQ)                |
| leverage         | Covariate     | Total Liabilities / Total Assets                                  | Compustat Quarterly (LTQ / ATQ)          |
| cso_index        | NLP Measure   | Term frequency of customer success & retention terms in Form 10-K | SEC EDGAR Annual Reports                 |

### Figures

#### Figure 1: Proposed Conceptual Research Framework
![Figure 1: Proposed Conceptual Research Framework](paper/figures/conceptual_framework.png)

#### Figure 2: Pilot Cumulative Standardized Abnormal Returns (CSAR) Plot
![Figure 2: Pilot Cumulative Standardized Abnormal Returns (CSAR) Plot](paper/figures/car_plot_clean_[-1,1].png)

#### Figure 3: Proposed Staggered DiD Causal Identification Design
![Figure 3: Proposed Staggered DiD Causal Identification Design](paper/figures/causal_identification.png)

## 11. Study Limitations and Future Directions

The pilot study and proposed research design possess several limitations:
1.  **Small Sample Size:** The pilot's usable returns sample (N=11) limits statistical inference.
2.  **Low Statistical Power:** As shown by the MDE and exact power calculations, the pilot is unlikely to detect realistic stock market effects.
3.  **Sector Concentration:** The event sample is concentrated in US B2B software companies, limiting external validity to hardware or consumer services.
4.  **Proxy Limitations:** Strategic announcements of executive appointments are imperfect proxies for the actual depth of CSM implementation.
5.  **Timing Uncertainty:** Lacking exact hour-level timestamps for most announcements creates potential event day misalignments.
6.  **Voluntary Disclosure:** Companies may selectively announce appointments only when performing well, creating self-selection bias.
7.  **Missing Delisted Returns:** The inability of free APIs to provide returns for delisted stocks (Splunk, Zendesk, Zuora) creates survivorship bias.
8.  **Confounding Events:** Even with screening, unobserved announcements (e.g., product updates, minor partnerships) may contaminate the event window.
9.  **Multiple Testing:** Running significance tests over multiple windows ([-1,+1], [-3,+3], [-5,+5]) increases Type I error rates.
10. **Lack of Completed Panel Data:** This manuscript does not present completed long-term causal regressions.
11. **Treatment Misclassification:** Firms may implement CSM without a formal public announcement, resulting in control pool contamination.
12. **External Validity:** The findings may not apply to non-US markets or firms with different governance structures.
13. **Treatment-Date Misclassification:** Executive appointments may occur after an organization has already developed a CSM function, leading to measurement error.


## 12. Conclusion

This research project develops a dual-method causal framework to evaluate the financial returns of Customer Success Management. Our completed pilot event study (N=11) provides no statistically significant evidence of an average investor response to CSM-related strategic announcements. Over the primary [-3, +3] event window for the clean sample, the Mean CAR is 0.0193% (p > 0.10) and the Median CAR is 1.8212% (p > 0.10$). 

Interpretation of this null result is limited by low statistical power, with an analytical Minimum Detectable Effect of 4.71% and an exact power of only 14.67% for a 1.5% effect. Consequently, we frame these pilot findings as exploratory. The proposed extensions, including a matched quarterly panel using Compustat/CRSP, a staggered DiD estimator, and SEC EDGAR NLP text analytics, will serve as the core of a proposed PhD dissertation at KU Leuven to resolve the causal, long-term impact of CSM on growth and efficiency.


## References

*   Barney, J. (1991). Firm resources and sustained competitive advantage. *Journal of Management*, 17(1), 99-120. DOI: [10.1177/014920639101700108](https://doi.org/10.1177/014920639101700108)
*   Boehmer, E., Musumeci, J., & Poulsen, A. B. (1991). Event-study methodology under conditions of event-induced variance. *Journal of Financial Economics*, 30(2), 253-272. DOI: [10.1016/0304-405X(91)90039-9](https://doi.org/10.1016/0304-405X(91)90039-9)
*   Boyd, D. E., Chandy, R. K., & Coote, M. (2010). Innovations in competitive markets: The impact of CMO appointments on firm value. *Journal of Marketing*, 74(6), 74-90. DOI: [10.1509/jmkg.74.6.74](https://doi.org/10.1509/jmkg.74.6.74)
*   Callaway, B., & Sant’Anna, P. H. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics*, 225(2), 200-230. DOI: [10.1016/j.jeconom.2020.12.001](https://doi.org/10.1016/j.jeconom.2020.12.001)
*   Fama, E. F. (1970). Efficient capital markets: A review of theory and empirical work. *Journal of Finance*, 25(2), 383-417. DOI: [10.2307/2325486](https://doi.org/10.2307/2325486)
*   Homburg, C., Vomberg, A., Enke, M., & Grimm, M. S. (2015). The value of marketing employees in turbulent times: The moderating role of customer orientation. *Journal of Marketing Research*, 52(5), 625-645. DOI: [10.1509/jmr.13.0426](https://doi.org/10.1509/jmr.13.0426)
*   Kozlenkova, I. V., Samaha, S. A., & Palmatier, R. W. (2014). Resource-based view in marketing. *Journal of the Academy of Marketing Science*, 42(2), 119-141. DOI: [10.1007/s11747-013-0336-7](https://doi.org/10.1007/s11747-013-0336-7)
*   MacKinlay, A. C. (1997). Event studies in economics and finance. *Journal of Economic Literature*, 35(1), 13-39. URL: [https://www.jstor.org/stable/2729691](https://www.jstor.org/stable/2729691)
*   Nath, P., & Mahajan, V. (2008). Chief marketing officers: A study of their presence in firms' top management teams. *Journal of Marketing*, 72(1), 65-81. DOI: [10.1509/jmkg.72.1.065](https://doi.org/10.1509/jmkg.72.1.065)
*   Patell, J. M. (1976). Corporate forecasts of earnings per share and stock price behavior: Empirical test. *Journal of Accounting Research*, 14(2), 246-276. DOI: [10.2307/2490443](https://doi.org/10.2307/2490443)
*   Rust, R. T., Lemon, K. N., & Zeithaml, V. A. (2004). Return on marketing: Using customer equity to focus marketing strategy. *Journal of Marketing*, 68(1), 109-127. DOI: [10.1509/jmkg.68.1.109.24030](https://doi.org/10.1509/jmkg.68.1.109.24030)
*   Sorescu, A., Warren, N. L., & Ertekin, L. (2017). Event study methodology in marketing. *Journal of the Academy of Marketing Science*, 45(2), 186-207. DOI: [10.1007/s11747-017-0525-5](https://doi.org/10.1007/s11747-017-0525-5)
*   Spence, M. (1973). Job market signaling. *The Quarterly Journal of Economics*, 87(3), 355-374. DOI: [10.2307/1882010](https://doi.org/10.2307/1882010)
*   Srivastava, R. K., Shervani, T. A., & Fahey, L. (1998). Market-based assets and shareholder value: A framework for analysis. *Journal of Marketing*, 62(1), 2-18. DOI: [10.1177/002224299806200102](https://doi.org/10.1177/002224299806200102)
*   Teece, D. J., Pisano, G., & Shuen, A. (1997). Dynamic capabilities and strategic management. *Strategic Management Journal*, 18(7), 509-533. DOI: [10.1002/(SICI)1097-0266(199708)18:7<509::AID-SMJ882>3.0.CO;2-Z](https://doi.org/10.1002/(SICI)1097-0266(199708)18:7%3C509::AID-SMJ882%3E3.0.CO;2-Z)


## Appendices

### Appendix A: Full Event Database & Coding Ledger
Table 1 in Section 4 presents the list of verified events. Individual audit notes, direct disclosure URLs, and timing validation logs are available in the provenance ledger (docs/provenance_ledger.md).

### Appendix B: Event Study OLS Estimates
Expected stock returns are modeled using the standard Market Model:
R_it = alpha_i + beta_i * R_mt + epsilon_it
where S&P 500 return (R_mt) is the benchmark. Table A1 lists the estimated beta_i and R-squared for the usable events, estimated programmatically from cached stock and market returns.

**Table A1: Market Model Estimation Diagnostics**
| Event ID | Ticker | OLS Beta (beta_i) | Estimation Days ($T_i$) | R-squared |
| :--- | :--- | :--- | :--- | :--- |
| `evt_001` | HUBS | 1.6249 | 221 | 0.3496 |
| `evt_002` | TWLO | 1.6848 | 221 | 0.2381 |
| `evt_004` | WDAY | 1.5048 | 221 | 0.3625 |
| `evt_006` | PD | 1.3790 | 221 | 0.2192 |
| `evt_007` | CXM | 0.9940 | 221 | 0.0588 |
| `evt_008` | PATH | 2.1890 | 221 | 0.4213 |
| `evt_010` | PTC | 1.4889 | 221 | 0.3806 |
| `evt_011` | DT | 0.7867 | 221 | 0.1282 |
| `evt_012` | BL | 1.9622 | 221 | 0.3056 |
| `evt_013` | ZS | 1.8581 | 221 | 0.2114 |
| `evt_016` | TDC | 1.0894 | 221 | 0.0306 |

### Appendix C: Reproducibility Instructions
1.  **Environment Setup:** Create a virtual environment and run `pip install -e ".[dev]"`. Install `python-docx` and `reportlab` for document generation.
2.  **Download Cache:** Execute `python scratch/download_and_cache.py` to cache Yahoo Finance returns and financials.
3.  **Run Analysis:** Execute `python scratch/run_analysis.py` to regenerate CSV results.
4.  **Launch Dashboard:** Run `streamlit run app/dashboard.py` to browse the interactive event data explorer.

