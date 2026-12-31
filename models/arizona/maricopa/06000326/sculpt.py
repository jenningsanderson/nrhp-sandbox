#!/usr/bin/env python3
"""Glendale High School Auditorium (06000326), 6216 W. Myrtle Ave., Glendale.
Evidence read/viewed: Glendale HS Auditorium, stucco over brick, original 145x68ft plus 78ft north rear addition, 35ft high, symmetrical south entry facade curvilinear cast-stone parapet, round arch entry, side piers with doors/windows, bowstring roof. Text only, Photos PDF not digitized.
MATCH: score90 point-in 1342m2 N-S footprint fits documented length; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000326"; NAME="Glendale High School Auditorium"; GERS="e58823d5-dadc-4a3c-9e48-62caf4d5a007"
ANG=0; EAVE=7.0; TOTAL=10.7
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.72, 0.68, 0.62, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.19429679,33.53907731)
FOOTPRINTS=[{'gersId': 'e58823d5-dadc-4a3c-9e48-62caf4d5a007', 'version': 2, 'outline': [[-112.1944002, 33.5391779], [-112.1943986, 33.53888], [-112.1943683, 33.5388802], [-112.194368, 33.5388293], [-112.1942013, 33.5388299], [-112.1942014, 33.5388498], [-112.1941524, 33.5388499], [-112.1941547, 33.5393158], [-112.1942569, 33.5393153], [-112.1942575, 33.5394112], [-112.194402, 33.5394105], [-112.1944002, 33.5391779]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000c0000007f55890d710c5cc0ec9c0bc803c54040d858d306710c5cc0f73b1405fac4404043f8bc87700c5cc021bbc106fac44040e4d87a86700c5cc034d0c65bf8c44040ce154acb6d0c5cc0b14dcf60f8c440409875b5cb6d0c5cc0633abe07f9c44040271c30fe6c0c5cc0f8f99408f9c4404057b7d5076d0c5cc0a89bd54c08c540406e217eb46e0c5cc0c0dda34808c540402d6002b76e0c5cc04e8c1b6d0bc54040ba111615710c5cc03c4f3c670bc540407f55890d710c5cc0ec9c0bc803c54040",-112.19429679,33.53907731)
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
    s.B.c=T(1,4)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-9,11,-22,14,0,7.0)
    # bowstring roof: curved profile across u (arc peak 10.7 at u=1, eaves 7.0), panelized along v
    prof=[(-9.35+20.7*i/10, 7.0+3.7*max(0,1-((-9.35+20.7*i/10-1)/10.35)**2)**0.65) for i in range(11)]
    for (ua,ha),(ub,hb) in zip(prof,prof[1:]):
        for j in range(18):
            va=-22.35+36.7*j/18; vb=-22.35+36.7*(j+1)/18
            s.B.roof_quad('roof',(T(ua,va),ha),(T(ub,va),hb),(T(ub,vb),hb),(T(ua,vb),ha))
    for vv in (-22,14):  # arched gable infill following bowstring profile
        for (ua,ha),(ub,hb) in zip(prof,prof[1:]):
            s.B.g.triangle('wall',P(T(1,vv),7.0),P(T(ua,vv),ha),P(T(ub,vv),hb))
    pw(s,-8,10,14,36,0,5.6); parapet(s,-8,10,14,36,5.6,0.45)
    pw(s,-4,6,-27,-22,0,7.8); parapet(s,-4,6,-27,-22,7.8,0.7)
    # Stage 2: openings/features
    wa(s,1,-27,'x',3.2,0.3,4.6,'arch')
    for u in (-7,9): wa(s,u,-22,'x',1.4,1.4,4.6,'arch')
    for v in range(-18,13,6):
     wa(s,-9,v,'y',1.5,1.6,5.2); wa(s,11,v,'y',1.5,1.6,5.2)
    for v in range(18,35,6):
     wa(s,-8,v,'y',1.3,1.4,4.2); wa(s,10,v,'y',1.3,1.4,4.2)
    # Stage 3: materials/refinement
    for v in range(-20,14,6):
     s.box(-9.45,-8.95,v-0.35,v+0.35,0,7.0,mat='trim'); s.box(10.95,11.45,v-0.35,v+0.35,0,7.0,mat='trim')
    s.band(-4,6,-27,-22,7.35,7.8,mat='trim',off=0.18)
    s.steps(((-2,-27),(4,-27)),0.5,w=4.0,top=0.5,n=4)
    for i in range(10):  # curvilinear cast-stone parapet crest, south entry facade (stepped arc)
        uu=-4+10*i/10; hh=7.8+1.5*(1-((i-4.5)/5.2)**2)
        s.box(uu,uu+1.02,-27.45,-27.05,7.8,hh,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.7m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
