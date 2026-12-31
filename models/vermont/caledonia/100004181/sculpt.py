#!/usr/bin/env python3
"""Lower Waterford Congregational Church (100004181), Waterford, Caledonia County, VT.
Evidence: 2-story Greek Revival church (1859), white clapboards, stone foundation, asphalt gable roof, 42ft wide x 62ft long, 20ft wall height (Section 7).
Evidence: North facade: centred 16/16 window flanked by identical 6-panel doorways, pedimented label mouldings, corner boards with entablature and cornice returns; sides three tall 16/16 windows over basement 6/6 windows.
Evidence: Three-stage bell tower at north end: base to ridgeline, two hip-roofed diminishing stages, octagonal spire with wood shingles; tall exterior brick chimney on south elevation. Photos PDF not digitized (placeholder).
Match: confident (point-in-footprint + name-sim 1.00, score 115). Chosen 0cd68a6a-0a59-46f5-b09b-1c2619436cb8 score 115.0 dist 0.0m.
Footprint problem: none: footprint 19.1x13.3m matches documented 62x42ft
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -64.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="100004181"; NAME='Lower Waterford Congregational Church'; GERS="0cd68a6a-0a59-46f5-b09b-1c2619436cb8"
ANG=-64.1; EAVE=6.1; TOTAL=23.4
WALL=[0.94, 0.93, 0.9]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.90739454999999, 44.3545)
FOOTPRINTS=[
 {'gersId': '0cd68a6a-0a59-46f5-b09b-1c2619436cb8', 'version': 1, 'outline': [[-71.9073716, 44.3546036], [-71.9075223, 44.3545515], [-71.9074175, 44.3543964], [-71.9072668, 44.3544485], [-71.9073716, 44.3546036]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006ed4546012fa51c09d8598a6632d464001b969d814fa51c0b69f8cf1612d46405b94d92013fa51c0fae879dc5c2d4640c8afc4a810fa51c0e1ce85915e2d46406ed4546012fa51c09d8598a6632d4640",-71.90739454999999,44.3545)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="accent"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.24)/L
        for t in ts:
            P(seg,t-d,0.42,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.42,h0,h1,mat=mat,off=0.09)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def QUAD(pts,mat="roof"): s.B.g.quad(mat,*[P3(p) for p in pts])
    # stage-5: tall three-stage tower + slender octagonal spire, clean front, basement/attic windows
    s.walls(-9.6,9.6,-6.7,6.7,0,6.1); s.roof_gable(-9.6,9.6,-6.7,6.7,6.1,10.4,axis='u')
    s.box(-9.75,9.75,-6.85,6.85,0,0.65,mat='roof')  # stone foundation
    for seg in [((-9.6,-6.7),(9.6,-6.7)),((9.6,6.7),(-9.6,6.7))]:
        W(seg,[0.22,0.5,0.78],1.15,1.7,5.3)                       # three tall 16/16 side windows
        W(seg,[0.22,0.5,0.78],0.9,0.35,1.25)                      # basement 6/6 windows
        for t in (0.22,0.5,0.78): P(seg,t,1.5,5.32,5.58,mat='trim')  # label mouldings
    front=((9.6,-6.7),(9.6,6.7))
    s.win(front,0.5,1.55,1.7,5.3)                                 # centred 16/16 window
    for t in (0.22,0.78):
        s.win(front,t,1.15,0.35,3.05,'door')                      # twin doorways
        P(front,t,1.55,3.12,3.38,mat='trim')
        TRI([(9.78,-6.7+13.4*t-0.85,3.38),(9.78,-6.7+13.4*t+0.85,3.38),(9.78,-6.7+13.4*t,3.95)],mat='trim')
    P(front,0.5,1.95,5.32,5.58,mat='trim')
    TRI([(9.78,-1.05,5.58),(9.78,1.05,5.58),(9.78,0,6.18)],mat='trim')
    rear=((-9.6,6.7),(-9.6,-6.7))
    W(rear,[0.28,0.72],1.05,1.7,5.0); s.win(rear,0.5,0.9,7.0,8.7)  # south attic window
    s.band(-9.6,9.6,-6.7,6.7,5.55,6.1,mat='trim',off=0.13)       # entablature
    for v in (-6.7,6.7):
        for u in (-9.6,9.6):
            s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,6.1,mat='trim')      # corner boards
            s.box(u-0.55,u+0.55,v-0.2,v+0.2,5.85,6.25,mat='trim')  # cornice returns
    # three-stage tower at north (front) end
    s.box(7.15,9.85,-1.35,1.35,6.1,11.6,mat='wall')               # base stage to ridgeline
    s.band(7.15,9.85,-1.35,1.35,10.9,11.6,mat='trim',off=0.1)
    W(((9.85,-1.35),(9.85,1.35)),[0.5],0.95,7.6,10.4,'arch')
    s.pyramid(8.5,0,1.55,1.55,11.6,12.75)                         # hip cap
    s.box(7.7,9.3,-0.85,0.85,12.75,15.9,mat='wall')               # belfry stage
    for seg in [((9.3,-0.85),(9.3,0.85)),((7.7,0.85),(7.7,-0.85)),
                ((7.7,-0.85),(9.3,-0.85)),((9.3,0.85),(7.7,0.85))]:
        s.win(seg,0.5,0.85,13.35,15.35,'arch')
    s.band(7.7,9.3,-0.85,0.85,15.55,15.95,mat='trim',off=0.12)
    s.cone(8.5,0,1.28,15.9,22.9,seg=8)                            # slender octagonal spire
    s.column(8.5,0,22.85,23.4,r=0.06,mat='accent')
    s.chimney(-10.05,0,0,11.4,w=0.72,mat='roof')                   # tall south brick chimney
    s.steps(front,0.22,w=1.8,top=0.5,n=3); s.steps(front,0.78,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wall 6.1m (documented 20ft), ridge 10.4m, spire to 19.5m; Overture height 14.9m is tower-stage scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
