<!-- Reconstructed only from the authoritative 45-page supplied PDF; original reference SHA-256 8f2132bafc945b6923c162145ac84c483d6dfc283f5f2dfc0ccc490a4bb51698. Source-page boundaries retain provenance, not final page numbering. -->



<!-- source-page: 1 -->

# RemitRight LA Validation

> **Live presentation verified; final media/PDF assembly pending.** The editable sources describe the verified e09b2d0 public release. The existing 50-page validation.pdf and seven-page response-letter.pdf remain unchanged baseline PDFs and are temporarily out of sync with Markdown. Edison is preparing a replacement demo; the original demo.mp4 is preserved. Do not submit this intermediate document set. Regenerate/reconcile/visually inspect both PDFs only after final video information and Markdown are settled; no final ZIP has been created.

## Introduction

<!-- Final document build: provenance comments retain original-source mapping; see documentation/PDF-HANDOFF.md for current build evidence. -->

RemitRight LA supports outreach researchers and consumer educators investigating the cost of sending money from the United States to other countries. Our original ambition was to support campaign research and planning: identifying a corridor and a price issue worth explaining to a community. The contribution supported by our cases is more specific: investigating historical price concerns, preparing qualified educational or advocacy messages, and identifying questions for further research. Final campaign priorities require outside evidence and staff judgment. This scope develops the project's [original vision][ref-001] without treating a cost ranking as a complete decision rule.

The app uses prepared U.S.-origin service quotes from the World Bank's Remittance Prices Worldwide Q3 2025 release, including earlier survey quarters. These are historical observations, not current offers or records of customers' transactions. An optional Census American Community Survey input supplies Los Angeles County population context. It does not measure remittance demand or community need. The distinction matters because a price concern is useful evidence only when its dates, coverage and meaning fit the decision. [World Bank methodology][ref-002]; [Census Table B05006 definitions][ref-003]

**Version and capture scope.** The public app was verified at `e09b2d02bf877b47b347573e9a5191694d59f307`. The historical numerical baseline 57465d4, logging-only 7dbb343 and test-only UTF-8 repair retain their separate evidence. This release changes score publication and table presentation, preserving full-precision calculations, weights, data and dependencies. December 4 final-live case figures below replace affected grid/companion screenshots; original images remain retained as historical assets. Unchanged supporting figures retain their original dates.

The [supplied original startup log](documentation/evidence/deployment-e09b2d0/streamlit-log-20261204T210733Z-original.txt) identifies the public app, watched `feature/mvp-change-requests` branch and `prof-build-M2/streamlit_app.py` entrypoint. New startup: December 4, 2026, 21:06:39 UTC (13:06:39 PST); server start: 21:07:02.493 UTC. Its final untimestamped runtime line records `e09b2d02bf877b47b347573e9a5191694d59f307`. No later deployment appears in this log. The 21:07:33.935Z filename is export metadata, not the exact SHA-line time or proof of an indefinitely later state. Earlier 7dbb343 entries and the [earlier configuration capture](documentation/evidence/deployment-2026-12-04/README.md) remain historical evidence. Public behavior and actual downloads were checked separately after the new startup; identity is not inferred solely from visible features.

The live provenance panel reports prepared-data SHA-256 fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910 and original-workbook SHA-256 f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8, consistent with the checked release files and R5 input. A matching reported fingerprint is useful consistency evidence, not an independent inspection of every hosted file.

# 1. Design

## 1.1 A research workflow for outreach and education

Our primary users are staff researching outreach and consumer-education messages, with CHIRLA as the illustrative setting. CHIRLA documents financial-literacy and consumer-protection workshops, presentations and materials. That supports the educational context, without establishing an actual remittance campaign or organizational endorsement of this app. The design offers these researchers a sequence: **define a historical question, inspect costs and coverage, examine underlying** **quotes, and save a traceable briefing**. Its practical purpose is to make a proposed message and its supporting evidence inspectable before staff decide what to communicate. [CHIRLA, Community Education &amp; Outreach][ref-009]

The five cases test this purpose and its boundaries. [Ana, the illustrative CHIRLA outreach researcher][ref-010], examines a channel comparison for a workshop; [Elena, the illustrative NCLC advocate][ref-011], evaluates a qualified historical publication claim. NCLC's published advocacy identifies limits of remittance-cost evidence, supporting the need to check what a statistic can establish. [Ana, the illustrative IFAD project officer][ref-012], tests a secondary research-shortlisting use consistent with IFAD's research on costs, flows, regulations and market participants. These sources support relevant activities, not the invented assignments. A different [Ana, the fictional cash-pickup sender][ref-013], and [Lea, the fictional sender comparing schedules][ref-014], show why historical summaries cannot settle current transactions. They are difficult boundary cases, not additional primary audiences. [NCLC,][ref-015] [January 11, 2023 letter, p. 3][ref-016]; [IFAD, Financing Facility for Remittances][ref-017]

<!-- source-page: 2 flow -->

## 1.2 Define the comparison before interpreting it

Researchers need a question narrow enough for the data to answer. Country, survey-quarter and transfer-basket controls define the comparison; executed settings identify what actually produced the results. Streamlit provides this workflow without requiring notebook execution. These choices make scope visible to a reviewer, but do not establish adoption or measured time savings. The tradeoff is a bounded historical analysis rather than a flexible tool for every amount, place or transaction. [Integrated application source][ref-018]

Dates and coverage are part of the answer. Quarterly views retain missing intervals, distinguish absent surveys from unavailable results, and show eligible costs relative to matching quotes. The recent-calendar shortcut defines a window without replacing missing quarters with older observations. This fits a researcher deciding how strongly to describe a historical pattern. As Elena's case shows, usable-cost coverage within a sample does not establish unchanged services across surveys; her service-profile matching requires separate calculations. The interface exposes this question without supplying a fixed-product comparison. [Elena's interpretation and separate checks][ref-019]

## 1.3 Explain costs and inspect the records behind them

An educator needs to explain a price concern, rather than present a ranking alone. The app therefore shows actual median quoted costs and eligible counts alongside scores, with fee distributions, exchange-rate views and service-level dollar breakdowns. These features let staff examine components and variation relevant to explaining charges beyond a visible fee. Their limits matter: component medians are not additive, and quoted costs do not establish actual household expenses or affordability. NCLC's coalition letter documents the importance of cost and recipient-amount disclosure. [NCLC coalition][ref-020] [letter, October 28, 2024, pp. 1 and 3][ref-021]; [calculation and display definitions][ref-022]

For a workshop question, separate Internet-only, Counter-only, Mixed and Other/unknown categories keep different access patterns visible. Sample counts accompany the dollar-equivalent difference, while an Internet-access checklist prompts discussion of reliability, security and service requirements. This fits Ana's educational use: a comparison becomes a starting point for questions about access. The tradeoff is that different sampled services are not a switching experiment and cannot promise a sender savings. Small-sample warnings help flag thin evidence; they do not establish representativeness. [Workshop evidence and verdict][ref-023]

Researchers also need to challenge a summary. Provider search, sorting and filters expose dates, service identifiers and known or unavailable cost components. They help inspect which records support a result, particularly a high-cost corridor with few quotes, as in the IFAD case. View filters do not recalculate the corridor analysis or remove records from the complete briefing. Service matching, paired-basket calculations and additional composition summaries therefore remain separate work or open requests. Quote inspection is evidence access, not a substitute for those analyses. [Provider-view][ref-024] [implementation][ref-025]; [IFAD research-priority case][ref-026]

**Local standard tables.** The candidate replaces the affected numeric grids with the existing formatted semantic tables. Sorting uses original numeric/date values, ties remain stable and missing values stay last. Each 25-row page identifies the range and total. Explicit CSV controls download the complete current view across pages with full precision; copying cells copies formatted text. Provider search changes that CSV scope, not complete saved HTML. Native grid menus/header sorting/fullscreen are replaced by explicit controls. This is locally checked presentation, not a final-live claim.

## 1.4 Use inspectable scores and optional population context

Scoring offers an inspectable way to organize historical price concerns for further investigation: visible components and contributions explain the ranking, and adjustable weights make the chosen emphasis explicit. This is design intent, not demonstrated decision improvement. Default weights are project choices, not validated user preferences or measures of social benefit. Keeping the actual costs and counts visible lets researchers assess whether a ranking fits their question. [Scoring definitions][ref-027]

Cost &amp; disclosure is the default mode, weighted two-thirds relative cost and one-third disclosure; Community campaign priority is optional. The disclosure component is the share of matching quotes whose applied exchange rate was not disclosed at the survey: transparent=no quotes divided by all matching quotes, including those with missing costs. It does not measure overall pricing clarity, hidden charges or consumer harm. Relative cost uses a shared reference across available U.S.-origin corridors for the selected periods and basket. This keeps the reference stable when only the displayed countries change, at the cost of making the score relative to that wider dataset. Missing required evidence leaves a score unavailable.

**Reasons for the opening choices and weights.** Cost & disclosure opens first because a researcher can inspect historical quoted prices without first supplying a staff rating. Giving relative cost twice the nominal weight of the exchange-rate-disclosure component keeps price central while retaining a separate term for missing exchange-rate information. This is a present design justification, not empirical validation of the exact two-thirds/one-third ratio. The inspected project history records these values but does not document a numerical optimization or user study selecting that ratio. Nominal weights are not corresponding actual shares of ranking influence; component variation and scaling also matter. General composite-indicator guidance supports making weighting judgments explicit, not these particular values. [OECD/JRC handbook, weighting and aggregation](https://www.oecd.org/content/dam/oecd/en/publications/reports/2008/08/handbook-on-constructing-composite-indicators-methodology-and-user-guide_g1gh9301/9789264043466-en.pdf)

**Deployed score-publication policy.** For saved Cost & disclosure results with positive cost weight, complete applicable components, finite internal scores and zero disclosure contribution throughout the saved selection, the release presents median sampled costs, eligible counts and disclosure separately. It withholds the combined Score, scoring status and weighted-score contribution table from comparison, technical/exact and HTML views. Configured mode/weights and internal numerical values/order are preserved. It does not use agreement of rankings as a trigger. Nonzero constant disclosure, varying disclosure, other modes, zero cost weight and unavailable required components are outside this narrow rule. This removes the demonstrated redundant published result under the verified condition, not every possible composite-score rubric concern.

The optional Community campaign priority mode uses nominal weights 0.50 cost, 0.25 disclosure and 0.25 documented relevance. A present justification is to retain cost emphasis while allowing documented audience context to affect research priorities. Those exact ratios are not empirically validated. ACS population is not remittance participation, CHIRLA membership or validated campaign need; missing required evidence leaves the score unavailable.

Mexico is an illustrative opening corridor, USD 200 is a publisher-defined basket, and the latest available single quarter provides a bounded first example rather than an initially pooled historical comparison. These are not recommendations about corridor priority or a household's transfer amount. A contemporaneous empirical rationale for these exact opening selections was not found.

**A combined score can add no second signal.** In 2025 Q3 all 1,010 matching quotes across the 42 corridors are transparent, so the disclosure term is zero and score order is exactly median-cost order. The formula is calculated correctly, but adds no disclosure evidence for that selection. Other supported historical selections contain nonzero disclosure shares: the original-source check for Mexico in 2017 Q1 finds one flagged quote among 26. Read-only prepared-data checks for 2017 Q1 and 2021 Q1 also show that varying disclosure can change combined ranking order; those diagnostic comparisons are not a new original-workbook verification or priority recommendation. Neither choosing another period nor explaining the formula eliminates the rubric's concern about a combined score determined by one input. We therefore keep actual costs, counts and component definitions visible and interpret the latest-quarter ranking as historical price evidence, not independently corroborated corridor priority.

<!-- source-page: 3 -->

[Data dictionary: transparent][ref-028]; [disclosure calculation][ref-029]; [shared-reference implementation][ref-030]

For staff considering whom to consult locally, optional ACS evidence supplies Los Angeles County foreign-born population context, with source information and margins of error. Its positive role is to identify potential outreach audiences and questions for community consultation. Population share makes an audience-size emphasis explicit in scoring, with a fixed county denominator rather than one that changes with the displayed countries. This is an optional design choice, not validated outreach relevance: birthplace does not measure remittance use, attendance, need or intervention benefit, and uncertainty is displayed rather than propagated into the score. Users can instead supply documented researcher ratings; ACS is not their rating rubric. None of the submitted cases demonstrates live ACS use. [Census B05006 definitions][ref-031]; [ACS evidence][ref-032] [implementation][ref-033]

## 1.5 Save a traceable briefing and use alternatives where needed

A research message needs evidence that another reader can follow. The offline HTML briefing retains executed settings, provenance, charts and provider records. Export is blocked when analytical inputs no longer match saved results, reducing the risk of circulating results for the wrong question. Together with selection, coverage, cost explanation and quote inspection, this supports a traceable educational or advocacy briefing. It does not independently establish source accuracy or validate the message; the case verdicts are reasoned task assessments, not measured benefits. [Analysis and export workflow][ref-034]

The alternatives serve different parts of the same task. World Bank corridor pages provide service terms, including receiving methods and transfer speed. Original records allow flexible checks beyond the interface, such as Elena's service-profile matching or paired-basket analysis; published reports supply broader context. The dashboard's chosen contribution is a bounded, inspectable path from a historical question to a saved briefing, while original records remain necessary for checks its views cannot perform. [World Bank corridor example][ref-035]; [Elena's alternatives][ref-036]

For the CHIRLA workshop decision, the World Bank RPW U.S.–Mexico corridor page is a concrete alternative. Its quote records give staff source terms to inspect. In Ana's same-quarter, same-basket example, RemitRight LA puts the eligible channel counts (29 Internet-only and 15 Counter-only), the 0.590-point difference and the underlying quote rows in one briefing. That supports using it when staff need to explain and qualify this specific historical comparison. Staff who need current options or only an individual provider's recorded terms have reason to stay with the original source or a current provider quote. For a CHIRLA educator preparing this briefing, using RemitRight LA in place of manually totaling the corridor records is worthwhile because the channel denominators and dollar conversion are visible with the saved settings. This is a judgment from the case workflow. No observation of CHIRLA staff adoption is available. [Workshop case][ref-037]

For an actual transfer, current provider quotes and delivery information are necessary; the cash-pickup and schedule cases cannot resolve those decisions from historical data. The CFPB explains the importance of exchange rates, fees, taxes and recipient amounts, while provider tools address current delivery choices. Community consultation is needed to establish circumstances, access and outreach priorities. These alternatives complement historical research; neither combining information nor offering a ranking makes our app universally better. [CFPB, Send money abroad with more confidence][ref-038]; [Western Union's Mexico estimator and delivery information][ref-039]

## 1.6 Documented scope choices and unfinished work

The [original build scope][ref-040] prioritized CHIRLA outreach and deferred an IFAD adaptation. The following present scope rationale is supported by the documented user decisions and source characteristics; it is not claimed to reconstruct every original team design decision.

- **Annual flow integration.** A CHIRLA educator deciding how to explain the observed Mexico channel gap needs comparable sample counts, quoted costs and access context. National bilateral flow estimates do not identify Los Angeles senders, workshop audiences or their channel use. Their periods can differ from price survey quarters and would need country mapping and time alignment. Treat flow as separate context for the IFAD shortlist, where the scale of a corridor is a different decision input. [Auxiliary-data review][ref-041]

<!-- source-page: 4 -->

- **Standard staff-rating rubric.** A CHIRLA campaign researcher needs ratings that represent the audience and intervention being considered. The documented ACS option estimates population context. It supplies no evidence about a community's remittance activity, language access, workshop interest or the relative importance of these factors. The current workflow takes an explicitly documented researcher rating when one exists and otherwise makes the ranking component unavailable. A common rubric would require staff-defined criteria and evidence that researchers apply them consistently. [Community][ref-042] [evidence inputs][ref-043]

- **Composition and paired comparisons.** Quarterly medians and coverage answer what was observed in each survey. A fixed-service trend requires a defensible matching rule, which Elena tests separately using both seven and eleven recorded fields. For Lea, the pooled basket benchmarks serve a first look, and the 57-pair check answers a narrower same-record question. These checks require different populations and explain why interpreting the pooled outputs as individual savings would be misleading.

- **Company breadth and current transaction suitability.** Recorded provider names are useful for reviewing quotes, and may represent several brands of one company. A company-weighted result requires an ownership map and a justified weighting choice for the research decision. Current pickup access, documentation, delivery time and the amount a family receives require a current provider quote. The app retains historical payout and separate sender-channel fields for reviewing past offers. [Shared change requests][ref-044]

Historical prices, no personal member records and human-controlled decisions were explicit boundaries. They fit a tool for examining historical evidence without collecting individual member data or making decisions automatically. Sample quotes are not customers, transaction volumes or market shares; they cannot establish current availability, predict prices, promise savings or identify policy effects. The original campaign-planning ambition therefore remains broader than the contribution supported by our cases: qualified research and education, with outside evidence and staff judgment needed for final campaign priorities. [Original scope][ref-045]; [World Bank methodology and limitations][ref-046]

<!-- source-page: 5 -->

# 2. Cases

Final-live replacements below were captured unedited from the public release on December 4,2026(Pacific), with applied selection context visible. The paired IFAD images show ranking rows and their policy/cautions separately, without fabricating a combined screen. Original December2 assets and earlier December 4 captures remain historical reference evidence; unchanged supporting figures are not relabeled as new captures. The figure manifest records selections and hashes.

## 2.1 Elena - illustrative NCLC consumer advocate

**Author:** Nicharee Ratanajaratkul (Prae).

### Case: Elena - what historical remittance-cost claims can an advocacy briefing support?

**Publication recommendation.** Use the app to inspect and check a qualified description of historical USA-Mexico USD 200 quotes. Publish the three observed medians with the missing Q2 interval and service-comparability limitation; do not turn the lower endpoint into a consumer-savings, affordability or policy-effect claim.

### 1. The person and the decision

Elena is an **illustrative consumer advocate at the National Consumer Law Center (NCLC)** reviewing evidence for a hypothetical remittance advocacy briefing. Her decision is whether to publish a qualified description of quoted costs for sending USD 200 from the United States to Mexico between 2024 Q4 and 2025 Q3, seek further evidence, or omit the trend claim. An unsupported statement could misrepresent consumers' experience and weaken the briefing's argument.

Elena, this assignment and its publication process are illustrative; no interview, actual NCLC assignment, deadline or NCLC selection of Mexico is claimed.

### 2. Their real situation and alternatives

**Documented context.** NCLC's published advocacy uses attributed cost evidence and identifies limits to its interpretation. The October 2024 coalition letter cites a dated World Bank global USD 200 average and seeks fuller disclosure of charges and recipient amounts ([pp. 1 and 3][ref-048]). More directly, NCLC's January 2023 letter explains that World Bank reports covering USD 200 and USD 500 do not capture the full range of transfer amounts, highlighting smaller transfers and requesting broader research ([p. 3][ref-049]). **Illustrative application:** Elena therefore asks whether her proposed statement identifies its measure, dates and population accurately, and whether missing observations or service differences require qualification. These are this case's review questions, not a documented NCLC publication procedure.

Mexico is a defensible bounded example: BBVA Research, using Banco de Mexico data, reports that the US supplied 96.6% of Mexico's remittance receipts in 2024. This supports corridor relevance, not generalization to every US-origin corridor. [NCLC-hosted coalition letter, October 28, 2024][ref-050], [BBVA Research, Mexico: Record in remittances in 2024][ref-051]

In this illustrative workflow, Elena uses the dashboard to inspect quarterly medians, coverage, missing periods and settings. She uses the frozen World Bank workbook for independent calculations and explicitly defined service-profile comparisons; those comparisons are separate from the dashboard and do not prove unchanged products. The [official corridor page][ref-052] supplies service details and collection dates, while [published RPW reports][ref-053] supply broader average-cost context, rather than confirmation of her corridor medians. All use quoted-price evidence: RPW describes snapshots and potentially untracked recipient charges ([methodology][ref-054]). Claims about actual expenses or affordability would require transaction and household evidence beyond these sources.

Sources:

- Coalition letter hosted by NCLC: [Support for petition to address hidden and unnecessary fees in International Remittance][ref-055] [Transactions][ref-056], October 28, 2024. Page 1 cites cost research; page 3 requests fuller cost and recipient-amount disclosures. These establish advocacy context, not a current assignment or current-law finding.

<!-- source-page: 6 -->

- National Consumer Law Center (NCLC): [Our Request for Additional Information on International Remittances][ref-057], January 11, 2023. Page 3, including footnotes 6-8, identifies limitations of the USD 200/USD 500 report baskets and requests research across corridors, amounts, providers and urban/rural locations. This supports the evidence-review context, not an internal publication procedure.

- World Bank: [RPW Methodology][ref-058]. Explains sampling, snapshot limitations and potentially untracked recipient charges.

- BBVA Research: [Mexico: Record in remittances in 2024][ref-059], February 4, 2025. Its key points report the US share of Mexico's 2024 receipts.

- World Bank: [USA-Mexico corridor][ref-060] and [RPW Issue 54, September 2025][ref-061]. These provide alternative service-level evidence and published broader analysis.

### 3. The app in use

**Live link:** [RemitRight LA public dashboard][ref-062]

**What they select:** USA origin; Mexico (MEX) only; USD 200; Cost &amp; disclosure; survey periods 2024 Q4, 2025 Q1 and 2025 Q3, within the requested 2024 Q4-2025 Q3 calendar window. Community evidence is missing and has zero weight; no community rating or composite score is used in this case. The cost chart uses Start at zero. The screenshots show the executed mode and periods, rather than only pending controls.

**Why this window:** it is the reproducible four-calendar-quarter window ending at the latest survey quarter in the frozen Q3 2025 release. It contains three observed surveys, with Q2 missing, and provides a bounded recent period for the publication decision. It is not a year-over-year comparison or evidence of a long-term trend; the longer-history check below tests sensitivity to its starting point.

**AI assistance:** ChatGPT captured public-dashboard screenshots supplied by the student. Codex assisted with research, calculations and editing. The author is responsible for reviewing the evidence and conclusions.

What they see:

| Quarter | Total quotes | Eligible USD 200 costs | Non-transparent exclusions | Transparent missing costs | Median quoted total cost |
| --- | --- | --- | --- | --- | --- |
| 2024 Q4 | 46 | 46 | 0 | 0 | 4.620% |
| 2025 Q1 | 46 | 46 | 0 | 0 | 4.715% |
| 2025 Q2 | No survey observations | Unavailable | Unavailable | Unavailable | Unavailable |
| 2025 Q3 | 46 | 46 | 0 | 0 | 4.485% |

**Data version:** repository calculations used commit 208b0375 and its prof-build-M2/data/rpw\_usa\_clean.csv.gz. Its SHA-256 is:

```text
fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910
```

The Git-free check independently reproduced the prepared SHA-256 on the release archive. The exact preparation-source workbook was independently retrieved and verified against its recorded fingerprint, and its relevant USD 200 records and medians were compared with the prepared data. These checks support the selected results, not the accuracy of every original market quote or the deployed code commit.

<!-- source-page: 7 landscape -->

![Final-live applied-selection evidence: case-2-1-pooled](report-assets/final-live-e09b2d0/case-2-1-pooled.jpg)

*Final-live capture December 4,2026(Pacific), e09b2d0. Case 2.1a. Mexico USD 200, Cost &amp; disclosure, and three applied surveys. The pooled median is 4.610% on 138 eligible quotes.*

<!-- source-page: 8 landscape -->

![Final-live applied-selection evidence: case-2-1-chart](report-assets/final-live-e09b2d0/case-2-1-chart.jpg)

*Final-live capture December 4,2026(Pacific), e09b2d0. Case 2.1b. The zero-based cost plot retains the missing 2025 Q2 interval. The observed quarters each have 46 eligible costs.*

<!-- extra-page: quarter-values-table -->

### Quarterly values and coverage: Mexico, USD 200

Requested calendar window: 2024 Q4 through 2025 Q3; Cost & disclosure. This readable table supplements the preceding historical chart and the following unedited public screenshot. It does not replace the missing 2025 Q2 interval with an older observation or zero.

| Survey quarter | Median total cost (%) | Eligible costs / matching quotes | Non-transparent quotes | Usable-cost coverage |
|---|---|---|---|---|
| 2024 Q4 | 4.620 | 46 / 46 | 0 | 100% |
| 2025 Q1 | 4.715 | 46 / 46 | 0 | 100% |
| 2025 Q2 | Unavailable | 0 / 0 | No observations | Unavailable: no survey observations |
| 2025 Q3 | 4.485 | 46 / 46 | 0 | 100% |

The zero matching count describes absent observations, not a zero price or 0% usable-cost coverage. Equal observed counts do not establish identical services. The existing original-workbook ledger and the Git-free Elena case check reproduce these medians and counts; the case script alone is prepared-data verification, not original-workbook verification.

<!-- extra-page: quarter-values-figure landscape -->

![Final-live applied-selection evidence: case-2-1-values](report-assets/final-live-e09b2d0/case-2-1-values.jpg)

Case 2.1c. Unedited final-live public capture, December 4,2026(Pacific), release e09b2d0. Mexico; requested2024Q4–2025Q3; USD200; Cost & disclosure. The standard semantic table shows medians4.62%,4.715%,4.485%, each46 eligible of46;2025Q2 is Unavailable/No survey data. Placeholder quote counts0 do not imply a zero cost. Full precision remains in calculations and current-view CSV.

<!-- source-page: 9 -->

### 4. Reading the result for their decision

**Does the number measure what this person cares about?** It supports a limited publication statement: the middle quoted total-cost percentage among eligible sampled services in each observed quarter. It does not measure the typical customer's expense or the price change of a verified unchanged product. The quarterly results and coverage are given in the case table. The pooled 4.610% summarizes all 138 eligible quotes across the three surveys.

The dashboard supplies quarterly inspection, coverage, gaps, service evidence and saved settings. Service-profile matching and common-profile medians below were calculated separately from the data; they are not dashboard features.

**Who is in the rows, and who is not?** Rows are surveyed service quotes, not customers or completed transfers. All 46 recorded quotes are eligible in each selected observed quarter. This is complete usable-cost coverage within the samples, not complete market coverage. Actual transaction volumes, customers' choices and household resources are absent.

Equal counts conceal changes. The independent comparison uses seven fields: firm, payment\_instrument, access\_point,

pickup\_method, cc1\_lcu\_code, cc1\_lcu\_amount and cc1\_denomination\_amount. Each field is casefolded, whitespace is collapsed, comma-separated tokens are sorted and rejoined, and other spelling and punctuation are retained. There is no numeric recoding, provider aliasing or matching by quote ID. Prices and collection dates are excluded from the key. Each quarter has 46 unique keys, so no ambiguous matches were assigned. All 46 basic profiles match Q4 to Q1, but only 43 are common across all three surveys. Their medians are 4.610%, 4.700% and 4.600%. These profiles are not proven persistent product identities; transfer speed and other attributes can change. The different subset results show sensitivity to sample definition, not that composition caused the full-sample movement. A stricter sensitivity rule adds firm type, pickup location, transfer speed and receiving-network coverage: 31 profiles are common, with medians 4.610%, 4.590% and 4.370%. The matching rule therefore matters; neither subset is a validated fixed-product panel.

**What outside the data matters to this decision?** Publication scope matters: a description of sampled quotes needs different evidence from a claim about household affordability. RPW's snapshot design and potentially omitted recipient charges constrain interpretation ([World Bank methodology][ref-063]). Causal explanations require additional evidence.

Starting-point sensitivity is material. Independent longer-history calculations, keeping the endpoint at 2025 Q3 (4.485%), show:

| Starting quarter | Starting median | Endpoint comparison |
| --- | --- | --- |
| 2023 Q4 | 4.300% | Final median higher |
| 2024 Q1 | 4.700% | Final median lower |
| 2024 Q3 | 4.485% | Same displayed median |
| Selected start: 2024 Q4 | 4.620% | Final median lower |

The verification script reports the full 37-quarter available history as well as these comparisons. This sensitivity check does not replace the selected window; it is independent calculated evidence rather than a dashboard screenshot.

**What could they wrongly conclude from it?** A lower final median could be mistaken for a steady decline, unchanged products becoming cheaper, consumer savings, improved affordability or a policy effect. Q1 is higher than Q4, Q2 is missing, service profiles differ and the data lack customer outcomes or a causal comparison. Relevant Module 11 issues include one row per what, the real thing or a stand-in, which dates belong and same mix.

**Reproducible independent check.** cases/elena/verification/verify\_elena\_trends.py is a clearly labelled reconstruction of the earlier in-memory investigation, rerun for this review. It uses only the Python standard library, reads the prepared file bundled with the submission, verifies its SHA-256, rejects duplicate profile keys, and imports no application calculation helpers. It checks prepared data; it does not repeat the earlier independent Excel-source comparison. Full saved output:

<!-- source-page: 10 -->

```text
cases/elena/verification/elena-verification-output.txt.
```

Run the script from prof-build-M2 after installing the locked environment. It resolves

prof-build-M2/data/rpw\_usa\_clean.csv.gz relative to the submitted source tree and checks its pinned SHA-256 before reading it. It runs in an extracted ZIP without Git history. Commit 208b0375 identifies the historical case baseline. The supplied screenshots record an earlier case run.

```text
uv run python ../cases/elena/verification/verify_elena_trends.py
```

The calculation and profile-key functions are:

```text
def median(rows):
    values = sorted(Decimal(row['cc1_total_cost_pct']) for row in rows if eligible(row))
    n = len(values)
    return (values[(n - 1) // 2] + values[n // 2]) / 2 if n else None

def normalized(value):
    tokens = (' '.join(token.casefold().split()) for token in value.split(','))
    return '|'.join(sorted(tokens))

def signature(row, fields=FIELDS):
    return tuple(normalized(row[field]) for field in fields)
```

Rerun output excerpt (costs in percent; differences in percentage points):

```text
QUARTERS: total eligible nontransparent transparent_missing median_pct
2024_4Q 46 46 0 0 4.620
2025_1Q 46 46 0 0 4.715
2025_2Q 0 0 0 0 Unavailable
2025_3Q 46 46 0 0 4.485
2025_2Q rows in complete committed USA data: 0

Pair matches: 2024_4Q 2025_1Q 46
Pair matches: 2025_1Q 2025_3Q 43
Basic profiles common to all three: 43
COMMON BASIC MEDIANS: period profiles median_pct
2024_4Q 43 4.610
2025_1Q 43 4.700
2025_3Q 43 4.600

START SENSITIVITY: start median_pct endpoint_minus_start_percentage_points
2023_4Q 4.300 0.185
2024_1Q 4.700 -0.215
2024_3Q 4.485 0.000
2024_4Q 4.620 -0.135
```

The Q2 zeros count records in this file; they are not observed prices or zero market activity. All selected observed rows are eligible, so the recorded-row and eligible-row profile populations coincide.

<!-- source-page: 11 -->

### 5. The verdict: prove or break

**Publication verdict: approve a narrowly descriptive statement.** The supplied live images confirm the quarterly values, coverage, executed settings and matching prepared-data fingerprint. The supported briefing statement is:

In the checked World Bank RPW USA-Mexico USD 200 samples, median quoted total cost was 4.620% in 2024 Q4, 4.715% in 2025 Q1 and 4.485% in 2025 Q3. Each observed quarter contained 46 eligible quotes; 2025 Q2 was missing. The samples did not contain identical recorded service profiles, so these figures describe sampled quotes rather than a measured price change for unchanged products or consumers.

Elena is better equipped with the dashboard as an inspection and briefing tool combined with independent source checks. It brings quarterly results, coverage, explicit gaps and settings together. The official corridor page remains useful for service details; independent workbook calculations permit comparability checks; published reports provide broader context. This is a reasoned assessment of the app's features, not a measured productivity benefit. It does not establish individual savings, affordability improvements, nationwide trends or policy effects.

**Break finding:** the app correctly reports these sampled medians, but coverage counts alone do not show changes in service composition. Existing root requests CR-05, CR-06 and CR-09 address calendar selection, coverage and service-table exploration. The general limitation already says survey composition changes; a compact quarter-by-quarter composition comparison would make that warning more actionable. The recommended change below supplements those requests without changing data, scoring or existing medians.

Change request

### CR-11: Show quarterly service composition beside historical trends

- **From:** Nicharee Ratanajaratkul (Prae), 2026-11-07

- **Part:** Survey quarters view and exported briefing.

- **Evidence:** The three selected Mexico quarters each contain 46 eligible USD 200 quotes, but separate analysis finds only 43 basic service profiles common across all three. Full-sample and common-profile medians differ.

- **Change:** Add per-quarter provider and payment/access/payout-category counts beside the cost and coverage evidence. Explain that equal counts do not establish unchanged services. Retain existing medians, expose missing categories and do not automatically assert product matches. This supports other corridors and historical users without changing scores or other users' answers.

- **Priority:** medium

- **Status:** open

<!-- source-page: 12 -->

## 2.2 Ana - illustrative CHIRLA outreach researcher

**Author:** Kanishk Balasubramaniae.

### Ana's Mexico remittance workshop

**Bottom line:** Use the online-versus-counter comparison as one section of a broader workshop. Combine it with current provider quotes and conversations about participants' circumstances. The app does not establish guaranteed savings, channel popularity or who should switch online.

### 1. The person and the decision

Ana is an illustrative outreach researcher at CHIRLA, not an interviewed employee. Before preparing a workshop for people sending money from the United States to Mexico, she must decide whether online-versus-counter costs should be its main focus. Choosing poorly could use limited workshop time on advice that offers little practical benefit or does not fit participants' circumstances.

### 2. Their real situation and alternatives

CHIRLA's [Community Education &amp; Outreach][ref-064] page includes financial literacy and consumer protection workshops. It lists "Financial access and literacy," supporting this case's setting without establishing that CHIRLA currently runs this particular workshop.

Ana's alternatives include investigating the World Bank price database directly, comparing current provider quotes and talking with participants. The World Bank's [Remittance Prices Worldwide methodology][ref-065] describes its prices as a "snapshot of a moment in time" and explains that costs include fees and exchange-rate margins. Historical prices therefore need a current-price check. The Consumer Financial Protection Bureau (CFPB)'s [Problems sending money to another country?][ref-066] describes the information generally available before payment: costs, exchange rates and the expected recipient amount. Its guidance says consumers "can shop around and compare costs with other companies." These quotes can support current choices; participant discussions can address needs and stable, secure internet access absent from the price data. These discussions are proposed, not interviews conducted for this case.

### 3. The app in use

**Live app:** [RemitRight LA][ref-067], checked December 2, 2026.

**Selections:** United States origin; Mexico; Q3 2025; USD 200 basket; Cost &amp; disclosure mode. Click **Update analysis**, then **Channels**. No community rating is required for this comparison.

| Channel | Eligible / total quotes | Median total cost |
| --- | --- | --- |
| Internet-only | 29 / 29 | 4.01% |
| Counter-only | 15 / 15 | 4.60% |
| Other/unknown | 2 / 2 | 4.73% |

There are no Mixed quotes. All 46 quotes are eligible, with an overall median of 4.485%. Counter minus Internet is **0.59** **percentage points**, equivalent to **$1.18 on $200**. These are separate groups of historical service quotes.

Live-app evidence: channel comparison and access questions

<!-- source-page: 13 landscape -->

![Final-live applied-selection evidence: case-2-2-channels](report-assets/final-live-e09b2d0/case-2-2-channels.jpg)

*Final-live capture December 4,2026(Pacific), e09b2d0. Case 2.2. Mexico, 2025 Q3, USD 200, Cost &amp; disclosure. The channel table shows Internet-only 4.010% on 29 quotes and Counter-only 4.600% on 15 quotes.*

![Final-live channel differences and small-group caution](report-assets/final-live-e09b2d0/case-2-2-gap.jpg)

Final-live Ana comparison, December 4,2026(Pacific): standard semantic cells show0.59percentagepoints/USD1.18, with the two-quote group caution.

<!-- source-page: 14 -->

### 4. Reading the result for their decision

**Does it measure what Ana cares about?** The $1.18 difference gives Ana a concrete cost example for one section of the workshop. It measures the difference between two group medians, not what a particular participant would save. It is insufficient on its own to choose the workshop's main focus.

**Who is in the rows, and who is not?** This is Module 11 **Kind 1: one row per what?** One prepared row is a sampled provider/service observation containing costs for two transfer baskets. The view selects USA-to-Mexico observations from Q3 2025 and uses the $200 field. Medians require transparency and an observed cost; here all 46 qualify. The two Other/unknown observations remain separate from the 29 Internet and 15 Counter observations. These are quotes, not customers, completed transactions or identified Los Angeles workshop participants. More Internet quotes do not show more users or more frequent sending.

**What outside the data matters?** Whether a person has stable, secure internet access matters before discussing a switch. The checklist prompts this conversation but does not answer it. Participants' circumstances and current provider prices must be checked separately, consistent with the World Bank's snapshot limitation and the CFPB's comparison guidance in Part 2.

**What could Ana wrongly conclude?** Both that everyone will save $1.18 by switching online and that more Internet quotes mean more people use online services. Neither follows from these rows. Different services and customers may differ in other ways; this comparison does not establish that switching causes savings.

**Independent calculation:** The appendix includes the complete code and actual output from

cases/ana/check\_ana\_channels.py. This uses sorted Decimal values rather than the app's pandas aggregation. It reproduced Internet 4.010% (29 quotes), Counter 4.600% (15), Other/unknown 4.730% (2), the overall 4.485% median and the $1.18 difference. No costs were excluded. Results matched the live display at its shown precision; minor floating-point tails in the CSV explain extra digits. This checks aggregation, not the original workbook cleaning, survey representativeness or today's prices.

The 29 Internet-only and 15 Counter-only observations are quote counts, not independent provider counts or customer counts. The 0.590-percentage-point gap compares different service sets in one survey quarter. A few observations near the middle can move a median, particularly in the 15-quote group; service composition or this particular survey period could therefore explain the gap. The recorded checks do not rule those explanations out. Neither group triggers the one-to-five caution, but its absence does not establish representativeness or outlier robustness. No cross-quarter persistence, significance or matched-product switching effect has been demonstrated here. The defensible use remains one historical workshop section followed by current price checks and participant discussion, rather than a promise of USD 1.18 switching savings.

### 5. The verdict: prove or break

The current comparison and access checklist are sufficient for one section of a broader workshop, when combined with current quotes and participant conversations. The dashboard puts medians, sample sizes, the dollar difference and suitability questions together, making the historical comparison easier to explain than examining the underlying World Bank records alone.

The independent calculation confirms the numbers used here. The visible sample counts, separate channel categories, causal warning and access checklist support the limited discussion use Ana needs. Current provider quotes remain necessary for current prices; participant conversations remain necessary for personal circumstances. The available quote data cannot settle those questions.

I would keep this feature for that limited purpose and make no additional change request for this case. Ana should not use it to promise savings, infer channel popularity, recommend that everyone switch, or choose the workshop's main topic on price evidence alone.

Appendix: independent calculation

Complete code for the check summarized in Part 4. Save it as cases/ana/check\_ana\_channels.py. From the team repo, change into prof-build-M2, then run uv run python ../cases/ana/check\_ana\_channels.py. The script reads prepared data and imports none of the app calculation functions.

```text
import csv
from decimal import Decimal
import gzip
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
groups = {name: [] for name in ('Internet-only', 'Counter-only', 'Mixed', 'Other/unknown')}
counts = dict.fromkeys(groups, 0)
```

<!-- source-page: 15 flow -->

```text
excluded = 0
def middle(values):
    ordered = sorted(values)
    n = len(ordered)
    return ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
with gzip.open(ROOT / 'prof-build-M2/data/rpw_usa_clean.csv.gz', 'rt', newline='') as source:
    for row in csv.DictReader(source):
        if (row['source_code'], row['destination_code'], row['period']) != ('USA', 'MEX', '2025_3Q'):
            continue
        words = {part.strip().lower() for part in row['access_point'].split(',') if part.strip()}
        known = {'internet', 'agent', 'bank branch', 'post office branch', 'call center'}
        online = 'internet' in words
        counter = bool(words & {'agent', 'bank branch', 'post office branch'})
        channel = ('Other/unknown' if not words or words - known else
                   'Mixed' if online and counter else 'Internet-only' if online else
                   'Counter-only' if counter else 'Other/unknown')
        counts[channel] += 1
        value = row['cc1_total_cost_pct'].strip()
        if row['transparent'].strip().lower() != 'yes' or not value:
            excluded += 1
            continue
        cost = Decimal(value)
        if not cost.is_finite():
            raise ValueError('Nonfinite cost')
        groups[channel].append(cost)
print('USA to Mexico | USD 200 | Q3 2025')
print('Channel | total quotes | eligible costs | median cost (%)')
for channel, values in groups.items():
    median = f'{middle(values):.3f}' if values else 'Unavailable'
    print(f'{channel} | {counts[channel]} | {len(values)} | {median}')
delta = middle(groups['Counter-only']) - middle(groups['Internet-only'])
print(f'Counter minus Internet: {delta:.3f} percentage points')
print(f'Dollar equivalent: ${delta * Decimal(200) / 100:.2f}')
print(f'All-quote median: {middle([cost for values in groups.values() for cost in values]):.3f}%')
print(f'Excluded non-transparent or missing costs: {excluded}')
assert len(groups['Internet-only']) == 29
assert len(groups['Counter-only']) == 15
# Match the displayed precision; the prepared CSV retains floating-point tails.
assert middle(groups['Internet-only']).quantize(Decimal('.001')) == Decimal('4.010')
assert middle(groups['Counter-only']).quantize(Decimal('.001')) == Decimal('4.600')
assert delta.quantize(Decimal('.001')) == Decimal('0.590')
print('Comparison with live medians and counts: MATCH')
```

Actual output:

```text
USA to Mexico | USD 200 | Q3 2025
Channel | total quotes | eligible costs | median cost (%)
Internet-only | 29 | 29 | 4.010
Counter-only | 15 | 15 | 4.600
Mixed | 0 | 0 | Unavailable
Other/unknown | 2 | 2 | 4.730
Counter minus Internet: 0.590 percentage points
Dollar equivalent: $1.18
All-quote median: 4.485%
Excluded non-transparent or missing costs: 0
Comparison with live medians and counts: MATCH
```

<!-- source-page: 16 -->

## 2.3 Ana - fictional sender needing cash pickup

**Author:** Yuqian Chen.

### Ana: choosing a USD 200 cash-pickup transfer to Mexico

**To Ana:** Use RemitRight LA to explore historical services, then compare current recipient amounts and confirm cash-pickup conditions with providers before choosing. Do not treat its historical cost ranking or sender-channel labels as a current, usable offer for your mother.

Prepared by Yuqian Chen · November 8, 2026

### 1. The person and the decision

Ana is a fictional Los Angeles resident who wants to send USD 200 to her mother in Mexico today. Her mother needs to collect the money in cash. Ana must decide which provider to use for this transfer; choosing poorly could leave her mother with less money or a service she cannot use. This is a difficult case at the boundary of RemitRight LA's intended use, which is historical research rather than live provider selection.

### 2. Their real situation and alternatives

Ana needs an actual transfer quote and a workable cash-pickup option. The CFPB explains that pre-payment information includes the exchange rate, fees/taxes and recipient amount; availability information also matters ([CFPB, Send money][ref-068] [abroad with more confidence][ref-069]). This supports comparing what her mother would receive, rather than choosing from a historical cost percentage alone.

An alternative is a provider's current estimator and agent locator. Western Union's Mexico page offers these tools and says cost depends on payment method, payout method and the exchange rate at transfer time. Its cash-pickup FAQ says recipients typically need valid ID and an MTCN at a participating agent. Ana should confirm an accessible location and timing with her mother ([Western Union, Send money to Mexico][ref-070]). This is an example alternative, not a recommendation or a claim that Western Union is cheapest. No live transaction quote has been collected for Ana.

Sources:

- Consumer Financial Protection Bureau, [Send money abroad with more confidence][ref-071], accessed November 8, 2026. Supporting points: pre-payment price components and recipient amount; availability information.

- Western Union, [Send money to Mexico][ref-072], accessed November 8, 2026. Supporting sections: cheapest transfer, price estimator, and cash-pickup FAQ.

### 3. The app in use

**Live link:** [https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/][ref-073]

**What they select:** Mexico (MEX), survey period 2025 Q3, USD 200, Cost &amp; disclosure mode. Click Update analysis. The saved analysis confirms one selected survey quarter, 2025 Q3; cost weight is 2/3 and disclosure weight is 1/3.

<!-- source-page: 17 landscape -->

![Final-live applied-selection evidence: case-2-3-provider](report-assets/final-live-e09b2d0/case-2-3-provider.jpg)

*Final-live capture December 4,2026(Pacific), e09b2d0. Case 2.3. Mexico, 2025 Q3, USD 200, Cost &amp; disclosure. Western Union’s six historical rows include four Cash and two Bank account payout methods.*

<!-- source-page: 18 -->

**What they see:** The saved live result shows a 4.485% median quoted cost, 46 eligible costs from 46 quotes and zero quotes flagged for not disclosing the exchange rate. The overview explicitly warns that these are historical sampled quotes. The provider views retain collection dates and cost components; the complete export is preserved in

```text
cases/ana-cash-pickup/evidence/ana-provider-export.csv.
```

### 4. Reading the result for their decision

**Does the number measure what this person cares about?** Only partly. The 4.485% median describes the historical USD 200 quotes selected, not today's best usable cash-pickup offer or the pesos her mother would receive. This is a date mismatch (kind 5) and a stand-in for her actual outcome (kind 3). The screen labels the data historical. The exported provider table contains dated service quotes, not a current quote for Ana.

**Who is in the rows, and who is not?** The integrated provider table and offline HTML briefing label the original pickup\_method as **Recipient payout method**, separately from **Channel category**. An independent count of the 46 prepared Mexico quotes gives 31 Cash, 14 Bank account and one Own/partner Bank account. For example, Walmart2World record 1212256148 combines Internet-only sender access with Cash payout. The provider evidence search helps locate recorded terms. The dates, actual pickup location and eligibility for today's transfer still require confirmation with the provider. The older case CSV was saved before the payout column was added and remains evidence for its 4.485% median. [Integrated provider][ref-074] [display][ref-075], [HTML rendering][ref-076], [payout regression][ref-077]

**What outside the data matters to this decision?** Current exchange rate, fees, recipient pesos, and cash-pickup availability matter, along with a reachable agent, required identification and timing. The CFPB and Western Union sources in Part 2 support these checks. Ana's mother's exact location and documents are not specified in this fictional case, so suitability remains unresolved.

**What could they wrongly conclude from it?** Ana might treat the lowest historical cost as today's cheapest usable offer, or interpret Internet-only as a statement about how her mother receives the money. The integrated payout field describes how the recipient could receive that historical quote. Use it separately from sender channel. The app can help her explore historical services, but she still needs a current cash-pickup quote.

Check of the preserved live-app export, using Python's standard-library CSV reader and decimal median rather than the app's pandas calculation. Script: cases/ana-cash-pickup/verification/verify\_ana\_export.py.

Command from the team repository:

```text
python3 cases/ana-cash-pickup/verification/verify_ana_export.py
```

```text
Rows: 46
Countries: Mexico
Periods: 2025 Q3
Eligible transparent costs: 46
Median total cost (%): 4.485
Collection dates: 2025-08-04 to 2025-08-28
```

This checks arithmetic on the exported values, not independent raw-workbook preparation or today's price. The script also inventories the columns in the preserved MVP CSV. The newer integrated provider table and briefing carry the payout field described above.

### 5. The verdict: prove or break

**Verdict and next step.** Ana uses the 31 cash-payout records to identify historical options worth checking, then requests current cash-pickup quotes. She compares the recipient amounts only after confirming a practical pickup agent, acceptable identification and delivery timing with her mother. CR-13's historical payout visibility is implemented in the integrated source. Today's service terms still determine her choice.

<!-- source-page: 19 -->

## 2.4 Lea - transfer schedule

**Author:** edijiang0431.

### Lea’s case: Five transfers or two?

Bottom line. Two $500 transfers had lower estimated historical costs on 50 of 57 paired service records. Lea can use that pattern to decide which schedule to price first. The current quotes and her family’s timing needs should determine the actual schedule.

### 1. The person and the decision

Lea is a fictional hospital employee in Los Angeles who wants to send $1,000 in savings principal to family in the Philippines over the next five months. She is deciding whether to send $200 five times or $500 twice. Her family can wait for the larger installments, and Lea can set aside enough for either schedule. She wants to avoid repeated charges while getting the money there before her family needs it.

### 2. Their real situation and alternatives

Lea can ask her family when the funds need to arrive and which deposit or pickup options they can use. She can then request both amounts from the same provider using the same funding and delivery methods. The CFPB explains that prepayment disclosures show the exchange rate, fees and taxes, and expected amount received. It also notes that recipient-bank charges or foreign taxes can reduce what arrives. \[1\] The World Bank’s public Remittance Prices Worldwide site offers a historical benchmark at both $200 and $500. Its methodology explains that prices are snapshots and that costs include the exchange-rate margin as well as the transfer fee. RemitRight LA makes the selected corridor and quarter easy to inspect. A provider’s current quote is the better source for pricing a transfer Lea is ready to make. \[2\]

Sources

\[1\] Consumer Financial Protection Bureau. [Send money abroad with more confidence][ref-078].

\[2\] World Bank, Remittance Prices Worldwide. [Methodology][ref-079].

### 3. The app in use

Open [RemitRight LA][ref-080]. Select Philippines, 2025 Q3 and Cost &amp; disclosure. Run Update analysis at USD 200, then change only the transfer amount to USD 500 and run Update analysis again.

<!-- source-page: 20 landscape -->

![Final-live applied-selection evidence: case-2-4-usd200](report-assets/final-live-e09b2d0/case-2-4-usd200.jpg)

*Final-live capture December 4,2026(Pacific), e09b2d0. Case 2.4a. Philippines, 2025 Q3, Cost &amp; disclosure, USD 200. The median is 3.960% from 58 eligible quotes.*

<!-- source-page: 21 landscape -->

![Final-live applied-selection evidence: case-2-4-usd500](report-assets/final-live-e09b2d0/case-2-4-usd500.jpg)

*Final-live capture December 4,2026(Pacific), e09b2d0. Case 2.4b. Philippines, 2025 Q3, Cost &amp; disclosure, USD 500. The median is 2.860% from 57 eligible quotes.*

<!-- source-page: 22 -->

### 4. Reading the result for their decision

Does the number fit? The app shows the median quoted cost rate for a single transfer. Lea cares about the dollar cost of a schedule. Multiplying the displayed rates by $1,000 gives historical benchmarks of $39.60 and $28.60. The $11.00 gap compares two medians with different eligible sets. It does not measure what Lea would save on the same service.

Who is in the rows? The project’s cleaned RPW file has 58 U.S.-to-Philippines service records from August 2025. Each row describes a sampled service and its quote terms, without weighting by customer use. One Ria cash-funded agent/cash-pickup record has a $200 cost (5.49%) and a blank $500 cost. That row cannot support a paired comparison. Actual transfers and services outside the sample are outside the comparison.

Paired check. In rpw\_usa\_clean.csv.gz, filter destination PHL and period 2025\_3Q. On each row with both cc1\_total\_cost\_pct and cc2\_total\_cost\_pct, calculate five times the $200 quote’s dollar cost minus twice the $500 quote’s dollar cost. Equivalently, subtract the two percentage values and multiply by 10. Of 57 pairs, 50 favored two transfers, 6 tied, and 1 favored five. The median paired difference was $13.10 in favor of two.

What could Lea misread? Treating the pooled medians as a same-service comparison is a same mix problem (11.5, kind 7). For one Western Union online credit-card quote to a bank account, the rates were 3.46% and 5.36%. Under the same historical-price assumption, two transfers cost $19.00 more on that service. A schedule that looks cheaper in the pooled view can cost more for a specific option.

What else matters? Repeating a historical quote assumes its terms hold across installments. Future rates, fees and delivery times can change. Lea also has to confirm when her family needs the money, how they can receive it and whether recipient-side charges apply. \[1, 2\]

### 5. The verdict: break

The app is useful for seeing how often a larger transfer was cheaper in the historical sample. For choosing a schedule, Lea is better off comparing current quotes for both amounts on services her family can use. The app’s corridor median cannot establish her savings or the pesos her family will receive. Change request for RemitRight LA. Add an optional paired-basket view within a corridor and quarter. Use only records with eligible costs at both amounts. Show the paired and excluded counts, the two implied costs per $1,000, and the distribution of paired differences. Label the results as historical and explain the constant-price assumption. Keep the existing corridor view available for outreach and trend users.

<!-- source-page: 23 -->

## 2.5 Ana - illustrative IFAD project officer

**Author:** Jiayi Liu. Individual case memo dated November 7, 2026.

### Choosing one corridor for further research

Recommendation: Use the dashboard to build a shortlist, but do not choose the one priority corridor from its ranking alone. Afghanistan has the highest observed median cost. The evidence does not establish where further research would be most useful.

### 1. The person and the decision

Ana is a fictional project officer in IFAD's Financing Facility for Remittances (FFR). She has resources to investigate only one U.S.-origin remittance corridor first for opportunities to reduce costs. A poor choice could waste staff time and funding. Ana, her resource limit and this assignment are scenario assumptions, not a documented IFAD project.

### 2. Her real situation and alternatives

IFAD's FFR overview describes research into remittance flows, costs, regulations and market participants \[1\]. This supports Ana's role; it does not establish a procedure for choosing one U.S.-origin corridor. For this scenario, she needs both evidence of a price problem and a realistic opportunity to improve it. Her alternatives include reviewing World Bank records directly, reading IFAD research, and consulting providers, country specialists and recipient communities. The dashboard organizes historical comparisons and service details, reducing the need to filter and summarize source records separately. It does not replace current local information. The World Bank describes its prices as snapshots and notes that some recipient-side charges are not tracked \[2\].

### 3. The app in use

[Public app][ref-081]. Applied settings were USA, all 42 receiving countries, 2025 Q3, USD 200 and Cost &amp; disclosure, with two-thirds cost and one-third disclosure. Clearing Destinations applies all available countries. Case 2.5 shows the top of the live ranking. Provider-name counts come from the separate source check.

| Receiving country | Median total cost (%) | Eligible quotes | Provider names\* |
| --- | --- | --- | --- |
| Afghanistan | 8.875 | 6 | 3 |
| Cuba | 7.750 | 4 | 3 |
| Bangladesh | 7.525 | 24 | 9 |
| Guyana | 7.350 | 21 | 5 |
| Armenia | 6.950 | 16 | 5 |

\*Recorded provider names, without consolidating related companies. Screenshots are excerpts, not the complete dataset. Details checked only in the prepared CSV are identified below.

### 4. Reading the result for her decision

Does the number measure what Ana cares about? Partly. Median cost identifies expensive sampled services, while Ana needs to know where research is most worthwhile. Cost is a stand-in for that broader goal (kind 3). All 1,010 selected quotes are marked transparent, so the disclosure term is zero throughout. The retained internal score ranks these corridors in the same order as their cost medians; the deployed release withholds that redundant combined result and publishes the descriptive comparison instead. Neither supplies evidence about affected families, research feasibility or likely benefits.

For this latest-quarter selection, the zero disclosure component gives no second independent reason for the corridor order. Section1.4 distinguishes correct internal arithmetic from conditional suppression and its remaining scope limits. The final-live figures show descriptive cost order without a redundant combined Score; this does not validate the weights or guarantee rubric compliance.

<!-- source-page: 24 -->

Who is in the rows, and who is not? Each row is a sampled service quote, not a customer, transaction or independent provider. The prepared-CSV check found six Afghanistan quotes: MoneyGram (3), Western Union (2) and Walmart2World (1). More quotes in Bangladesh do not establish more users or greater need. These summaries are not weighted by actual use and do not show all recipients' circumstances.

Are the services comparable? Amount and quarter are fixed, but service mixes differ. The CSV check found cash receiving for all six Afghanistan quotes; Bangladesh also includes bank accounts and mobile wallets. The recorded case channel check separates Afghanistan into four Internet-only quotes and two counter-only quotes, with warnings for both small groups. This raises kind 7, "same mix?" It does not demonstrate Simpson's paradox or that switching channels causes savings.

What outside the data matters? Ana still needs current prices and services, corridor flows, recipient access, regulations, potential partners and realistic cost-reduction opportunities. The data used here are from 2025 Q3. The CSV check found five of Afghanistan's six pickup-location fields blank; that does not prove cash pickup is unavailable. The app already advises checking current prices and consulting the community. Community inputs are optional in Cost &amp; disclosure; their absence is not a cost-calculation error.

For Afghanistan, the public fee/FX view shows a median fee of USD 7.745 and a median FX margin of 4.945%. These have different units, and separately calculated component medians cannot simply be added to reconstruct the 8.875% median total cost. Historical quotations can also omit some recipient charges \[2\].

### 5. The verdict: prove or break

Break for Ana's full decision. The app helps her form a shortlist and inspect historical costs, but it does not support choosing one priority corridor on its own. Organized comparisons are useful alongside source records and local consultation. The ranking must not be used as a complete resource-allocation rule or a description of today's prices. No single corridor is selected in this case; Ana's original decision remains unresolved.

**Scenario assumption — next action.** Ana takes the historical shortlist to her team and gathers current service offers, corridor flows, recipient access, regulatory constraints and partner evidence before selecting a corridor. The team can then compare feasible interventions and decide whether any corridor merits a project. This is a proposed next action in the illustrative scenario, not an activity observed at IFAD. The ranking alone cannot choose the priority corridor.

CR-14: Show provider breadth beside corridor results. The request is recorded as open in the local team working copy of change-requests.md. It asks for distinct provider-name counts and the largest provider's count/share of eligible quotes beside each corridor and in exported briefings. Afghanistan would show three names and MoneyGram's 3/6 (50%). These must be labeled as sample composition, not market shares, with existing costs and scores unchanged.

This would help outreach researchers and advocacy writers as well as Ana judge the evidence. It would not supply the additional information needed for her one-corridor choice. At preparation, CR-14 was not implemented, committed or pushed.

Sources

\[1\] IFAD. Financing Facility for Remittances. Official overview. [https://www.ifad.org/en/remittances/financing-facility-for-remittances][ref-082]

\[2\] World Bank. Remittance Prices Worldwide: Methodology. [https://remittanceprices.worldbank.org/methodology][ref-083]

Both official pages were checked on November 7, 2026. Additional provider-level details above come from the prepared-CSV check documented in the case working memo.

<!-- source-page: 25 landscape -->

![Final-live applied-selection evidence: case-2-5-ranking](report-assets/final-live-e09b2d0/case-2-5-ranking.jpg)

Case 2.5. Paired unedited final-live public captures, December 4,2026(Pacific), release e09b2d0. USA origin; all42destinations(empty selector);2025Q3;USD200;Cost & disclosure. The original saved cost order starts Afghanistan8.875%(6),Cuba7.750%(4),Bangladesh7.525%(24),Guyana7.350%(21). The second capture shows the score-withheld explanation and Cuba-four/Somalia-five cautions. These sampled historical results are not a current priority recommendation.

![Final-live score policy and thin-group cautions](report-assets/final-live-e09b2d0/case-2-5-policy-cautions.jpg)

<!-- source-page: 26 -->

# 3. Results

The checked dashboard calculations agree with independent calculations from the prepared quote data. This section defines the main measures, shows the results for the team's cases, and explains apparent differences that should not be treated as calculation errors. Correct arithmetic does not establish current prices, individual savings or the right campaign priority.

The main results are the default corridor costs, eligible counts and disclosure share; shared reference and scores; quarterly costs and coverage; Elena's profile and start-date sensitivities; workshop channel costs and dollar gap; provider and payout records; Lea's pooled basket and paired schedule comparisons; the IFAD shortlist and component/breadth results; ACS mapping and score; and the negative-cost caution and searched provider records. Sections 3.1–3.9 give the units, populations and comparisons. Appendix A maps each group to its paired values and ledger.

## 3.1 Data, method and evidence

We checked the prepared World Bank Remittance Prices Worldwide file used by RemitRight LA: **29,542 USA-origin** **service-quote records**, with 29,542 distinct service IDs, 37 survey periods and 42 destination corridors. Each row is a provider/service observation containing the two surveyed transfer baskets, not a customer or a completed transfer. All-country Q3 2025 selections contain **1,010 quotes**.

The independent checker reads the gzip CSV with Python's standard-library CSV reader. It groups records with dictionaries, sorts Decimal values to calculate medians, and computes counts, shares, dollar equivalents and weighted scores separately from the app's pandas calculations. Application functions are called only to produce the comparison values, not the independent answers. Exact counts and category states must agree; numeric values must agree within **0.000000001 in their** **stated units**, allowing harmless floating-point differences.

The verification is recorded at code commit 82200456fc44746f38ee354ac33142bc0255b023. The checked prepared-file SHA-256 is:

```text
fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910
```

**Reproduce:** from the team repository, run:

```text
cd prof-build-M2
uv run python ../verification/check_mvp_numbers.py
```

Evidence files:

- [Independent checker][ref-084].

- [Full comparison ledger][ref-085]: selection, metric, independent value, application/case value and pass/fail result.

- [Run output][ref-086] and [machine-readable summary][ref-087].

The numerical sweep covers all corridors with records in Q3 2025 at both USD 200 and USD 500, default Cost &amp; disclosure, community mode with and without ACS evidence, Mexico's latest-four-quarter window, and a historical Mexico selection with a non-transparent quote. It checks corridor, quarter and channel summaries; fee and FX summaries; fee minima, maxima and zero counts; service-level dollar breakdowns; reference bounds; scores; missing states; and calendar coverage. The ledger contains many scalar comparisons of these outputs, not that many independent surveys or test-suite cases.

## 3.2 Counts, eligibility and median total cost

**Total quotes** counts all matching service records, including non-transparent records and records missing a cost. **Eligible cost** **quotes** counts matching records marked transparent = yes with an observed cost for the selected basket. **Median total cost** **(%)** is the median of those eligible cost percentages. For an even count, the middle two costs are averaged. These are quote-weighted calculations, not customer- or transaction-weighted estimates.

<!-- source-page: 27 -->

**Non-transparent quote share** is the number marked transparent = no divided by **all matching quotes**, not by eligible cost quotes. The percentage display multiplies that fraction by 100. **Cost coverage (%)** is eligible cost quotes divided by all matching quotes, multiplied by 100. No denominator means unavailable, not zero.

| Selection | Independent result | Application result | Finding |
| --- | --- | --- | --- |
| Mexico, Q3 2025, USD 200 | 46 total; 46 eligible; median 4.485%; 0 flagged | Same | Match |
| Philippines, Q3 2025, USD 200 | 58 total; 58 eligible; median 3.960%; 0 flagged | Same | Match |
| Philippines, Q3 2025, USD 500 | 58 total; 57 eligible; median 2.860%; 0 flagged | Same | Match |
| Mexico, Q1 2017, USD 200 | 26 total; 25 eligible; median 4.760%; 1 flagged | Same | Match |

The older Mexico selection checks a real exclusion: the disclosure share is **1/26 = 3.846154%**, while the cost median uses 25 quotes. For the Philippines USD 500 selection, one transparent quote has no USD 500 cost: coverage is **57/58 = 98.275862%**, not 100%. A missing cost is not a zero-price offer. Source: the independent ledger and summary above.

The app's corridor ranking also matches the independent Q3 2025 USD 200 medians. The five highest are Afghanistan **8.875% (6 eligible quotes)**, Cuba **7.750% (4)**, Bangladesh **7.525% (24)**, Guyana **7.350% (21)** and Armenia **6.950% (16)**. Their small or unequal samples remain an interpretation limit; a correct ranking is not a measure of market size or need. These are the figures used in Jiayi Liu's case.

**Live cross-check, December 2, 2026.** The opening view automatically showed Mexico, 2025 Q3, USD 200, Cost &amp; disclosure, with a 4.485% median, 46 eligible costs from 46 quotes and zero flagged quotes.

<!-- source-page: 28 landscape -->

![Final-live applied-selection evidence: opening-mexico](report-assets/final-live-e09b2d0/opening-mexico.jpg)

*Final-live capture December 4,2026(Pacific), e09b2d0. Opening selection. Mexico, 2025 Q3, USD 200, Cost &amp; disclosure. The saved analysis reports 4.485% and 46 of 46 eligible quotes.*

<!-- source-page: 29 -->

## 3.3 Channel comparison and dollar difference

Channels describe **sender access**, not the recipient's payout method. Records with Internet access only are Internet-only; agent, bank-branch or post-office access without Internet is Counter-only; both is Mixed. Unrecognized or absent access descriptions remain Other/unknown, rather than being assigned to a preferred channel. Medians and eligibility use the same rules as the corridor view.

For the workshop case, Mexico, Q3 2025, USD 200:

| Channel | Total / eligible quotes | Independent median | Application median |
| --- | --- | --- | --- |
| Internet-only | 29 / 29 | 4.010% | 4.010% |
| Counter-only | 15 / 15 | 4.600% | 4.600% |
| Other/unknown | 2 / 2 | 4.730% | 4.730% |

There are no Mixed quotes in this selection. Counter minus Internet is **4.600 - 4.010 = 0.590 percentage points**. Its dollar equivalent is **0.590 / 100 × USD 200 = USD 1.18**. Both the independent calculation and the application agree. This is a difference between medians of separate groups, not guaranteed savings from switching. The two Other/unknown quotes do not justify a broad claim about that category.

## 3.4 Quarterly trends, coverage and sample composition

Quarterly medians use eligible records **within each quarter**. A pooled multi-quarter median uses all eligible quote rows together; it is not an average of quarterly medians. The latest-four-calendar-quarter preset requests **2024 Q4, 2025 Q1, 2025** **Q2 and 2025 Q3**. Because 2025 Q2 is absent from the prepared USA data, it remains a gap rather than being replaced by an older quarter.

| Mexico, USD 200 | Total / eligible quotes | Independent median | Application median / state |
| --- | --- | --- | --- |
| 2024 Q4 | 46 / 46 | 4.620% | 4.620% |
| 2025 Q1 | 46 / 46 | 4.715% | 4.715% |
| 2025 Q2 | No records | Unavailable | No survey data; no median |
| 2025 Q3 | 46 / 46 | 4.485% | 4.485% |

Observed-quarter cost coverage is 100%; coverage for the missing survey quarter is unavailable. Zero records in the file do not mean zero remittance activity or zero cost.

**Supporting Elena case calculation, not a built-in dashboard metric:** matching the seven recorded profile fields used in her case leaves 43 basic profiles common to the three observed quarters. Their medians are 4.610%, 4.700% and 4.600%, respectively. These independently reproduced figures differ from the full-sample medians because the populations differ. They do not demonstrate a dashboard error or prove unchanged products; field matches are not established product identities. The full-sample endpoint difference is **-0.135 percentage points**; the common-profile endpoint difference is **-0.010 percentage points**. A trend statement must identify which population it describes. The profile definition is preserved in the checker.

<!-- source-page: 30 -->

## 3.5 Fees, FX margins and service-level dollars

**Median transfer fee** is in the recorded fee currency; **median FX margin** is a percentage of the selected transfer basket. Each uses transparent records with an observed value for that component, grouped by corridor and fee currency. Their eligible counts can differ from the total-cost count. The checker independently reproduces these medians, component counts, fee minima/maxima and zero-fee counts.

For Afghanistan, Q3 2025, USD 200, the independent and application results are the same: **median fee USD 7.745**, **median** **FX margin 4.945%**, and six observed values for each. The total-cost median is **8.875%**. Adding the separate component medians gives **7.745/200 × 100 + 4.945 = 8.8175%**, which is a different calculation: a median of sums need not equal the sum of medians.

At service level, the checker verifies each displayed component from the corresponding prepared row:

```text
FX-margin dollars = FX-margin percent × selected basket / 100
Component total dollars = USD fee + FX-margin dollars
Published total dollars = published total-cost percent × basket / 100
Difference = component total dollars - published total dollars
```

Non-transparent, missing or non-USD fee components remain unknown/unavailable; the app does not invent conversions or substitute zero. Published totals and component-derived totals remain separate. In the checked Q3 records, their largest absolute difference is **USD 0.02**, for service ID 1212255537 at the USD 500 basket. The independent calculation reproduces that difference. The two fields describe different calculations from published components; source rounding may contribute, but its original cause was not independently established. This is not an unexplained discrepancy between the app and the independent method.

## 3.6 Relative cost and the two score modes

**Internal calculation versus publication.** The numerical checks below retain the unchanged internal formula. The Cost & disclosure value 0.209732 is historical/live-baseline and internal arithmetic evidence; it is not published as a combined result by the remedied local selection. Community-mode publication is unchanged. Source ledger comparisons remain valid and are not relabeled as new source-workbook runs.

Relative cost is (corridor median - reference minimum) / (reference maximum - reference minimum). The reference uses **all** **available USA-origin corridors for the selected periods and basket**, before filtering the countries displayed. It is not recalculated using only the visible shortlist. With fewer than two valid reference corridors it is unavailable; with equal reference medians it is zero, which does not mean free transfers.

For Q3 2025, USD 200, the independent reference bounds are **2.470% and 8.875%**, matching the application. Mexico's normalized cost is approximately **0.314598**.

| Mode and default formula | Mexico independent score | Internal application value / recorded baseline display |
| --- | --- | --- |
| Cost &amp; disclosure: (2/3 × relative cost) + (1/3 × non-transparent share) | 0.209732 | 0.209732 |
| Community campaign priority with ACS: (0.50 × relative cost) + (0.25 × non-transparent share) + (0.25 × community input) | 0.244307 | 0.244307 |

These are unitless weighted indices, not cost percentages, probabilities or provider recommendations. Higher values indicate higher relative costs/non-disclosure and, in community mode, a larger documented relevance input. The checker also confirms that community mode without required evidence gives an unavailable score, not zero, while Cost &amp; disclosure needs no community rating. Valid weights must sum to one; inputs are not silently redistributed.

For ACS evidence, we checked the saved official [Census ACS 2024 five-year Table B05006, Los Angeles County][ref-088]. The source describes **2020–2024**, not a single 2024 census count. Mexico's country-of-birth estimate is **1,141,433**, with a **90% margin of**

<!-- source-page: 31 -->

**error of ±9,233**; the county foreign-born total is **3,279,681**. The app's 0–5 rating is 5 × country estimate / county total, then divided by five in scoring. The normalized input is therefore **0.348031714**, or **34.803171%**. This checks the arithmetic of a project-defined population proxy, not the validity of population as a measure of remittance need.

The independent mapping and raw-value checks reproduce 41 country matches; South Sudan remains unavailable instead of inheriting Sudan's population. Changing displayed countries leaves Mexico's ACS score unchanged. Sampling margins are displayed in the evidence, but not propagated into the composite score. Other researcher-supplied ratings remain judgments; their predictive or decision validity is not established by a numerical check.

**Live cross-check:** same Mexico, Q3 2025, USD 200 selection; choose ACS community-size proxy, Load community evidence, Community campaign priority, then Update analysis. The live score was **0.244307**, matching the independent calculation rounded to six decimals.

## 3.7 Checking the Philippines schedule comparison

Lea's case compares five USD 200 transfers with two USD 500 transfers, each schedule moving USD 1,000 in principal. Multiplying the two pooled median rates by USD 1,000 produces **USD 39.60** and **USD 28.60**, a **USD 11.00** gap. These medians use different eligible sets, so that gap is not a same-service saving.

The independent paired analysis retains only records with transparent, observed costs at **both** amounts. For each retained service, it calculates:

```text
Five-transfer cost = 5 × 200 × USD-200 cost percent / 100
Two-transfer cost = 2 × 500 × USD-500 cost percent / 100
Paired difference = 10 × (USD-200 cost percent - USD-500 cost percent)
```

There are **57 pairs**: **50** favor two larger transfers, **6** tie and **1** favors five smaller transfers. The median paired difference is **USD 13.10**. These reproduce Lea's reported check; they are supporting case calculations, not a paired-basket feature currently displayed by the dashboard. Differences smaller than USD 0.000000001 are treated as floating-point ties. The USD 13.10 paired median differs legitimately from the USD 11.00 difference between pooled medians: the calculations and eligible populations differ. Both assume historical terms repeated across installments, not guaranteed future prices.

## 3.8 Results, reconciliation and limits

The earlier prepared-CSV run completed **20,194 scalar comparisons with zero failures**. The full ledger includes counts, numeric values, missing states and case-analysis comparisons. We also checked the preserved 46-row public provider export from the cash-pickup case: its median is 4.485%, matching the independently read Mexico data. Live checks of the Mexico baseline and ACS score agree with the separate calculations; other case screenshots and their recorded settings remain in [cases/][ref-089].

No application calculation changes were needed. Tiny binary floating-point tails are handled by the stated tolerance and display rounding. Missing evidence, missing quarters, different component medians, different eligible baskets and different service populations explain the apparent differences above; they are not filled, merged or relabeled to force agreement.

This verifies arithmetic on the specified prepared-data version and selections. Section 3.9 adds the separate original-workbook evidence. Both checks are limited to the audited selections and historical observations. Survey representativeness, current prices, personal circumstances and campaign effectiveness are outside their scope. Part 2 interprets fitness for users' decisions; Part 4 explains the regression tests. This section supplies the numerical evidence for those discussions.

<!-- source-page: 32 -->

## 3.9 Original-workbook verification (R5)

This check extends the earlier prepared-CSV validation in Sections 3.1-3.8. Its expected price results start from the World Bank's untouched original workbook, not the app's prepared subset. The existing definitions and exclusions in those sections still apply. This R5 addition does not claim the rest of the final-project feedback is complete.

### Main results and definitions

The opening/case decision evidence checked here consists of corridor medians and their quote counts; non-transparent quote shares; corridor scores and ranked order; quarterly medians and cost coverage; channel medians and their dollar difference; fee/FX summaries and service-level dollar breakdowns. The check also recomputes the two supporting case analyses (Philippines paired baskets and Mexico common profiles), which are not dashboard features. Optional community scores are checked using the saved official ACS source row in addition to RPW prices.

One row is a historical surveyed service quote, not a customer or transaction. Scope is the modern worksheet's USA-origin rows. A median uses nonmissing published total-cost percentages for the selected USD 200 or USD 500 basket where the exchange rate is disclosed (transparent=yes); negative published values remain. Total and disclosure denominators include every matching quote. Shares have denominator all matching quotes; missing denominators stay unavailable. Quarterly medians use each quarter separately; pooled medians use all eligible rows across selected quarters. The channel dollar difference is (Counter-only median minus Internet-only median) times the basket / 100. Fees use their published currency; FX margins are percentages; component medians cannot be added. Service dollar components are fee in USD plus basket times margin / 100, with unknown components left missing.

The cost reference spans all USA corridors for the selected quarters and basket, before display filtering. Scores use the documented reference min/max and weights, not customer/market weights. Both default score modes, ranked order, missing-community states and applied ACS population shares are compared. The full ledger records each precise selection/metric, independent value, app value and PASS/FAIL.

### Original source and reproducible command

- File: rpw\_dataset\_2011\_2025\_q3.xlsx, **50,780,339 bytes**; historical project copy retrieved December 1, 2026 (Pacific). The expanded archive run fetched its own copy at 23:01:08 UTC on December 2, 2026. The publisher's exact release date is unconfirmed.

- Publisher URL: [World Bank original Q3 2025 workbook][ref-090].

- SHA-256: f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8. This matches the app preparation metadata's source fingerprint. The earlier course downloader lists a different fingerprint; this check pins the preserved source actually used by the app.

- Worksheet: Dataset (from Q2 2016), published columns A:AP. The checker streams every modern row and independently selects USA origin; it does not use the course sample. It reads 204,469 modern rows, yielding 29,542 USA rows, 37 periods and 42 destinations. The downloaded raw workbook is stored under the Git-ignored prof-build-M2/data/raw/ folder and must be downloaded or supplied separately for a ZIP checkout.

From the repository root, after installing the README dependencies:

```text
cd prof-build-M2
uv sync --locked
uv run python ../verification/check_original_workbook.py --download --output-dir ../verification/r5-rerun
```

If an untouched copy is already available, supply --workbook PATH instead. No download is made when the pinned local copy exists. A changed publisher download is retained under a temporary name and rejected rather than silently treated as the recorded release. The check runs without Git history. The saved provenance includes source URL, filename, bytes, hash, copy retrieval time and verification timestamps. Retrieval time for a supplied copy remains unknown unless supported by

<!-- source-page: 33 -->

matching metadata.

Expected calculations use a separate original-file reader, Python dictionaries and Decimal arithmetic. No application calculation helper provides an expected value; the app runs separately to supply comparison values from its prepared input. The checker fails on any discrepancy beyond 0.000000001 in the stated numerical units; IDs, categories and counts must match exactly. Its nonzero exit status makes disagreement visible.

### Original and application results

Unless specified otherwise, the following rows use 2025 Q3, USD 200. The quarterly rows use the case's 2024 Q4-2025 Q3 window; 2025 Q2 remains missing, not zero. Full precision is shown where necessary to expose binary floating-point differences.

| Main result / selection | Original workbook | App value |
| --- | --- | --- |
| Mexico USD 200: median (%) | 4.485 | 4.484999999999999 |
| Mexico USD 200: eligible quotes | 46 | 46 |
| Mexico USD 200: matching quotes | 46 | 46 |
| Mexico USD 200: non-transparent share | 0 | 0.0 |
| Mexico USD 200: score | 0.2097319802237835024720270622 | 0.20973198022378342 |
| Mexico USD 500: median (%) | 3.04 | 3.04 |
| Internet-only median (%) | 4.01 | 4.01 |
| Counter-only median (%) | 4.6 | 4.6 |
| Counter minus Internet (USD) | 1.18 | 1.1799999999999997 |
| Mexico 2024 Q4 median (%) | 4.62 | 4.62 |
| Mexico 2025 Q1 median (%) | 4.715 | 4.715 |
| Mexico 2025 Q3 median (%) | 4.485 | 4.484999999999999 |
| Afghanistan USD 200 median (%) | 8.875 | 8.875 |
| Cuba USD 200 median (%) | 7.75 | 7.75 |
| Bangladesh USD 200 median (%) | 7.525 | 7.525 |
| Philippines USD 500 eligible quotes | 57 | 57 |
| Mexico USD 200 median fee (USD) | 5.695 | 5.695 |
| Mexico USD 200 median FX margin (%) | 1.60 | 1.6 |

Every comparison passed. Differences such as 4.485 versus 4.484999999999999 and USD 1.18 versus 1.1799999999999997 are floating-point representation, far below tolerance; they do not change the result. Source rounding differences between a

<!-- source-page: 34 -->

published total and a component-derived total remain separate fields rather than being called checker errors. No substantive calculation difference was found in these selections. This is not proof every market quote is accurate, and it does not validate current prices or campaign relevance.

### Recorded runs and added case checks

| Recorded run | Comparisons | Failures | Coverage added |
| --- | --- | --- | --- |
| MVP original-workbook check | 20,741 | 0 | Initial historical price and case checks |
| Integration check | 23,935 | 0 | 3,194 recipient-payout comparisons |
| Expanded check in a fresh source archive | 24,149 | 0 | 214 more comparisons across recorded gaps in the 13 audited result groups |

The keyed reconciliation preserved all 23,935 prior metrics and independent answers. The 51 new numeric representation differences were at most 3.0 × 10⁻¹⁵, within the 10⁻⁹ absolute tolerance. Counts, labels, memberships and ordering agreed exactly.

| Result | Original-source calculation | Observed app or case output |
| --- | --- | --- |
| Elena, Q4 2024 / Q1 2025 / Q3 2025 matched profiles | Basic 43 profiles: 4.610%, 4.700%, 4.600%. Strict 31: 4.610%, 4.590%, 4.370%. | Same medians, counts and matched/unmatched membership |
| Elena, trend start sensitivity to Q3 2025 | Starts Q4 2023 / Q1 2024 / Q3 2024 / Q4 2024: changes +0.185 / −0.215 / 0 / −0.135 percentage points | Same changes and 4.485% endpoint |
| Lea, Western Union exception, ID 1212255507 | Five USD 200 transfers cost USD 34.60. Two USD 500 transfers cost USD 53.60. | Same costs and signed USD −19.00 difference (five minus two) |
| IFAD shortlist, AFG / CUB / BGD / GUY / ARM | Distinct recorded provider names 3 / 3 / 9 / 5 / 5. Missing pickup locations 5 / 4 / 22 / 19 / 15. | Same counts and name lists |
| Mexico, Q3 2025, USD 200 warning and search | 2 of 46 negative total costs, minimum −2.44% from Walmart2World. Combined MoneyGram query returned 3 Mexico IDs and 140 IDs across the full U.S.-origin history. | Same warning inputs and exact ordered search IDs |

Elena's profile matching, the Philippines repeated-transfer analysis and the IFAD composition counts are supporting case calculations. The ACS comparison uses the saved official Census source separately. The R5 result applies to the 13 audited groups and their checked selections. Publisher anomalies and equivalence across every retained field remain outside this result.

The expanded archive log reports:

<!-- source-page: 35 -->

```text
Original USA rows / unique IDs / periods / corridors: 29542 / 29542 / 37 / 42
Latest-quarter quotes: 1010
Numeric and state comparisons: 24149; failures: 0
```

Three original records behind the default selection were inspected: Wells Fargo 1212256111 (bank-branch access, bank-account payout, 4.12%); Wells Fargo 1212256112 (bank-branch access, cash payout, 4.12%); Walmart2World 1212256148 (Internet access, cash payout, -2.44%). These are historical service quotes, and sender access does not determine recipient payout. The negative quote is retained, not advertised as a current saving.

The [R5 archive evidence index][ref-091] links the exact command, original and expanded outputs, copy provenance, side-by-side ledger and reconciliation script. New selections or results added to the final video need corresponding checks.

<!-- source-page: 36 -->

# 4. Tests and hardening

RemitRight LA tests the steps that can change a researcher’s conclusion: selecting the right quotes, calculating costs and scores, and exporting the results from the settings that produced them.

| What the tests protect | Evidence from the tests | Why it matters |
| --- | --- | --- |
| Results reflect the selected quarter, destinations and transfer amount. | In a hand-calculated dashboard example, switching from $200 to $500 changes Mexico’s median from 3% to 14% and India’s from 9% to 5%, reversing their cost-and-disclosure scores. The calculation tests also check that the selected basket is used across the result tables. A notebook workflow test checks that the selected quarter and destination reach the calculation. A second dashboard example changes quotes outside the selected quarter and in a hidden corridor. The displayed counts and medians stay fixed, and the shared normalization bounds use the hidden corridor’s selected-quarter quote. | A researcher can change the basket or the countries shown without confusing which quotes contribute to a result or how the relative scores are scaled. |
| Cost medians and eligible counts use the right quotes. | An independent calculation from the prepared World Bank CSV checks Mexico’s latest-quarter counts and medians for both transfer amounts and verifies the service IDs in the detail table. A separate CSV cross-check recomputes channel counts and medians for the $200 basket. A small example checks that opaque and other-channel quotes do not enter the Internet-only median. | Incorrect counts or channel classifications could change which costs a researcher highlights in a briefing. |
| Edge cases preserve the meaning of the evidence. | A hand-calculated example keeps negative costs in the details and yields corridor medians of −4%, −1% and 2%. Repository tests also check that missing survey quarters remain gaps and that zero fees and missing costs are handled separately. | Dropping negative costs or filling gaps can distort historical comparisons. |

<!-- source-page: 37 -->

| What the tests protect | Evidence from the tests | Why it matters |
| --- | --- | --- |
| Provider evidence can be searched and sorted without changing the source rows. | Search treats punctuation in provider names as literal text. Tests check numeric sorting by total cost, transfer fee and exchange-rate margin in both directions, with missing values last. | Researchers can find and compare quotes without confusing a missing value with a low price. |
| Exports reflect the applied analysis and include its evidence. | Repository tests check that changing settings blocks export until analysis is rerun, that exports include all provider rows even when the preview is limited, and that ACS evidence carries its source and calculation into the briefing. | Readers can trace a saved briefing back to the settings and evidence used to generate it. |

The team extended the starting build with dashboard checks for basket switching and selection scope, independent cross-checks on real data, provider search and sorting checks, and tests for the later shared normalization, channel comparisons, and ACS evidence. For the selection test, we updated the original expected values to match the documented shared reference in CR-04. A hidden corridor in the selected quarter can change the reference bounds, while its quotes stay out of the displayed corridor’s median and count.

## 4.1 Regression runs and deliberate calculation faults

The Module 10 review at 8220045 recorded 127 passes. The later integrated export/reference suite recorded **189 passed in** **164.48 seconds**, using uv run pytest -q --basetemp ../../pytest-export-integration-full from prof-build-M2. After the R5 checker and focused tests changed, its closure record reported **25 passed in 7.66 seconds** across R5, R6 and Elena verification. Those historical runs overlap. The release record below supersedes their suite totals for this source. [Recorded][ref-092] [commands and results][ref-093]

The [R6 fault matrix][ref-094] maps 38 deliberate faults to 13 audited result groups. Thirty-seven faults caused assertion failures and one triggered the production selection guard. The same selected checks passed after restoration. Examples from the recorded output:

- M01 replaced a pooled median with a mean. The test reported assert np.float64(3.6666666666666665) == 1.

- M10 applied the wrong channel dollar scale. The tests got USD 11.80 and USD −11.80 where they expected USD 1.18 and USD −1.18.

- M38 used a mean only for channel summaries. The independent prepared-CSV test reported 4.381724137931035 versus 4.01.

- The R10 portability change removed the Git subprocess fixture. The original assertions were retained and the four affected Elena faults M20–M23 were repeated in an isolated archive. The earlier CR-04 selection expectation changed to reflect the documented shared normalization. Appendix B gives the MVP-to-release test inventory. The known R10 fixture removal and CR-04 expectation change are recorded here.

<!-- source-page: 38 -->

| Main result group | Representative deliberate fault and recorded failure |
| --- | --- |
| Default costs, counts and disclosure | M01 mean instead of median returned 3.6666666666666665, expected 1. M03 used the wrong disclosure denominator and returned 2, expected 2/3. |
| Shared reference and scores | M06 used displayed corridors only and returned one valid reference corridor, expected two. M08 ignored weights and returned 1, expected 2/3. |
| Quarterly trend and coverage | The quarterly-only mean returned 3.6667 instead of 1 and 30 instead of 15 in the recorded R6 experiment. M28 returned 100% coverage, expected 97.8260869565%. |
| Matched profiles | M22 used the basic rule for strict profiles and returned 43, expected 31. |
| Alternative trend starts | M23 reversed the Q4 2023 change to −0.185, expected +0.185 percentage points. |
| Workshop channel medians and gap | M38 channel-only mean returned 4.381724137931035, expected 4.01%. M10 shifted the dollar scale by a factor of ten. |
| Complete provider and payout evidence | M31 truncated the provider result to one ID, expected the complete set of 46. M16 copied sender channel into recipient payout. |
| Pooled basket benchmarks | M36 changed USD 39.60 to USD 396. |
| Paired schedule | M24 changed the Philippines median difference from USD 13.10 to USD 1.31. |
| IFAD ranked shortlist | M09 reversed ranking and returned Nigeria and Pakistan first, expected Afghanistan and Cuba. |
| Fees, FX and provider breadth | M12 used a mean and returned 3, expected 0. M32 counted one missing location, expected five. |
| ACS mapping and score | M34 dropped a mapping and returned 40, expected 41. M14 used the wrong denominator and returned 0.533816938, expected 0.348031714. |
| Negative warning and provider search | M18 reported four negative records out of four, expected two. M19 returned extra IDs by matching any search term. |

Fixed-behavior checks include [recipient payout][ref-095], [small samples][ref-096], [provider search and sorting][ref-097], [published-cost cautions][ref-098], [saved-result export][ref-099], [startup and display][ref-100] and [ZIP verification][ref-101].

<!-- source-page: 39 -->

## 4.2 Hardening findings

| Check | Observations and repairs | Remaining limits |
| --- | --- | --- |
| Heavy everyday use | The team repeated updates and exports on 29,542 quotes. Large grids now use numeric transport and export controls run in an isolated Streamlit fragment. In paired local AppTest runs, first/warm broad updates were 12.549/12.245 s before and 8.847/9.020 s after. Local server fragment export took 12.186/11.652 s without rerendering saved results. | Startup varied. Fragment timings exclude client and network latency. Concurrent use and long-duration capacity were outside the recorded runs. |
| Unusual selections | Team browser and validator checks covered empty/explicit-all selections, malformed or invalid ratings, invalid weights and contradictory provider bounds. Pending settings retain the saved result and disable stale briefing creation. The current public replay used an empty destination list and resolved 42 countries. | Evidence covers the tested selections and recovery paths. |
| Tiny groups | The repository tests cover 0, 1, 5 and 6 eligible quotes. The public ranking and quarterly view both identified Cuba (4) and Somalia (5) in 2025 Q3. Zero eligible quotes have a separate unavailable-median state. | Retaining one-to-five-quote results lets researchers inspect sparse historical evidence and counts instead of hiding it; nearby cautions prevent an unqualified reading. This is a present design justification, not statistical validation. Five is the instructor’s example, not a validated cutoff; more than five guarantees neither reliability nor representativeness. Zero eligible quotes means unavailable, not zero. Pooled and quarterly cautions use their own groups’ eligible counts. |
| Data problems | Current source records show scoped cautions for eligible costs over 100%, identical retained profiles and material component residuals. Examples include Nepal 2023 Q2 at 100.33% for USD 200, 18 identical-profile groups across distinct IDs, and four USD 200/two USD 500 component residuals under the documented diagnostic. Published records and values are retained. | Sampling units, quote conventions, actual rounding and reference-rate anomalies require publisher evidence. Historical prices and absent Q2 2025 observations limit what can be inferred. |
| Consistency | The release broad-export check preserved six result frames, 29,542 provider IDs in order, existing provider cells and embedded chart hashes. The recorded saved-file comparison agrees across the 46-row Mexico selection. | Earlier case screenshots retain their dated public-session provenance; the affected case figures have now been refreshed on December 4. The earlier logging-only baseline is historical. Current supplied log and separate public checks substantiate e09b2d0 within their recorded scope; current affected figures have been refreshed. |

<!-- source-page: 40 -->

[Hardening measurements and repairs][ref-102]; [broad output parity][ref-103]; [hardening history][ref-104].

## 4.3 Release tests and original-source evidence

The immutable release tree contains the recorded final full suite output, **220 passed in 235.96 seconds**. From prof-build-M2, the recorded run used the locked environment and python -B -m pytest -q -p no:cacheprovider --basetemp

../../pytest-r7-final-suite. An earlier focused run across six test files recorded **47 passed in 56.88 seconds**. The two suites are separate historical runs. The later logging-only deployment received a local logging check and a hosted startup and default-result check. [Focused run command and output][ref-105]. [Full-suite log][ref-106]; [recorded commands][ref-107].

The expanded R5 archive run recorded **24,149 comparisons, zero failures** from the pinned original publisher workbook. Re-running the committed ledger reconciliation on the release archive confirmed 23,935 prior comparisons, 214 additions, zero failures and identical prior independent answers. This verified the saved ledgers. The original-workbook computation is the recorded archive run described in Part 3. The release copy of Elena’s verifier also reproduced the prepared-data SHA-256 and all three quarter medians directly from the extracted Git-free archive. [R5 run output][ref-108]; [R5 reconciliation][ref-109]; [Elena verifier][ref-110].

## 4.4 Public app and export comparison

**Verified public release:** `e09b2d02bf877b47b347573e9a5191694d59f307`. Fresh default Mexico / 2025 Q3 / USD 200 results appear automatically (4.485%, 46 eligible of 46). Standard semantic cell text, numeric sorting, provider pagination 25 + 21 without overlap, “MoneyGram 2025 Q3” search 3/46, stale-setting export blocking and Update recovery to USD 500 (3.040%, 45/46) were observed. Mexico negative-cost, Cuba four-quote and Nepal 100.33% cautions remain. All-corridor 2017 Q1 retains combined-score publication with varying disclosure. Actual CSVs contain 46 original-order, 46 sorted and 3 filtered rows; complete HTMLs contain 46 Mexico, 4 Cuba, 31 Nepal and 496 all-2017-Q1 rows despite view-only search. Saved-ID/order/cost/payout comparisons report zero failures. See [live evidence](documentation/evidence/deployment-e09b2d0/README.md). This is accessibility-tree/keyboard inspection, not actual screen-reader testing or new original-workbook verification.

The December 4 independent audit recovered historical native CSVs 2026-12-02T04-54_export.csv (46 rows, 18 columns) and 2026-12-02T05-04_export.csv (three MoneyGram rows). It compared all 828 cells of the full CSV and all 54 filtered cells against saved prepared-data results keyed by service ID, including published numeric values and payouts. These are CSV-versus-saved-result checks, not a claimed 828-cell CSV-versus-HTML join. A later read-only hash check confirmed the same physical bytes. Historical browser dates are December 1 Pacific/December 2 UTC; this is not a new download or an original-workbook check.

The recovered HTML briefings are remitright_briefing_20261203_014134_a84411b981e8.html (Mexico, 2025 Q3, USD 200: 46 rows), remitright_briefing_20261203_014309_8e78a64c660d.html (Nepal, 2023 Q2, USD 200: 31 rows) and remitright_briefing_20261203_014538_65964bc3c4b8.html (Cuba, 2025 Q3, USD 200: four rows). The recorded audit compared saved provider membership, order, costs and payouts; all agreed. Mexico includes the two-negative-cost/−2.44% caution, Nepal the 100.33% historical-cost caution and Cuba the ranking/quarterly small-sample cautions. The Mexico briefing retains all 46 saved rows despite a three-row provider search. These HTML downloads were observed December 2 Pacific/December 3 UTC, not newly exported here.

The Mexico case values remain 4.485%/46 and 31 Cash, 14 Bank account, one Own/partner Bank account. Channel values remain 4.010%/29 Internet-only, 4.600%/15 Counter-only, 4.730%/two Other/unknown; counter-minus-internet 0.590 percentage points/USD 1.18. Independent numerical/source support is in Part 3; export checks establish output consistency within their stated scope. The CSV has no separate basket column; HTML saved settings and basket-sensitive values identify USD 200. UTF-8 file/charset agreement and successful exports are separate from the now-repaired test-reader encoding issue.

The physical pair originally named in the supplied report was not recovered from inspected files or available Git history. Its exact field-by-field pairwise-comparison claim is not relied on in this report. The [export evidence record](documentation/evidence/final-review/export-evidence.json) preserves the recovered artifacts, hashes and audit scope; [the internal reconciliation](documentation/evidence/final-review/historical-pair-disposition.json) retains the removed claim’s provenance. Matching results or source links alone do not establish runtime identity; the separately preserved host log/capture substantiate the recorded SHA and source configuration within their stated scope.

### 4.4.1 Demo evidence checklist

Edison is preparing the final live recording; no new recording or review is claimed complete. The following checklist covers only the preserved historical original, approximately 4:44.47. The table distinguishes separately supplied narration/screen-review evidence from re-inspection of saved frames attributed to that recording. It is not a new continuous playback or independent audio transcript.

| Time (approx.) | Check and supported evidence | Remaining qualification |
|---|---|---|
|0:00–0:22|Supplied review identifies the user, decision and alternatives. 5s/15s frames show the public URL and Mexico/Q3/200 default.|No independent audio listening or invented verbatim wording.|
|0:25–1:15|Saved frames show selections/saved-analysis state and readable 4.485%, 46/46, zero undisclosed; historical/negative-cost notices are visible.|Stills do not prove exact click timing or every spoken instruction.|
|1:25–2:05|Channels and semantic companion appear; highlighted rows show 4.01%/29, 4.6%/15, 4.73%/2.|Observed sampled states, not continuous narration alignment.|
|2:15–2:45|Gap companion and highlighted 0.59 percentage points/USD 1.18 are readable.|Supplied review supports spoken interpretation; no new audio review.|
|2:55–3:05|Internet-access/security/ID/recipient-access checklist and historical-comparison limits visible; supplied review credits limitations.|No claim that historical channel differences prove a switching saving.|
|3:15–3:45|Western Union search and six provider rows visible: four Cash/two Bank account.|Exact narrated actions between samples remain unchecked.|
|3:49–3:57|Supplied review reports the chosen answer explicitly.|The 3:55 saved frame shows Channels/checklist context; it does not verify the spoken option.|
|4:03–4:11|Supplied review reports the next action; 4:05 frame shows the gap summary.|Context is visible; no independent verbatim next-action check.|
|4:15–4:35|Create HTML control, creation success and download control visible in successive frames.|Button visibility alone does not prove a physical save.|

Twenty-eight saved frames at 5 + 10n seconds (n = 0…27) were re-inspected. No new continuous playback was performed: visuals before 0:05, after 4:35 and transitions between the saved samples are not newly observed. No original audio interval was independently heard here; universal narration/action agreement under R8.1(a) is therefore not certified. Supplied review supports the named user/options, readable supporting numbers, limitations, answer and next action; those are not treated as absent. The [detailed timestamp/provenance checklist](documentation/evidence/final-review/video-checklist.md) records the distinction. Unavailable review capability is not evidence of a defective video.


<!-- source-page: 41 -->

## Appendix. Professor feedback disposition

| Required item | Status and evidence |
| --- | --- |
| R1 Recipient payout | Integrated provider table and HTML carry the published payout method. Case 2.3 now distinguishes the 31 historical cash rows from current provider eligibility. The public provider table and both downloaded files confirm the payout field. |
| R2 Small groups | Integrated ranking and quarterly cautions cover 1–5 eligible quotes, with separate zero-count behavior. Tests exercise the boundary at six and pooled versus quarterly warnings. See Part 4. |
| R3 Same-decision comparison and omitted features | Part 1 uses the World Bank corridor page and the CHIRLA channel workshop, and gives supported reasons for the current flow-data, rating and analytical scope. |
| R4 Selections in screenshots | Part 2 replaces the earlier captures with live screenshots of all five cases and both Lea baskets, with applied selections visible. |
| R5 Original workbook | Recorded 24,149 comparisons passed across the audited groups. Part 3 shows the original source, reproduction command, outputs and side-by-side results. The committed ledger independently reconciled in the extracted release. The original-workbook computation is the recorded R5 archive run. |
| R6 Fault detection | Part 4 maps deliberate calculation failures to the 13 result groups, including the separate quarterly median test. The historical focused run recorded 47 passes. The historical release suite recorded 220 passes; the current presentation candidate recorded 247 passes in 87.33 seconds. |
| R7 Hardening | All five categories have recorded local evidence in Part 4. Part 4 includes measured repair evidence, unresolved publisher limitations and hosted CSV/HTML parity. |
| R8 Decision video | Edison’s final public-release recording and complete audio/action review remain pending. The original approximately 4:44 recording is preserved as historical evidence. A supplied narration/screen review identifies the user and alternatives, chosen option at 3:49–3:57 and next action at 4:03–4:11. Independent visual inspection is distinct from supplied audio/transcript review; a summary of key passages alone does not enumerate every narrated action. The earlier 6:36 recording is historical. |
| R9 Opening readability | Automatic startup and readable headers remain. The deployed release replaces affected numeric grids with standard semantic tables and explicit full-precision current-view CSVs. Public accessibility-tree checks confirm formatted cells; actual screen-reader testing is not claimed. See the local test record, current public evidence and final-live handoff. |
| R10 ZIP portability | Elena’s script ran successfully again from the release archive and verified the bundled prepared input. Part 2 gives the bundled-file command. |

**Optional item — what the supplied implementation and report support**

**O1 Sender payment, rates and amount received.** Recipient payout and historical cost components are available. Sender funding, paired rates and estimated recipient amount remain outside the displayed provider evidence.

**O1 current scope decision (December 4).** Defer the additional payment/rates/proceeds view. Existing payout and cost components remain available; an additional view needs defensible mapping of payment fields, currency/rate units, selected basket and quoted charges, with current terms needed for prospective recipient amounts. This is a current decision, not a claim about the team’s historical rationale.

<!-- source-page: 42 -->

| Optional item | What the supplied implementation and report support |
| --- | --- |
| O2 USD payout currency | Current decision: defer payout-currency classification pending defensible source mapping. Recorded payout method does not identify currency; country or a rate of one is not sufficient on its own. Rate units remain a source question; no classification or correction is claimed implemented. |
| O3 Changing quote composition and pooled reversals | Pooled results describe the combined sample. Elena's case tests composition and start-date sensitivity separately. No built-in composition or reversal diagnostic was found. |
| O4 Negative costs and benchmark anomalies | Integrated negative-total cautions carry through to HTML. A general rate-outlier or negative-margin-only annotation was not established. Retain published values while investigating rate units. |
| O5 Firm concentration | Provider evidence and the IFAD case expose raw names and counts. The integrated app has no parent-company grouping or largest-firm-share result. |
| O6 Score interpretation | Current decision: retain the explanation and defer additional scenario/ceiling UI; the subsequently authorized local publication guard withholds the redundant result under the narrow rule in Section 1.4. Disclosure is zero in the latest-quarter case but varies and can affect ranks in other checked historical selections. That does not eliminate the rubric risk. Browser behavior after typing an out-of-range weight such as 1.5 remains explicitly unverified, not fixed or reproduced. |
| O7 Identical baskets | Lea compares 57 matched quote records separately. The app still displays separate basket runs and marks unavailable costs. |
| O8 Unsurveyed LA communities | Current decision: retain the documented coverage limitation and defer the app notice. The ACS labels include Korea, Iran and Taiwan, but RPW U.S.-origin coverage excludes those corridors. ACS population cannot fill missing price surveys or establish remittance activity or need. No app notice is claimed implemented. |
| O9 Text encoding and video | Subsequently authorized test-only repair: five reads in test_integration.py (three), test_acs_evidence.py (one) and test_mvp_requests.py (one) now explicitly decode UTF-8, matching the unchanged export writer. Fresh candidate 5c4543b: cp1252 5/5, UTF-8 5/5; full suite 220 passed in 92.36 seconds. Assertions/expected values unchanged. Earlier UTF-8-only results remain historical; this is not an export-generation repair or a portability/rubric guarantee. |

The Introduction cites the fresh owner log and separate e09b2d0 public checks. The original approximately4:44 video remains historical and unchanged; Edison’s final live replacement and its continuous audio/action review are pending. The supplied original-video review remains separately credited, not relabeled as review of a new recording.

**Verified execution instructions (Windows PowerShell).** From `prof-build-M2`:

```powershell
$env:PYTHONUTF8 = "1"
uv run pytest -q --basetemp ../../pytest-temp
```

Use a dedicated writable pytest scratch directory. A POSIX shell can set `export PYTHONUTF8=1` before the same command, but no fresh POSIX test run is claimed. The five explicit test encodings are now repaired; fresh candidate/environment/results are recorded in Test-only encoding repair verification below. O3/O4/O5/O7 retain their recorded analysis/open-request scope; these current decisions do not reopen completed fixes.

<!-- source-page: 43 -->

# Appendix A. Main results verification crosswalk

This crosswalk follows the 13 main-result groups in Parts 3 and 4. The [complete R5 verification ledger][ref-111] records the selection, metric, independent value, application or case value, and result for all 24,149 comparisons. Reproduce the original-workbook check with the command and pinned input in Part 3.9.

Default and latest-quarter rows use USA origin, 2025 Q3, USD 200 and Cost &amp; disclosure unless stated. The archived result values are displayed to report precision. For case calculations outside the dashboard, the right column is the recorded case calculation. Part 3.9 explains floating-point and source-component differences.

| Result and selection | Independent | App or case | Ledger locator |
| --- | --- | --- | --- |
| D1. Mexico median (%), eligible, total, flagged | 4.485 / 46 / 46 / 0 | 4.485 / 46 / 46 / 0 | Latest USD 200; corridor.MEX |
| D2. Reference low/high (%) and internal Mexico score | 2.470 / 8.875 / 0.20973198 | 2.470 / 8.875 / 0.20973198 | Latest USD 200; reference.\* and MEX.score |
| E1. Mexico three-survey pooled median (%) and count | 4.610 / 138 | 4.610 / 138 | Mexico latest four calendar quarters |
| E1. Mexico coverage: observed quarters; missing 2025 Q2 | 46 / 46 / 46 / No survey data | 46.0 / 46.0 / 46.0 / No survey data | Calendar coverage; quarterly medians in Part 3.9 |
| E2. Mexico basic and strict profile counts | 43 / 31 | 43 / 31 | E2 case-only basic / strict profiles; IDs and medians |
| E3. Mexico endpoint minus start (percentage points), starting Q4 2023 / Q1, Q3, Q4 2024 | 0.185 / -0.215 / 0.000 / -0.135 | 0.185 / -0.215 / 0.000 / -0.135 | E3 dashboard start sensitivity; full history in separate case group |
| W1. Mexico Internet-only (%) and count | 4.010 / 29 | 4.010 / 29 | Latest USD 200; channel.MEX by access group |
| W1. Mexico Counter-only (%) and count; gap (pp and USD) | 4.600 / 15 / 0.590 / 1.18 | 4.600 / 15 / 0.590 / 1.18 | Latest USD 200; MEX.channel\_gap.\* |
| C1. Mexico provider export rows and median (%) | 46 / 4.485 | 46 / 4.485 | Preserved live provider export; current file parity in Part 4.4 |

<!-- source-page: 44 -->

# Appendix A. Main results verification crosswalk

| Result and selection | Independent | App or case | Ledger locator |
| --- | --- | --- | --- |
| L1. Philippines USD 200 / 500 case medians (%) | 3.960 / 2.860 | 3.960 / 2.860 | Latest USD 200 / USD 500; corridor.PHL |
| L1. Five / two transfers in USD, then gap in USD | 39.60 / 28.60 / 11.00 | 39.60 / 28.60 / 11.00 | L1/L2 case-only schedule illustration |
| L2. Philippines pairs / favor two / ties / favor five; median gap in USD | 57 / 50 / 6 / 1 / 13.10 | 57 / 50 / 6 / 1 / 13.10 | Lea case: supporting paired analysis; named exception separately in L2 |
| I1. Latest-quarter sampled-cost order, first five (same retained internal order) | AFG / CUB / BGD / GUY / ARM | AFG / CUB / BGD / GUY / ARM | Latest USD 200; corridor.rank\_order contains all 42 |
| I2. Afghanistan quote count, recorded provider-name count, missing pickup locations | 6 / 3 / 5 | 6 / 3 / 5 | I2 case-only AFG; CUB, BGD, GUY, ARM also indexed |
| I2. Mexico median fee (USD) and FX margin (%) | 5.695 / 1.60 | 5.695 / 1.60 | Latest USD 200; per-service fee and margin fields also in ledger |
| A1. Mexico ACS variable and community-mode score | B05006\_160E / 0.24430691 | B05006\_160E / 0.24430691 | ACS source, mapping and values; latest USD 200 Community + ACS |
| N1. Mexico negative count / total and lowest (%) | 2 / 46 / -2.44 | 2 / 46 / -2.44 | N1 negative warning; exact service IDs and provider |
| N1. Latest Mexico search count and first ordered service ID | 3 / 1212255417 | 3 / 1212255417 | N1 search Mexico latest and All USA history; ordered\_IDs |

The Q3 2025 provider-level ledger compares record IDs, dates, sender channels, payout methods, published prices and any available cost components. Part 4.4 gives the independent check of the physical CSV and HTML files. Profile matching, schedule illustrations and provider breadth are case analyses whose values are labeled as such above.

<!-- source-page: 45 -->

# Appendix B. Test changes since the MVP

Baseline: [MVP snapshot 8220045][ref-112]. Endpoint: [application source checkout 7dbb343][ref-113] (recorded hosted runtime supported by the supplied log/capture, within their documented scope). The tracked test tree contains 13 MVP files and 29 endpoint files. The comparison found 16 added test files, zero deleted test files, and one modified baseline test file.

| Change | Reason and verification |
| --- | --- |
| Replaced test\_ui\_requires\_update\_and\_blocks\_stale\_export with test\_ui\_initial\_results\_and\_blocks\_stale\_export in tests/test\_dashboard.py. | R9 changes opening behavior to automatic results. The new test checks the default USD 200 saved state and keeps the stale-export checks after controls change. Its export test double forwards the optional arguments used by the current export implementation. |
| Elena portability: removed the Git subprocess fixture from the verifier workflow. | R10 requires the submitted ZIP to run without Git history. The verifier reads the bundled input and checks its pinned hash. tests/test\_elena\_zip\_verification.py covers portability, and Part 4 records the retained and repeated case assertions. |
| CR-04 expectation update recorded in Part 4. | The test expectation follows the documented shared USA-corridor reference. This keeps hidden corridors out of the displayed corridor’s count and median while including them in score normalization. |
| Added regression areas | Recipient payout; small samples; quarterly medians; provider search, sorting and accessible tables; original-source checking and error detection; export and startup; R7 anomalies, numeric transport and saved presentation. |

The 57465d4 and 7dbb343 application trees match except for *streamlit\_app.py*. The diff adds startup commit logging and its call. Data, tests, dependencies and calculation modules in the application tree match byte for byte. [Release-to-recorded-runtime-source diff][ref-114].

**Supplied-report source-suite record:** 220 passed in 78.86s (0:01:18). The original report records a run of the archived source on Windows with Python 3.14.10 and pytest 9.1.1. Command: python -B -X utf8 -m pytest -q -p no:cacheprovider --basetemp &lt;scratch-dir&gt; from *prof-build-M2*.

A separate December 4 check of a Git-free 7dbb343 source extraction recorded 220 passes in 91.30 seconds on Windows/CPython 3.14.7 with PYTHONUTF8=1 and a writable pytest temporary directory. It also repeated the original-workbook download workflow: 24,149 comparisons, zero failures. These are distinct records from the supplied report’s 78.86-second source-suite entry above. Neither test/source-check record independently proves hosted identity; the separate supplied host log/capture now substantiate recorded7dbb343, with their stated timing limits; no expensive suite or source verification was repeated during the earlier 00b1206 document reconstruction. The subsequently authorized test-only repair has its own fresh full-suite result in Test-only encoding repair verification below.

<!-- Original PDF citation targets: retained without substituting repository prose. -->


## Test-only encoding repair verification

The fresh Git-free test-only repair candidate `5c4543b` passed all five affected tests under a confirmed cp1252 default (**5 passed in 13.75 seconds**) and UTF-8 mode (**5 passed in 11.34 seconds**). The full suite then ran once with the README command: **220 passed in 92.36 seconds**. Assertions and expected values are unchanged; only five exported-HTML test reads now specify `encoding='utf-8'`, matching the existing writer. This fixes test decoding, not export generation. Exact commands, environment probes and logs are in [the repair evidence](documentation/evidence/encoding-repair/README.md). The subsequent Markdown/evidence revision preserves the tested application/test tree.

The clean candidate export installed the committed lock into its own fresh virtual environment, started locally, and automatically displayed Mexico/2025 Q3/USD 200 at 4.485% with 46 eligible/46 matching quotes and the existing two-negative/−2.44% caution. Both case-check commands ran from that export; Elena also matched from another working directory. The original-source workbook/download checker and bundled source comparison inputs are unchanged, so the recorded 24,149-comparison official-download run is reused rather than needlessly repeated. A fresh original-workbook run still requires the documented network download; no raw workbook is silently borrowed or bundled.

The latest supplied attributable log records e09b2d0 after the December 4,21:07:02.493UTC server start, as explained in the Introduction. Runtime/data/dependency/test files in this documentation checkout match that release. The five test-reader encoding repairs are already included in it. The conditional score-publication remedy, unvalidated weights and remaining rubric interpretation risk remain explicit.

No independent audio listening was available. Separately supplied review covers the user/alternatives around 0:00–0:22, channel comparison/limits, chosen option 3:49–3:57 and next action 4:03–4:11. The coordinator's independently unchecked audio spans the full approximately 0:00–4:44 recording. In particular, no exhaustive narrated-action log exists for 0:22–3:49, 3:57–4:03 or 4:11–4:44; this does not assert those portions are defective. Existing frame inspection is not relabeled as audio review.

Section4.4 now relies only on the recovered CSV/HTML checks in their actual scopes. The unlocated pair’s exact field-by-field claim was removed from the report’s evidentiary claims; its provenance remains in the internal record. Independent source ledgers continue to support the numerical results.

<!-- Build status and parity checks are recorded in documentation/PDF-HANDOFF.md. -->


[ref-001]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/00-vision.md

[ref-002]: https://remittanceprices.worldbank.org/methodology

[ref-003]: https://api.census.gov/data/2024/acs/acs5/groups/B05006.html

[ref-004]: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

[ref-005]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/README.md

[ref-006]: https://github.com/edijiang0431/project/blob/feature/mvp-change-requests/prof-build-M2/streamlit_app.py

[ref-007]: https://github.com/edijiang0431/project/commit/57465d4a53038c5163b19d8eb3793c6b37fafac8

[ref-008]: https://github.com/edijiang0431/project/commit/7dbb3432b7faeff3dd6fd1c89057fd39c1e3a491

[ref-009]: https://www.chirla.org/what-we-do/programs-initiatives/community-education-outreach/

[ref-010]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/ana/ana-mexico-workshop-final.md

[ref-011]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/elena/elena-remittance-trends-final.md

[ref-012]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/jiayi/Jiayi_Liu_Module11_Individual_Case_CR-14.pdf

[ref-013]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/ana-cash-pickup/ana-mexico-remittance-final.md

[ref-014]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/lea/case-lea-remittance.pdf

[ref-015]: https://www.nclc.org/wp-content/uploads/2023/01/letter-remittances-1-11-23.pdf

[ref-016]: https://www.nclc.org/wp-content/uploads/2023/01/letter-remittances-1-11-23.pdf

[ref-017]: https://www.ifad.org/en/remittances/financing-facility-for-remittances

[ref-018]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/streamlit_app.py

[ref-019]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/elena/elena-remittance-trends-final.md

[ref-020]: https://www.nclc.org/wp-content/uploads/2024/10/Oct-24-Letter-to-the-CFPB-Urging-Remittance-Regulations-Margot-Saunders.pdf

[ref-021]: https://www.nclc.org/wp-content/uploads/2024/10/Oct-24-Letter-to-the-CFPB-Urging-Remittance-Regulations-Margot-Saunders.pdf

[ref-022]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/README.md

[ref-023]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/ana/ana-mexico-workshop-final.md

[ref-024]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/streamlit_app.py

[ref-025]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/streamlit_app.py

[ref-026]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/jiayi/Jiayi_Liu_Module11_Individual_Case_CR-14.pdf

[ref-027]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/src/dashboard_presentation.py

[ref-028]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/data_overview_wb-remittance-prices.md

[ref-029]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/src/calculate_summaries.py

[ref-030]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/src/dashboard_workflow.py

[ref-031]: https://api.census.gov/data/2024/acs/acs5/groups/B05006.html

[ref-032]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/src/acs_evidence.py

[ref-033]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/src/acs_evidence.py

[ref-034]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/src/dashboard_workflow.py

[ref-035]: https://remittanceprices.worldbank.org/corridor/United-States/Mexico

[ref-036]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/elena/elena-remittance-trends-final.md

[ref-037]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/ana/ana-mexico-workshop-final.md

[ref-038]: https://www.consumerfinance.gov/consumer-tools/money-transfers/send-money-abroad-with-more-confidence/

[ref-039]: https://www.westernunion.com/us/en/send-money-to-mexico.html

[ref-040]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/one-shot-prompt.md

[ref-041]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/auxiliary.md

[ref-042]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/inputs/community_relevance.csv

[ref-043]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/inputs/community_relevance.csv

[ref-044]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/change-requests.md

[ref-045]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/one-shot-prompt.md

[ref-046]: https://remittanceprices.worldbank.org/methodology

[ref-047]: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

[ref-048]: https://www.nclc.org/wp-content/uploads/2024/10/Oct-24-Letter-to-the-CFPB-Urging-Remittance-Regulations-Margot-Saunders.pdf

[ref-049]: https://www.nclc.org/wp-content/uploads/2023/01/letter-remittances-1-11-23.pdf

[ref-050]: https://www.nclc.org/wp-content/uploads/2024/10/Oct-24-Letter-to-the-CFPB-Urging-Remittance-Regulations-Margot-Saunders.pdf

[ref-051]: https://www.bbvaresearch.com/en/publicaciones/mexico-record-in-remittances-64745-million-dollars-in-2024-and-dark-spots-for-2025/

[ref-052]: https://remittanceprices.worldbank.org/corridor/United-States/Mexico

[ref-053]: https://remittanceprices.worldbank.org/sites/default/files/2026-04/RPW_main_report_and_annex_Q325.pdf

[ref-054]: https://remittanceprices.worldbank.org/methodology

[ref-055]: https://www.nclc.org/wp-content/uploads/2024/10/Oct-24-Letter-to-the-CFPB-Urging-Remittance-Regulations-Margot-Saunders.pdf

[ref-056]: https://www.nclc.org/wp-content/uploads/2024/10/Oct-24-Letter-to-the-CFPB-Urging-Remittance-Regulations-Margot-Saunders.pdf

[ref-057]: https://www.nclc.org/wp-content/uploads/2023/01/letter-remittances-1-11-23.pdf

[ref-058]: https://remittanceprices.worldbank.org/methodology

[ref-059]: https://www.bbvaresearch.com/en/publicaciones/mexico-record-in-remittances-64745-million-dollars-in-2024-and-dark-spots-for-2025/

[ref-060]: https://remittanceprices.worldbank.org/corridor/United-States/Mexico

[ref-061]: https://remittanceprices.worldbank.org/sites/default/files/2026-04/RPW_main_report_and_annex_Q325.pdf

[ref-062]: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

[ref-063]: https://remittanceprices.worldbank.org/methodology

[ref-064]: https://www.chirla.org/what-we-do/programs-initiatives/community-education-outreach/

[ref-065]: https://remittanceprices.worldbank.org/methodology

[ref-066]: https://www.consumerfinance.gov/consumer-tools/sending-money/

[ref-067]: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

[ref-068]: https://www.consumerfinance.gov/consumer-tools/money-transfers/send-money-abroad-with-more-confidence/

[ref-069]: https://www.consumerfinance.gov/consumer-tools/money-transfers/send-money-abroad-with-more-confidence/

[ref-070]: https://www.westernunion.com/us/en/send-money-to-mexico.html

[ref-071]: https://www.consumerfinance.gov/consumer-tools/money-transfers/send-money-abroad-with-more-confidence/

[ref-072]: https://www.westernunion.com/us/en/send-money-to-mexico.html

[ref-073]: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

[ref-074]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/streamlit_app.py

[ref-075]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/streamlit_app.py

[ref-076]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/src/rendering.py

[ref-077]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_recipient_payout.py

[ref-078]: https://www.consumerfinance.gov/consumer-tools/money-transfers/send-money-abroad-with-more-confidence/

[ref-079]: https://remittanceprices.worldbank.org/methodology

[ref-080]: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

[ref-081]: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

[ref-082]: https://www.ifad.org/en/remittances/financing-facility-for-remittances

[ref-083]: https://remittanceprices.worldbank.org/methodology

[ref-084]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/check_mvp_numbers.py

[ref-085]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/mvp-number-comparisons.csv

[ref-086]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/mvp-number-output.txt

[ref-087]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/mvp-number-summary.json

[ref-088]: https://data.census.gov/table/ACSDT5Y2024.B05006?g=050XX00US06037

[ref-089]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/README.md

[ref-090]: https://datacatalogfiles.worldbank.org/ddh-published/0037898/DR0095523/rpw_dataset_2011_2025_q3.xlsx

[ref-091]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r5-output/closure-6019e2a/README.md

[ref-092]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/hardening-notes.md

[ref-093]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/hardening-notes.md

[ref-094]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r6/README.md

[ref-095]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_recipient_payout.py

[ref-096]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_small_sample_cautions.py

[ref-097]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_part4_provider_search_sort.py

[ref-098]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_pricing_caveats.py

[ref-099]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_export_consistency.py

[ref-100]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_r9_display.py

[ref-101]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/prof-build-M2/tests/test_elena_zip_verification.py

[ref-102]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r7/repairs-README.md

[ref-103]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r7/repairs-output-parity.json

[ref-104]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/hardening-notes.md

[ref-105]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/hardening-notes.md#commands-and-actual-test-results

[ref-106]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r7/repairs-full-suite.txt

[ref-107]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r7/repairs-README.md

[ref-108]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r5-output/closure-6019e2a/archive/original-number-output.txt

[ref-109]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/verification/r5-output/closure-6019e2a/reconciliation.json

[ref-110]: https://github.com/edijiang0431/project/blob/57465d4a53038c5163b19d8eb3793c6b37fafac8/cases/elena/verification/verify_elena_trends.py

[ref-111]: https://github.com/edijiang0431/project/blob/57465d4/verification/r5-output/closure-6019e2a/archive/original-number-comparisons.csv

[ref-112]: https://github.com/edijiang0431/project/commit/82200456fc44746f38ee354ac33142bc0255b023

[ref-113]: https://github.com/edijiang0431/project/commit/7dbb3432b7faeff3dd6fd1c89057fd39c1e3a491

[ref-114]: https://github.com/edijiang0431/project/compare/57465d4...7dbb3432b7faeff3dd6fd1c89057fd39c1e3a491


## Presentation-release addendum — e09b2d0

**Live presentation verified; final media/PDF assembly pending.** The editable sources describe the verified e09b2d0 public release. The existing 50-page validation.pdf and seven-page response-letter.pdf remain unchanged baseline PDFs and are temporarily out of sync with Markdown. Edison is preparing a replacement demo; the original demo.mp4 is preserved. Do not submit this intermediate document set. Regenerate/reconcile/visually inspect both PDFs only after final video information and Markdown are settled; no final ZIP has been created.

**Verified public release:** `e09b2d02bf877b47b347573e9a5191694d59f307`. Fresh default Mexico / 2025 Q3 / USD 200 results appear automatically (4.485%, 46 eligible of 46). Standard semantic cell text, numeric sorting, provider pagination 25 + 21 without overlap, “MoneyGram 2025 Q3” search 3/46, stale-setting export blocking and Update recovery to USD 500 (3.040%, 45/46) were observed. Mexico negative-cost, Cuba four-quote and Nepal 100.33% cautions remain. All-corridor 2017 Q1 retains combined-score publication with varying disclosure. Actual CSVs contain 46 original-order, 46 sorted and 3 filtered rows; complete HTMLs contain 46 Mexico, 4 Cuba, 31 Nepal and 496 all-2017-Q1 rows despite view-only search. Saved-ID/order/cost/payout comparisons report zero failures. See [live evidence](documentation/evidence/deployment-e09b2d0/README.md). This is accessibility-tree/keyboard inspection, not actual screen-reader testing or new original-workbook verification.

Six representative selections preserve all six internal result frames exactly, including order, index, types and full-precision scores, against a disposable e3592d7 export. The prepared fingerprint remains unchanged. The downloaded local Mexico/Cuba/Nepal/2017-Q1 briefings and full/filtered provider CSVs have their actual values, scope and hashes recorded. This is output consistency verification, not a repeated original-source R5 run. Existing source-number and numerical mutation evidence remains attributed to unchanged calculations; publication policy and table routing have separate regressions.

The first full suite found duplicated quarterly caution lists after the table-route change (246 passed, one failed). The implementation was corrected to keep the full grouped caution once beside the chart, retain separate zero-eligible information, and associate all quarterly tables through an explicit reference. The original small-sample regression was preserved. The existing accessibility-table test now additionally asserts the single grouped warning, absence of zero IDs in warnings, separate zero information and explicit table association. The verification record gives actual final results and all commands.

Appendix A numerical score values remain internal formula checks where publication is withheld; the latest-quarter shortlist is a sampled-cost order. All source claims, unresolved publisher conventions and current-price limits remain. Final-live identity and affected screenshot replacements are complete. Edison’s new video, report/letter regeneration and final page reconciliation remain pending. No universal rubric-compliance guarantee is made.


Approved candidate final correct-code test result: **247 passed in 87.33 seconds**, after the recorded quarterly-warning duplication correction. The prior 220-pass encoding/release records are historical, not this run. No original-workbook or numerical mutation replay was needed for unchanged calculations.
