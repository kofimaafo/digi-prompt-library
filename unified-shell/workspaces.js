/* Append after shell.js. Enhance its existing nav, never create a second banner or route. */
;(() => {
  'use strict';
  const D=document, home='https://digitransact.net', consultancy='https://ai.digitransact.net/';
  const fr=/^fr(?:-|$)/i.test(D.documentElement.lang), t=(en,frText)=>fr?frText:en;
  const groups = [
    [t('Learn','Apprendre'), [[t('Foundations','Fondations'),fr?'/fr/ai-foundations/':'/ai-foundations/'],[t('Paths','Parcours'),'/paths/'],[t('Vibe Coding Academy','Vibe Coding Academy (anglais)'),'/vibe-coding/'],[t('Placement','Test de niveau'),'/placement/'],[t('Glossary','Glossaire'),'/ai-foundations/glossary/'],[t('Learn AI: your questions answered','Apprendre l’IA : vos questions'),'/answers/learn-ai/']]],
    [t('Academies','Académies'), [[t('Learning Centre','Centre d’apprentissage'),'/ai-learning'],[t('Prompt Academy','Académie du prompt'),'/academy'],[t('Agentic Academy','Académie des agents IA'),'/agentic-ai']]],
    [t('Build','Créer'), [[t('Prompt Library','Bibliothèque de prompts'),fr?'/fr/prompts/':'/prompts-index'],['Agent Studio','/agent-studio'],[t('Role-Play','Jeux de rôle'),'/roleplay/'],[t('Practical Tasks','Travaux pratiques'),'/tasks/']]],
    ['Organisations', [[t('Cohort Training','Formation en cohorte'),'/for-organisations/'],[t('Consultancy','Conseil'),consultancy],[t('Trainer Network','Réseau de formateurs'),'/trainers/']]]
  ];
  const node=(tag,cls,text)=>{const n=D.createElement(tag);if(cls)n.className=cls;if(text)n.textContent=text;return n};
  // Only normalise the site's verified pretty document aliases, not queries, hashes or arbitrary paths.
  const key=href=>{const u=new URL(href,D.baseURI);return u.origin+u.pathname.replace(/\/index\.html$/,'/').replace(/\.html$/,'').replace(/\/$/,'')+u.search+u.hash};
  const route=key(location.origin+location.pathname);
  const esc=(box,e)=>{if(e.key==='Escape'&&box.open){e.stopPropagation();box.open=false;box.querySelector(':scope > summary').focus()}};
  function enhance(nav){
    if(nav.hasAttribute('data-dtw-ready'))return;
    const foot=D.querySelector('#dt-global-footer .dts-resources');
    if(!foot)return; // The shell mounts its header and footer in one synchronous operation.
    const old=[...nav.children];if(old.some(n=>!n.matches('a[href]')))return; // Do not overwrite an unknown shell revision.
    const brand=D.querySelector('#dt-global-header .dts-brand');
    const known=new Set(), fragment=D.createDocumentFragment(), boxes=[];
    for(const [title,entries] of groups){
      const box=node('details','dtw-group'),sum=node('summary','',title),panel=node('div','dtw-links');box.append(sum,panel);boxes.push(box);
      for(const [label,path] of entries){const a=node('a','',label);a.href=new URL(path,home).href;a.hreflang=path.startsWith('/fr/')?'fr':'en';const url=key(a.href);known.add(url);
        if(url===route)a.setAttribute('aria-current','page');if(url===route||route.startsWith(url+'/'))box.setAttribute('data-dtw-current','');panel.append(a)}
      box.addEventListener('keydown',e=>esc(box,e));
      box.addEventListener('toggle',()=>{if(box.open)for(const other of boxes)if(other!==box)other.open=false});
      fragment.append(box);
    }
    // Preserve former standalone network destinations (Community, Learning blog) outside primary navigation.
    for(const a of old){if(!known.has(key(a.href))&&brand?.href!==a.href&&![...foot.querySelectorAll('a')].some(n=>n.href===a.href))foot.append(a);else a.remove()}
    nav.append(fragment);nav.setAttribute('aria-label',t('Workspaces','Espaces de travail'));nav.setAttribute('data-dtw-ready','');
    D.addEventListener('click',e=>{for(const b of boxes)if(b.open&&!b.contains(e.target))b.open=false});
    nav.addEventListener('focusout',e=>{if(e.relatedTarget&&!nav.contains(e.relatedTarget))boxes.forEach(b=>b.open=false)});
    adaptSections(known);
  }
  function adaptSections(known){
    // nav.js can append links at DOMContentLoaded. Keep its panel and its live nodes in place.
    // Unknown links (even same-path links with a query, hash, handler or download) remain available.
    const learn=D.querySelector('.dts-section nav.hv-nav .hv-dd-learn'),panel=learn?.querySelector(':scope > .hv-dd-panel'),summary=learn?.querySelector(':scope > summary');
    if(panel&&summary){
      const label=[...summary.childNodes].find(n=>n.nodeType===3&&/^\s*(Learn|Apprendre)\s*$/i.test(n.textContent));
      if(label)label.textContent=t('More learning resources','Autres ressources pédagogiques')+' ';
      const update=()=>{for(const a of panel.querySelectorAll(':scope > a[href]')){
        const plain=[...a.attributes].every(at=>['href','data-dtw-covered'].includes(at.name))&&!a.childElementCount;
        a.toggleAttribute('data-dtw-covered',plain&&known.has(key(a.href)));
      }};update();new MutationObserver(update).observe(panel,{childList:true,attributes:true,attributeFilter:['href'],subtree:true});
    }
    // Match exact app containers, never a page-wide [role=tablist]. Keep the tablist and every
    // button in their original parent: app click delegation, arrow keys and module boot stay native.
    for(const [prefix,name,region] of [['ail','Learning Centre','.ail-subnav-wrap'],['aca','Prompt Engineering Academy','.aca-subnav-wrap'],['agt','Agentic AI Academy','.agt-subnav']]){
      const bar=D.querySelector(region+' nav.'+prefix+'-tabs[role="tablist"]');if(!bar)continue;
      const local=localMenu(name,prefix,bar);local.bind(bar);
      new MutationObserver(local.sync).observe(bar,{attributes:true,attributeFilter:['aria-selected','class'],subtree:true,childList:true});
    }
    // Studio destroys and recreates its entire canvas on tab selection. Mount the button outside
    // that renderer and bind each new strip after its original handlers have been installed.
    const canvas=D.querySelector('main#st-main #st-canvas');if(canvas){const local=localMenu('Agent Studio','st',canvas);const bind=()=>local.bind(canvas.querySelector(':scope > .st-tabs'));bind();new MutationObserver(bind).observe(canvas,{childList:true})}
  }
  function localMenu(name,prefix,before){
    const toggle=node('button','dtw-local-toggle');toggle.type='button';toggle.setAttribute('data-dtw-local-toggle','');toggle.hidden=true;before.before(toggle);
    let bar=null,open=false;
    function sync(){if(!bar)return;const active=bar.querySelector(':scope > .active') || bar.querySelector(':scope > [aria-selected="true"]');const view=active?.textContent.trim()||'';
      const text=t(name+' sections','Rubriques : '+name)+(view?' · '+view:'');if(toggle.textContent!==text)toggle.textContent=text;
      toggle.setAttribute('aria-expanded',String(open));bar.setAttribute('data-dtw-local',open?'open':'closed');
    }
    const close=()=>{open=false;sync()};
    const escape=e=>{if(e.key==='Escape'&&open){e.stopPropagation();close();toggle.focus()}};
    toggle.addEventListener('click',()=>{open=!open;sync()});toggle.addEventListener('keydown',escape);
    const onChoose=e=>{if(!e.target.closest('button[data-view],button[data-tab]'))return;
      // Do not cancel, dispatch or emulate the native click. Let its handler route and choose focus.
      queueMicrotask(()=>{close();if(bar?.contains(D.activeElement)||D.activeElement===D.body)toggle.focus({preventScroll:true})});
    };
    function bind(next){if(next===bar)return;if(bar){bar.removeEventListener('keydown',escape);bar.removeEventListener('click',onChoose,true)}bar=next;open=false;toggle.hidden=!next;if(!next){toggle.removeAttribute('aria-controls');return}
      if(!bar.id)bar.id='dtw-'+prefix+'-sections';toggle.setAttribute('aria-controls',bar.id);bar.addEventListener('keydown',escape);bar.addEventListener('click',onChoose,true);sync();
    }
    return {bind,sync};
  }
  function start(){const nav=D.querySelector('#dt-global-header .dts-nav');if(nav)enhance(nav)}
  if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',start,{once:true});else start();
})();
