// Serialized into standalone exports and the trusted interpreter. No external dependencies.
export function bindDemo(kind, prefix, root=document, log=()=>{}) {
 const get=id=>root.querySelector('#'+prefix+'-'+id), button=get('run'), out=get('out');
 if(!button||!out)throw Error('Restore the button and output IDs for '+prefix+'.');
 const fields=[...root.querySelectorAll('#'+prefix+' input, #'+prefix+' select')];
 let total=0,count=0; const records=new Map();
 const money=n=>'GH₵'+n.toFixed(2), list=()=>[...records].map(([k,v])=>k+' · '+v).join('\n');
 const choose=(value,choices)=>{const row=choices.find(([k])=>k===value);if(!row)throw Error('Select a listed option.');return row[1];};
 const whole=n=>{if(!Number.isSafeInteger(n)||n<1)throw Error('Use a positive whole number.');return n;};
 button.addEventListener('click',()=>{
  try{
   if(count>=100)throw Error('Practice limit reached. Refresh the preview to start again.');
   const values=fields.map(el=>{const s=el.value.trim().slice(0,120);if(!s)throw Error('Complete each field before continuing.');if(el.type!=='number')return s;const n=Number(s);if(!Number.isFinite(n)||n<0||n>1000000)throw Error('Use a number from 0 to 1,000,000.');return n;});
   const [a,b,c]=values;let msg;
   switch(kind){
    case 'portfolio':msg=choose(a,[['Makola signage','Makola signage — Painted stall markers helped shoppers locate textile vendors.'],['Cape Coast posters','Cape Coast posters — A two-colour series for a fictional arts festival.']]);break;
    case 'corporate':msg='Service desk: '+choose(a,[['Freight','Tema port coordination · prepare shipment dimensions.'],['Warehousing','Storage planning · prepare stock volume.'],['Distribution','Route planning · prepare delivery towns.']]);break;
    case 'profit':msg='Net profit: '+money(a-b)+' · Margin: '+(a?((a-b)/a*100).toFixed(1)+'%':'undefined without revenue');break;
    case 'expenses':total+=b;records.set('#'+(count+1)+' '+a,money(b));msg=list()+'\nExpense total: '+money(total);break;
    case 'inventory':total+=whole(a);msg='Warehouse balance: '+(12+total)+' bags';break;
    case 'restaurant':case 'store':{const price=choose(a,kind==='store'?[['Basket',85],['Fan',25]]:[['Waakye',25],['Banku',32],['Jollof',30]]);total+=price*whole(b);records.set(a,(records.get(a)||0)+b);msg=list()+'\n'+(kind==='store'?'Cart':'Meal')+' total: '+money(total);break;}
    case 'school':msg=choose(a,[['Science','Science · Mean 74% · 32 learners'],['Maths','Maths · Mean 68% · 31 learners'],['History','History · Mean 81% · 30 learners']]);break;
    case 'attendance':case 'lms':case 'registration':{if(records.has(a))throw Error('Already recorded: '+a);records.set(a,kind==='attendance'?'Present':kind==='lms'?'Complete':'Demo profile');msg=list()+'\nRecorded: '+records.size+(kind==='lms'?' / 3 modules':'');break;}
    case 'appointments':if(records.has(a))throw Error('This practice slot is already reserved.');records.set(a,b);msg='Reservations\n'+list();break;
    case 'invoice':total+=whole(b)*c;records.set('#'+(count+1)+' '+a,b+' × '+money(c));msg=list()+'\nInvoice total: '+money(total);break;
    case 'crm':case 'projects':case 'office':records.set(a,b);msg=({crm:'Lead pipeline',projects:'Delivery board',office:'Team presence'})[kind]+'\n'+list();break;
    case 'chatbot':msg=/open|hours/i.test(a)?'FAQ: The sample studio opens Monday to Friday, 09:00–17:00.':/cost|price/i.test(a)?'FAQ: Practice workshops are free.':'Offline FAQ: try “hours” or “cost”. No live answer is available.';break;
    case 'agriculture':msg=choose(a,[['Rainfall','Field note: record rainfall dates and ask the local extension officer about planting windows.'],['Storage','Field note: inspect storage for moisture before filling.'],['Records','Field note: label each plot and record sowing dates.']]);break;
    case 'legal':msg='Meeting checklist: '+choose(a,[['Lease','bring the draft lease, dates and questions about renewal.'],['Employment','bring the offer, job description and a timeline.'],['Sale','bring the agreement, receipts and an item inventory.']]);break;
    case 'events':if(total+whole(b)>40)throw Error('Not enough seats available.');total+=b;msg=a+': '+b+' seats reserved · '+(40-total)+' remaining';break;
    case 'property':if(total+a>800)throw Error('Payment exceeds the outstanding demo rent.');total+=a;msg='Paid '+money(total)+' · Outstanding '+money(800-total);break;
    case 'hotel':msg=a+' · '+whole(b)+' night(s) · Estimate '+money(choose(a,[['Courtyard',250],['Ocean view',410]])*b);break;
    case 'sales':msg='Sales change: '+money(b-a)+' · '+(a?((b-a)/a*100).toFixed(1)+'%':'no previous baseline');break;
    case 'hr':if(total+whole(a)>18)throw Error('Request exceeds the remaining allowance.');total+=a;msg='Leave allocated: '+total+' days · '+(18-total)+' remaining';break;
    case 'budget':msg='After essentials and savings: '+money(a-b-c)+(a<b+c?' · Shortfall':' · Available');break;
    case 'grant':msg='Proposal outline: '+a+'\nBeneficiaries: '+b+'\nRequested: '+money(c)+'\nNext: describe the activity and how outcomes will be measured.';break;
    case 'support':records.set('Ticket '+(count+1),a+' · '+(b==='Urgent'?'Escalate to duty lead':'Queue for customer care'));msg=list();break;
    case 'translation':msg=([['thank you','Medaase'],['welcome','Akwaaba'],['good morning','Mema wo akye']].find(([k])=>k===a.toLowerCase())||[null,'Not in this phrasebook. Try “thank you”, “welcome” or “good morning”.'])[1];break;
    case 'security':msg=choose(a,[['Backups','Backups · Restore drill pending. Schedule a test restore with the data owner.'],['Updates','Updates · Two fictional devices await their maintenance window.'],['Access review','Access review · Ask the team owner to confirm active accounts.']]);break;
    case 'insights':{const n=choose(a,[['Ashanti',4500],['Greater Accra',3500],['Northern',2000]]);msg=a+': '+money(n)+' · '+(n/100)+'% of sample sales';break;}
    case 'agent':if(whole(c)>10)throw Error('Limit the practice agent to 10 steps.');msg='Draft only: '+a+'\nReview: '+b+'\nStop after '+c+' steps. No agent has run.';break;
    case 'login':msg=a==='Demo'?'Demo session opened. No authentication performed.':'Try the fictional alias Demo.';break;
    case 'navigation':msg=choose(a,[['Overview','Overview · Welcome to the practice site.'],['Services','Services · Explore the local demo catalogue.'],['Contact','Contact · Fictional enquiry desk, Accra.']]);break;
    case 'theme':msg='Dark mode '+(document.body.classList.toggle('dark')?'on':'off');break;
    default:throw Error('Unknown starter action.');
   }
   count++;out.textContent=msg;log('Action: '+button.textContent+' completed.');
  }catch(err){out.textContent=err.message;log('Input: '+err.message);}
 });
}
