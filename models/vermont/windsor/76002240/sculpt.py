#!/usr/bin/env python3
"""Bridgewater Woolen Mill (76002240), Bridgewater, Windsor County, VT.
Evidence: Mill complex: four 3/3.5-story wood-frame clapboard buildings, 6/6 sash in pairs; Building A 3.5 stories, c.41x76ft, gable roof parallel street (Section 7).
Evidence: Massive square louvered cupola on two-stage base, hip roof metal cresting + weathervane; south gable double-door loading bays floors 2-3.
Evidence: Building B only brick structure, two stories c.30x55ft parallel A; one-story buildings south/east. Photos viewed.
Match: weak reassigned: 22232690 'Ramuntos' (481m2, h13.3) is merged mill complex; top 174m2 candidate is annex/B, rejected as principal. Chosen 22232690-9588-4153-a7bd-3c938b23dcce score 22.7 dist 17.3m.
Footprint problem: assumptive-flagged merged complex; A+B modelled inside footprint, other wings simplified, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="76002240"; NAME='Bridgewater Woolen Mill'; GERS="22232690-9588-4153-a7bd-3c938b23dcce"
ANG=80.3; EAVE=10.4; TOTAL=13.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.62071581666667, 43.58692213333333)
FOOTPRINTS=[
 {'gersId': '22232690-9588-4153-a7bd-3c938b23dcce', 'version': 1, 'outline': [[-72.6205987, 43.5867861], [-72.620545, 43.5870154], [-72.6207221, 43.587062], [-72.620824, 43.5869416], [-72.6207757, 43.5869027], [-72.6208294, 43.586825], [-72.6205987, 43.5867861]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000002b1c9ce3b72752c0aa9f92ce1bcb4540912c6002b72752c0ca9f145223cb4540e2d92fe9b92752c0b85cfdd824cb45409a249694bb2752c0ba5400e720cb4540b26900caba2752c09137afa01fcb45404d593cabbb2752c0d3bce3141dcb45402b1c9ce3b72752c0aa9f92ce1bcb4540",-72.62071581666667,43.58692213333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat='roof')
    # stage-1 massing/footprint lock
    s.walls(-13.2,12.5,-11.8,3.1,0,10.4)
    s.roof_gable(-13.2,12.5,-11.8,3.1,10.4,13.8,axis='u')
    s.walls(-12.1,0.7,3.1,9.0,0,6.2)
    s.roof_gable(-12.1,0.7,3.1,9.0,6.2,8.6,axis='u')
    # stage-2 identity/openings
    W(((-13.2,-11.8),(12.5,-11.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.6)
    W(((12.5,3.1),(-13.2,3.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.0,3.6)
    W(((-13.2,3.1),(-13.2,-11.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.6)
    W(((12.5,-11.8),(12.5,3.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.6)
    W(((-13.2,-11.8),(12.5,-11.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.8,7.4)
    W(((12.5,3.1),(-13.2,3.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.8,7.4)
    W(((-13.2,3.1),(-13.2,-11.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.8,7.4)
    W(((12.5,-11.8),(12.5,3.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.8,7.4)
    W(((-13.2,-11.8),(12.5,-11.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,8.4,10.2)
    W(((12.5,3.1),(-13.2,3.1)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,8.4,10.2)
    W(((-13.2,3.1),(-13.2,-11.8)),[0.125, 0.375, 0.625, 0.875],1.05,8.4,10.2)
    W(((12.5,-11.8),(12.5,3.1)),[0.125, 0.375, 0.625, 0.875],1.05,8.4,10.2)
    W(((-12.1,3.1),(0.7,3.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((0.7,9.0),(-12.1,9.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-12.1,9.0),(-12.1,3.1)),[0.25, 0.75],1.05,1.0,3.2)
    W(((0.7,3.1),(0.7,9.0)),[0.25, 0.75],1.05,1.0,3.2)
    W(((-12.1,3.1),(0.7,3.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((0.7,9.0),(-12.1,9.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((-12.1,9.0),(-12.1,3.1)),[0.25, 0.75],1.05,4.0,6.0)
    W(((0.7,3.1),(0.7,9.0)),[0.25, 0.75],1.05,4.0,6.0)
    s.win(((-13.2,-11.8),(12.5,-11.8)),0.5,1.25,0.25,2.85,'door')
    # stage-3 materials/refinement
    s.band(-13.2,12.5,-11.8,3.1,9.8,10.4,mat='trim',off=0.11)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: massive two-stage louvered cupola; brick Building B; loading bays
    s.box(-4.2,2.2,-4.2,2.2,13.0,15.3,mat='wall')  # cupola first stage
    s.band(-4.2,2.2,-4.2,2.2,14.85,15.3,mat='trim',off=0.15)
    s.box(-3.6,1.6,-3.6,1.6,15.3,18.4,mat='wall')  # louvered second stage
    for seg in (((-3.6,-3.6),(1.6,-3.6)),((1.6,1.6),(-3.6,1.6)),
                ((-3.6,1.6),(-3.6,-3.6)),((1.6,-3.6),(1.6,1.6))):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,15.8,18.0,'arch',mat='roof')
            for h in (16.3,16.9,17.5): pass
    s.roof_hip(-3.9,1.9,-3.9,1.9,18.4,20.6,1.5)
    s.cyl(-1.0,-1.0,0.07,20.6,22.0,mat='trim',seg=8)  # cresting/weathervane mast
    s.box(-1.65,-0.35,-1.08,-0.92,21.55,21.8,mat='trim')
    for seg_box in ((-12.1,0.7,2.92,3.1),(-12.1,0.7,9.0,9.18),
                    (-12.28,-12.1,3.1,9.0),(0.7,0.88,3.1,9.0)):
        s.box(seg_box[0],seg_box[1],seg_box[2],seg_box[3],0,6.2,mat='accent')  # brick B skin
    for t in (0.1,0.3,0.5,0.7,0.9):
        s.win(((-12.1,2.9),(0.7,2.9)),t,1.05,1.0,3.2,mat='roof')
        s.win(((-12.1,2.9),(0.7,2.9)),t,1.05,4.0,6.0,mat='roof')
    for v in (-7.3,-0.3):  # south gable loading bays, floors 1-3
        for h0 in (0.2,3.9,7.6):
            s.box(12.5,12.72,v-1.35,v+1.35,h0,h0+3.0,mat='trim')
            s.box(12.72,12.86,v-1.15,v+1.15,h0+0.12,h0+2.85,mat='accent')
            s.box(12.86,12.94,v-0.07,v+0.07,h0+0.12,h0+2.85,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.4m/ridge 13.8m, cupola 17.8m; Overture height 13.3m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
