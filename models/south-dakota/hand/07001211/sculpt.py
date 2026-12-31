#!/usr/bin/env python3
"""Jones, Mack, House (07001211) — NPS Text Section 7; Photos not digitized. 1949 Westchester Lustron, dove-gray 2x2 ft porcelain-enameled steel panels, green roof tiles, concrete foundation, 6x12 ft (1.83x3.66 m) porch cut-out at south gable-end entrance, large picture window left of entrance, east two picture windows (one bay) flanked by 4-pane sidelights, north two 6-pane, west picture+6-pane+3-pane+second door, garage not modelled. Match: size convergence 9.4x9.8 m vs documented 31x35 ft, 4.1 m from NRHP point, assumptive. Stage-5: porch narrowed to documented size, 4-pane sidelights at picture windows, east bay kept inside footprint, light dove-gray panel grid at 0.61 m seams. Held pending re-judge."""
FOOTPRINTS=[
 {'gersId': '0aa2b895-9665-4c93-96ff-b73854164c54', 'version': 4, 'outline': [[-98.9843137, 44.5208815], [-98.9844307, 44.5208803], [-98.9844288, 44.5207931], [-98.9843119, 44.5207944], [-98.9843137, 44.5208815]]},
]
import sys
from pathlib import Path
REF="07001211"; NAME="Jones, Mack, House"
GERS="0aa2b895-9665-4c93-96ff-b73854164c54"
ANG=0; EAVE=2.75; TOTAL=4.55
WALL=[0.80, 0.82, 0.80, 1]; ROOF=[0.25, 0.42, 0.34, 1]; ACCENT=[0.30, 0.34, 0.35, 1]; TEXTURE="panel"
ANCHOR=(-98.984371275, 44.520837325)
WKB="010300000001000000050000004ea0e3fefebe58c0b4cbb73eac4246406b6b9fe900bf58c0bad0a634ac424640654fa7e100bf58c0c13d2a59a942464012e456f7febe58c050f81164a94246404ea0e3fefebe58c0b4cbb73eac424640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local metres: u=east, v=north about footprint ring vertex-mean anchor.
# Porch cut-out SE exactly 1.83 wide (u 2.82..4.65) x 3.66 deep (v -4.85..-1.19).
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-4.65,-4.85),(2.82,-4.85),(2.82,4.85),(-4.65,4.85)],0,EAVE,mat="wall")
    s.prism([(2.82,-1.19),(4.65,-1.19),(4.65,1.9),(2.82,1.9)],0,EAVE,mat="wall")  # east, south of bay
    s.prism([(2.82,1.9),(4.25,1.9),(4.25,4.85),(2.82,4.85)],0,EAVE,mat="wall")  # east, recessed at bay
    # east bay inside footprint: angled sides, front flush at u=4.65
    s.prism([(4.25,2.2),(4.65,2.6),(4.65,3.9),(4.25,4.3)],0,2.5,mat="wall")
    s.roof_hip(4.25,4.65,2.2,4.3,2.5,2.9,0.18,over=0.06)
    s.roof_gable(-4.65,4.65,-4.85,4.85,EAVE,TOTAL,axis="v",over=0.35)
    def picture(seg,t,w=1.9):
        """Picture window flanked by narrow 4-pane sidelights."""
        a,b=seg; L=((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5
        s.win(seg,t,w,0.75,2.35)
        for sgn in (-1,1):
            tt=t+sgn*(w/2+0.32)/L
            s.win(seg,tt,0.45,0.75,2.35)
            for z in (1.15,1.55,1.95):  # extra horizontal bars -> 4 panes
                s.B.poly(s.T(*a),s.T(*b),tt,0.45,[(-.5,z),(.5,z),(.5,z+0.05),(-.5,z+0.05)],"trim",0.14)
    for u,v in ((4.45,-4.65),(4.45,-1.39),(3.02,-4.65)): s.column(u,v,0,EAVE,r=0.09)
    s.win(((2.82,-1.19),(2.82,-4.85)),0.45,1.0,0.1,2.35,"door")  # south entrance in cut-out
    picture(((2.82,-4.85),(-4.65,-4.85)),0.38,2.0)  # south picture + sidelights
    picture(((4.65,-1.19),(4.65,1.9)),0.5,1.5)  # east picture + sidelights
    picture(((4.65,2.6),(4.65,3.9)),0.5,0.85)  # bay picture + sidelights (narrow front)
    s.win(((4.25,4.3),(4.65,3.9)),0.5,0.35,0.85,2.25)
    s.win(((4.65,2.6),(4.25,2.2)),0.5,0.35,0.85,2.25)
    N=((4.65,4.85),(-4.65,4.85))
    for t in (0.32,0.68): s.win(N,t,1.0,1.05,2.3)  # north 6-pane x2
    W=((-4.65,4.85),(-4.65,-4.85))
    picture(W,0.22,1.5)  # west picture + sidelights
    s.win(W,0.55,1.0,1.05,2.3); s.win(W,0.75,0.8,1.25,2.3)
    s.win(W,0.9,0.95,0.1,2.3,"door")
    # concrete foundation, L-plan clipped
    s.band(-4.65,2.82,-4.85,4.85,0,0.35,mat="trim",off=0.04)
    s.band(2.82,4.65,-1.19,4.85,0,0.35,mat="trim",off=0.04)
    # 2x2 ft (0.61 m) enameled-steel panel grid: horizontal + vertical seams
    for z in (0.61,1.22,1.83,2.44):
        s.band(-4.65,2.82,-4.85,4.85,z,z+0.035,mat="accent",off=0.025)
        s.band(2.82,4.65,-1.19,4.85,z,z+0.035,mat="accent",off=0.025)
    u=-4.04
    while u<4.6:  # vertical seams S/N faces
        if u<2.82: s.box(u-0.018,u+0.018,-4.89,-4.85,0.35,EAVE,"accent")
        s.box(u-0.018,u+0.018,4.85,4.89,0.35,EAVE,"accent"); u+=0.61
    v=-4.24
    while v<4.8:  # vertical seams W/E faces
        s.box(-4.69,-4.65,v-0.018,v+0.018,0.35,EAVE,"accent")
        if v>-1.19: s.box(4.65,4.69,v-0.018,v+0.018,0.35,EAVE,"accent")
        v+=0.61
    s.box(2.82,4.65,-4.85,-1.19,0,0.18,"trim")  # porch slab
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights: One-story light dove-gray Lustron with 0.61 m panel grid, N-S gable (eave 2.75, ridge 4.55 m), documented 1.83x3.66 m SE porch cut-out, picture windows with 4-pane sidelights, bay inside footprint, green tile roof. Held pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"assumptive","heldReason":"held pending independent re-judge after stage-5 fix; photos not digitized, fenestration from Section 7 only, porch corner SE inferred; heights typical Lustron."}))
