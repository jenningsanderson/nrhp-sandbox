#!/usr/bin/env python3
"""Buckhorn Baths Motel (05000421), 5900 E. Main St., Mesa.
Evidence read/viewed: Buckhorn Baths motel units row (complex; bathhouse/office/cottages not modelled), Pueblo Revival rough stucco, flat stepped parapets, false vigas, clay tile porch covers, wood headers/posts. Photo 1 viewed, sign lettering not modelled.
MATCH: nearest 18.5m score21.5, 99x10m north motel-unit row fits documented L plan; south complex rejected for this model; identity_held complex, one wing modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000421"; NAME="Buckhorn Baths Motel"; GERS="059ecd0c-4c79-45fa-ae73-a8b316c1c7bc"
ANG=0; EAVE=3.6; TOTAL=4.4
WALL=[0.82, 0.72, 0.6, 1]; ROOF=[0.62, 0.34, 0.22, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.70270098,33.41679472)
FOOTPRINTS=[{'gersId': '059ecd0c-4c79-45fa-ae73-a8b316c1c7bc', 'version': 4, 'outline': [[-111.7031269, 33.4168055], [-111.7031242, 33.4167452], [-111.7020621, 33.4167785], [-111.7020648, 33.4168389], [-111.7031269, 33.4168055]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000061cf80700ed5bc07fa5f3e159b54040ad01a5fcffec5bc0eb611ee857b54040b6d0df95eeec5bc0859675ff58b540400feb32a1eeec5bc0ae9921fa5ab54040061cf80700ed5bc07fa5f3e159b54040",-111.70270098,33.41679472)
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
    s.B.c=T(10,0)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-35,55,-4.5,4.5,0,3.6); cap(s,-34.7,54.7,-4.2,4.2,3.75,mat='trim')
    for i in range(9): pw(s,-35+i*10,-25+i*10,-4.5,4.5,3.6,4.05+(i%2)*0.35)
    # Stage 2: openings/features
    for u in range(-31,54,7):
     wa(s,u,-4.5,'x',1.0,0.2,2.5,'door')
     wa(s,u+2.6,-4.5,'x',1.3,1.1,2.5)
     wa(s,u,4.5,'x',1.2,1.1,2.5)
    # Stage 3: materials/refinement
    s.roof_shed_v(-35,55,-6.2,-4.5,2.75,3.15,over=0.15,mat='roof')
    for u in range(-33,55,12): s.column(u,-5.9,0,2.75,0.13,mat='roof')
    for u in range(-34,55,6): s.box(u-0.1,u+0.1,-5.1,-4.2,3.25,3.45,mat='roof')
    s.box(55,55.7,-2.5,2.5,0,6.2,mat='trim'); s.box(55.7,55.9,-2.2,2.2,3.6,6.0,mat='trim')  # blank pale sign panel, lettering not modelled (no accent-black)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.4m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
