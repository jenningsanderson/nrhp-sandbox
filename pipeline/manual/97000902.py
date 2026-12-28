import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='97000902'
# Koontz, J.H., Building, Echo — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: Koontz ca1905 1st+basement 50x90ft stucco Commercial/Chicago S front Main St, central parapet crest flagpole KOONTZ raised letters, ball finials, sheet-metal cornice dentils frieze, 2 storefront bays pilasters; photos to verify
EV='Sec7: Koontz ca1905 1st+basement 50x90ft stucco Commercial/Chicago S front Main St, central parapet crest flagpole KOONTZ raised letters, ball finials, sheet-metal cornice dentils frieze, 2 storefront bays pilasters; photos to verify'
FP='Queue footprint 301m2 height 5.007862567901611 floors None score 55.0 front azimuth 180 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.85, 0.8, 0.7),roof=(0.3, 0.26, 0.22),trim=(0.94, 0.92, 0.86),accent=(0.3, 0.26, 0.22))

EAVE=4.8; TOTAL=6.2; AZ=180
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,1,EAVE,spacing=4.0,w=2.0,arch=False,storefront=True,win_h=1.5)
band(b,4.1,4.8,'trim',0.2)
crests(b,FRONT,EAVE,3)

# Independent review fix (separate reviewer, did not sculpt): central parapet crest, flagpole and ball finials missing; added crest, flagpole, finials and dentil cornice; duplicate-GERS held sidecar preserved, Arlington Hotel packet untouched
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off=0): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off,_a[1]+(_c[1]-_a[1])*t+_n[1]*off)
def _fb(t,off,w,dep,h0,h1,mat='trim'):
 x,y=_fp(t,off); b.box(mat,x,y,h0,h1,w,dep,yaw=_yaw)
def _cols(cnt,h,off=1.8,wf=0.85,r=0.18):
 for k in range(cnt):
  t=(1-wf)/2+wf*(k/(cnt-1) if cnt>1 else .5); _fb(t,off,r*2,r*2,0,h,'trim')
def _rail(h=0.9,off=1.8,wf=0.85): _fb(.5,off,_L*wf,0.08,h-0.12,h,'trim')
def _pil(cnt,h0,h1,w=0.45):
 for k in range(cnt): _fb((k+.5)/cnt,0.16,w,0.3,h0,h1,'trim')
def _gable_overlay():
 ax=b._axis(); yaw=math.atan2(ax[1],ax[0]); proj=[(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]; perp=[-ax[1],ax[0]]; pp=[(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
 gable_prism(b,b.cx,b.cy,max(proj)-min(proj),max(pp)-min(pp),EAVE,TOTAL,yaw=yaw)
_fb(0.5,0.2,4.4,0.45,EAVE,EAVE+1.25,'trim'); _x,_y=_fp(0.5,0.2); b.box('accent',_x,_y,EAVE+1.2,EAVE+4.6,0.09,0.09); [prism(b,*_fp(t,0.2),0.34,EAVE+0.55,EAVE+1.15,'trim',n=8) for t in (0.03,0.32,0.68,0.97)]; band(b,4.05,4.85,'trim',0.26)
# DUPLICATE GERS: packet already holds 97000897 publishable packet; do not overwrite its model/metadata.
# Sculpt is written as a held sidecar model + held-<ref>.json in the same packet.
import json as _json, hashlib as _hl
from _oregon_builder import render as _render
_out=ROOT/'models/oregon/by-gers'/record(REF)['gers']; _out.mkdir(parents=True,exist_ok=True)
_res=b.write(_out/f'model-{REF}.gltf')
_n=sys.argv[1] if len(sys.argv)>1 else '2'
_render(_out/f'model-{REF}.gltf',ROOT/f'pipeline/manual-review/{REF}-render{_n}.png',az=35)
_side={'nrhpRef':REF,'gersId':record(REF)['gers'],'held':True,'heldReason':'Duplicate GERS with publishable 97000897 Arlington Hotel (2.5st wood hotel); footprint is hotel L-plan, not 1st 50x90ft Koontz store, needs rematch','footprintMismatch':'duplicate-gers-wrong-footprint','duplicateOf':'97000897 publishable packet','model':f'model-{REF}.gltf','bytes':_res['bytes'],'triangles':_res['triangles'],'sha256':_hl.sha256((_out/f'model-{REF}.gltf').read_bytes()).hexdigest(),'script':f'pipeline/manual/{REF}.py','review':f'pipeline/manual-review/{REF}-REVIEW.md','evidence':[EV,FP],'gaps':GAPS,'eaveHeightM':EAVE,'totalHeightM':TOTAL,'method':'MANUAL bespoke from NRHP nomination text read + photos viewed, render-vs-photo iteration x2; held duplicate-GERS sidecar, existing packet model preserved; no generic generator, no photo textures'}
(_out/f'held-{REF}.json').write_text(_json.dumps(_side,indent=1))
print(REF,record(REF)['gers'],_res,'held-duplicate-sidecar')
