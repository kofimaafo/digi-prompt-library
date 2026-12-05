export const names=['index.html','styles.css','app.js','project.json'];
const lex=/<!--[\s\S]*?(?:-->|$)|\/\*[\s\S]*?(?:\*\/|$)|\/\/[^\n]*|"(?:\\[\s\S]|[^"\\])*"|'(?:\\[\s\S]|[^'\\])*'|`(?:\\[\s\S]|[^`\\])*`|<\/?[\w:-]+|#[\da-fA-F]{3,8}\b|\b(?:const|let|var|function|return|if|else|for|class|new|export|import|true|false|null|async|await)\b|\b\d+(?:\.\d+)?\b/g;
export function tokens(text){return text.matchAll(lex)}
export function tokenClass(s){return s.startsWith('<!--')||s.startsWith('/')?'comment':/^['"`]/.test(s)?'string':s.startsWith('<')?'tag':/^[\d#]/.test(s)?'number':'key'}
export function diagnose(name,text){
 if(name==='project.json'){try{JSON.parse(text);return {message:'JSON syntax checked.'}}catch(e){const pos=Number(/position (\d+)/i.exec(e.message)?.[1]??text.length);const line=text.slice(0,pos).split('\n').length;return {line,message:`Invalid JSON · line ${line}. Check quotes, commas and brackets.`}}}
 if(name==='index.html')return {message:'Markup is shown as text. HTML conformance is not assessed.'};
 if(name==='app.js'&&text.includes('/'))return {message:'JavaScript with slash syntax needs a parser; not assessed.'};
 const stripped=text.replace(lex,m=>m.replace(/[^\n]/g,' '));let line=1;const stack=[];const close={'}':'{',']':'[',')':'('};
 for(const c of stripped){if(c==='\n')line++;else if('{[('.includes(c))stack.push({c,line});else if(Object.hasOwn(close,c)&&stack.pop()?.c!==close[c])return {line,message:`Mismatched ${c} · line ${line}.`}}
 if(stack.length){const x=stack.pop();return {line:x.line,message:`Unclosed ${x.c} · line ${x.line}.`}}
 return {message:'Delimiter check only. No unmatched brackets found.'};
}
export function format(name,text){
 if(name==='project.json'){
  JSON.parse(text);let out='',depth=0;const parts=text.match(/"(?:\\.|[^"\\])*"|[^\s\[\]{},:"]+|[[\]{},:]/g)||[];const nl=()=> '\n'+'  '.repeat(depth);
  parts.forEach((t,i)=>{if(t==='{'||t==='['){out+=t;depth++;if(!['}',']'].includes(parts[i+1]))out+=nl()}else if(t==='}'||t===']'){depth--;if(!['{','['].includes(parts[i-1]))out+=nl();out+=t}else if(t===',')out+=','+nl();else if(t===':')out+=': ';else out+=t});return out+'\n';
 }
 if(/`|\\\r?\n|\/\*|<!--|<(?:pre|textarea|script|style)\b/i.test(text))throw Error('Formatting skipped to preserve multiline content.');
 if(name==='index.html'&& !text.split('\n').every(l=>!l.trim()||/^\s*<(?:!doctype|\/?(?:html|head|body|main|section|article|header|footer|nav|div|ul|ol|li|p|h[1-6])\b)/i.test(l)))throw Error('Formatting skipped to preserve inline text spacing.');
 let depth=0;return text.split('\n').map(l=>{const s=l.trim();if(!s)return '';let before=0,delta=0;if(name==='index.html'){before=Number(/^<\//.test(s));for(const m of s.matchAll(/<(\/?)(html|head|body|main|section|article|header|footer|nav|div|ul|ol|li|p|h[1-6])\b[^>]*>/gi))delta+=m[1]?-1:1}else{const code=s.replace(lex,'');before=code.match(/^[}\]]+/)?.[0].length||0;delta=(code.match(/[{\[]/g)||[]).length-(code.match(/[}\]]/g)||[]).length}const out='  '.repeat(Math.min(80,Math.max(0,depth-before)))+s;depth=Math.max(0,depth+delta);return out}).join('\n');
}
