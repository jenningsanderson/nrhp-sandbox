#!/usr/bin/env python3
"""Memorial Gymnasium (77000466), University of Idaho campus, Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1927-28 collegiate Gothic brick, outset 80ft memorial tower with corbelled Tudor-arched precast stone entry, stained glass with Tudor caps/tracery on buttressed tower three sides, frieze figures, octagonal bell tower rising 24ft above frieze, three-story gymnasium eight bays demarcated by modified buttresses, glazed tile inset panels, skylights, 160x108ft gym floor, pool lower level. Photo front from north: steep gabled gym, tall tower right of center.
MATCH: Point-in-footprint, named Memorial Gym score110, 2680m2 complex outline; gym+tower modelled dominant, south pool/addition protrusions demoted. Candidate bc0e5f93-c2ac-40d2-9f0a-a095269f6740 v2 score 110.0 dist 0.0m area 2680.4m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-117.01365084137932, 46.72649983793104], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000466"; NAME="Memorial Gymnasium"; GERS="bc0e5f93-c2ac-40d2-9f0a-a095269f6740"
ANG=0; EAVE=14.0; TOTAL=24.4
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.01365084137932,46.72649983793104)
FOOTPRINTS=[{'gersId': 'bc0e5f93-c2ac-40d2-9f0a-a095269f6740', 'version': 2, 'outline': [[-117.0143124, 46.7266484], [-117.0143131, 46.7263506], [-117.0138682, 46.7263501], [-117.0138684, 46.7262528], [-117.0138185, 46.7262527], [-117.0138184, 46.7263458], [-117.013709, 46.7263457], [-117.0137091, 46.7263046], [-117.0135477, 46.7263046], [-117.0135477, 46.7262426], [-117.0134807, 46.7262426], [-117.0134809, 46.7263404], [-117.013386, 46.7263405], [-117.0133861, 46.7264015], [-117.0133771, 46.7264015], [-117.0133805, 46.7265912], [-117.0133475, 46.7265915], [-117.0133488, 46.7266563], [-117.0134016, 46.7266558], [-117.0134028, 46.7267106], [-117.0135239, 46.7267101], [-117.0135338, 46.7267144], [-117.0135592, 46.7267162], [-117.0135782, 46.7267021], [-117.0135688, 46.7266802], [-117.0135949, 46.7266802], [-117.0135949, 46.7266569], [-117.0142081, 46.7266571], [-117.0142081, 46.7266483], [-117.0143124, 46.7266484]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001e000000587b8e7eea405dc06ad894d0025d4740e1197e81ea405dc00a37740ef95c4740155d7237e3405dc02179420af95c4740aa1c4938e3405dc070500cdaf55c47401b65fd66e2405dc0dc9035d9f55c474051059266e2405dc0214b30e6f85c47404caab69be0405dc08d8b59e5f85c4740160a229ce0405dc099f7938cf75c4740e81b2cf7dd405dc099f7938cf75c4740e81b2cf7dd405dc023fb7b84f55c4740246827dedc405dc023fb7b84f55c4740b927fededc405dc0bce1e3b8f85c47405a0ef450db405dc051a1bab9f85c4740256e5f51db405dc0f7216fb9fa5c4740fbc09f2bdb405dc0f7216fb9fa5c4740dd79e239db405dc0dcc7c0f0005d4740effe78afda405dc09a0645f3005d474037dcecb4da405dc058f7d912035d4740b36d6292db405dc07039a80e035d474030eb6a97db405dc009545ada045d4740b80d5993dd405dc0219628d6045d47400019dfbcdd405dc021c43afa045d4740d6236827de405dc0983c5409055d4740113c1977de405dc09eb70c93045d4740be0fac4fde405dc04bd356db035d47401db924bdde405dc04bd356db035d47401db924bdde405dc0d574e217035d4740a73517c9e8405dc0fef38f19035d4740a73517c9e8405dc0d518becf025d4740587b8e7eea405dc06ad894d0025d4740",-117.01365084137932,46.72649983793104)
T,_th=uv_transform(ANG)


def op(s,face,c,fix,w,h0,h1,kind="rect"):
    # seated proud opening: trim surround + dark glazing box (no fan/X muntins)
    sgn=-1 if face in "SW" else 1
    def seg(half,d0,d1,hh0,hh1,mat):
        b0,b1=fix+sgn*d0,fix+sgn*d1
        if face in "SN": s.box(c-half,c+half,min(b0,b1),max(b0,b1),hh0,hh1,mat=mat)
        else: s.box(min(b0,b1),max(b0,b1),c-half,c+half,hh0,hh1,mat=mat)
    seg(w/2+0.09,-0.03,0.07,h0-0.07,h1+0.07,"trim")
    if kind=="arch":
        seg(w/2,-0.02,0.13,h0,h1-w*0.28,"accent")
        seg(w*0.36,-0.02,0.13,h1-w*0.28,h1-w*0.10,"accent")
        seg(w*0.20,-0.02,0.13,h1-w*0.10,h1,"accent")
    elif kind=="gothic":
        seg(w/2,-0.02,0.13,h0,h1-w*0.42,"accent")
        seg(w*0.34,-0.02,0.13,h1-w*0.42,h1-w*0.18,"accent")
        seg(w*0.16,-0.02,0.13,h1-w*0.18,h1,"accent")
        seg(0.035,-0.02,0.16,h0,h1-w*0.3,"trim")
    elif kind=="door":
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,h1-0.55,h1-0.48,"trim")
    else:
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim")
        if w>1.25: seg(0.035,-0.02,0.16,h0,h1,"trim")
def dorm(s,u,v,face,base,w=1.9,h=1.9,depth=1.8):
    if face in "SN":
        v1=v+depth if face=="S" else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),base,base+h,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),base+h,base+h+w*0.55,axis="v",over=0.14)
        op(s,face,u,v,w*0.58,base+0.3,base+h-0.2)
    else:
        u1=u+depth if face=="W" else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,base,base+h,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",over=0.14)
        op(s,face,v,u,w*0.58,base+0.3,base+h-0.2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=s.T(-20,0)
    # gym inset in too-big complex outline; south pool/additions demoted low
    s.walls(-49.0,6.0,-16.0,17.0,0,14.0)
    s.roof_gable(-49.0,6.0,-16.0,17.0,14.0,19.5,axis="u",over=0.4)
    s.walls(-16.0,13.0,-27.0,-16.0,0,7.0)
    s.box(-16.2,13.2,-27.2,-15.8,7.0,7.45,mat="roof")
    for u in (-10.0,-2.0,6.0): op(s,'S',u,-27.0,1.6,2.0,5.4,'gothic')
    # outset memorial tower: 80ft total, frieze 56ft, bell tower 24ft above
    s.walls(6.0,19.0,8.0,23.5,0,17.1)
    for u,v in ((6.0,23.5),(19.0,23.5),(6.0,8.0),(19.0,8.0)):
        s.box(u-0.65,u+0.65,v-0.65,v+0.65,0,12.0,mat="wall")
        s.box(u-0.48,u+0.48,v-0.48,v+0.48,12.0,16.2,mat="wall")
    s.band(6.0,19.0,8.0,23.5,15.9,17.1,mat="trim",off=0.16)
    for u in (8.5,11.0,14.0,16.5):
        s.box(u-0.45,u+0.45,23.5,23.88,16.0,17.0,mat="trim")
    s.cyl(12.5,18.5,2.7,17.1,23.2,mat="wall",seg=8)
    s.cyl(12.5,18.5,3.0,22.55,23.2,mat="trim",seg=8)
    s.cone(12.5,18.5,3.1,23.2,24.4,mat="roof",seg=8)
    op(s,'N',12.5,21.17,1.1,18.2,22.2,'gothic')
    op(s,'E',18.5,15.17,1.1,18.2,22.2,'gothic')
    op(s,'W',18.5,9.83,1.1,18.2,22.2,'gothic')
    # corbelled Tudor entry + stained glass on three tower sides
    s.box(10.1,14.9,23.5,23.78,0,6.0,mat="trim")
    s.box(10.8,14.2,23.78,23.98,0,4.4,mat="accent")
    s.box(11.4,13.6,23.78,23.98,4.4,5.4,mat="accent")
    s.box(12.0,13.0,23.78,23.98,5.4,6.0,mat="accent")
    s.box(10.0,15.0,23.5,25.2,0,0.35,mat="trim")
    op(s,'N',12.5,23.5,2.4,7.0,14.8,'gothic')
    op(s,'E',15.75,19.0,2.4,7.0,14.8,'gothic')
    op(s,'W',15.75,6.0,2.4,7.0,14.8,'gothic')
    # eight gym bays: modified buttresses, tall windows, glazed-tile panels
    for i in range(9):
        u=-49.0+i*6.875
        s.box(u-0.55,u+0.55,16.55,17.7,0,14.6,mat="wall")
        s.box(u-0.55,u+0.55,-17.7,-16.55,0,14.6,mat="wall")
    for i in range(8):
        u=-49.0+(i+0.5)*6.875
        op(s,'N',u,17.0,2.6,4.2,11.8,'gothic')
        op(s,'S',u,-16.0,2.6,4.2,11.8,'gothic')
        s.box(u-1.7,u+1.7,17.0,17.24,12.2,12.9,mat="trim")
        s.box(u-1.7,u+1.7,-17.24,-17.0,12.2,12.9,mat="trim")
    op(s,'W',0.5,-49.0,2.6,4.2,11.8,'gothic')
    s.band(-49.0,6.0,-16.0,17.0,12.9,13.5,mat="trim",off=0.12)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.0m/total 26.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
