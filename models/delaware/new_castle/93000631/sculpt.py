#!/usr/bin/env python3
"""Tatnall, Joseph, House (S. James St., W side, near Christiana Cr., Christiana Hundred, Newport).
Evidence: NPS Text Section 7 + Photos viewed (cache-NC33). 'five bays wide, two rooms deep, 2-1/2 stories in height with a gambrel roof', principal facade south to Christiana Creek; ca.1750 east two bays + later-18th-c. west three bays; ca.1915 1-1/2-story gambrel ell on north, one-story hip-roofed brick sunporch east end, vault with false hipped roof west end. Brick partially stuccoed (stucco south/east, exposed brick north/west), slate gambrel, pent roof spans south facade, central 8-panel door + 4-pane transom, 9/9 east + 12/12 west first floor, 6/9 second floor all five bays, east end four small second-story windows + attic window, west attic two 6/3. Photo p.1 south/east viewed.
MATCH: Top candidate chosen: exact name 'Joseph Tatnall House', dist 0.3 m; footprint main rectangle + north ell + west vault projection matches text. East sunporch taken as east strip of footprint (inferred split). Anchor = footprint ring vertex-mean, unverified.
Frame u at 25 deg from east, v 90 deg CCW; no procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; inferred splits are labelled in the docstring/README.
"""
import math, sys
from pathlib import Path
REF="93000631"; NAME="Tatnall, Joseph, House"; GERS="f093898d-4fff-49ed-9182-947ae3bcca42"
ANG=25; EAVE=5.6; TOTAL=8.6
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.36, 0.38, 0.42, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.60955985833333, 39.71090218333333)
FOOTPRINTS=[
 {'gersId': 'f093898d-4fff-49ed-9182-947ae3bcca42', 'version': 2, 'outline': [[-75.6095127, 39.7109922], [-75.6095851, 39.7109695], [-75.6095583, 39.7109293], [-75.6096294, 39.7109035], [-75.6096173, 39.7108859], [-75.6096482, 39.7108746], [-75.6096213, 39.710824], [-75.6095918, 39.7108364], [-75.6095838, 39.7108251], [-75.6094215, 39.7108849], [-75.6094644, 39.710954], [-75.6094845, 39.7109468], [-75.6095127, 39.7109922]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000c93f8e4102e752c0055bdbca01db43404028397103e752c00b7a6f0c01db434058e0d00003e752c053a236bbffda434087eb072b04e752c0548ec9e2feda4340daa447f803e752c001d8254ffeda43402d44e27904e752c04e475bf0fdda43407b9c0e0904e752c0209be447fcda43403a3a538d03e752c03767e9affcda4340f84ac56b03e752c085d61e51fcda4340acfe08c300e752c0315cc246feda4340e184f87601e752c0ee7a698a00db4340cfba46cb01e752c01299034e00db4340c93f8e4102e752c0055bdbca01db4340",-75.60955985833333,39.71090218333333)
T,_th=uv_transform(ANG)

def gambrel_u(s,u0,u1,v0,v1,eave,mid,ridge):
    vm=(v0+v1)/2; prof=[(v0,eave),(v0+1.15,mid),(vm,ridge),(v1-1.15,mid),(v1,eave)]
    for (va,ha),(vb,hb) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(s.T(u0-0.35,va),ha),(s.T(u1+0.35,va),ha),(s.T(u1+0.35,vb),hb),(s.T(u0-0.35,vb),hb))
    for u in (u0,u1):
        for (va,ha),(vb,hb) in zip(prof,prof[1:]):
            s.B.g.triangle("wall",P(s.T(u,va),ha),P(s.T(u,vb),hb),P(s.T(u,vm),eave))
def massing(s):
    s.walls(-5.5,8.0,-6.9,1.7,0,5.6); gambrel_u(s,-5.5,8.0,-6.9,1.7,5.6,7.5,8.6)  # main, slate gambrel
    s.walls(1.4,7.9,1.7,7.7,0,5.0); s.roof_gable(1.4,7.9,1.7,7.7,5.0,7.4,axis="v",over=0.35)  # north ell (gambrel approx.)
    s.walls(8.0,9.9,-6.7,1.7,0,3.0,mat='wall'); s.roof_hip(8.0,9.9,-6.7,1.7,3.0,4.1,inset=0.8,over=0.25)  # east sunporch
    s.walls(-8.4,-5.5,-5.6,0.4,0,3.2,mat='wall'); s.roof_hip(-8.4,-5.5,-5.6,0.4,3.2,4.3,inset=1.1,over=0.25)  # west vault, false hip
    s.box(-5.6,8.1,-7.8,-6.8,3.25,3.5,mat='roof')  # south pent roof slab
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    ts=[(i+0.5)/5 for i in range(5)]  # five-bay south facade
    W((8.0,-6.9),(-5.5,-6.9),[ts[0],ts[1],ts[3],ts[4]],1.1,0.95,2.95); W((8.0,-6.9),(-5.5,-6.9),ts,1.0,3.75,5.25)
    s.win(((8.0,-6.9),(-5.5,-6.9)),0.5,1.3,0.15,3.15,"door")
    W((-5.5,1.7),(8.0,1.7),[0.12,0.32,0.82],1.05,0.95,2.95); W((-5.5,1.7),(8.0,1.7),[0.12,0.32,0.62,0.82],0.95,3.75,5.25)
    W((8.0,-6.9),(8.0,1.7),[0.18,0.4,0.62,0.84],0.7,3.9,4.9); W((8.0,-6.9),(8.0,1.7),[0.5],0.65,6.3,7.2)
    W((-5.5,1.7),(-5.5,-6.9),[0.38,0.62],0.8,6.2,7.1)  # west attic
    W((9.9,-6.7),(9.9,1.7),[0.25,0.5,0.75],1.15,0.8,2.6)  # sunporch glazing
    W((1.4,7.7),(7.9,7.7),[0.3,0.7],1.0,0.95,2.9); W((1.4,7.7),(7.9,7.7),[0.3,0.7],0.9,3.6,4.9)
    W((7.9,1.7),(7.9,7.7),[0.5],1.0,0.95,2.9); W((1.4,7.7),(1.4,1.7),[0.5],1.0,0.95,2.9)
def refine(s):
    s.band(-5.5,8.0,-6.9,1.7,5.35,5.6,mat='trim',off=0.09)  # boxed cornice
    s.band(-5.5,8.0,-6.9,1.7,0.55,0.8,mat='trim',off=0.07)  # water table
    s.chimney(6.6,-2.6,6.8,9.0,w=0.9,mat='wall'); s.chimney(-3.6,-2.6,6.8,9.0,w=0.9,mat='wall')
    s.steps(((0.1,-6.9),(2.4,-6.9)),0.5,w=2.0,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/gambrel ridge 8.6, ell ridge 7.4 m from 2.5 stories + photo; Overture height 4.92 m below eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
