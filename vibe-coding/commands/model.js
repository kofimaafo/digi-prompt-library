const commands=[
 {
  "name": "/BUILD",
  "purpose": "Turn an idea into requirements",
  "steps": [
   "Name the primary user, the problem and one journey worth building first.",
   "Separate must-haves from later requests. Give each must-have an observable acceptance check.",
   "Return a one-page requirements brief with exclusions, assumptions and open decisions; do not implement yet."
  ]
 },
 {
  "name": "/DEBUG",
  "purpose": "Diagnose an ordinary software error",
  "steps": [
   "Separate the observed symptom from the intended result using a synthetic local fixture.",
   "Rank two plausible causes and propose one observation that would distinguish them.",
   "Suggest the smallest correction and a regression check. Do not claim checks ran without output."
  ]
 },
 {
  "name": "/REFACTOR",
  "purpose": "Improve code without changing behaviour",
  "steps": [
   "Map callers and describe the observable contract of the supplied code.",
   "Choose one structural improvement; preserve public names unless migration is approved.",
   "Show a small diff, before-and-after examples, and tests that demonstrate equivalent behaviour."
  ]
 },
 {
  "name": "/AUDIT",
  "purpose": "Review the application against its promises",
  "steps": [
   "Trace one important user journey against its acceptance criteria using supplied artefacts.",
   "Record evidence, impact and uncertainty for gaps in correctness, accessibility and maintainability.",
   "Return a prioritised findings table with an owner, next check and release blockers."
  ]
 },
 {
  "name": "/SECURE",
  "purpose": "Review safeguards in supplied source and design",
  "steps": [
   "Map sensitive data, access roles, retention and trust boundaries using only redacted artefacts.",
   "Compare declared safeguards with the supplied code or configuration. No active probing, exploit examples or attack reproduction.",
   "Return evidence-backed defensive changes, owners and safe configuration verification steps."
  ]
 },
 {
  "name": "/TEST",
  "purpose": "Generate and run supported local checks",
  "steps": [
   "Translate the named behaviours into ordinary, boundary and failure cases using synthetic fixtures.",
   "Run only supported, approved local project tests if execution is available. Do not contact live systems or install dependencies.",
   "Report actual commands, output and skipped checks separately; otherwise give a clearly unexecuted plan."
  ]
 },
 {
  "name": "/OPTIMISE",
  "purpose": "Improve performance with measurements",
  "steps": [
   "Choose a representative workload and identify the user-visible delay or resource cost.",
   "Specify a baseline protocol and compare a single proposed change under matching conditions.",
   "Report measurements, uncertainty, trade-offs and a regression budget; do not fabricate timings."
  ]
 },
 {
  "name": "/REDESIGN",
  "purpose": "Improve a user interface",
  "steps": [
   "Walk through the current task using keyboard and small-screen assumptions.",
   "Sketch a revised flow with visible labels, focus order, empty states and recovery messaging.",
   "Return a before-and-after comparison and a usability task that could disprove the proposed improvement."
  ]
 },
 {
  "name": "/DEPLOY",
  "purpose": "Prepare a release runbook",
  "steps": [
   "Identify target environment, build artefact, configuration names and approval owner without revealing values.",
   "Order preflight checks, release steps, smoke checks and rollback triggers.",
   "Produce instructions only; never publish, change DNS or run production commands."
  ]
 },
 {
  "name": "/MIGRATE",
  "purpose": "Plan a reversible technology migration",
  "steps": [
   "Inventory affected data, consumers and agreements that must stay compatible.",
   "Sequence a synthetic rehearsal, additive changes, reconciliation and cutover checkpoints.",
   "Define rollback boundaries, backup evidence and human approval for any destructive operation. Do not run the migration."
  ]
 },
 {
  "name": "/DOCUMENT",
  "purpose": "Write maintainable technical documentation",
  "steps": [
   "Identify the reader, prerequisites and one successful end-to-end task.",
   "Trace every command or setting to supplied project evidence; mark unknown details for confirmation.",
   "Return a quick start, troubleshooting table and a maintenance checklist for the next release."
  ]
 },
 {
  "name": "/LOOP",
  "purpose": "Set up a bounded improvement cycle",
  "steps": [
   "Choose one approved local change, a time budget and explicit file boundaries.",
   "Alternate propose, review, edit and check; stop on repeated failure, scope drift or budget exhaustion.",
   "Return an iteration log and human handoff. No external actions, access expansion or autonomous deployment."
  ]
 },
 {
  "name": "/PRODUCTION-READY",
  "purpose": "Assess readiness without releasing",
  "steps": [
   "Collect evidence for reliability, accessibility, privacy, costs, monitoring and restore procedures.",
   "Classify each gate as verified, missing evidence or blocked. A working demo alone does not pass.",
   "Return a go/no-go recommendation, accountable owner and specific next check for each blocker."
  ]
 },
 {
  "name": "/MONETISE",
  "purpose": "Develop a sustainable commercial model",
  "steps": [
   "Identify buyer, beneficiary and willingness-to-pay assumptions.",
   "Compare two pricing models using stated currency, support effort, payment fees and refund exposure.",
   "Design a small opt-in pilot with an outcome metric and stopping rule; label estimates, not invented sales."
  ]
 }
] ;
function expand(c,context,constraints){return `${c.purpose}

Project context: ${context.trim()||'[describe project and audience]'}
Constraints: ${constraints.trim()||'[state constraints]'}

${c.steps.map((x,i)=>`${i+1}. ${x}`).join('\n')}`;}
if(typeof module!=='undefined')module.exports={commands,expand};