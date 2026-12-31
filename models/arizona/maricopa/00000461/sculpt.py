#!/usr/bin/env python3
"""Tempe Woman's Club (00000461), 1290 S. Mill Ave., Tempe.
Evidence read/viewed: 1936 single-storey adobe/stucco, main hall approx 36x76ft medium gable, smaller south wing 16x57ft perpendicular centre gable, wood siding gable ends, entry offset into south wing on Mill Ave. Photo 1 east facade viewed.
MATCH: nearest 9.9m score30.1 west of Mill Ave, 379m2/8.5m height fits hall+wing; NW house rejected; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00000461"; NAME="Tempe Woman's Club"; GERS="d84d53c1-9791-4eb6-9d91-5be52ed2bb05"
ANG=0; EAVE=4.2; TOTAL=6.8
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.94023429,33.415072)
FOOTPRINTS=[{'gersId': 'd84d53c1-9791-4eb6-9d91-5be52ed2bb05', 'version': 1, 'outline': [[-111.94015, 33.415049], [-111.940151, 33.415166], [-111.940403, 33.415165], [-111.940402, 33.415013], [-111.940192, 33.415013], [-111.940192, 33.415049], [-111.94015, 33.415049]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000067d5e76a2bfc5bc0679e5c5320b540404f93196f2bfc5bc0a034d42824b54040dc8310902ffc5bc0d0b8702024b54040f4c5de8b2ffc5bc01a355f251fb540407efd101b2cfc5bc01a355f251fb540407efd101b2cfc5bc0679e5c5320b5404067d5e76a2bfc5bc0679e5c5320b54040",-111.94023429,33.415072)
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
    s.B.c=T(-3,2)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-14,8,0,11,0,4.2); s.roof_gable(-14,8,0,11,4.2,6.8,axis='u',over=0.4,gable='roof')  # wood-siding gable ends (dark roof palette)
    pw(s,0,8,-6,0,0,3.4); s.roof_gable(0,8,-6,0,3.4,5.3,axis='v',over=0.35,gable='roof')
    # Stage 2: openings/features
    for u in (-11,-7,-3,1,5): wa(s,u,0,'x',1.5,1.0,3.1); wa(s,u,11,'x',1.5,1.0,3.1)
    wa(s,8,5.5,'y',1.6,1.2,2.8)
    wa(s,8,-3,'y',1.2,0.2,2.6,'door')
    for v in (-4,-1): wa(s,0,v,'y',1.0,1.1,2.7)
    # Stage 3: materials/refinement
    wa(s,8,5.5,'y',0.8,5.0,5.9,'disc')
    s.band(-14,8,0,11,3.95,4.2,mat='trim',off=0.18)
    for i in range(5):  # horizontal wood-siding strips on east gable end, narrowing to ridge
        hh=4.35+i*0.45; ww=4.6-i*0.95; s.box(7.95,8.12,5.5-ww,5.5+ww,hh,hh+0.16,mat='roof')
    s.box(8,9.2,-4.2,-1.8,0,0.25,mat='trim'); s.steps(((8,-4),(8,-2)),0.5,w=1.8,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.8m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
