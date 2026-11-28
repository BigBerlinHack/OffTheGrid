"use strict";
const el=id=>document.getElementById(id);
let de=localStorage.lang==="de", muted=localStorage.muted==="true", cfg, rows=[], selected, metrics, ctx;
const t=(en,german)=>de?german:en;
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const words={
category:"Kategorie",urgency:"Dringlichkeit",address:"Adresse",people_count:"Personenzahl",vulnerable_groups:"Schutzbedürftige Gruppen",needs:"Bedarf",contact:"Kontakt",next_action:"Nächster Schritt",follow_up_question:"Rückfrage",language:"Sprache",
medical_emergency:"Medizinischer Notfall",power_dependent_device:"Stromabhängiges Gerät",vulnerable_person:"Schutzbedürftige Person",evacuation_help:"Evakuierungshilfe",shelter:"Unterkunft",supplies:"Versorgung",hazard:"Gefahr",missing_person:"Vermisste Person",information:"Auskunft",other:"Sonstiges",critical:"Kritisch",high:"Hoch",medium:"Mittel",low:"Niedrig",dispatch_now:"Sofort entsenden",ask_followup:"Nachfragen",refer_to_resource:"Weitervermitteln",info_only:"Nur Information",new:"Neu",followup:"Rückfrage gestellt",dispatched:"Entsandt",referred:"Vermittelt",closed:"Geschlossen",stub:"Demo",connected:"Verbunden",unreachable:"Nicht erreichbar",elderly:"Ältere Menschen",child:"Kind",disabled:"Behinderung",pregnant:"Schwanger",medical_device:"Medizingerät",student_score:"Studentenmodell · Bewertung",teacher_score:"Lehrermodell · Bewertung",student_size:"Studentenmodell · Größe",teacher_size:"Lehrermodell · Größe",median_latency:"Mediane Latenz",critical_recall:"Erkennungsrate kritischer Fälle",regex_baseline:"Regex-Vergleichswert"};
const icons={medical_emergency:"✚",power_dependent_device:"ϟ",vulnerable_person:"◇",evacuation_help:"↗",shelter:"⌂",supplies:"▣",hazard:"⚠",missing_person:"◎",information:"ⓘ",other:"○"};
const label=k=>de?(words[k]||k):k==="followup"?"Follow-up asked":k.replaceAll("_"," ").replace(/^./,c=>c.toUpperCase());
const opt=(vals,sel)=>vals.map(v=>'<option value="'+esc(v)+'" '+(v===sel?'selected':'')+'>'+esc(label(v))+'</option>').join("");
const urgency=r=>r.case?.urgency||r.field;
const priority=r=>({'critical':'‼','high':'▲','medium':'◆','low':'●'}[urgency(r)]||'⚑')+' '+(urgency(r)?label(urgency(r)):t("Manual triage","Manuell sichten"));
async function api(url,data){
 const res=await fetch(url,data?{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)}:{});
 if(!res.ok)throw Error(res.status===409?t("Case changed. Reload before editing.","Fall geändert. Bitte neu laden."):t("Could not save. Check the fields and exact address.","Speichern fehlgeschlagen. Felder und genaue Adresse prüfen."));
 return res.json();
}
function chrome(){
 document.documentElement.lang=de?"de":"en";
 const texts={station:t("EMERGENCY INFO POINT","KATASTROPHENSCHUTZ-LEUCHTTURM"),title:t("Shift desk","Schichtzentrale"),about:t("ⓘ  About this model","ⓘ  Über das Modell"),intake:t("Message intake","Meldung aufnehmen"),label:t("What did the resident say?","Was wurde gemeldet?"),submit:t("Triage message  →","Meldung sichten  →"),board:t("Shift queue","Fallübersicht"),export:t("Shift export","Schichtexport"),lang:de?"EN":"DE",badge:t("Offline · local model · 0 bytes sent","Offline · lokales Modell · 0 Bytes gesendet")+"  /  "+label(cfg.health)};
 for(const [id,str] of Object.entries(texts))el(id).textContent=str;
 el("retry").ariaLabel=t("Retry model connection","Modellverbindung prüfen");
 el("msg").placeholder=t("Type the message in German or English…","Meldung auf Deutsch oder Englisch eingeben…");
 const names=de?["Sauerstoffgerät","Baby ohne Heizung","Nachbar","Adresse fehlt","Trinkwasser"]:["Oxygen battery","Family without heat","Neighbour","Missing address","Drinking water"];
 el("samples").innerHTML=names.map((n,i)=>'<button data-sample="'+i+'">'+n+'</button>').join("");
 for(const [id,vals,all] of [["statusFilter",cfg.statuses,t("All statuses","Alle Status")],["catFilter",cfg.enums.category,t("All categories","Alle Kategorien")]]){
 const s=el(id),prev=s.value;s.innerHTML='<option value="">'+all+'</option>'+opt(vals,prev);s.ariaLabel=all;}
 el("mode").hidden=!cfg.field;el("mode").ariaLabel=t("Intake mode","Aufnahmemodus");el("mode").innerHTML='<option>'+t("Resident message","Meldung")+'</option><option>'+t("Field note","Feldnotiz")+'</option>';
 el("results").innerHTML='<h2>'+texts.about+'</h2><dl>'+Object.entries(metrics).map(([k,v])=>'<dt>'+label(k)+'</dt><dd>'+esc(v??t("Pending","Ausstehend"))+'</dd>').join("")+'</dl>';
 render();
}
function render(){
 const sorted=[...rows].sort((a,b)=>rank(a)-rank(b)||a.time.localeCompare(b.time));
 const shown=sorted.filter(r=>(!el("statusFilter").value||r.status===el("statusFilter").value)&&(!el("catFilter").value||r.case?.category===el("catFilter").value));
 el("count").textContent=rows.length;
 el("queue").innerHTML=shown.map(r=>'<button class="entry '+(urgency(r)==="critical"?"critical":"")+'" data-id="'+r.id+'"><strong>'+priority(r)+' · '+esc(r.case?icons[r.case.category]+" "+label(r.case.category):t("Report","Meldung"))+'</strong><span>'+esc(r.case?.address||r.message.slice(0,65))+'</span><small>'+clock(r)+' · <b class="chip">'+label(r.status)+'</b></small></button>').join("")||'<p>'+t("No cases in this view.","Keine Fälle in dieser Ansicht.")+'</p>';
 const r=rows.find(x=>x.id===selected);el("card").innerHTML=r?card(r):"";
}
function rank(r){return urgency(r)?cfg.enums.urgency.indexOf(urgency(r)):1;}
function clock(r){return new Date(r.time).toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"});}
function highlighted(r){
 const spans=Object.values(r.flags.spans||{}).filter(Boolean);
 return Array.from(r.message).map((c,i)=>spans.some(([a,b])=>i>=a&&i<b)?'<mark>'+esc(c)+'</mark>':esc(c)).join("");
}
function editor(c){
 return cfg.keys.map(k=>{
 let v=c?.[k], control;
 if(cfg.enums[k])control='<select required name="'+k+'"><option value=""></option>'+opt(cfg.enums[k],v)+'</select>';
 else if(k==="vulnerable_groups")control='<select multiple name="'+k+'">'+cfg.groups.map(g=>'<option value="'+g+'" '+(v?.includes(g)?"selected":"")+'>'+label(g)+'</option>').join("")+'</select>';
 else control='<input name="'+k+'" '+(k==="people_count"?'type="number" step="1"':'')+' value="'+esc(Array.isArray(v)?v.join(" | "):v)+'">';
 return '<label>'+label(k)+(k==="needs"?t(" (separate with |)"," (mit | trennen)"):"")+control+'</label>';
 }).join("");
}
function card(r){
 const c=r.case,f=r.flags;
 let out='<div class="cap"><span>'+t("Case record","Fallkarte")+' · '+r.id.slice(0,6)+'</span><span>'+clock(r)+'</span></div><h2 tabindex="-1" id="caseTitle" class="'+(urgency(r)==="critical"?"critical":"")+'">'+priority(r)+(c?' · '+label(c.next_action):'')+'</h2>';
 out+='<p>'+t("Triaged in ","Gesichtet in ")+r.latency+t(" s, on this laptop"," s, auf diesem Laptop")+'</p><blockquote>'+highlighted(r)+'</blockquote>';
 if(r.manual)out+='<p class="flag">'+t("Couldn't read this one, please triage by hand","Nicht lesbar. Bitte von Hand sichten.")+'</p>';
 if(c){
 out+='<p>✓ '+t("Schema checked","Schema geprüft")+'</p>';
 if(f.held)out+='<p class="flag">'+t("Held: no exact address","Zurückgehalten: genaue Adresse fehlt")+'</p>';
 for(const k of f.unverified)out+='<p class="flag">'+label(k)+' · '+t("Not found in message: please confirm","Nicht in Meldung gefunden: bitte bestätigen")+' '+(r.confirmed.includes(k)?'✓':'<button data-confirm="'+k+'">'+t("Confirm","Bestätigen")+'</button>')+'</p>';
 if(c.follow_up_question)out+='<h3 class="question">'+esc(c.follow_up_question)+'</h3>';
 out+='<dl>'+['category','address','needs','contact','people_count','vulnerable_groups','language'].map(k=>'<dt>'+label(k)+'</dt><dd>'+esc(k==="category"?label(c[k]):k==="vulnerable_groups"?c[k].map(label).join(", ")||"—":Array.isArray(c[k])?c[k].join(", "):c[k]??"—")+'</dd>').join("")+'</dl>';
 }
 if(r.field)out+='<label>'+label("urgency")+'<select id="fieldEdit">'+opt(cfg.enums.urgency,r.field)+'</select></label><button id="saveField">'+t("Save correction","Korrektur speichern")+'</button>';
 if(!r.field)out+='<details '+(r.manual?"open":"")+'><summary>'+t("Edit case","Fall bearbeiten")+'</summary><form id="edit">'+editor(c)+'<button>'+t("Save corrections","Korrekturen speichern")+'</button></form></details>';
 out+='<details><summary>'+t("Show raw JSON","Roh-JSON anzeigen")+'</summary><pre>'+esc(r.raw??r.field)+'</pre></details><details><summary>'+t("Correction history","Korrekturverlauf")+' ('+r.audit.length+')</summary><pre>'+esc(JSON.stringify(r.audit,null,2))+'</pre></details>';
 return out+'<div class="actions"><label>'+t("Status","Status")+' <select id="state">'+opt(cfg.statuses,r.status)+'</select></label><button id="saveState">'+t("Set status","Status setzen")+'</button>'+(c?'<button id="print">'+t("Print slip","Laufzettel drucken")+'</button>':'')+'</div>';
}
async function change(data){
 const r=rows.find(v=>v.id===selected);
 const updated=await api("/api/cases/"+r.id,{...data,version:r.version});
 rows[rows.indexOf(r)]=updated;render();if(urgency(updated)==="critical"&&urgency(r)!=="critical")chime();
}
function chime(){if(muted||!ctx)return;const osc=ctx.createOscillator(),g=ctx.createGain();osc.connect(g);g.connect(ctx.destination);osc.frequency.value=660;g.gain.setValueAtTime(.1,ctx.currentTime);g.gain.exponentialRampToValueAtTime(.001,ctx.currentTime+.32);osc.start();osc.stop(ctx.currentTime+.32);}
const sound=document.createElement("button");el("retry").before(sound);
function soundLabel(){sound.textContent=muted?t("Sound off","Ton aus"):t("Sound on","Ton an");}
sound.onclick=()=>{muted=!muted;localStorage.muted=muted;soundLabel();};
async function triage(){
 const input=el("msg"),btn=el("submit");if(btn.disabled||!input.value.trim())return;
 if(window.AudioContext){ctx??=new AudioContext();ctx.resume().catch(()=>{});}
 btn.disabled=true;input.readOnly=true;el("notice").textContent=t("Reading the message locally…","Meldung wird lokal gelesen…");
 try{const r=await api("/api/cases",{message:input.value,field:cfg.field&&el("mode").selectedIndex===1});sessionStorage.removeItem("draft");rows.push(r);selected=r.id;input.value="";el("notice").textContent="";render();el("caseTitle").focus();if(urgency(r)==="critical")chime();}
 catch(e){error(e);}finally{btn.disabled=false;input.readOnly=false;}
}
function error(e){el("notice").textContent=e.message;el("notice").scrollIntoView({block:"nearest"});}
el("msg").value=sessionStorage.draft||"";
el("msg").oninput=()=>sessionStorage.draft=el("msg").value;
el("submit").onclick=triage;el("msg").onkeydown=e=>{if(e.ctrlKey&&e.key==="Enter")triage();};
el("samples").onclick=e=>{if(e.target.dataset.sample&&!el("submit").disabled){el("msg").value=cfg.samples[e.target.dataset.sample];el("msg").oninput();el("msg").focus();}};
el("queue").onclick=e=>{const b=e.target.closest("[data-id]");if(b){selected=b.dataset.id;render();el("caseTitle").focus();}};
el("card").onclick=async e=>{
 const r=rows.find(v=>v.id===selected);
 try{if(e.target.dataset.confirm)await change({confirm:[e.target.dataset.confirm]});
 if(e.target.id==="saveField")await change({field:el("fieldEdit").value});
 if(e.target.id==="saveState")await change({status:el("state").value});
 if(e.target.id==="print"){el("slip").innerHTML='<h2>Off the Grid · '+r.id.slice(0,6)+'</h2><p>'+priority(r)+' · '+label(r.status)+'</p>'+["address","needs","contact"].map(k=>'<p>'+label(k)+'<br><strong>'+esc(r.case[k]??"—")+'</strong></p>').join("")+(r.flags.unverified.some(k=>!r.confirmed.includes(k))||r.flags.held?'<p>'+t("HOLD · confirm details","HALT · Angaben prüfen")+'</p>':'');window.print();}
 }catch(err){error(err);}
};
el("card").onsubmit=async e=>{e.preventDefault();const data=new FormData(e.target),c=Object.fromEntries(data);c.vulnerable_groups=data.getAll("vulnerable_groups");c.needs=c.needs.split("|").map(v=>v.trim()).filter(Boolean);c.people_count=c.people_count===""?null:Number(c.people_count);for(const k of ["address","contact","follow_up_question"])c[k]=c[k].trim()||null;try{await change({case:c});}catch(err){error(err);}};
el("statusFilter").onchange=el("catFilter").onchange=render;
el("about").onclick=()=>el("results").hidden=!el("results").hidden;
el("lang").onclick=()=>{de=!de;localStorage.lang=de?"de":"en";chrome();soundLabel();};
el("retry").onclick=async()=>{try{cfg=await api("/api/config");chrome();}catch(e){error(e);}};
Promise.all([api("/api/config"),api("/api/cases"),api("/results.json")]).then(values=>{[cfg,rows,metrics]=values;el("submit").disabled=false;chrome();soundLabel();}).catch(error);
