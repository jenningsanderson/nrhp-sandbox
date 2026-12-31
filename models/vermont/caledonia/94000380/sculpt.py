#!/usr/bin/env python3
"""Morency Paint Shop and Apartment Building (94000380), St. Johnsbury, Caledonia County, VT.
Evidence: 2.5-story gable-front Queen Anne building (1890), 8 apartments, clapboards, asphalt roof, concrete-covered brick foundation, gable wall dormer east slope, two interior ridge chimneys (Section 7).
Evidence: 2-story Queen Anne front porch (turned posts/balusters, differing levels), 2-story polygonal bay in second front bay; 2-story rear wing, 2-3-story flat-roof rear ell (former barn), c.1924 garage ell.
Evidence: Footprint merges main block + rear wing/ells (509m2); all masses modelled.
Match: confident (point-in-footprint, score 90). Chosen acf8318f-07e4-48f4-b304-cd5f86588604 score 90.0 dist 0.0m.
Footprint problem: complex merged footprint; rear ells simplified to masses
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -82.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="94000380"; NAME='Morency Paint Shop and Apartment Building'; GERS="acf8318f-07e4-48f4-b304-cd5f86588604"
ANG=-82.2; EAVE=7.6; TOTAL=10.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.00790912, 44.42038273)
FOOTPRINTS=[
 {'gersId': 'acf8318f-07e4-48f4-b304-cd5f86588604', 'version': 1, 'outline': [[-72.0079286, 44.4205687], [-72.0080808, 44.420554], [-72.0080231, 44.4202498], [-72.0078943, 44.4202622], [-72.0078983, 44.4202833], [-72.0077647, 44.4202962], [-72.0077837, 44.4203964], [-72.007906, 44.4203845], [-72.0079119, 44.4204155], [-72.0078998, 44.4204167], [-72.0079286, 44.4205687]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000ff6cf5e6810052c0511cf631d53546406fee5465840052c0db19a6b6d435464034075273830052c04593d5beca354640ca141857810052c05d5fda26cb3546406a0cdf67810052c00947dad7cb3546400c2483377f0052c009d11044cc354640483c34877f0052c096ad9a8ccf3546404ddc2a88810052c0669fc728cf354640f3efe9a0810052c0a19dd32cd035464047a9296e810052c09b98e436d0354640ff6cf5e6810052c0511cf631d5354640",-72.00790912,44.42038273)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # stage-5 helpers (explicit local primitives; dimensions at call sites)
    def panel(seg,t,w,h0,h1,mat='accent',off=0.10):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def shutters(seg,ts,w,h0,h1):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**.5
        for t in ts:
            for d in (-(w/2+0.30),(w/2+0.30)): panel(seg,t+d/L,0.44,h0,h1)
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,inset):
        prof=[(v0-0.3,eave),(v0+inset,mid),((v0+v1)/2,ridge),(v1-inset,mid),(v1+0.3,eave)]
        for (va,ha),(vb,hb) in zip(prof,prof[1:]):
            s.B.roof_quad('roof',(s.T(u0-0.3,va),ha),(s.T(u1+0.3,va),ha),(s.T(u1+0.3,vb),hb),(s.T(u0-0.3,vb),hb))
        for u in (u0,u1):
            for i in range(1,len(prof)-1):
                s.B.g.triangle('wall',P(s.T(u,prof[0][0]+0.3),eave),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    def mansard(u0,u1,v0,v1,eave,top,inset):
        stages=[(eave,0.0),((eave+top)/2,inset*0.38),(top,inset)]
        for (ha,ia),(hb,ib) in zip(stages,stages[1:]):
            A=[(u0+ia,v0+ia),(u1-ia,v0+ia),(u1-ia,v1-ia),(u0+ia,v1-ia)]
            B=[(u0+ib,v0+ib),(u1-ib,v0+ib),(u1-ib,v1-ib),(u0+ib,v1-ib)]
            for k in range(4):
                s.B.roof_quad('roof',(s.T(*A[k]),ha),(s.T(*A[(k+1)%4]),ha),(s.T(*B[(k+1)%4]),hb),(s.T(*B[k]),hb))
        s.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.08,top,mat='roof')
    # stage-1 massing/footprint lock
    s.walls(-3.6,13.4,-11.0,0.3,0,7.6)
    s.roof_gable(-3.6,13.4,-11.0,0.3,7.6,10.8,axis='u')
    s.walls(-20.6,-3.6,-11.0,1.2,0,6.4)
    s.roof_gable(-20.6,-3.6,-11.0,1.2,6.4,9.2,axis='u')
    s.walls(-0.2,11.0,0.3,10.1,0,8.6)
    s.box(-0.2,11.0,0.3,10.1,8.6,9.2,mat='roof')
    # stage-2 identity/openings
    W(((-3.6,-11.0),(13.4,-11.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.4)
    W(((13.4,0.3),(-3.6,0.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.4)
    W(((-3.6,0.3),(-3.6,-11.0)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((13.4,-11.0),(13.4,0.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-3.6,-11.0),(13.4,-11.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,7.1)
    W(((13.4,0.3),(-3.6,0.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,7.1)
    W(((-3.6,0.3),(-3.6,-11.0)),[0.167, 0.5, 0.833],1.05,4.6,7.1)
    W(((13.4,-11.0),(13.4,0.3)),[0.167, 0.5, 0.833],1.05,4.6,7.1)
    W(((-20.6,-11.0),(-3.6,-11.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-3.6,1.2),(-20.6,1.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-20.6,1.2),(-20.6,-11.0)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-3.6,-11.0),(-3.6,1.2)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-20.6,-11.0),(-3.6,-11.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((-3.6,1.2),(-20.6,1.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((-20.6,1.2),(-20.6,-11.0)),[0.167, 0.5, 0.833],1.05,4.0,6.0)
    W(((-3.6,-11.0),(-3.6,1.2)),[0.167, 0.5, 0.833],1.05,4.0,6.0)
    W(((-0.2,0.3),(11.0,0.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((11.0,10.1),(-0.2,10.1)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-0.2,10.1),(-0.2,0.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((11.0,0.3),(11.0,10.1)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-0.2,0.3),(11.0,0.3)),[0.167, 0.5, 0.833],1.05,4.6,7.0)
    W(((11.0,10.1),(-0.2,10.1)),[0.167, 0.5, 0.833],1.05,4.6,7.0)
    W(((-0.2,10.1),(-0.2,0.3)),[0.167, 0.5, 0.833],1.05,4.6,7.0)
    W(((11.0,0.3),(11.0,10.1)),[0.167, 0.5, 0.833],1.05,4.6,7.0)
    W(((-0.2,0.3),(11.0,0.3)),[0.167, 0.5, 0.833],1.05,7.6,8.4)
    W(((11.0,10.1),(-0.2,10.1)),[0.167, 0.5, 0.833],1.05,7.6,8.4)
    W(((-0.2,10.1),(-0.2,0.3)),[0.167, 0.5, 0.833],1.05,7.6,8.4)
    W(((11.0,0.3),(11.0,10.1)),[0.167, 0.5, 0.833],1.05,7.6,8.4)
    s.win(((-3.6,-11.0),(13.4,-11.0)),0.5,1.25,0.25,2.85,'door')
    for lvl in (0,3.5):
        s.box(1.0,9.0,-12.8,-11.0,lvl+3.2,lvl+3.5,mat='roof')
        for u in (1.4,4.0,6.6,8.7): s.column(u,-12.55,lvl,lvl+3.2,r=0.11)
    s.prism([(8.6,-11.0),(11.4,-11.0),(11.75,-11.9),(10.9,-12.65),(9.1,-12.65),(8.25,-11.9)],0,7.3,mat='wall')  # polygonal bay
    for h0,h1 in [(1.1,3.4),(4.6,7.1)]:
        s.win(((9.1,-12.65),(10.9,-12.65)),0.5,1.35,h0,h1)
        s.win(((8.25,-11.9),(9.1,-12.65)),0.5,0.62,h0,h1); s.win(((10.9,-12.65),(11.75,-11.9)),0.5,0.62,h0,h1)
    s.prism([(8.85,-11.15),(11.15,-11.15),(11.45,-11.9),(10.75,-12.45),(9.25,-12.45),(8.55,-11.9)],7.3,8.05,mat='roof',cap='roof')  # faceted bay hip
    # stage-3 materials/refinement
    for u in (0.0,9.0): s.chimney(u,-5.4,9.8,11.6,w=0.75,mat='roof')
    s.band(-3.6,13.4,-11.0,0.3,7.2,7.6,mat='trim',off=0.1)
    s.dormer(5.0,-10.4,'S',8.0,w=1.6,h=1.6,depth=1.6)

    # stage-5 fix: 2-story Queen Anne front porch, polygonal bay (above), rear ell/garage articulation
    for lvl in (0,3.5):
        s.box(0.85,9.15,-13.0,-11.0,lvl,lvl+0.32,mat='trim')  # porch deck
        s.box(0.85,9.15,-13.0,-12.62,lvl+2.82,lvl+3.2,mat='trim')  # entablature
        for u in (1.15,3.1,5.0,6.9,8.85): s.column(u,-12.8,lvl+0.32,lvl+3.2,r=0.11)  # turned posts
        s.rail(((0.85,-13.0),(9.15,-13.0)),lvl+0.45,lvl+1.3,n=15)  # balusters
        s.brackets(((0.85,-13.0),(9.15,-13.0)),lvl+2.82,n=12)
    s.roof_hip(0.85,9.15,-13.0,-11.0,6.7,7.55,0.95,over=0.25)
    s.band(-0.2,11.0,0.3,10.1,8.25,8.6,mat='trim',off=0.12)  # flat-roof ell parapet cornice
    s.band(-20.6,-3.6,-11.0,1.2,5.95,6.4,mat='trim',off=0.1)  # rear wing entablature
    panel(((11.0,0.3),(11.0,10.1)),0.5,3.4,0.25,3.4,mat='roof',off=0.12)  # garage ell door
    panel(((11.0,0.3),(11.0,10.1)),0.5,3.4,1.7,1.88,mat='trim',off=0.14)
    s.band(-3.6,13.4,-11.0,0.3,0,0.65,mat='roof',off=0.08)  # concrete-covered brick foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/ridge 10.8m main block; Overture height 10.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
