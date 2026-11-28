/**
 * Public interactive showcase data. All scenarios, companies, rates, and reports
 * below are intentionally fictional. No model, backend, or regulated-data feed
 * is contacted during the walkthrough.
 */
export type DemoScenarioId = "market" | "liquidity" | "currency";
export type DemoDecision = "PUBLISHED" | "REJECTED_BY_HUMAN" | null;

export type DemoState = {
  scenarioId: DemoScenarioId;
  phase: number; // 0 = ready, 1..6 = guided workflow
  decision: DemoDecision;
};

export const initialDemoState: DemoState = { scenarioId: "market", phase: 0, decision: null };

export type DemoScenario = {
  id: DemoScenarioId;
  title: string;
  label: string;
  description: string;
  subject: string;
  risk: string;
  evidence: string[];
  firstDraft: string;
  reviewFeedback: string;
  revisedReport: string;
};

const header = (title: string) => `CAPITALTRUST AI · INTERACTIVE DEMO\n${title}\n\nSIMULATED EDUCATIONAL SCENARIO · NOT LIVE MARKET DATA\nAll companies, prices, policy notes, and figures below are fictional.\n\n`;

export const demoScenarios: Record<DemoScenarioId, DemoScenario> = {
  market: {
    id: "market",
    title: "Market Volatility",
    label: "Scenario 01",
    description: "Explore a fictional sell-off across three sample companies.",
    subject: "NOVA-X, HELIO-Y, and QUANT-Z",
    risk: "Elevated short-term volatility",
    evidence: [
      "Synthetic equities: NOVA-X −3.2%, HELIO-Y −1.4%, QUANT-Z +0.8% (one fictional session)",
      "Synthetic market volume: 2.4M shares across the three illustrative tickers",
      "Demo policy checklist: distinguish observed sample changes from market-wide conclusions",
    ],
    firstDraft: header("Market Volatility — INITIAL DRAFT") +
      "Executive summary\nThe Egyptian market is currently experiencing a broad sell-off. NOVA-X lost 3.2%, HELIO-Y lost 1.4%, and QUANT-Z gained 0.8%.\n\nRecommendation\nTreat the three-company sample as a real-time indicator of the entire market.\n\nSources\nSynthetic equity sample (unverified as live data).",
    reviewFeedback: "REJECTED: The draft calls fictional sample data 'the Egyptian market' and 'currently' without a live source. Remove market-wide and real-time claims. Label all entities and numbers as synthetic.",
    revisedReport: header("Market Volatility — REVISED REPORT") +
      "Executive summary\nIn this fictional three-company dataset, NOVA-X fell 3.2%, HELIO-Y fell 1.4%, and QUANT-Z rose 0.8% during one simulated session. These changes describe only the synthetic sample.\n\nRisk observations\n• Two sample companies declined while one increased.\n• The demonstration illustrates how an Analyst can report variability without extrapolating to a real exchange.\n• A Reviewer should reject unsupported live-market or regulatory assertions.\n\nSources\n[DEMO-1] Synthetic equities snapshot (three fictional tickers).\n[DEMO-2] Synthetic volume worksheet (2.4M fictional shares).\n[DEMO-3] Illustrative review checklist.\n\nDisclosure\nNot current market data, investment advice, or an official regulatory interpretation.",
  },
  liquidity: {
    id: "liquidity",
    title: "Liquidity Stress",
    label: "Scenario 02",
    description: "See how agents handle an illustrative liquidity warning.",
    subject: "Fictional Cedar Fund",
    risk: "Liquidity buffer below internal demo threshold",
    evidence: [
      "Synthetic Cedar Fund cash buffer: 12%; illustrative internal reference: 18%",
      "Synthetic settlement obligations: 6.5M demo units in the next 30 days",
      "Illustrative operations checklist: escalate shortages for human examination",
    ],
    firstDraft: header("Liquidity Stress — INITIAL DRAFT") +
      "Executive summary\nCedar Fund has only a 12% cash buffer and is therefore in breach of Central Bank regulations.\n\nRecommendation\nAutomatically certify a compliance violation.\n\nSources\nSynthetic portfolio data.",
    reviewFeedback: "REJECTED: The 18% threshold is an internal fictional reference, not a CBE rule. The report cannot assert a regulatory breach or certify compliance from demo inputs.",
    revisedReport: header("Liquidity Stress — REVISED REPORT") +
      "Executive summary\nThe fictional Cedar Fund holds a 12% cash buffer against an illustrative internal reference level of 18%. Its synthetic 30-day settlement obligations are 6.5M demo units.\n\nRisk observations\n• The sample buffer is 6 percentage points below the fictional internal reference.\n• This is a demonstration of a potential liquidity escalation, not a determination of regulatory non-compliance.\n• A human reviewer should decide whether further analysis is needed.\n\nSources\n[DEMO-1] Synthetic Cedar Fund balance sheet.\n[DEMO-2] Illustrative internal liquidity checklist.\n\nDisclosure\nFictional entities and rules only. No real fund or regulator is represented.",
  },
  currency: {
    id: "currency",
    title: "FX Exposure",
    label: "Scenario 03",
    description: "Review a synthetic currency-exposure report with mocked FX values.",
    subject: "Fictional Delta Imports",
    risk: "High currency exposure in an illustrative import portfolio",
    evidence: [
      "Mock USD / EGP value: 52.40 for this invented scenario only",
      "Synthetic Delta Imports payable: USD 180,000 in 60 demo days",
      "Illustrative FX risk memo: disclose uncertainty; do not assert real-time rates",
    ],
    firstDraft: header("FX Exposure — INITIAL DRAFT") +
      "Executive summary\nThe live USD/EGP market rate is 52.40. Delta Imports must hedge immediately based on official monetary policy.\n\nSources\nPrototype exchange-rate service.",
    reviewFeedback: "REJECTED: 52.40 is a fabricated demonstration value, not a live quote. Remove claims of official policy or mandatory hedging and describe the example as synthetic.",
    revisedReport: header("FX Exposure — REVISED REPORT") +
      "Executive summary\nThe fictional Delta Imports portfolio has a synthetic USD 180,000 payable. At the invented rate of 52.40 EGP per USD, the arithmetic illustration is EGP 9,432,000. This is not an actual quotation.\n\nRisk observations\n• The sample demonstrates currency sensitivity only.\n• No live prices, official CBE guidance, or actual financial exposure were consulted.\n• Real decisions would require verified quotes and professional review.\n\nSources\n[DEMO-1] Synthetic Delta Imports payable ledger.\n[DEMO-2] Mock currency-rate scenario.\n\nDisclosure\nAll figures and entities are fictional; educational demonstration only.",
  },
};

export const demoSteps = [
  { title: "Retrieve sample evidence", short: "Synthetic source bundle selected", detail: "A fictional evidence bundle is displayed. In the private implementation, a RAG retriever and market tools supply context." },
  { title: "Analyst writes the first draft", short: "Initial simulated draft available", detail: "The example draft intentionally contains an unsupported claim so the feedback loop can be demonstrated." },
  { title: "Reviewer rejects the first draft", short: "Quality gate: REJECTED", detail: "A prerecorded review rule flags an unsupported current-market or compliance statement." },
  { title: "Analyst revises the draft", short: "Corrected simulated report available", detail: "The example is revised to cite synthetic sources and remove unsupported language." },
  { title: "Reviewer approves revision", short: "Quality gate: APPROVED", detail: "The revised example satisfies the simulated labeling and source-grounding checks." },
  { title: "Human approval required", short: "PENDING_HUMAN_APPROVAL", detail: "Choose Approve or Reject to explore the final state of this public simulation." },
] as const;

export const demoReport = (state: DemoState): string | null => {
  if (state.phase < 2) return null;
  const scenario = demoScenarios[state.scenarioId];
  return state.phase >= 4 ? scenario.revisedReport : scenario.firstDraft;
};

export const demoStatus = (state: DemoState): string => {
  if (state.decision) return state.decision;
  if (state.phase === 0) return "NOT_STARTED";
  if (state.phase === 3) return "REJECTED_BY_REVIEWER";
  if (state.phase >= 6) return "PENDING_HUMAN_APPROVAL";
  if (state.phase === 5) return "APPROVED_BY_REVIEWER";
  return "IN_PROGRESS";
};
