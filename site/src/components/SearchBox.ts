import { esc, type NrhpModel } from '../types';
export class SearchBox {
  /** Search again, for buildings that loaded after the text was typed. */
  refresh: () => void;
  constructor(parent:HTMLElement, models:NrhpModel[], onPick:(m:NrhpModel)=>void){
    const input=document.createElement('input'); input.type='search'; input.id='search';
    input.placeholder='Search name, city, NRHP ref…'; input.autocomplete='off';
    const results=document.createElement('div'); results.id='results';
    parent.append(input,results);
    this.refresh=()=>{
      const q=input.value.trim().toLowerCase();
      if(q.length<2){results.innerHTML='';return;}
      const hits=models.filter(m=>m.name.toLowerCase().includes(q)||
        (m.city||'').toLowerCase().includes(q)||m.ref.includes(q)).slice(0,12);
      results.innerHTML=hits.map(m=>`<button data-ref="${m.ref}">${esc(m.name)} — ${esc(m.city||'')} (${m.ref})</button>`).join('');
      for(const btn of results.querySelectorAll('button')) (btn as HTMLElement).onclick=()=>{
        const m=models.find(x=>x.ref===btn.dataset.ref)!;
        results.innerHTML=''; input.value=''; onPick(m); };
    };
    input.addEventListener('input',this.refresh);
  }
}
