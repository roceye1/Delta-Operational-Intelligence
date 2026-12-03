# GFAM | Delta Business Analysis Improvement Case

**Author:** Aamir Sohaib  
**Status:** Completed portfolio proposal; operational implementation and stakeholder validation have not occurred.  
**Evidence:** 2025 BTS-derived operational reporting, executed EDA notebook, consolidated FY2021–2025 financial reporting, and independently checked retrospective ML prediction exports.  
**Independence:** This project is not affiliated with or endorsed by Delta Air Lines.

## 1. Decision and business problem

Recommend a limited, human-reviewed pilot of earlier disruption assessment for flights serving LGA, with network-wide retrospective benchmarking. Prioritize sufficiently large airport/route/time groups using both delay volume and rates. The pilot is a proposal, not an implemented Delta process or an assertion that LGA caused inbound delays.

LGA combines 18,554 delayed eligible arrivals with a 23.46% destination delay rate, compared with 19.44% for the analyzed network. Its September and December rates were 13.37% and 34.55%, respectively. These are descriptive differences, not seasonally adjusted causal effects. ATL has greater absolute exposure (46,481 delayed arrivals), but its 16.93% rate is below the network average; volume alone is not sufficient to select a poor-performing location.

The process problem is a proposed decision-support gap: retrospective reporting can identify disruption patterns, but does not itself establish a controlled workflow for reviewing a prospective risk queue, recording actions, and measuring incremental benefit. Delta's actual internal workflow has not been observed.

**Business objective:** Determine whether a capacity-limited, human-reviewed risk queue can improve identification of actionable disruption exposure and support measurable operational decisions without increasing cancellations, workload, or unsafe operational pressure.

## 2. Evidence and population reconciliation

| Population / measure | Value | Verification boundary |
|---|---:|---|
| Original Delta-marketed domestic records | 1,626,898 | Existing reporting exports reconcile |
| Descriptive eligible arrivals | 1,600,753 | Not cancelled/diverted; valid arrival delay |
| Descriptive delayed arrivals | 311,211 | Arrival delay ≥15 minutes |
| EDA eligible flights | 1,600,752 | Executed notebook additionally excludes non-positive scheduled duration |
| EDA delayed arrivals | 311,210 | One excluded invalid-duration record was delayed |
| Late departures in recovery analysis | 299,006 | Sum of five distance-band counts in executed EDA output |
| Recovered late departures | 52,374 | Sum of five distance-band recovered counts |
| Recovery success rate | 17.52% | 52,374 / 299,006; arrival delay <15 after departure delay ≥15 |
| Eligible ML population | 1,600,744 | Final notebook requires completed flights with valid arrival delay, valid schedule fields, scheduled duration ≥30 minutes and positive distance |
| Verified exported test population | 258,903 | November–December 2025; row-level outcomes and confusion indicators reconcile |
| True positives / false positives | 15,880 / 29,571 | Recomputed from exported prediction rows |
| False negatives / true negatives | 41,964 / 171,488 | Recomputed from exported prediction rows |
| Precision / recall | 34.94% / 27.45% | Recomputed from counts |
| F1 / alert rate | 0.3075 / 17.56% | Recomputed from counts |
| Actual test delay rate | 22.34% | 57,844 / 258,903 |
| Missed share of actual test delays | 72.55% | 41,964 / 57,844 |
| ROC-AUC / average precision | 0.6373 / 0.3196 | Independently recomputed from probabilities rounded to eight decimals; agrees within export precision |

The ML model is **LightGBM Advanced Tuned**, described as a retrospective risk-prioritization prototype. The proposed cutoff is 60 minutes before scheduled departure; historical schedule snapshots at that time remain unverified. The final notebook uses January–August for training, September for model selection, October 1–15 for calibration, October 16–31 for threshold selection, and November–December for retrospective testing. Earlier full-year EDA and validation experiments limit holdout independence. Departure-delay and recovery information belongs to retrospective outcome analysis and must not become a pre-departure predictor.

Sources: [executed EDA](../notebooks/01_exploration.ipynb), [monthly operations](../powerBI/vw_monthly_operations.csv), [airport-month operations](../powerBI/vw_airport_monthly_operations.csv), [reporting SQL](../sql/04_powerbi_views.sql), and [report identity audit](powerbi_consolidation_audit.md).

## 3. Stakeholders and proposed governance

All roles below are hypothetical stakeholder roles. No interviews, approvals, or organizational commitments are claimed.

| Role | Interest / power | Information and engagement |
|---|---|---|
| Pilot sponsor / operations leadership | High / high | Scope, service reliability, guardrails; approve pilot gates |
| Airport operations lead | High / high | Actionable queue, constraints, workload; co-design review workflow |
| Network planning / operations control | High / high | Route/schedule dependencies; validate intervention feasibility |
| Flight operations / safety representative | High / high | Operational constraints; reject unsafe or unauthorized actions |
| Data science lead | High / medium | Feature provenance, model behavior, drift and scoring integrity |
| BI / data engineering lead | High / medium | Stable definitions, refresh lineage, report behavior |
| Finance / FP&A | Medium / high | Incremental costs, auditable benefit attribution, scenario assumptions |
| Business analyst / change lead | High / medium | Requirements, process design, adoption and issue resolution |
| Front-line reviewers | High / medium | Clear instructions, manageable review capacity and feedback |

### Proposed RACI

R = responsible; A = accountable; C = consulted; I = informed. Each activity has one accountable role.

| Activity | Sponsor | Ops lead | DS lead | BI lead | Finance | BA / change | Safety |
|---|---|---|---|---|---|---|---|
| Scope and pilot gate approval | A | R | C | I | C | R | C |
| Source and scoring validation | I | C | A/R | R | I | C | C |
| Review queue and action approval | I | A/R | C | I | I | C | C |
| Operational safety controls | I | R | C | I | I | C | A |
| KPI reporting and reconciliation | I | C | C | A/R | C | R | I |
| Benefit evaluation | A | C | C | R | R | C | I |
| Training and adoption | I | A | C | C | I | R | C |
| Go / revise / stop decision | A | R | C | C | C | R | C |

## 4. AS-IS process — illustrative analytical baseline

This map represents the portfolio's available analytical workflow, not verified Delta procedures.

```mermaid
flowchart TD
 A["Historical public data"] --> B["Clean and validate"]
 B --> C["Monthly SQL and Power BI reporting"]
 C --> D["Analyst investigates hotspots"]
 D --> E["Management review hypothesis"]
 E --> F["No observed intervention log or counterfactual"]
```

Inputs are historical flight outcomes, reported delay-attribution minutes, financial statements and fuel benchmarks. Outputs are performance indicators and investigation priorities. The public data does not expose real-time aircraft/crew constraints, action authority, marginal disruption costs, or an operational decision log.

## 5. TO-BE process — proposed pilot

```mermaid
flowchart TD
 A["Validate scoring inputs and freshness"] --> B{"Data and model checks pass?"}
 B -->|No| C["Suspend model queue; use established review"]
 B -->|Yes| D["Rank risk within agreed capacity"]
 D --> E{"Reviewer finds an actionable case?"}
 E -->|No| F["Record reason and monitor"]
 E -->|Yes| G["Authorized operations team assesses action"]
 G --> H["Log action, effort and outcome"]
 F --> H
 H --> I["Compare outcomes and guardrails"]
 I --> J{"Pilot gate"}
 J -->|Pass| K["Sponsor considers limited expansion"]
 J -->|Fail| L["Revise or stop"]
```

The model informs review priority. It does not dispatch aircraft, alter safety decisions, cancel flights, or replace operations control.

## 6. Gap and root-cause assessment

| Gap / observed pattern | Hypothesis | Evidence needed | Proposed response |
|---|---|---|---|
| LGA delay-rate and seasonal exposure | Time/route mix, capacity or upstream disruption may contribute | Stratified routes, departure times, comparable periods, operational review | Select a narrow pilot cohort and compare like-for-like groups |
| Carrier and Late Aircraft jointly account for 71.66% of attributed minutes | Aircraft rotations or controllable process constraints may matter | Rotation, turnaround, staffing and action logs | Investigate with operations; do not equate attribution with root cause |
| Recovery depends strongly on initial delay severity | Late intervention may offer less opportunity | Time-stamped decisions and actionability assessments | Test earlier review and record reasons for non-action |
| Most actual test delays are missed | Current features and ranking have limited discrimination | Score distributions, subgroup recall, drift, feature provenance | Retain normal monitoring and assess missed-delay cohorts |
| Test probabilities underestimate delay frequency | Mean predicted risk is 15.81% versus 22.34% observed; verified Brier score 0.1713 | Prospective calibration by period and subgroup | Keep probabilities labeled as model estimates; assess future calibration without retuning on the test set |
| No observed action-cost-benefit linkage | Financial impact cannot be inferred from consolidated expenses | Incremental case-level costs and controlled outcome comparison | Use scenarios only until measured evidence exists |

No verified operational root cause has been established. Weather, congestion, staffing, rotations and scheduling are investigation hypotheses. A Five Whys workshop should begin only after an operations-supported failure case is available; it must not invent interview evidence.

## 7. Requirements, MoSCoW and traceability

These are proposed portfolio requirements, not approved Delta requirements.

| ID / type | Requirement | MoSCoW | Acceptance criterion / evidence | Proposed owner |
|---|---|---|---|---|
| BR-01 Business | Define pilot cohort, decision time and capacity before launch | Must | Signed pilot specification names airport, routes, period, K reviews/shift and decision authority | Sponsor / Ops |
| DR-01 Data | Preserve population lineage and exclusions | Must | Reconcile original, descriptive, EDA, train, validation and test counts with reason-coded exclusions | DS / BI |
| FR-01 Functional | Score only information available at the decision cutoff | Must | Feature allowlist and timestamp audit exclude actual outcomes and future information | DS |
| FR-02 Functional | Prioritize within approved reviewer capacity | Must | Queue never exceeds agreed K per shift; all overflow and overrides logged | Ops / DS |
| FR-03 Functional | Record every reviewed case and action decision | Must | Every reviewed row has model version, decision time, reviewer role, action/reason and effort | Ops / BI |
| FR-04 Functional | Report classification outcomes and model limitations | Must | Exact confusion reconciliation and metric checks pass from exported scores; remaining reproduction and independence limits are explicit | DS / BI |
| FR-05 Functional | Separate descriptive, test-summary and scenario filters | Must | Date/airport selections do not misleadingly alter fixed test summaries or global risk-band rates | BI |
| NFR-01 Reliability | Fail safely on invalid/stale inputs | Must | Missing required fields, unknown schema or failed freshness checks suspend the model queue | BI / DS |
| NFR-02 Reproducibility | Reproduce scores from frozen inputs and a versioned model | Must | Clean-environment scoring reproduces the recorded row IDs, probabilities and classifications within documented tolerance | DS |
| NFR-03 Accessibility | Provide readable, consistent reporting | Must | No clipping/overlap; counts and rates labeled; risk conveyed through text as well as color | BI / BA |
| NFR-04 Governance | Preserve access and operational authority boundaries | Must | No public exposure or autonomous operational action introduced by the pilot | Sponsor / Safety |
| FR-06 Explainability | Present validated SHAP output with correct units | Should | Feature order, background population, class, output space and sampling are documented; no causal wording | DS |
| FR-07 Monitoring | Compare seasonal and subgroup performance | Should | Monthly metrics include counts, prevalence, precision, recall, calibration and flagged volume | DS / BI |
| FR-08 Recovery | Report recovery by initial severity and distance | Should | Recovery numerator and late-departure denominator reconcile with eligible EDA records | BI |
| FR-09 Scenario | Provide editable financial assumptions | Could | Every result recomputes from disclosed costs, capacity, actionability and assumed efficacy | Finance / BI |
| OOS-01 Scope | Production dispatch integration or proven savings claims | Won't in this phase | Portfolio labels remain retrospective; pilot outcomes are not represented as achieved | Sponsor |

## 8. KPI framework and acceptance gates

| KPI | Definition / denominator | Baseline | Proposed decision use |
|---|---|---|---|
| Arrival delay rate | Arrivals ≥15 minutes late / eligible completed arrivals | Network 19.44%; LGA 23.46% in 2025 | Operational outcome; compare aligned cohorts |
| Cancellation / diversion rates | Cancelled or diverted / all flights; separately measured | 1.36% / 0.24% network | Guardrails against apparent improvement through exclusions |
| Recovery success | Departures ≥15 minutes late arriving <15 minutes late / eligible departures ≥15 minutes late | 17.52% in EDA | Retrospective resilience; not causal intervention efficacy |
| Precision / recall | TP/(TP+FP); TP/(TP+FN) | 34.94% / 27.45% verified exported test counts | Review yield and missed-delay exposure |
| Alert rate | Flagged flights / scored flights | 17.56% verified exported test counts | Workload proxy, not approved intervention capacity |
| Precision at capacity K | True delayed outcomes among top-K / K | Not established | Evaluate realistic fixed review capacity |
| Review coverage | Reviewed alerts / alerts offered to reviewers | Not established | Adoption and workload |
| Actionability | Cases with a feasible authorized action / reviewed cases | Not established | Distinguish a correct prediction from an actionable case |
| Decision latency | Review completion time minus queue creation time | Not established | Feasibility within operational lead time |
| Calibration / Brier score | Predicted probabilities vs binary outcomes | Verified exported Brier score 0.1713; test mean risk 15.81% versus 22.34% observed | Probability reliability and seasonal monitoring |
| Incremental net benefit | Attributable avoided marginal cost less review, action and platform costs | Not measured | Finance-led pilot evaluation |

No untested delay-reduction target is presented as evidence-backed. Before launch, the sponsor must choose the smallest worthwhile effect, maximum acceptable workload, service guardrails and minimum sample size. A statistician should design the measurement around clustering by route/day and seasonal variation.

**Release acceptance:** population lineage, source artifacts, scoring reproduction, DAX reconciliation, accessibility review, and source-status labeling pass. Export-level population, probability metrics and aggregate checks pass. Full fitted-model replay now passes for all 258,903 rows in a documented modern environment with a legacy warning-class adapter; the original environment was not recreated. Historical schedule availability and prospective validation remain open.

**Pilot launch acceptance:** named operations authority, approved K, training, action log, data-failure fallback and pre-registered evaluation plan are present.

**Expansion acceptance:** a prospectively defined analysis demonstrates a meaningful benefit with uncertainty reported, no material guardrail deterioration, and finance-validated incremental costs. Otherwise revise or stop.

## 9. Intervention strategy and pilot roadmap

| Stage | Illustrative duration | Deliverables and gate |
|---|---|---|
| 0 — Evidence and design | Weeks 1–2 | Verify final ML files, feature availability, calibration and split provenance; agree cohort, K and authority |
| 1 — Shadow operation | Weeks 3–4 | Generate a queue without operational changes; measure precision at K, missing data, reviewer burden and actionability |
| 2 — Controlled pilot | Weeks 5–8 | Test only authorized interventions with a pre-specified comparison; capture actions, costs, outcomes and spillovers |
| 3 — Evaluation | Weeks 9–10 | Analyze effect and confidence intervals, seasonal/subgroup results, guardrails and net benefit |
| 4 — Decision | After evaluation | Sponsor decides stop, revise or limited expansion; maintain rollback and monitoring |

Durations are planning assumptions. They are not committed delivery dates or a claim that ten weeks is statistically sufficient.

Candidate interventions include earlier coordination review, targeted turnaround-risk investigation, and improved handoff visibility. Operational specialists must establish feasibility. There is no proposal to pressure crews to recover time, bypass safety controls, or treat all flagged flights as intervention candidates.

Prefer randomization within operationally feasible units; otherwise document a justified matched comparison or difference-in-differences design, its assumptions, spillovers and residual confounding. The historical model evaluation is not evidence that an intervention reduces delays.

## 10. Financial scenario analysis — hypothetical only

The consolidated financial statements provide context, not a per-flight cost allocation. The following scenarios are illustrative arithmetic and are not Delta cost estimates, a forecast, or demonstrated savings.

For 1,000 reviewed alerts, let:
- p = 15,880 / 45,451 = 0.34938725 (historical verified exported test precision).
- a = assumed fraction of true-positive cases with a feasible intervention.
- e = assumed effectiveness among actionable true-positive cases.
- c = assumed avoidable marginal cost per prevented delayed flight.
- Review cost = assumed $5 per reviewed alert; fixed pilot cost = assumed $1,000.

Expected prevented delays = 1,000 × p × a × e.  
Gross benefit = expected prevented delays × c.  
Net benefit = gross benefit − $5,000 − $1,000.  
Break-even c = $6,000 / expected prevented delays.

| Scenario | a | e | Assumed c | Expected prevented delays | Gross benefit | Net benefit |
|---|---:|---:|---:|---:|---:|---:|
| Conservative | 25% | 10% | $100 | 8.73 | $873 | −$5,127 |
| Central | 50% | 20% | $150 | 34.94 | $5,241 | −$759 |
| Optimistic | 75% | 30% | $200 | 78.61 | $15,722 | $9,722 |

The historical precision is not guaranteed for the pilot, LGA, future periods, or a top-K queue. All other inputs are invented scenario assumptions. Action costs beyond the assumed review and fixed costs would reduce net benefit further. Delay-minute and delayed-flight benefits must not be added without checking overlap. Do not infer actual operating margin improvement from this table.

## 11. Risk register

| Risk | Likelihood / impact | Mitigation and owner |
|---|---|---|
| Seasonal and future-year distribution shift | High / high | Shadow testing and monthly evaluation; DS |
| Missed delays create false confidence | High / high | Retain established monitoring; disclose 72.55% missed test delays; Ops |
| False positives overload reviewers | High / medium | K cap, precision-at-K and workload monitoring; Ops |
| Score miscalibration | Observed / high | Test probabilities underestimate delay frequency; validate and monitor future calibration before probability-based decisions; DS |
| Leakage or unavailable historical schedule features | Medium / high | Timestamp provenance and allowlist audit; DS |
| Survivor bias from completed-flight eligibility | High / high | Monitor cancellations/diversions separately; BI |
| Root-cause attribution overreach | Medium / high | Treat associations and SHAP as non-causal; BA |
| Unsupported financial benefit claim | Medium / high | Clearly labeled scenarios; independent marginal-cost evidence; Finance |
| Stakeholder or action-log non-adoption | Medium / medium | Co-design, role training and feedback; BA / Ops |
| Report duplication or model dependency breakage | Medium / high | Canonical report IDs, dependency audit and versioned documentation; BI |

## 12. Change management and recommendation

Co-design a reviewer playbook with operations and safety representatives. Provide role-based training on false positives, missed delays, conditional eligibility, overrides and escalation. Use short shadow-stage feedback reviews and a versioned decision log. The BA owns requirement changes; the sponsor owns scope and funding; DS owns model versions; BI owns published definitions.

The appropriate recommendation is **a gated feasibility pilot**, conditional on completing source verification and operational design. It is not a production deployment recommendation. No operational intervention, causal improvement, or financial savings has been demonstrated by this independent portfolio project.

## Supporting documentation

[Project charter](project_charter.md) · [Methodology](methodology.md) · [Data dictionary](data_dictionary.md) · [Validation report](validation_report.md) · [Power BI documentation](../powerBI/POWER_BI_TECHNICAL_DOCUMENTATION.md)


## Verified ML evidence update — December 2, 2026

Status: updated portfolio proposal. No operational pilot has been implemented.

The completed notebook and prediction exports are now available. Export verification was rerun successfully across all 258,903 test rows, confusion indicators, five reporting aggregations and risk segments. A separate full fitted-model replay now establishes saved-score parity within 5.1e-9, with zero flag/risk-band mismatches. It does not establish pristine holdout independence.

### Decision-relevant findings

- Alerts identify 34.94% delayed outcomes compared with 22.34% across the test population: 1.56 times the network test delay frequency. This is retrospective concentration, not intervention effectiveness.
- The queue misses 41,964 of 57,844 delays (72.55%). Maintain broader operational monitoring.
- 27 of 61 days exceed the hypothetical 20% daily alert share. The maximum is 28.64% on 2025-12-21. A validation constraint on average alert rate is not a daily capacity guarantee.
- Mean predicted probability is 15.81% versus 22.34% observed, a 6.54 percentage-point shortfall. Do not translate probabilities directly into expected savings.
- The Critical tier has a 40.73% observed delay rate; High 33.39%, Medium 25.70%, Low 15.27%. Labels are validation-derived model bands, not independently approved operating categories.

### Monthly monitoring

| Test month | Flights | Observed delay rate | Mean predicted risk | Alert rate | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| 2025-11 | 128,565 | 17.78% | 15.32% | 17.00% | 29.02% | 27.75% |
| 2025-12 | 130,338 | 26.84% | 16.29% | 18.10% | 40.43% | 27.26% |

### LGA proposal boundary

The existing LGA pilot proposal remains an investigation priority from descriptive analysis. The separate `outputs/results/phase3/lga_destination_monitoring.csv` reports the destination-LGA retrospective test cohort. Network-wide precision must not be presented as LGA precision. No pilot location has operational approval.

### Next acceptance evidence

1. Reproduce serialized-model scoring in a compatible environment using frozen raw schedules. The current review did not load the model binary.
2. Audit input availability at the proposed cutoff and validate on an independent future-year period.
3. Define an actual K-per-shift queue, deterministic tie handling, overflow logging and prospective evaluation before capacity claims.
4. Enhance the existing fourth Power BI summary page with flight-level data and validate slicer behavior against the supplied cohort baselines. The existing summary metrics reconcile and its verification note has been saved.
5. Keep all financial assumptions and operational stakeholder commitments explicitly hypothetical until independently established.

Source files: [verification](../outputs/results/independent_export_verification.json), [model metadata](../outputs/model/model_metadata.json), [monthly monitoring](../outputs/results/phase3/monthly_monitoring.csv), [daily workload](../outputs/results/phase3/daily_workload.csv), and [Power BI build guide](../powerBI/ml_page/BUILD_GUIDE.md).
