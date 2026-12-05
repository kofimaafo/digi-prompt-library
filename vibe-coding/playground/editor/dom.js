export function el(tag,text,cls){const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e}
export function button(text,action){const b=el('button',text);b.type='button';b.addEventListener('click',action);return b}
export function styles(){const href=new URL('./editor.css',import.meta.url).href;if(![...document.querySelectorAll('link[rel=stylesheet]')].some(l=>l.href===href)){const l=el('link');l.rel='stylesheet';l.href=href;document.head.append(l)}}
