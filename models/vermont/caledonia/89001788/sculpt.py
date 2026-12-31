#!/usr/bin/env python3
"""Thurston, Phineas, House (89001788), Barnet, Caledonia County, VT.
Evidence: Story-and-a-half Cape Cod farmhouse, five-bay one-story facade under broad cedar-shingle roof, 9/6 windows with louvered shutters, paneled central doorway with transom, faces east to Barnet Town Hwy 12 (Section 7).
Evidence: Connecting ell north with summer kitchen, then barn with two arched open-bay carriage openings; ell one story with high attic, metal roof; backs of house and ell aligned.
Evidence: South gable end 1.5 stories/two bays with attic window. Long thin footprint (28.9x6.4m) matches house+ell+carriage-shed string.
Match: assumptive-nearest (22.8m; only nearby candidate, long connected plan matches description). Chosen 0f3b50d9-7c8b-46ac-9589-6cf565173e2a score 17.2 dist 22.8m.
Footprint problem: none: connected house/ell/carriage shed in one footprint, modelled as three masses
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -88.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="89001788"; NAME='Thurston, Phineas, House'; GERS="0f3b50d9-7c8b-46ac-9589-6cf565173e2a"
ANG=-88.9; EAVE=3.2; TOTAL=6.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.46, 0.4, 0.34]; ACCENT=[0.3, 0.42, 0.32]; TEXTURE="clapboard"
ANCHOR=(-72.02418424999999, 44.365902)
FOOTPRINTS=[
 {'gersId': '0f3b50d9-7c8b-46ac-9589-6cf565173e2a', 'version': 1, 'outline': [[-72.024221, 44.365771], [-72.024141, 44.365772], [-72.024147, 44.366033], [-72.024228, 44.366032], [-72.024221, 44.365771]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000017b83cd68c0152c0a1698995d12e4640895fb1868b0152c071e5ec9dd12e4640fad2db9f8b0152c0de205a2bda2e464070e998f38c0152c00da5f622da2e464017b83cd68c0152c0a1698995d12e4640",-72.02418424999999,44.365902)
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
    s.walls(-14.4,-4.0,-3.2,3.2,0,3.2)
    s.roof_gable(-14.4,-4.0,-3.2,3.2,3.2,6.2,axis='u')
    s.walls(-4.0,6.0,-3.2,3.2,0,3.4)
    s.roof_gable(-4.0,6.0,-3.2,3.2,3.4,6.0,axis='u')
    s.walls(6.0,14.4,-3.2,3.2,0,3.8)
    s.roof_gable(6.0,14.4,-3.2,3.2,3.8,6.4,axis='u')
    # stage-2 identity/openings
    W(((-14.4,-3.2),(-4.0,-3.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.7)
    W(((-4.0,3.2),(-14.4,3.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.7)
    W(((-14.4,3.2),(-14.4,-3.2)),[0.25, 0.75],1.05,1.0,2.7)
    W(((-4.0,-3.2),(-4.0,3.2)),[0.25, 0.75],1.05,1.0,2.7)
    W(((-4.0,-3.2),(6.0,-3.2)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.7)
    W(((6.0,3.2),(-4.0,3.2)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.7)
    W(((-4.0,3.2),(-4.0,-3.2)),[0.25, 0.75],1.05,1.0,2.7)
    W(((6.0,-3.2),(6.0,3.2)),[0.25, 0.75],1.05,1.0,2.7)
    W(((6.0,-3.2),(14.4,-3.2)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((14.4,3.2),(6.0,3.2)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((6.0,3.2),(6.0,-3.2)),[0.25, 0.75],1.05,1.0,2.8)
    W(((14.4,-3.2),(14.4,3.2)),[0.25, 0.75],1.05,1.0,2.8)
    s.win(((-14.4,-3.2),(-4.0,-3.2)),0.5,1.25,0.25,2.85,'door')
    s.box(-10.6,-7.8,-4.0,-3.2,2.75,3.0,mat='trim')
    for t in (0.3,0.7): s.win(((6.0,-3.2),(14.4,-3.2)),t,2.4,0.3,3.2,'arch')
        # stage-3 materials/refinement
    s.chimney(-9.2,0,5.2,7.2,w=1.0,mat='roof'); s.chimney(1.0,0,5.0,6.8,w=0.75,mat='roof')
    s.band(-14.4,-4.0,-3.2,3.2,2.95,3.2,mat='trim',off=0.08)
    s.steps(((-14.4,-3.2),(-4.0,-3.2)),0.5,w=1.8,top=0.4,n=2)

    # stage-5 fix: five-bay Cape facade, paneled doorway, twin arched carriage openings, ell articulation
    front=((-14.4,-3.2),(-4.0,-3.2))
    shutters(front,[0.1,0.3,0.7,0.9],1.05,1.0,2.9)  # louvered shutters, 9/6 sash
    for d in (-0.8,0.8): s.box(-9.2+d-0.14,-9.2+d+0.14,-3.62,-3.2,0,2.95,mat='trim')  # doorway pilasters
    s.box(-10.25,-8.15,-3.7,-3.2,2.95,3.2,mat='trim'); panel(front,0.5,1.3,2.62,2.95,mat='accent',off=0.12)  # entablature + transom
    for h0 in (0.3,1.15): panel(front,0.5,0.9,h0,h0+0.68,mat='trim',off=0.11)  # paneled door
    for t in (0.3,0.7):  # twin arched carriage openings: dark interior + trim arch surround
        s.win(((6.0,-3.2),(14.4,-3.2)),t,2.7,0.25,3.35,'arch')
        panel(((6.0,-3.2),(14.4,-3.2)),t,2.25,0.3,3.0,mat='accent',off=0.13)
        panel(((6.0,-3.2),(14.4,-3.2)),t,2.25,1.55,1.72,mat='trim',off=0.15)
    for u in (-4.0,6.0): s.box(u-0.28,u+0.28,-3.45,3.45,0,3.4,mat='trim')  # house/ell/barn junctions
    s.band(-4.0,6.0,-3.2,3.2,3.05,3.4,mat='trim',off=0.09)  # ell eaves band
    s.win(((-4.0,-3.2),(6.0,-3.2)),0.5,1.15,0.2,2.7,'door')  # ell/summer-kitchen door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m/ridge 6.2m Cape; Overture height 7.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
