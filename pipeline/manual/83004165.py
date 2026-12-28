import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import *
from _oregon_finish import finish
REF='83004165'
# Bend Amateur Atheletic Club Gymnasium, Bend — bespoke manual sculpt, tranche23
# Evidence read/viewed: Sec7: 1918 Jacobean 3st brick 70x114ft on tuff foundation, curvilinear gables, inset polygonal 2st W entrance bay, grand dog-leg stair, patterned brick banding, multi-pane casements, gable roof ridge on main axis + lateral gables; photos W entrance/stair/curved gable
EV='Sec7: 1918 Jacobean 3st brick 70x114ft on tuff foundation, curvilinear gables, inset polygonal 2st W entrance bay, grand dog-leg stair, patterned brick banding, multi-pane casements, gable roof ridge on main axis + lateral gables; photos W entrance/stair/curved gable'
FP='Queue footprint 2254m2 height 5.616556167602539 floors 3 score 55.0 front azimuth 250 (nomination/photo)'
GAPS=['Unseen elevations inferred from footprint bay rhythm; undocumented inference', 'Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour']
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.45, 0.4, 0.34),trim=(0.72, 0.7, 0.66),accent=(0.3, 0.26, 0.22))

EAVE=9.5; TOTAL=13.0; AZ=250
FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 _cands.append((_d-min(_L,24)*0.9,-_L,_i)) if _L>=3 else None  # reviewer: length-weighted front edge, skip tiny segments
if _cands: FRONT=min(_cands)[2]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,3,EAVE,spacing=3.6,w=1.2,arch=False,storefront=False,win_h=1.5)
band(b,0,1.6,'stone',0.16)
bay_front(b,FRONT,2,7.0,side=0.5,size=4.2)
pediment_front(b,FRONT,EAVE,TOTAL,0.4,0.8)
chimneys(b,2,TOTAL)

# Independent review fix (separate reviewer, did not sculpt): curvilinear-gable W entrance bay/stair not legible; added entrance bay, grand stair cheeks and patterned banding; duplicate-GERS held sidecar preserved, packet model untouched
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
bay_front(b,FRONT,2,7.4,side=0.5,size=5.0); pediment_front(b,FRONT,EAVE,TOTAL+0.3,0.34,0.9); _cols(2,3.4,2.6,0.22,0.28); _fb(0.5,2.2,4.6,1.6,0,0.55,'stone'); band(b,4.4,4.75,'trim',0.16)
# DUPLICATE GERS: packet already holds 93000916 held packet; do not overwrite its model/metadata.
# Sculpt is written as a held sidecar model + held-<ref>.json in the same packet.
import json as _json, hashlib as _hl
from _oregon_builder import render as _render
_out=ROOT/'models/oregon/by-gers'/record(REF)['gers']; _out.mkdir(parents=True,exist_ok=True)
_res=b.write(_out/f'model-{REF}.gltf')
_n=sys.argv[1] if len(sys.argv)>1 else '2'
_render(_out/f'model-{REF}.gltf',ROOT/f'pipeline/manual-review/{REF}-render{_n}.png',az=325)
_side={'nrhpRef':REF,'gersId':record(REF)['gers'],'held':True,'heldReason':'Duplicate GERS with held 93000916 Bend High School; footprint 2254m2 whole school complex vs gymnasium 70x114ft (741m2), needs rematch/split','footprintMismatch':'duplicate-gers-footprint-oversize','duplicateOf':'93000916 held packet','model':f'model-{REF}.gltf','bytes':_res['bytes'],'triangles':_res['triangles'],'sha256':_hl.sha256((_out/f'model-{REF}.gltf').read_bytes()).hexdigest(),'script':f'pipeline/manual/{REF}.py','review':f'pipeline/manual-review/{REF}-REVIEW.md','evidence':[EV,FP],'gaps':GAPS,'eaveHeightM':EAVE,'totalHeightM':TOTAL,'method':'MANUAL bespoke from NRHP nomination text read + photos viewed, render-vs-photo iteration x2; held duplicate-GERS sidecar, existing packet model preserved; no generic generator, no photo textures'}
(_out/f'held-{REF}.json').write_text(_json.dumps(_side,indent=1))
print(REF,record(REF)['gers'],_res,'held-duplicate-sidecar')
