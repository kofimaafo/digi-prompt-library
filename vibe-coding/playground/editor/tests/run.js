import {mountEditor,readiness,downloadProject} from '../index.js';
const expect=(ok,msg)=>{if(!ok)throw Error(msg)};
try {
 const files={'index.html':'<h1>Accra</h1>','styles.css':'main { color: teal }','app.js':'const city = "Accra";','project.json':'{"a":1}'};
 const project={name:'Ghana studio',files,prompts:['Write a plan'],documents:{Requirements:'Serve small businesses'},settings:{},checks:[{name:'Security verified',passed:true,detail:'Claim'}]};
 const field=()=>editor.querySelector('textarea');const btn=(root,t)=>[...root.querySelectorAll('button')].find(b=>b.textContent===t);
 const edits=[];const api=mountEditor(editor,files,(...v)=>edits.push(v));expect(field().value===files['index.html'],'initial file');expect(!editor.querySelector('h1'),'untrusted markup');
 api.focusFile('project.json');btn(editor,'Format').click();expect(JSON.parse(field().value).a===1 && field().value.includes('\n'),'format JSON');btn(editor,'Undo').click();expect(field().value===files['project.json'],'undo');btn(editor,'Redo').click();expect(field().value.includes('\n'),'redo');
 api.focusFile('app.js');editor.querySelector('[aria-label="Find text"]').value='Accra';editor.querySelector('[aria-label="Replacement text"]').value='Kumasi';btn(editor,'Find next').click();btn(editor,'Replace').click();expect(field().value.includes('Kumasi')&&edits.at(-1)[0]==='app.js','replace callback');
 api.setFiles({...files,'project.json':'{'});api.focusFile('project.json');expect(editor.textContent.includes('Invalid JSON'),'diagnostic');
 readiness(dashboard,project);expect(dashboard.textContent.includes('Not assessed')&&dashboard.textContent.includes('Accessibility'),'coverage');downloadProject(project);expect(document.querySelector('dialog[open]'),'review modal');btn(document,'Cancel').click();
 downloadProject({...project,files:{...files,'app.js':'const password = "example123";'}});expect(document.querySelector('dialog').textContent.includes('Blocked'),'risk check');expect(!document.querySelector('dialog').textContent.includes('example123'),'no secret echo');
 result.textContent='PASS: editor, readiness, export review and blocking';
} catch(e){result.textContent='FAIL: '+e.message;}
