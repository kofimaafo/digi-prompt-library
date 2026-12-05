const stages=[
 {
  "name": "Idea",
  "purpose": "Idea validation",
  "steps": [
   "Describe who experiences the problem and what they do today.",
   "Design a low-cost interview or observation that could disprove demand; do not invent responses.",
   "Hand off a hypothesis, success signal and decision threshold."
  ]
 },
 {
  "name": "Requirements",
  "purpose": "Requirements gathering",
  "steps": [
   "Use the validated hypothesis to write a primary user story and explicit non-goals.",
   "Identify input data, business rules, constraints and unanswered policy questions.",
   "Hand off a ranked scope with testable acceptance criteria and a decision owner."
  ]
 },
 {
  "name": "Design",
  "purpose": "Architecture planning and UI design",
  "steps": [
   "Map components, data ownership and interfaces for the approved scope.",
   "Sketch the critical screen journey including loading, empty, error and keyboard states.",
   "Hand off a design contract and two trade-offs for human review before code."
  ]
 },
 {
  "name": "Build",
  "purpose": "Code generation",
  "steps": [
   "Implement one approved vertical slice against the design contract in an authorised local workspace.",
   "Keep changes within the stated files and use synthetic data; ask before adding dependencies.",
   "Hand off a small diff, local run instructions and a list of unfinished behaviours."
  ]
 },
 {
  "name": "Test",
  "purpose": "Code review and debugging",
  "steps": [
   "Review the diff against each acceptance criterion and inspect accessibility and failure states.",
   "Run supported local tests. For ordinary functional defects, isolate the first incorrect transition and request a minimal fix.",
   "Hand off real results, skipped checks and unresolved blockers; do not invent a pass."
  ]
 },
 {
  "name": "Secure",
  "purpose": "Defensive security auditing",
  "steps": [
   "Review supplied source, data flows and configuration for least privilege, secret handling, retention and safe defaults.",
   "Do not probe systems, generate exploits or reproduce attacks. Cite redacted design or source evidence.",
   "Hand off a list of defensive corrections, verification owners and risks still awaiting review."
  ]
 },
 {
  "name": "Deploy",
  "purpose": "Deployment planning",
  "steps": [
   "Prepare a release checklist with artefact, environment settings, required approvals and restore evidence.",
   "Specify safe smoke checks, monitoring owners and explicit rollback triggers; do not execute deployment.",
   "Hand off a runbook and a human go/no-go gate."
  ]
 },
 {
  "name": "Improve",
  "purpose": "Continuous improvement",
  "steps": [
   "Compare user feedback and actual measurements against the original success signal.",
   "Choose one reversible improvement, define a comparison and bound its cost and duration.",
   "Hand off an experiment card with owner, stop rule and a decision to revisit the requirements."
  ]
 }
] ;
function stagePrompt(s,ctx,notes){return `Project brief: ${ctx.trim()||'[add project brief]'}
Purpose: ${s.purpose}
Inputs and decisions: ${notes.trim()||'Use the preceding handoff; ask about missing evidence.'}

${s.steps.map((x,i)=>`${i+1}. ${x}`).join('\n')}`;}
function master(ctx,edits){return '# Master development prompt\n\n'+(ctx.trim()||'[add project brief]')+'\n\nWork in order. Pause after each handoff for review before continuing.\n\n'+stages.map((s,i)=>`## ${i+1}. ${s.name} — ${s.purpose}\n\n${edits[i]}`).join('\n\n');}
if(typeof module!=='undefined')module.exports={stages,stagePrompt,master};