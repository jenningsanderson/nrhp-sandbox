export interface ManifestModel { ref:string; gers:string; name:string; lon:number; lat:number;
  city?:string; county?:string; address?:string; path:string; confidence?:string;
  provisional?:boolean; iterations?:number; total?:number; eave?:number; heightSource?:string;
  triangles?:number; bytes?:number; materials?:Record<string,any>; heightNote?:string;
  footprintMismatch?:string; gaps?:string[] }
export const esc = (s:unknown) => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]!));
