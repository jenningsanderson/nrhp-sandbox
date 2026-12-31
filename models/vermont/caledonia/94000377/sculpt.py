#!/usr/bin/env python3
"""Cote Apartment House (94000377), St. Johnsbury, Caledonia County, VT.
Evidence: 3-story flat-roofed late Italianate apartment house c.1914, 4x2 bays, three flats, clapboards, brick foundation, wide eaves on scrollsawn brackets, frieze/moulded cornice (Section 7).
Evidence: 2-story Queen Anne porch wraps east front and south side sheltering entrances; square Queen Anne sash with stained-glass perimeter lights; 1/1 and 2/2 sash with cornice caps; attached 2-story shed.
Evidence: Footprint 14.6x11.6m matches 4x2-bay block. Photos show porch wrap and flat roof.
Match: assumptive-nearest (6.1m, score 33.9 just under threshold; size/form match). Chosen 004da493-97f4-432c-94f8-8f12bdb0ff71 score 33.9 dist 6.1m.
Footprint problem: none: porch/shed modelled as projections
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="94000377"; NAME='Cote Apartment House'; GERS="004da493-97f4-432c-94f8-8f12bdb0ff71"
ANG=88.8; EAVE=9.6; TOTAL=10.2
WALL=[0.93, 0.91, 0.87]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.01046215, 44.42179085)
FOOTPRINTS=[
 {'gersId': '004da493-97f4-432c-94f8-8f12bdb0ff71', 'version': 1, 'outline': [[-72.0103875, 44.4218558], [-72.0105328, 44.4218581], [-72.0105368, 44.4217259], [-72.0103915, 44.4217236], [-72.0103875, 44.4218558]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000061325530aa0052c06050f05eff35464042e2c391ac0052c0bf863b72ff354640e3d98aa2ac0052c02630421dfb354640022a1c41aa0052c0c7f9f609fb35464061325530aa0052c06050f05eff354640",-72.01046215,44.42179085)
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
    s.walls(-7.3,7.3,-5.8,5.8,0,9.6)
    s.box(-7.3,7.3,-5.8,5.8,9.6,10.2,mat='roof')
    # stage-2 identity/openings
    W(((-7.3,-5.8),(7.3,-5.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2)
    W(((7.3,5.8),(-7.3,5.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2)
    W(((-7.3,5.8),(-7.3,-5.8)),[0.25, 0.75],1.05,1.1,3.2)
    W(((7.3,-5.8),(7.3,5.8)),[0.25, 0.75],1.05,1.1,3.2)
    W(((-7.3,-5.8),(7.3,-5.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((7.3,5.8),(-7.3,5.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((-7.3,5.8),(-7.3,-5.8)),[0.25, 0.75],1.05,4.2,6.4)
    W(((7.3,-5.8),(7.3,5.8)),[0.25, 0.75],1.05,4.2,6.4)
    W(((-7.3,-5.8),(7.3,-5.8)),[0.125, 0.375, 0.625, 0.875],1.05,7.4,9.2)
    W(((7.3,5.8),(-7.3,5.8)),[0.125, 0.375, 0.625, 0.875],1.05,7.4,9.2)
    W(((-7.3,5.8),(-7.3,-5.8)),[0.25, 0.75],1.05,7.4,9.2)
    W(((7.3,-5.8),(7.3,5.8)),[0.25, 0.75],1.05,7.4,9.2)
    s.win(((7.3,-5.8),(7.3,5.8)),0.3,1.25,0.25,2.85,'door')
    for lvl in (0,3.3):
        s.box(7.3,9.3,-5.8,2.0,lvl+3.0,lvl+3.3,mat='roof')
        for v in (-5.4,-2.6,0.2,1.8): s.column(9.05,v,lvl,lvl+3.0,r=0.11)
        s.rail(((9.3,-5.8),(9.3,2.0)),lvl+0.35,lvl+1.2,n=11)
    s.box(-7.3,-4.0,5.8,8.6,0,6.4,mat='wall'); s.roof_shed_v(-7.3,-4.0,5.8,8.6,7.0,6.2)
    # stage-3 materials/refinement
    s.band(-7.3,7.3,-5.8,5.8,9.05,9.6,mat='trim',off=0.12)
    s.brackets(((7.3,-5.8),(7.3,5.8)),9.0,n=10)
    s.chimney(-4.0,0,10.0,11.4,w=0.8,mat='roof')

    # stage-5 fix: 2-story Queen Anne porch wrapping front (+u) and south (-v) sides, stained-glass sash
    for lvl in (0,3.3):  # south wrap, both levels
        s.box(-7.3,9.3,-7.9,-5.8,lvl,lvl+0.32,mat='trim')  # deck
        s.box(-7.3,9.3,-7.9,-5.8,lvl+2.68,lvl+3.0,mat='trim')  # entablature
        s.roof_hip(-7.3,9.3,-7.9,-5.8,lvl+3.0,lvl+3.62,1.0,over=0.22) if lvl else None
        for u in (-6.8,-4.2,-1.6,1.0,3.6,6.2,8.8): s.column(u,-7.65,lvl+0.32,lvl+3.0,r=0.11)
        s.rail(((-7.3,-7.9),(9.3,-7.9)),lvl+0.42,lvl+1.25,n=18)
        s.brackets(((-7.3,-7.9),(9.3,-7.9)),lvl+2.68,n=14)
    for lvl in (0,3.3):  # front porch decks/rails/entablature over existing slabs
        s.box(7.3,9.45,-5.95,2.15,lvl,lvl+0.32,mat='trim')
        s.box(9.1,9.45,-5.95,2.15,lvl+2.68,lvl+3.0,mat='trim')
        s.rail(((7.3,2.0),(9.3,2.0)),lvl+0.42,lvl+1.25,n=4)
    front=((7.3,-5.8),(7.3,5.8))
    for t in (0.25,0.75):
        for h0,h1 in [(1.1,3.2),(4.2,6.4),(7.4,9.2)]:  # stained-glass perimeter lights (trim frame)
            panel(front,t,1.3,h0-0.12,h1+0.12,mat='trim',off=0.06)
            panel(front,t,0.72,h0+0.35,h1-0.35,mat='accent',off=0.12)
    s.brackets(((-7.3,-5.8),(7.3,-5.8)),9.0,n=12)  # scrollsawn eave brackets, south
    s.band(-7.3,7.3,-5.8,5.8,0,0.65,mat='roof',off=0.08)  # brick foundation
    s.box(-7.3,-4.0,5.8,8.75,6.4,6.75,mat='trim')  # shed cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m flat roof (3 stories); Overture height 10.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
