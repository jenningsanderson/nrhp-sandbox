#!/usr/bin/env python3
"""Christian Union Society Meetinghouse (80000385), South Walden, Caledonia County, VT.
Evidence: 2-story 3x4-bay timber-frame gable church, 40x50ft rectangle, sheet-metal roof, clapboards, fieldstone/concrete foundation, sloping site (nomination description).
Evidence: Wall entablature, box cornices/cornice returns, 4/4 sash with moulded drip caps; central double-door entrance under pedimented gable hood on Queen Anne brackets.
Evidence: Three-stage steeple free of roof at east end: bell chamber with large square windows, two telescoped octagonal stages, hipped campaniform copper roof, 18ft weathervane staff with fish vane.
Match: confident (name-sim 1.00, 7.6m). Chosen 48d07b22-9295-45ef-905d-b2230d978740 score 57.4 dist 7.6m.
Footprint problem: none: footprint 16.3x13.3m vs documented 50x40ft (15.2x12.2m)
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 19.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000385"; NAME='Christian Union Society Meetinghouse'; GERS="48d07b22-9295-45ef-905d-b2230d978740"
ANG=19.3; EAVE=6.2; TOTAL=19.0
WALL=[0.94, 0.93, 0.9]; ROOF=[0.42, 0.44, 0.46]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.29095715, 44.47889515)
FOOTPRINTS=[
 {'gersId': '48d07b22-9295-45ef-905d-b2230d978740', 'version': 1, 'outline': [[-72.2908324, 44.4788627], [-72.2908887, 44.4789763], [-72.2910819, 44.4789276], [-72.2910256, 44.478814], [-72.2908324, 44.4788627]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000080a77fff9c1252c01be3795f4b3d4640a951a3eb9d1252c090076c184f3d4640483dfa15a11252c06d93e57f4d3d46401f93d629a01252c0f86ef3c6493d464080a77fff9c1252c01be3795f4b3d4640",-72.29095715,44.47889515)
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
    s.walls(-8.2,8.2,-6.7,6.7,0,6.2)
    s.roof_gable(-8.2,8.2,-6.7,6.7,6.2,9.8,axis='u')
    # stage-2 identity/openings
    W(((-8.2,-6.7),(8.2,-6.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.5,4.8)
    W(((8.2,6.7),(-8.2,6.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.5,4.8)
    W(((-8.2,6.7),(-8.2,-6.7)),[0.167, 0.5, 0.833],1.05,1.5,4.8)
    W(((8.2,-6.7),(8.2,6.7)),[0.167, 0.5, 0.833],1.05,1.5,4.8)
    s.win(((8.2,-6.7),(8.2,6.7)),0.5,1.25,0.25,2.85,'door')
    s.win(((8.2,-6.7),(8.2,6.7)),0.5,1.9,0.3,3.2,'door')
    s.pyramid(8.7,0,0.8,1.5,3.2,4.4)
    s.box(5.6,8.4,-1.8,1.8,8.0,11.6,mat='wall')  # bell chamber
    s.band(5.6,8.4,-1.8,1.8,11.25,11.6,mat='trim',off=0.14)
    s.roof_hip(5.6,8.4,-1.8,1.8,11.6,12.7,1.0,over=0.3)
    s.cyl(7.0,0,1.02,12.7,14.9,mat='wall',seg=8)  # telescoped octagonal stage
    s.band(6.0,8.0,-1.0,1.0,14.55,14.9,mat='trim',off=0.12)
    s.cyl(7.0,0,0.72,14.9,16.3,mat='wall',seg=8)  # second octagonal stage
    s.cone(7.0,0,1.18,16.3,17.7,seg=8)  # hipped campaniform copper roof
    s.cyl(7.0,0,0.07,17.7,19.0,mat='accent',seg=6)  # weathervane staff
    panel(((7.0,0),(7.0,0.01)),0.5,0.55,18.35,18.75,mat='accent',off=0.02)  # fish vane (flat panel)
    for seg in [((8.4,-1.8),(8.4,1.8)),((5.6,1.8),(5.6,-1.8)),((5.6,-1.8),(8.4,-1.8)),((8.4,1.8),(5.6,1.8))]:
        s.win(seg,0.5,1.5,9.0,11.15,'arch')  # large square bell-chamber windows, all faces
    # stage-3 materials/refinement
    s.band(-8.2,8.2,-6.7,6.7,5.75,6.2,mat='trim',off=0.11)
    s.steps(((8.2,-6.7),(8.2,6.7)),0.5,w=2.2,top=0.5,n=3)

    # stage-5 fix: 3x4-bay 4/4 sash rhythm, entablature/hood brackets, steeple stages (above)
    for seg,ts in [(((-8.2,-6.7),(8.2,-6.7)),[0.125,0.375,0.625,0.875]),
                   (((8.2,6.7),(-8.2,6.7)),[0.125,0.375,0.625,0.875]),
                   (((-8.2,6.7),(-8.2,-6.7)),[0.167,0.5,0.833])]:
        for t in ts:  # moulded drip cap + sill + meeting rail on each tall 4/4 sash
            panel(seg,t,1.35,4.82,5.02,mat='trim',off=0.11)
            panel(seg,t,1.35,1.28,1.48,mat='trim',off=0.11)
            panel(seg,t,1.05,3.08,3.22,mat='trim',off=0.11)
    for u in (-8.2,8.2):  # corner pilasters under the wall entablature
        for v in (-6.7,6.7): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,5.75,mat='trim')
    s.band(-8.2,8.2,-6.7,6.7,5.35,5.75,mat='trim',off=0.09)  # frieze below entablature
    for v in (-1.45,-0.75,0.75,1.45):  # Queen Anne brackets under pedimented door hood
        s.box(8.2,8.95,v-0.11,v+0.11,2.45,3.25,mat='trim')
    s.brackets(((8.2,-6.7),(8.2,6.7)),5.75,n=9)  # cornice-return brackets, entrance gable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.8m, steeple/vane to 19.0m; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
