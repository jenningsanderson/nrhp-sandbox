#!/usr/bin/env python3
"""Whittier House (84003456), Danville, Caledonia County, VT.
Evidence: 1.5-story gambrel-roofed Cape dwelling c.1785, 5x3 bays, c.40x33ft, post-and-beam, cut granite blocks, central chimney, small 1-story shed-roofed rear wing (Section 7).
Evidence: Georgian entrance: transom lights, flanking pilasters with entasis, oversize nine-panel door; four flanking 12/12 windows, plain cornerboards/frieze, moulded eaves cornice; weathered unpainted exterior.
Evidence: Identity is the weakest in the county: no named candidate; chosen b730dbec is nearest footprint (57.6m) at documented scale. Gambrel approximated with steep gable + dormers.
Match: assumptive-nearest only (57.6m, no name/address convergence) — flag for judge/Mapillary verification; southern hollow candidates rejected as Greenbanks Hollow village buildings. Chosen b730dbec-f987-40c4-ab24-392f3e923580 score 0.0 dist 57.6m.
Footprint problem: unverified identity; gambrel roof approximated
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -90.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="84003456"; NAME='Whittier House'; GERS="b730dbec-f987-40c4-ab24-392f3e923580"
ANG=-90.0; EAVE=3.4; TOTAL=6.8
WALL=[0.44, 0.39, 0.33]; ROOF=[0.42, 0.38, 0.34]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.12252960000001, 44.379329816666676)
FOOTPRINTS=[
 {'gersId': 'b730dbec-f987-40c4-ab24-392f3e923580', 'version': 1, 'outline': [[-72.1225951, 44.379263], [-72.1224961, 44.379263], [-72.1224961, 44.3793189], [-72.1224961, 44.379378], [-72.1224991, 44.379378], [-72.1225951, 44.379378], [-72.1225951, 44.379263]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000097491e99d80752c09bcaa2b08b304640ced8e1f9d60752c09bcaa2b08b304640ced8e1f9d60752c09a208f858d304640ced8e1f9d60752c0346953758f30464086127706d70752c0346953758f30464097491e99d80752c0346953758f30464097491e99d80752c09bcaa2b08b304640",-72.12252960000001,44.379329816666676)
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
    s.walls(-5.3,7.4,-5.2,2.7,0,3.4)
    gambrel(-5.3,7.4,-5.2,2.7,3.4,5.5,6.8,1.9)  # gambrel Cape roof
    # stage-2 identity/openings
    W(((-5.3,-5.2),(7.4,-5.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.8)
    W(((7.4,2.7),(-5.3,2.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.8)
    W(((-5.3,2.7),(-5.3,-5.2)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((7.4,-5.2),(7.4,2.7)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    s.win(((-5.3,-5.2),(7.4,-5.2)),0.5,1.25,0.25,2.85,'door')
    s.box(-1.6,1.6,-6.0,-5.2,2.85,3.1,mat='trim')
    for u in (-1.35,1.35): s.box(u-0.14,u+0.14,-5.95,-5.65,0,2.85,mat='trim')
    s.box(1.0,6.4,2.7,5.0,0,2.7,mat='wall'); s.roof_shed_v(1.0,6.4,2.7,5.0,3.3,2.7)
        # stage-3 materials/refinement
    s.chimney(1.0,-1.2,5.6,7.6,w=1.0,mat='roof')  # central chimney
    s.band(-5.3,7.4,-5.2,2.7,3.1,3.4,mat='trim',off=0.08)
    s.steps(((-5.3,-5.2),(7.4,-5.2)),0.5,w=1.9,top=0.4,n=2)

    # stage-5 fix: gambrel (above, dormers removed), Georgian entrance, 12/12 five-bay front, weathered walls
    front=((-5.3,-5.2),(7.4,-5.2))
    for t in (0.1,0.3,0.7,0.9):  # four flanking 12/12 windows, enlarged with caps/sills
        s.win(front,t,1.2,0.95,2.9); panel(front,t,1.45,2.92,3.1,mat='trim',off=0.11); panel(front,t,1.45,0.78,0.95,mat='trim',off=0.11)
    for d in (-0.85,0.85):  # entrance pilasters with entasis (tapered stacks)
        s.box(1.05+d-0.16,1.05+d+0.16,-5.75,-5.2,0,2.2,mat='trim')
        s.box(1.05+d-0.12,1.05+d+0.12,-5.7,-5.2,2.2,3.05,mat='trim')
    s.box(-0.15,2.25,-5.85,-5.2,3.05,3.35,mat='trim')  # entrance entablature
    panel(front,0.5,1.5,2.9,3.25,mat='accent',off=0.12)  # transom lights
    for h0 in (0.35,1.15,1.95): panel(front,0.5,0.95,h0,h0+0.62,mat='trim',off=0.11)  # nine-panel door panels
    for u in (-5.3,7.4):  # plain cornerboards
        for v in (-5.2,2.7): s.box(u-0.2,u+0.2,v-0.2,v+0.2,0,3.4,mat='trim')
    s.band(-5.3,7.4,-5.2,2.7,0,0.55,mat='roof',off=0.08)  # cut-granite foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/ridge 6.8m (1.5-story Cape); Overture height 7.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
