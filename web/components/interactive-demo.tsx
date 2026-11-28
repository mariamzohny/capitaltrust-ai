"use client";

import {
  ArrowRight, CheckCircle2, CircleAlert, ClipboardCheck, Database,
  FileText, LockKeyhole, Play, RefreshCcw, ShieldCheck, Sparkles, X,
} from "lucide-react";
import {
  demoReport, demoScenarios, demoStatus, demoSteps,
  type DemoScenarioId, type DemoState,
} from "@/lib/demo-data";

type Props = {
  value: DemoState;
  onChange: (next: DemoState) => void;
  onOpenReport: () => void;
};

export function InteractiveDemo({ value, onChange, onOpenReport }: Props) {
  const scenario = demoScenarios[value.scenarioId];
  const running = value.phase > 0;
  const finished = value.decision !== null;
  const awaitingHuman = value.phase === 6 && !finished;
  const report = demoReport(value);
  const currentStep = value.phase > 0 ? demoSteps[value.phase - 1] : null;
  const setScenario = (id: DemoScenarioId) => onChange({ scenarioId: id, phase: 0, decision: null });
  const start = () => onChange({ ...value, phase: 1, decision: null });
  const advance = () => onChange({ ...value, phase: Math.min(6, value.phase + 1) });
  const choose = (decision: "PUBLISHED" | "REJECTED_BY_HUMAN") => onChange({ ...value, decision });
  const reset = () => onChange({ ...value, phase: 0, decision: null });

  return <div className="demo-layout">
    <div className="demo-notice" role="note">
      <span className="demo-notice-icon"><Sparkles size={18}/></span>
      <div><strong>Public Interactive Simulation — no live AI calls</strong><p>All scenarios, companies, numbers, reports, and decisions in this walkthrough are synthetic or scripted. It demonstrates the flow of the real private LangGraph system; it does not run Groq, RAG, or an API.</p></div>
      <span className="demo-flag">SIMULATED</span>
    </div>

    <div className="demo-columns">
      <section className="panel demo-input-panel" aria-label="Choose a demo scenario">
        <div className="panel-title"><div><h3>01 / Choose a scenario</h3><p className="panel-sub">Three fictional financial cases to explore</p></div><Database size={17} color="var(--mint)"/></div>
        <div className="demo-scenarios">
          {(Object.keys(demoScenarios) as DemoScenarioId[]).map(id => {
            const item = demoScenarios[id];
            return <button type="button" key={id} className={`demo-scenario ${id===value.scenarioId?"selected":""}`} onClick={()=>setScenario(id)} aria-pressed={id===value.scenarioId}>
              <span className="demo-scenario-content"><span className="demo-scenario-label">{item.label}</span><strong>{item.title}</strong><span>{item.description}</span></span>
              <span className="demo-scenario-check">{id===value.scenarioId?<CheckCircle2 size={18}/>:<span className="demo-radio"/>}</span>
            </button>;
          })}
        </div>
        <div className="demo-action-area">
          <div className="demo-small-label">CURRENT SIMULATED STATE</div>
          <div className="demo-state-title"><span className={`demo-state-dot ${finished?"done":running?"running":""}`}/>{demoStatus(value)}</div>
          <div className="demo-progress"><div style={{width:`${Math.round(Math.min(value.phase,6)/6*100)}%`}}/></div>
          <p className="demo-progress-caption">{value.phase === 0 ? "Select a scenario and begin" : `Step ${value.phase} of 6${finished ? " · Human decision recorded locally" : ""}`}</p>
          <div className="controls">
            {!running && <button type="button" className="primary" onClick={start}><Play size={15}/> Start interactive demo</button>}
            {running && value.phase < 6 && <button type="button" className="primary" onClick={advance}>Next workflow step <ArrowRight size={15}/></button>}
            {running && <button type="button" className="secondary" onClick={reset}><RefreshCcw size={14}/> Restart</button>}
          </div>
          {awaitingHuman && <div className="demo-approval" role="group" aria-label="Choose simulated human decision">
            <div className="demo-approval-head"><LockKeyhole size={17}/><strong>Human-in-the-loop decision</strong></div>
            <p>Try both outcomes using the buttons below. These buttons only change this browser&apos;s demo state; they do not publish anything.</p>
            <div className="controls"><button type="button" className="primary" onClick={()=>choose("PUBLISHED")}><CheckCircle2 size={15}/> Approve demo</button><button type="button" className="secondary" onClick={()=>choose("REJECTED_BY_HUMAN")}><X size={15}/> Reject demo</button></div>
          </div>}
          {finished && <div className="demo-result" role="status"><ClipboardCheck size={19}/><div><strong>{value.decision === "PUBLISHED" ? "Simulated report approved" : "Simulated report rejected"}</strong><p>Local interactive outcome only. No external publication or persistent checkpoint was created.</p></div></div>}
        </div>
      </section>

      <section className="panel demo-timeline-panel" aria-label="Interactive agent timeline">
        <div className="panel-title"><div><h3>02 / Evaluator–Optimizer journey</h3><p className="panel-sub">Walk through the steps of the private architecture</p></div><ShieldCheck size={18} color="var(--mint)"/></div>
        <ol className="demo-timeline">
          {demoSteps.map((step,index)=>{
            const stepNumber = index+1;
            const reached = value.phase>=stepNumber;
            const active = value.phase===stepNumber && !finished;
            const rejected = stepNumber===3;
            return <li key={stepNumber} className={`demo-timeline-item ${reached?"reached":""} ${active?"active":""}`}>
              <div className={`demo-timeline-number ${reached?"reached":""}`}>{reached?<CheckCircle2 size={18}/>:stepNumber}</div>
              <div className="demo-timeline-copy"><div className="demo-timeline-heading"><strong>{step.title}</strong>{active&&<span className="demo-current">CURRENT</span>}</div><p>{step.detail}</p>{active&&<div className={`demo-inline-result ${rejected?"warning":""}`}>{rejected?<CircleAlert size={13}/>:<CheckCircle2 size={13}/>} {step.short}</div>}</div>
            </li>;
          })}
        </ol>
      </section>
    </div>

    <div className="demo-columns demo-results-row">
      <section className="panel">
        <div className="panel-title"><div><h3>03 / Synthetic evidence</h3><p className="panel-sub">Fictional data used in this simulation only</p></div><Database size={17} color="var(--mint)"/></div>
        <div className="demo-dataset-heading"><strong>{scenario.subject}</strong><span className="pill warn">DEMO DATA</span></div>
        {running ? <ul className="demo-evidence">{scenario.evidence.map((source,index)=><li key={source}><span className="demo-evidence-num">0{index+1}</span>{source}</li>)}</ul> : <div className="demo-placeholder">Press <strong>Start interactive demo</strong> to reveal the example evidence sources.</div>}
        <div className="demo-risk"><span>Example risk theme</span><strong>{scenario.risk}</strong></div>
      </section>
      <section className="panel">
        <div className="panel-title"><div><h3>04 / Reviewer decision</h3><p className="panel-sub">Scripted feedback demonstrates the reject → revise loop</p></div><ShieldCheck size={17} color="var(--mint)"/></div>
        {value.phase<3 ? <div className="demo-placeholder">A reviewer result will appear at step 3.</div> : <div className="demo-review-content"><span className="demo-rejected-tag"><CircleAlert size={13}/> INITIAL DRAFT REJECTED</span><p>{scenario.reviewFeedback}</p>{value.phase>=5&&<div className="demo-approved-box"><CheckCircle2 size={17}/><div><strong>Revised report approved — simulated</strong><span>Unsupported statements removed; sources explicitly labeled as synthetic.</span></div></div>}</div>}
      </section>
    </div>

    <section className="panel demo-report-panel">
      <div className="panel-title"><div><h3>05 / Generated report preview</h3><p className="panel-sub">Illustrative drafts are prewritten, not generated by a model in this demo</p></div>{report&&<span className="pill warn"><FileText size={13}/>{value.phase>=4?"REVISED · SIMULATED":"DRAFT · SIMULATED"}</span>}</div>
      {report ? <><div className="report-paper demo-report-paper">{report}</div><div className="controls" style={{marginTop:14}}><button className="secondary" type="button" onClick={onOpenReport}>View in Report Center <ArrowRight size={14}/></button></div></> : <div className="empty"><FileText size={30}/><b>No simulated report yet</b><span>Proceed to the Analyst step to see the initial draft, then use the Reviewer feedback to see the revised version.</span></div>}
    </section>
    {currentStep&&<p className="demo-bottom-note">Selected stage: <strong>{currentStep.title}</strong> · Browser-only simulation · No API credentials or private information required</p>}
  </div>;
}
