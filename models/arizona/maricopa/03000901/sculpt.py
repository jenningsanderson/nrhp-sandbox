#!/usr/bin/env python3
"""Rancho Arroyo (03000901), 6737 N. 20th St., Phoenix.
Evidence read/viewed: Mid-1920s Pueblo Revival adobe main house (guesthouse/garage not modelled), grey-green stucco, flat parapet roofs, projecting vigas, wood lintels, covered/open patios, beehive fireplace, French doors, segmented living-room window. Text detailed; photo 1 aerial only.
MATCH: nearest 6.2m score33.8 angled 199m2 main-house footprint; guesthouse NW rejected; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 30deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000901"; NAME="Rancho Arroyo"; GERS="4c187c83-6793-4517-ad98-50bf556c8fd3"
ANG=30; EAVE=3.4; TOTAL=4.1
WALL=[0.58, 0.62, 0.55, 1]; ROOF=[0.42, 0.3, 0.2, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.03819727,33.53616409)
FOOTPRINTS=[{'gersId': '4c187c83-6793-4517-ad98-50bf556c8fd3', 'version': 1, 'outline': [[-112.038144, 33.5361626], [-112.0382165, 33.5362219], [-112.038245, 33.5361978], [-112.0382761, 33.5362233], [-112.0382693, 33.5362291], [-112.0383066, 33.5362596], [-112.0383528, 33.5362204], [-112.038231, 33.5361207], [-112.0382501, 33.5361045], [-112.0382251, 33.536084], [-112.0382051, 33.5361009], [-112.0382014, 33.5360979], [-112.0381692, 33.5361252], [-112.038138, 33.5360996], [-112.0380539, 33.5361709], [-112.038081, 33.5361931], [-112.0381127, 33.5361662], [-112.0381264, 33.5361775], [-112.038144, 33.5361626]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000792288f370025cc04e2be0f9a0c44040ba6a9e2372025cc012f351eba2c44040130f289b72025cc0f4972721a2c44040fb6d991d73025cc0366d10f7a2c4404036fc130173025cc0eed4b727a3c44040248e869d73025cc041159227a4c44040716d4d5f74025cc059b9bcdea2c4404060ac6f6072025cc0b49a649a9fc4404066248cb072025cc0855e7f129fc44040ba98b04772025cc056f487669ec4404096c2cdf371025cc0976d4cf49ec4404055ea48e471025cc026fa21db9ec44040ba6d3a5d71025cc0de4724c09fc4404008af5dda70025cc008b364e99ec440400eff9f796f025cc09048803fa1c4404056664aeb6f025cc0a16bbaf9a1c44040fc03407070025cc03c1c1318a1c440404f47b6a970025cc0efacdd76a1c44040792288f370025cc04e2be0f9a0c44040",-112.03819727,33.53616409)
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
    pw(s,-10,10,-5,5,0,3.4); parapet(s,-10,10,-5,5,3.4,0.5)
    pw(s,-4,6,5,8,0,2.9); parapet(s,-4,6,5,8,2.9,0.4)
    # angled plan wings following footprint diagonal/patio plan (not a plain rectangle)
    s.prism([(-10,-5),(-2,-5),(-6.5,-11),(-13,-8)],0,2.55,mat='wall',cap='trim')
    s.prism([(10,-3.5),(14.5,0.5),(10,4.5)],0,3.0,mat='wall',cap='trim')
    # Stage 2: openings/features
    for u in (-8,-4,0,4,8): wa(s,u,-5,'x',1.3,0.4,2.7,'door')
    for u in (-7,-2,3,8): wa(s,u,5,'x',1.2,1.0,2.6)
    wa(s,2,-5,'x',2.4,1.0,2.7)  # segmented living-room window between French-door bays
    for v in (-3,0,3): wa(s,-10,v,'y',1.1,1.0,2.6); wa(s,10,v,'y',1.1,1.0,2.6)
    # Stage 3: materials/refinement
    for u in range(-9,10,2):
     s.box(u-0.11,u+0.11,-5.7,-4.7,3.05,3.27,mat='roof'); s.box(u-0.11,u+0.11,4.7,5.7,3.05,3.27,mat='roof')
    s.box(-6,6,-8,-5,2.75,2.95,mat='roof')
    for u in (-5.5,0,5.5): s.column(u,-7.7,0,2.75,0.13,mat='roof')
    s.cone(7,-6.2,0.85,0,1.9,mat='wall',seg=10)
    for u in (-8,-4,0,4,8): s.box(u-0.85,u+0.85,-5.28,-5.02,2.78,2.98,mat='roof')  # wood lintels
    for uu,vv in ((-12.2,-7.6),(-6.8,-10.4)): s.column(uu,vv,0,2.55,0.13,mat='roof')  # angled patio posts
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.1m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
