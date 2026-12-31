#!/usr/bin/env python3
"""Cobb School (93001007), Hardwick, Caledonia County, VT.
Evidence: One-story gable-front vernacular Greek Revival school, main block c.33x37ft, massive granite-block foundation, clapboards, heavy 10-inch corner pilasters, full entablature with returns, wide frieze (Section 7).
Evidence: Asphalt gable roof with 1ft overhang, square open hipped-roof cupola with bell; oversize 1910 window bank on north side; 1-story shed ell c.1926 on south eaves side forming L-plan.
Evidence: Chosen footprint 12.3x8.5m at road junction matches documented scale.
Match: assumptive-nearest (35.1m; only candidate within 260m, at Cobb School Rd/Sanborn Cemetery Rd junction, size matches). Chosen 0fed7f26-e2b5-4b2e-a506-ad14e980e261 score 4.9 dist 35.1m.
Footprint problem: none: ell modelled as south projection
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 7.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="93001007"; NAME='Cobb School'; GERS="0fed7f26-e2b5-4b2e-a506-ad14e980e261"
ANG=7.3; EAVE=4.2; TOTAL=9.6
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.341628, 44.55620125)
FOOTPRINTS=[
 {'gersId': '0fed7f26-e2b5-4b2e-a506-ad14e980e261', 'version': 1, 'outline': [[-72.341698, 44.556157], [-72.341545, 44.55617], [-72.341558, 44.556246], [-72.341711, 44.556232], [-72.341698, 44.556157]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f3c64961de1552c082380f273047464030478fdfdb1552c017821c9430474640fbeb1516dc1552c0f243a51133474640be6bd097de1552c08d7e349c32474640f3c64961de1552c082380f2730474640",-72.341628,44.55620125)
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
    s.walls(-6.1,6.1,-4.3,4.2,0,4.2)
    s.roof_gable(-6.1,6.1,-4.3,4.2,4.2,7.4,axis='u')
    # stage-2 identity/openings
    W(((-6.1,-4.3),(6.1,-4.3)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.6)
    W(((6.1,4.2),(-6.1,4.2)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.6)
    W(((-6.1,4.2),(-6.1,-4.3)),[0.167, 0.5, 0.833],1.05,1.2,3.6)
    W(((6.1,-4.3),(6.1,4.2)),[0.167, 0.5, 0.833],1.05,1.2,3.6)
    s.win(((-6.1,4.2),(-6.1,-4.3)),0.5,1.25,0.25,2.85,'door')
    s.win(((-6.1,-4.3),(-6.1,4.2)),0.5,1.3,0.3,2.9,'door')
    for t in (0.22,0.5,0.78): s.win(((-6.1,4.2),(6.1,4.2)),t,1.7,1.2,3.8)
    s.box(-4.7,-2.1,-1.3,1.3,6.95,7.25,mat='trim')  # cupola base/entablature
    for du in (-1.05,1.05):
        for dv in (-1.05,1.05): s.column(-3.4+du,dv,7.25,8.45,r=0.13)  # open cupola posts
    s.cyl(-3.4,0,0.42,7.45,8.25,mat='accent',seg=10)  # bell
    s.roof_hip(-4.7,-2.1,-1.3,1.3,8.45,9.6,0.9,over=0.3)  # hipped cupola roof
    for v in (-4.3,4.2):
        for u in (-6.1,6.1): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,4.2,mat='trim')
    # stage-3 materials/refinement
    s.band(-6.1,6.1,-4.3,4.2,3.75,4.2,mat='trim',off=0.12)
    s.chimney(4.8,0,6.2,8.0,w=0.75,mat='roof')
    s.box(0.5,6.1,-6.4,-4.3,0,2.55,mat='wall'); s.roof_shed_v(0.5,6.1,-6.4,-4.3,2.35,3.35)  # 1-story shed ell, lowered
    s.steps(((-6.1,-4.3),(-6.1,4.2)),0.5,w=2.0,top=0.5,n=3)

    # stage-5 fix: oversize 1910 north window bank, open cupola (above), pilasters/entablature, shed ell
    north=((-6.1,4.2),(6.1,4.2))
    panel(north,0.5,9.6,1.05,3.95,mat='trim',off=0.06)  # shared bank frame
    for t in (0.16,0.33,0.5,0.67,0.84): s.win(north,t,1.55,1.2,3.8)  # five tall bank sash
    s.band(-6.1,6.1,-4.3,4.2,3.35,3.75,mat='trim',off=0.09)  # wide frieze under entablature
    s.band(-6.1,6.1,-4.3,4.2,0,0.85,mat='roof',off=0.1)  # massive granite-block foundation
    for u in (-6.1,6.1):  # entablature returns at gable ends
        s.box(u-0.35,u+0.35,-4.55,4.45,3.75,4.2,mat='trim')
    s.win(((0.5,-6.4),(6.1,-6.4)),0.3,1.05,0.9,2.3); s.win(((0.5,-6.4),(6.1,-6.4)),0.72,1.1,0.15,2.35,'door')  # ell window/door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/ridge 7.4m, cupola to 9.6m; Overture height 6.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
