#!/usr/bin/env python3
"""Ross, John M., House (00000145), 6722 N. Central Ave., Phoenix.
Evidence read/viewed: 1929 Tudor Revival, L-plan 80.5ft frontage/93ft wing, red klinker brick, tufa trim, steep wood-shingle roof, dormers, 3 chimneys with pots, copper-hooded entry porch, 2-storey circular stair tower with conical roof at inner L. Photo 1 viewed.
MATCH: nearest 9.4m score30.6 west of Central Ave (6722 even/west side); east candidate across street rejected; L footprint 24x39m fits documented plan; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000145"; NAME="Ross, John M., House"; GERS="5e35322b-7419-4f16-9204-d0f381b78a6e"
ANG=0; EAVE=4.6; TOTAL=8.2
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-112.07506306,33.52656293)
FOOTPRINTS=[{'gersId': '5e35322b-7419-4f16-9204-d0f381b78a6e', 'version': 1, 'outline': [[-112.0749259, 33.5264659], [-112.0750167, 33.5264661], [-112.0750163, 33.526654], [-112.0749911, 33.526654], [-112.0749909, 33.5267369], [-112.0750829, 33.5267371], [-112.0750831, 33.526664], [-112.0751424, 33.526664], [-112.0751426, 33.526605], [-112.0751639, 33.526605], [-112.0751641, 33.526475], [-112.0751869, 33.526475], [-112.0751871, 33.5263882], [-112.0749261, 33.5263878], [-112.0749259, 33.5264659]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000e5870096cb045cc0c77a0f3c63c34040d949d812cd045cc0f1f9bc3d63c34040afca2a11cd045cc05f27f56569c340406e7f78a7cc045cc05f27f56569c34040d9bfa1a6cc045cc0588c5f1d6cc3404049ff8128ce045cc0810b0d1f6cc34040debe5829ce045cc082fdd7b969c34040c0a21122cf045cc082fdd7b969c340405562e822cf045cc07e74eaca67c34040c0153f7ccf045cc07e74eaca67c3404054d5157dcf045cc0af94658863c340409c25b7dccf045cc0af94658863c3404030e58dddcf045cc00a0044b060c340407a47d796cb045cc0b701e9ac60c34040e5870096cb045cc0c77a0f3c63c34040",-112.07506306,33.52656293)
T,_th=uv_transform(ANG)
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.7m panels) on the modelled block, not footprint bbox
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def cap(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def parapet(s,u0,u1,v0,v1,h,ph=0.45):
    pw(s,u0,u1,v0,v1,h,h+ph); cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h+0.08)
    s.band(u0,u1,v0,v1,h+ph-0.12,h+ph,mat='trim',off=0.18)
def _panel(s,u,v,axis,w,h0,h1,mat,off):
    # flat panel on the wall plane, panelized <=0.9m, boosted offset (no bowtie fan)
    n=max(1,round(w/0.85))
    for i in range(n):
        a=-w/2+w*i/n; b=-w/2+w*(i+1)/n
        p,q=((u+a,v),(u+b,v)) if axis=='x' else ((u,v+a),(u,v+b))
        s.seg(p,q,h0,h1,mat,off=off)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    # flat dark opening panel centred at (u,v) on a modelled wall
    if kind=='disc':
        _panel(s,u,v,axis,w*0.62,h0,h0+(h1-h0)*0.25,'accent',0.30)
        _panel(s,u,v,axis,w,h0+(h1-h0)*0.25,h0+(h1-h0)*0.75,'accent',0.30)
        _panel(s,u,v,axis,w*0.62,h0+(h1-h0)*0.75,h1,'accent',0.30); return
    if kind=='arch':
        spring=h1-w/2
        _panel(s,u,v,axis,w+0.22,h0-0.07,spring+0.1,'trim',0.22)
        _panel(s,u,v,axis,w,h0,spring,'accent',0.30)
        for i,(f0,f1,ww) in enumerate(((0,0.45,0.92),(0.45,0.8,0.68),(0.8,1.0,0.36))):
            _panel(s,u,v,axis,w*ww,spring+(h1-spring)*f0,spring+(h1-spring)*f1,'accent',0.30)
        _panel(s,u,v,axis,0.07,h0,spring,'trim',0.36); return
    _panel(s,u,v,axis,w+0.2,h0-0.07,h1+0.07,'trim',0.22)
    _panel(s,u,v,axis,w,h0,h1,'accent',0.30)
    if kind=='door':
        _panel(s,u,v,axis,w*0.62,h1-0.85,h1-0.18,'trim',0.36)
        if w>1.3: _panel(s,u,v,axis,0.08,h0,h1,'trim',0.36)
    else:
        _panel(s,u,v,axis,0.07,h0,h1,'trim',0.36)
        _panel(s,u,v,axis,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,'trim',0.36)
def dormer2(s,u,v,face,h_base,w=1.0,h=1.5,depth=1.3):
    # dormer with flat panel window (s.dormer's fan window bowties)
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.55,axis="v",over=0.12)
        wa(s,u,v,'x',w*0.62,h_base+0.25,h_base+h-0.15)
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.55,axis="u",over=0.12)
        wa(s,u,v,'y',w*0.62,h_base+0.25,h_base+h-0.15)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(0,-2)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-9,-1,-14,10,0,4.6); s.roof_gable(-9,-1,-14,10,4.6,7.4,axis='v',over=0.35)
    pw(s,-1,9,-12,2,0,3.4); s.roof_gable(-1,9,-12,2,3.4,6.0,axis='u',over=0.35)
    s.cyl(-1,3.5,2.6,0,6.4,mat='wall',seg=16); s.cone(-1,3.5,3.0,6.4,8.2,mat='roof',seg=16)
    s.cyl(-1,3.5,2.68,3.1,3.35,mat='trim',seg=16); s.cyl(-1,3.5,2.68,6.15,6.4,mat='trim',seg=16)
    pw(s,-9,-3,10,12.5,0,3.0)
    # Stage 2: openings/features
    for v in (-11,-7,-3,1,5,8):
     wa(s,-9,v,'y',1.1,1.0,2.7)
     if v<2: wa(s,9,v,'y',1.1,1.0,2.7)
    for u in (1,4,7): wa(s,u,-12,'x',1.2,0.4,2.8,'door')
    for u in (-7,-5,-3): wa(s,u,10,'x',1.0,1.0,2.7)
    wa(s,-6,12.5,'x',1.3,0.2,2.8,'door')
    wa(s,-1,6.1,'x',0.8,3.2,5.6); wa(s,1.6,3.5,'y',0.8,3.2,5.6)
    for v in (-9,-5,-1,3): wa(s,-9,v,'y',1.0,3.1,4.35)
    for u in (-7,-5,-3): wa(s,u,10,'x',1.0,3.1,4.35)
    for u in (1,4,7): dormer2(s,u,-10.2,'S',3.9,w=1.1,h=1.2,depth=1.4)
    # Stage 3: materials/refinement
    for u,v in ((-5,-10),(-5,6),(4,-5)): s.chimney(u,v,5.6,7.9,0.8)
    s.roof_gable(-7.4,-4.6,10,13.7,3.05,3.95,axis='v',over=0.18,mat='roof')
    for u in (-7.1,-4.9): s.column(u,13.4,0,3.05,0.14)
    wa(s,-7.6,12.5,'x',0.8,0.9,2.6); wa(s,-4.4,12.5,'x',0.8,0.9,2.6)
    s.steps(((-7,13.7),(-5,13.7)),0.5,w=1.8,top=0.3,n=2)
    s.band(-9,-1,-14,10,4.35,4.6,mat='trim',off=0.18); s.band(-1,9,-12,2,3.15,3.4,mat='trim',off=0.18)
    wa(s,-6,12.5,'x',0.7,3.6,4.3,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.2m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
