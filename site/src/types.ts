export interface NrhpModel { ref:string; gers:string; name:string; lon:number; lat:number;
  city?:string; county?:string; state?:string; address?:string;
  iterations?:number; total?:number; triangles?:number; bytes?:number;
  materials?:Record<string,any>; footprintMismatch?:string; gaps?:string[] }
export const esc = (s:unknown) => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]!));
