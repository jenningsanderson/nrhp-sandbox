#!/usr/bin/env python3
"""Mathewson Block (99000623), Lyndon, Caledonia County, VT.
Evidence: 3-story 7x4-bay flat-roofed Italianate brick commercial block (1869), American bond, granite/brick/stone foundation, twin end-wall chimney stacks, solid decorative brick parapet and corbeled cornice except rear (Section 7).
Evidence: Principal east facade symmetrical 3-bay articulation, central pavilion defined by quoining, '1869' date centred above; east/north facades painted white with black trim, west/south natural brick.
Evidence: 3rd story shouldered semicircular-arch surrounds, 2nd segmental arches, granite sills; parapet blind round-arch arcades; altered c.1970 storefront.
Match: confident (point-in-footprint, score 90). Chosen a56cb6ab-5afe-49fc-80c9-59e7946eef0c score 90.0 dist 0.0m.
Footprint problem: footprint notch at north is entrance/pavilion zone; modelled as rectangle with quoin strips
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 65.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="99000623"; NAME='Mathewson Block'; GERS="a56cb6ab-5afe-49fc-80c9-59e7946eef0c"
ANG=65.0; EAVE=12.4; TOTAL=13.2
WALL=[0.9, 0.88, 0.84]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.1, 0.1, 0.11]; TEXTURE="brick"
ANCHOR=(-72.00530756250001, 44.535425187499996)
FOOTPRINTS=[
 {'gersId': 'a56cb6ab-5afe-49fc-80c9-59e7946eef0c', 'version': 1, 'outline': [[-72.0052879, 44.5355108], [-72.0053243, 44.5354549], [-72.0053816, 44.5354738], [-72.0054043, 44.5354388], [-72.005347, 44.5354199], [-72.0053896, 44.5353543], [-72.0052138, 44.5352962], [-72.005112, 44.5354528], [-72.0052879, 44.5355108]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000021640fa3560052c0d0532e9e8b444640f197bb3b570052c0d1fd41c9894446400300112c580052c0b36ecd678a4446407ff0468b580052c037813342894446406e88f19a570052c05510a8a38844464044ef9e4d580052c0f1225d7d864446403a1f436c550052c02756fc95844446404c3448c1530052c09c46a4b78944464021640fa3560052c0d0532e9e8b444640",-72.00530756250001,44.535425187499996)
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
    s.walls(-9.9,9.3,-12.8,2.6,0,12.4)
    s.box(-9.9,9.3,-12.8,2.6,12.4,13.2,mat='roof')
    # stage-2 identity/openings
    W(((-9.9,-12.8),(9.3,-12.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.8,7.6)
    W(((9.3,2.6),(-9.9,2.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.8,7.6)
    W(((-9.9,2.6),(-9.9,-12.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.8,7.6)
    W(((9.3,-12.8),(9.3,2.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.8,7.6)
    W(((-9.9,-12.8),(9.3,-12.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,9.0,11.8)
    W(((9.3,2.6),(-9.9,2.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,9.0,11.8)
    W(((-9.9,2.6),(-9.9,-12.8)),[0.125, 0.375, 0.625, 0.875],1.05,9.0,11.8)
    W(((9.3,-12.8),(9.3,2.6)),[0.125, 0.375, 0.625, 0.875],1.05,9.0,11.8)
    s.win(((9.3,2.6),(-9.9,2.6)),0.5,1.25,0.25,2.85,'door')
    for t in (0.12,0.3,0.7,0.88): s.win(((-9.9,2.6),(9.3,2.6)),t,2.4,0.6,3.8)
    s.win(((-9.9,2.6),(9.3,2.6)),0.5,2.0,0.3,3.6,'door')
    for t in (0.18,0.32,0.5,0.68,0.82): s.win(((-9.9,2.6),(9.3,2.6)),t,1.3,9.0,12.0,'arch')
    for u in (-6.5,6.5): s.box(u-0.35,u+0.35,2.6,2.95,0,12.4,mat='trim')  # facade articulation piers
    # stage-3 materials/refinement
    for h in (4.1,8.1): s.band(-9.9,9.3,-12.8,2.6,h,h+0.4,mat='accent',off=0.1)
    s.band(-9.9,9.3,-12.8,2.6,12.4,13.2,mat='accent',off=0.18)
    for t in [i/12 for i in range(1,12)]: s.win(((-9.9,2.6),(9.3,2.6)),t,0.85,12.45,13.1,'arch')
    for v in (-10.0,0.0): s.chimney(-9.6,v,12.6,14.2,w=0.95,mat='accent')  # twin end-wall stacks

    # stage-5 fix: quoining central pavilion, blind-arch parapet/corbeled cornice, arched surrounds, storefront
    front=((-9.9,2.6),(9.3,2.6))
    s.box(-2.45,2.45,2.6,3.05,0,12.4,mat='wall')  # projecting central pavilion, white-painted brick
    for u in (-2.45,2.45):  # quoining at pavilion edges
        for k in range(11): s.box(u-0.34,u+0.34,2.6,3.18,0.35+k*1.12,0.9+k*1.12,mat='accent' if k%2 else 'trim')
    for t in (0.071,0.214,0.357,0.5,0.643,0.786,0.929):  # 7-bay front: segmental 2nd, shouldered-arch 3rd
        s.win(front,t,1.25,4.8,7.6,'arch'); s.win(front,t,1.25,9.0,11.9,'arch')
    s.band(-9.9,9.3,-12.8,2.6,11.85,12.15,mat='trim',off=0.16)  # corbeled cornice, lower step
    s.band(-9.9,9.3,-12.8,2.6,12.15,12.45,mat='accent',off=0.22)  # corbeled cornice, upper step (black trim)
    for i in range(13):  # blind round-arch parapet arcade (solid panels, not glazing)
        panel(front,(i+0.5)/13,0.92,12.5,13.12,mat='trim',off=0.2)
        panel(front,(i+0.5)/13,0.58,12.55,13.05,mat='accent',off=0.23)
    panel(front,0.5,1.5,11.95,12.42,mat='trim',off=0.24)  # '1869' date panel (plain, no lettering)
    s.box(-9.9,9.3,2.6,3.0,3.85,4.35,mat='accent')  # storefront sign band / fascia
    for u in (-9.4,-6.2,-3.1,3.1,6.2,8.8): s.box(u-0.28,u+0.28,2.6,3.05,0,3.85,mat='trim')  # storefront piers
    for t in (0.12,0.3,0.7,0.88): panel(front,t,2.3,0.65,3.7,mat='accent',off=0.14)  # storefront glazing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 12.4-13.2m (3 stories); Overture height 14.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
