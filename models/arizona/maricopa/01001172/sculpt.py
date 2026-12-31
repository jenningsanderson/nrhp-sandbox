#!/usr/bin/env python3
"""Tubercular Cabin (01001172), 6140 Skyline Dr., Cave Creek.
Evidence read/viewed: 1919/20 one-room tubercular cabin 10ft2x12ft2, vertical bead siding, gabled roll roof, canvas awning sashes three sides, louvered door, on slab at Cave Creek Museum NW corner. Photos insufficient in render; text detailed.
MATCH: nearest 518m2 museum complex rejected as merged; 71m2 west footprint is only small structure, modelled block shrunk to documented cabin size centred on it; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01001172"; NAME="Tubercular Cabin"; GERS="e0958177-5b76-4b82-84dd-090b318042b5"
ANG=0; EAVE=2.4; TOTAL=3.4
WALL=[0.76, 0.68, 0.56, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-111.94862602,33.8290427)
FOOTPRINTS=[{'gersId': 'e0958177-5b76-4b82-84dd-090b318042b5', 'version': 4, 'outline': [[-111.9486588, 33.8290767], [-111.9486573, 33.8289907], [-111.9485768, 33.8289917], [-111.9485784, 33.8290777], [-111.9486588, 33.8290767]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000024466d3b6fc5bc01430702f1fea404025a71bcdb6fc5bc01598045e1cea4040a36f777bb5fc5bc0e61368661cea40404a6c2d82b5fc5bc0e4abd3371fea4040024466d3b6fc5bc01430702f1fea4040",-111.94862602,33.8290427)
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
    s.B.c=T(0,0)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-1.6,1.6,-1.9,1.9,0,2.4); s.roof_gable(-1.6,1.6,-1.9,1.9,2.4,3.4,axis='v',over=0.3)
    s.box(-1.9,1.9,-2.2,2.2,0,0.15,mat='trim')
    # Stage 2: openings/features
    wa(s,0,-1.9,'x',0.9,0.15,2.1,'door')
    wa(s,-1.6,0,'y',1.8,1.0,2.1); wa(s,1.6,0,'y',1.8,1.0,2.1); wa(s,0,1.9,'x',1.8,1.0,2.1)
    # Stage 3: materials/refinement
    # canvas awning sashes: sloped pale canvas panels + valance over E/W/N sashes
    for sgn in (-1,1):
        for i in range(2):
            a=-1.05+1.05*i; b=a+1.05
            s.B.roof_quad('trim',(T(sgn*1.62,a),2.32),(T(sgn*1.62,b),2.32),(T(sgn*2.5,b),1.92),(T(sgn*2.5,a),1.92))
        s.box(min(sgn*2.42,sgn*2.52),max(sgn*2.42,sgn*2.52),-1.05,1.05,1.68,1.94,mat='trim')
        s.column(sgn*2.42,-0.95,0,1.85,0.035); s.column(sgn*2.42,0.95,0,1.85,0.035)
    for i in range(2):
        a=-1.05+1.05*i; b=a+1.05
        s.B.roof_quad('trim',(T(a,1.92),2.32),(T(b,1.92),2.32),(T(b,2.8),1.92),(T(a,2.8),1.92))
    s.box(-1.05,1.05,2.72,2.82,1.68,1.94,mat='trim')
    for hh in (0.55,0.9,1.25,1.6): _panel(s,0,-1.9,'x',0.8,hh,hh+0.09,'trim',0.38)  # louver slats on door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.4m/total 3.4m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
