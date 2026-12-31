#!/usr/bin/env python3
"""District 6 School House (05001588), Lyndon, Caledonia County, VT.
Evidence: 1-story 2x5-bay wood-frame Greek Revival schoolhouse (1857), 27x37ft, clapboards, sheet-metal gable roof, concrete foundation, rear brick chimney (Section 7).
Evidence: Twin entrances in gable-front facade with corner pilasters and gable returns, plaque centred in gable; five 6/6 sash with single board shutters on each side.
Evidence: 2004 wheelchair ramp/porch at twin entrances. Photos show gable front and five-window sides.
Match: confident (point-in-footprint, score 90). Chosen 4433cfaf-a27b-4309-a3bb-46c1931ec0e5 score 90.0 dist 0.0m.
Footprint problem: oversize/merged L footprint (17.8x9.4m bounding) exceeds documented 27x37ft plan; model rooted inside footprint at documented scale
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 73.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="05001588"; NAME='District 6 School House'; GERS="4433cfaf-a27b-4309-a3bb-46c1931ec0e5"
ANG=73.6; EAVE=3.6; TOTAL=6.4
WALL=[0.96, 0.95, 0.92]; ROOF=[0.45, 0.47, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.0117388, 44.540910175)
FOOTPRINTS=[
 {'gersId': '4433cfaf-a27b-4309-a3bb-46c1931ec0e5', 'version': 2, 'outline': [[-72.0118302, 44.5408309], [-72.0117787, 44.5408202], [-72.0117454, 44.5409014], [-72.0116828, 44.5408884], [-72.011664, 44.5409343], [-72.0117266, 44.5409473], [-72.0117156, 44.5409741], [-72.0117671, 44.5409848], [-72.0118302, 44.5408309]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bb8674d3c10052c048156af23945464085d272fbc00052c01202a898394546403838c76fc00052c029aecf413c4546403ffb3669bf0052c09464c2d43b45464098a25c1abf0052c070e4cb553d45464092dfec20c00052c0042ed9c23d45464098b6c9f2bf0052c0d4bda9a33e454640cd6acbcac00052c009d16bfd3e454640bb8674d3c10052c048156af239454640",-72.0117388,44.540910175)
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
    # stage-5: five shuttered windows each long side, twin doors + plaque in gable front, narrow ramp
    s.walls(-5.6,5.6,-4.1,4.1,0,3.6); s.roof_gable(-5.6,5.6,-4.1,4.1,3.6,6.4,axis='u')
    s.box(-5.75,5.75,-4.25,4.25,0,0.4,mat='roof')  # concrete foundation
    for seg in [((-5.6,-4.1),(5.6,-4.1)),((5.6,4.1),(-5.6,4.1))]:
        W(seg,[0.1,0.3,0.5,0.7,0.9],0.82,1.15,2.95); SH(seg,[0.1,0.3,0.5,0.7,0.9],0.82,1.15,2.95)
    front=((-5.6,-4.1),(-5.6,4.1))
    for t in (0.3,0.7): s.win(front,t,1.05,0.2,2.7,'door')
    P(front,0.5,1.15,4.35,5.35,mat='trim',off=0.1)                 # gable plaque (not a window)
    P(front,0.5,0.85,4.55,5.15,mat='accent',off=0.12)
    W(((5.6,4.1),(5.6,-4.1)),[0.3,0.7],0.95,1.1,3.0)              # rear gable, two bays
    s.win(((5.6,4.1),(5.6,-4.1)),0.5,0.75,4.3,5.3)
    for v in (-4.1,4.1):  # corner pilasters + capitals + gable returns at front
        s.box(-5.85,-5.5,v-0.24,v+0.24,0,3.6,mat='trim')
        s.box(-5.92,-5.45,v-0.32,v+0.32,3.25,3.6,mat='trim')
        s.box(-6.15,-5.35,v-0.14,v+0.14,3.55,3.82,mat='trim')
    s.band(-5.6,5.6,-4.1,4.1,3.22,3.6,mat='trim',off=0.1)
    # door-width landing + narrow sloped ramp along front + steps
    s.box(-6.7,-5.6,-2.3,2.3,0,0.42,mat='trim')
    QUAD([(-6.6,-5.35,0.42),(-6.6,-4.35,0.42),(-0.6,-4.35,0.03),(-0.6,-5.35,0.03)],mat='trim')
    for v in (-5.28,-4.42):
        QUAD([(-6.6,v,1.28),(-0.6,v,0.9),(-0.6,v,0.78),(-6.6,v,1.16)],mat='accent')
        for u,h in [(-6.3,0.4),(-4.5,0.28),(-2.7,0.16),(-0.8,0.05)]:
            s.column(u,v,h,h+0.85,r=0.045,mat='accent')
    s.rail(((-6.65,-2.25),(-6.65,2.25)),0.45,1.3,n=8)
    s.steps(front,0.5,w=2.4,top=0.42,n=3)
    s.chimney(4.9,0,5.2,7.2,w=0.85,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/ridge 6.4m from 1 story + photos; Overture height 3.6m is eave-scale ML.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
