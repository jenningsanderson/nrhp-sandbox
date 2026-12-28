import { esc, type ManifestModel } from '../types';
import type { NrhpRow } from '../geoparquet/client';
export class DetailPanel {
  el=document.createElement('div');
  constructor(parent:HTMLElement){ this.el.id='info'; parent.append(this.el); }
  hide(){ this.el.style.display='none'; }
  show(m:ManifestModel,row?:NrhpRow){
    let pqMat:any={}; try{pqMat=JSON.parse(row?.materials_json||'{}');}catch{}
    const mat={...pqMat,...(m.materials||{})};
    this.el.innerHTML=`<button id="close" aria-label="Close">×</button><h2>${esc(m.name)}</h2>
    <div class="meta">${esc(m.address||'')}${m.city?' · '+esc(m.city):''}${m.county?', '+esc(m.county)+' County':''}<br>
    NRHP <a href="${esc(mat.asset)}" target="_blank" rel="noreferrer">${esc(m.ref)}</a>
    · match ${esc(m.confidence||'')}${m.provisional?' (provisional)':''} · manual model${m.iterations?`, ${m.iterations} review iterations`:''}<br>
    GERS <code>${esc(m.gers)}</code>${row?` · source GeoParquet blob ${Math.round((row.model_bytes||0)/1024)} KB sha256 ${esc(String(row.model_sha256||'').slice(0,12))}…`:''}<br>
    Height ${m.total??'—'} m total / ${m.eave??'—'} m eave (${esc(m.heightSource||'')})
    · ${m.triangles?.toLocaleString()??'—'} triangles · ${Math.round((m.bytes||0)/1024)} KB<br>
    Materials: <a href="${esc(mat.text)}" target="_blank" rel="noreferrer">nomination text</a> ·
    <a href="${esc(mat.photos)}" target="_blank" rel="noreferrer">nomination photos</a>
    ${row?.model_blob ? ' · <button id="download-model">Download model .gltf</button>' : ''}
    ${mat.evidence?.length?`<br>Evidence: ${mat.evidence.slice(0,3).map(esc).join('; ')}`:''}
    ${m.heightNote?`<br>${esc(m.heightNote)}`:''}
    ${m.footprintMismatch?`<br><span class="gap">Footprint note: ${esc(m.footprintMismatch)}</span>`:''}
    ${m.gaps?.length?`<br><span class="gap">Gaps: ${m.gaps.map(esc).join('; ')}</span>`:''}</div>`;
    this.el.style.display='block';
    this.el.querySelector('#close')!.addEventListener('click',()=>this.hide());
    this.el.querySelector('#download-model')?.addEventListener('click', () => {
      if (!row?.model_blob) return;
      const url = URL.createObjectURL(new Blob([Uint8Array.from(row.model_blob)], {type:'model/gltf+json'}));
      const link = document.createElement('a'); link.href = url; link.download = `${m.gers}.gltf`;
      link.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
    });
  }
}
