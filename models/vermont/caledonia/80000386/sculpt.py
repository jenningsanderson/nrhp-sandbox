#!/usr/bin/env python3
"""Darling Inn (80000386), Lyndonville, Caledonia County, VT.
Evidence: Brick gable-roofed 3.5-story Federal Revival former hotel, U-shaped symmetrical plan, main block 115.5ft overall, end pavilions 35ft wide/3 bays relieved 2ft, centre 5 bays with projecting entrance (nomination description).
Evidence: North elevation 1-story 5-bay entry porch: paired Tuscan columns, full entablature with patera frieze, pedimented centre pavilion; full-height round-headed windows under porch, glazed double doors with fanlight.
Evidence: Poured-concrete foundation/water table. Photos show brick facade, porch and pavilions.
Match: reassigned by size: chosen 9dda093c 33.2m wide matches documented 115.5ft (35.2m); nearer 03437bb8 (25.3m) too small. Both c.10.5m from point. Chosen 9dda093c-a920-4c25-b5f6-b254a8116cb2 score 29.2 dist 10.8m.
Footprint problem: footprint is plain rectangle; U-plan rear court and pavilion relief simplified, porch modelled as projection
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -23.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000386"; NAME='Darling Inn'; GERS="9dda093c-a920-4c25-b5f6-b254a8116cb2"
ANG=-23.2; EAVE=11.2; TOTAL=14.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.15, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-72.0039687, 44.5343265)
FOOTPRINTS=[
 {'gersId': '9dda093c-a920-4c25-b5f6-b254a8116cb2', 'version': 1, 'outline': [[-72.0038117, 44.534211], [-72.0037427, 44.534324], [-72.0041257, 44.534442], [-72.0041947, 44.534329], [-72.0038117, 44.534211]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e6b56d733e0052c0ec14ab0661444640528605523d0052c0e4bb94ba64444640aea47098430052c0eecd6f986844464042d4d8b9440052c0f62686e464444640e6b56d733e0052c0ec14ab0661444640",-72.0039687,44.5343265)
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
    s.walls(-16.6,16.6,-6.8,6.8,0,11.2)
    s.roof_gable(-16.6,16.6,-6.8,6.8,11.2,14.6,axis='u')
    # stage-2 identity/openings
    W(((-16.6,-6.8),(16.6,-6.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.2,3.8)
    W(((16.6,6.8),(-16.6,6.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.2,3.8)
    W(((-16.6,6.8),(-16.6,-6.8)),[0.167, 0.5, 0.833],1.05,1.2,3.8)
    W(((16.6,-6.8),(16.6,6.8)),[0.167, 0.5, 0.833],1.05,1.2,3.8)
    W(((-16.6,-6.8),(16.6,-6.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.0,7.6)
    W(((16.6,6.8),(-16.6,6.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.0,7.6)
    W(((-16.6,6.8),(-16.6,-6.8)),[0.167, 0.5, 0.833],1.05,5.0,7.6)
    W(((16.6,-6.8),(16.6,6.8)),[0.167, 0.5, 0.833],1.05,5.0,7.6)
    W(((-16.6,-6.8),(16.6,-6.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,8.6,10.8)
    W(((16.6,6.8),(-16.6,6.8)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,8.6,10.8)
    W(((-16.6,6.8),(-16.6,-6.8)),[0.167, 0.5, 0.833],1.05,8.6,10.8)
    W(((16.6,-6.8),(16.6,6.8)),[0.167, 0.5, 0.833],1.05,8.6,10.8)
    s.win(((16.6,6.8),(-16.6,6.8)),0.5,1.25,0.25,2.85,'door')
    for u in (-16.6,16.6): s.box(u-0.0,u+0.0,-6.8,6.8,0,0,mat='wall') if False else None
    s.box(-8.0,8.0,6.8,9.4,3.9,4.25,mat='roof')
    for u in (-7.4,-4.4,-1.5,1.5,4.4,7.4): s.column(u,9.1,0,3.9,r=0.16)
    s.pyramid(0,8.1,2.2,1.5,4.25,5.8)
    for t in (0.2,0.35,0.65,0.8): s.win(((-16.6,6.8),(16.6,6.8)),t,1.5,0.8,3.8,'arch')
    s.win(((-16.6,6.8),(16.6,6.8)),0.5,2.0,0.3,3.4,'door')
    # stage-3 materials/refinement
    s.band(-16.6,16.6,-6.8,6.8,10.7,11.2,mat='trim',off=0.12)
    for u in (-13.5,13.5): s.chimney(u,0,13.2,15.0,w=0.9,mat='wall')  # brick chimneys
    for u in (-13.0,-8.5,-4.0,0.0,4.0,8.5,13.0): s.dormer(u,6.1,'N',11.3,w=1.5,h=1.9,depth=1.7)  # photo dormer row

    # stage-5 fix: relieved end pavilions, 5-bay Tuscan porch w/ patera frieze, brick read
    for u0,u1 in [(-16.6,-6.6),(6.6,16.6)]:  # pavilions relieved 2ft on principal (porch) face
        s.box(u0,u1,6.8,7.45,0,11.2,mat='wall')
        s.pyramid((u0+u1)/2,7.1,(u1-u0)/2,0.55,11.2,12.5)  # partial pediment
        for t in (0.2,0.5,0.8):
            s.win(((u0,7.45),(u1,7.45)),t,1.05,1.2,3.8); s.win(((u0,7.45),(u1,7.45)),t,1.05,5.0,7.6); s.win(((u0,7.45),(u1,7.45)),t,1.05,8.6,10.8)
        for u in (u0+0.3,u1-0.3): s.box(u-0.3,u+0.3,6.8,7.6,0,11.2,mat='trim')  # pavilion quoin/pilaster strips
    s.box(-8.3,8.3,6.8,9.7,0,0.45,mat='trim')  # porch deck / water table
    s.box(-8.3,8.3,9.35,9.7,3.55,4.25,mat='trim')  # full entablature frieze
    s.box(-8.3,8.3,6.8,7.05,3.55,4.25,mat='trim')
    for u in (-7.4,-4.4,-1.5,1.5,4.4,7.4):  # paired Tuscan columns (second of each pair)
        s.column(u+0.55,9.1,0.45,3.9,r=0.15); s.box(u-0.28,u+0.83,8.82,9.38,0.45,0.8,mat='trim')  # plinths
    for i in range(9):  # patera discs in frieze
        s.win(((-8.3,9.7),(8.3,9.7)),(i+0.5)/9,0.42,3.72,4.12,'disc')
    s.win(((-16.6,6.8),(16.6,6.8)),0.5,2.2,3.45,4.6,'arch')  # glazed-door fanlight
    s.band(-16.6,16.6,-6.8,6.8,0,0.7,mat='trim',off=0.1)  # poured-concrete water table
    for u in (-11.6,11.6):  # rear U-court wing articulation on rear face (no spill past footprint)
        s.box(u-0.35,u+0.35,-7.15,-6.8,0,11.2,mat='trim')
    for u0,u1 in [(-16.6,-6.6),(6.6,16.6)]:  # rear U-plan wing ends relieved on rear face
        s.box(u0,u1,-7.45,-6.8,0,11.2,mat='wall')
        for t in (0.2,0.5,0.8):
            s.win(((u1,-7.45),(u0,-7.45)),t,1.05,1.2,3.8); s.win(((u1,-7.45),(u0,-7.45)),t,1.05,5.0,7.6); s.win(((u1,-7.45),(u0,-7.45)),t,1.05,8.6,10.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.2m/ridge 14.6m from 3.5 stories; Overture height 6.6m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
