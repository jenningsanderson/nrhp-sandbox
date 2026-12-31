#!/usr/bin/env python3
"""Barton, Welborn 'Doc', House (09001204), 202 S. Edwards St., Ingalls.
Evidence read/viewed: NPS nomination Section 7 + photos embedded in Text PDF / Photos PDF (see README). c.1880 single-story 850 sq ft Folk Victorian wood-frame house, cross perimeter, faces west, projecting bays W/N/S with 45-degree angled corner walls; outer dims east wall 36 ft 1 in, bay segments 5 ft 8 in / 12 ft as measured in nomination; four porches (two west flanking bays, one south, one north, enclosed porches to be removed); roof hipped over projecting bays extending east along main axis, asphalt shingles; white-painted weatherboard; eight exterior wooden doors, fourteen wood sash windows, ornamental wood applications above doors/windows; concrete-block foundation. Photos 1-6 viewed (W front, S/N bays, rear).
MATCH: Chosen score 38.8, dist 1.2 m, area 136.2 m2, margin 38.8 over next (67 m away). 11.6x11.8 m ML rectangle envelopes the 36-ft cross plan; cross modelled inside it. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.6m at 0.0deg, v depth 11.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09001204"; NAME="Barton, Welborn 'Doc', House"; GERS="82570984-0751-47b7-8830-1b6273bf49a9"
ANG=0.0; EAVE=3.4; TOTAL=5.6; W=11.6; D=11.8
WALL=[0.90,0.88,0.82,1]; ROOF=[0.45,0.42,0.40,1]; ACCENT=[0.35,0.33,0.30,1]; TEXTURE="clapboard"
ANCHOR=(-100.45415925,37.8259515)
FOOTPRINTS=[
 {'gersId': '82570984-0751-47b7-8830-1b6273bf49a9', 'version': 4, 'outline': [[-100.454094, 37.825898], [-100.454093, 37.826004], [-100.454225, 37.826005], [-100.454225, 37.825899], [-100.454094, 37.825898]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d4d347e00f1d59c079ea9106b7e94240ec1516dc0f1d59c0be2ec37fbae94240a301bc05121d59c08faa2688bae94240a301bc05121d59c04966f50eb7e94240d4d347e00f1d59c079ea9106b7e94240",-100.45415925,37.8259515)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    pts=[(5.5,-2.6),(0.0,-2.6),(0.0,-4.0),(-1.5,-5.6),(-4.0,-5.6),(-5.6,-4.0),(-5.6,4.0),(-4.0,5.6),(-1.5,5.6),(0.0,4.0),(0.0,2.6),(5.5,2.6)]
    s.prism(pts,0,3.4)
    # Stage 5 (judge fix): joined hips clipped to bay walls (stage-3 pyramid+hip
    # slabs overshot the cross-plan bays). West-bay hip over u -5.6..0.2/v -5.6..5.6,
    # main-axis hip east over the 5.2 m-deep east bar; only 0.25 m eaves overhang.
    s.roof_hip(-5.6,0.2,-5.6,5.6,3.4,5.0,inset=2.6,over=0.25)  # hipped roof over W/N/S bays
    s.roof_hip(-0.4,5.5,-2.6,2.6,3.4,4.8,inset=2.4,over=0.25)  # main-axis hip east
    # Stage 2: openings/features
    Wd=((-5.6,-4.0),(-5.6,4.0)); Sbay=((-4.0,-5.6),(-1.5,-5.6)); Nbay=((-1.5,5.6),(-4.0,5.6))
    S=((0.0,-2.6),(5.5,-2.6)); N=((5.5,2.6),(0.0,2.6)); E=((5.5,2.6),(5.5,-2.6))
    s.win(Wd,0.5,1.0,0.9,2.8); s.win(Wd,0.18,1.0,0.2,2.6,'door'); s.win(Wd,0.82,1.0,0.2,2.6,'door')
    s.win(Sbay,0.5,1.0,0.9,2.8); s.win(Nbay,0.5,1.0,0.9,2.8)
    for t in (0.25,0.6): s.win(S,t,0.95,0.9,2.8); s.win(N,t,0.95,0.9,2.8)
    s.win(S,0.88,1.0,0.2,2.6,'door'); s.win(N,0.15,1.0,0.2,2.6,'door')
    s.win(E,0.5,1.0,0.2,2.6,'door'); s.win(E,0.18,0.9,0.9,2.8); s.win(E,0.82,0.9,0.9,2.8)
    # Stage 5: documented 14 windows / 8 doors (stage 3 had ~8/5). Angled bay
    # corners each carry a sash; porch doors on S/N walls; second east door.
    for seg in (((-5.6,-4.0),(-4.0,-5.6)),((-1.5,-5.6),(0.0,-4.0)),
                ((0.0,4.0),(-1.5,5.6)),((-4.0,5.6),(-5.6,4.0))):
        s.win(seg,0.5,0.85,0.9,2.8)  # angled-corner sash windows
    s.win(((0.0,-4.0),(0.0,-2.6)),0.5,0.8,0.9,2.8)  # south-bay east return
    s.win(S,0.45,1.0,0.2,2.6,'door'); s.win(N,0.45,1.0,0.2,2.6,'door')  # porch doors
    s.win(((0.0,2.6),(0.0,4.0)),0.5,0.95,0.2,2.6,'door')  # north-bay east return door (8th)
    # ornamental wood trim caps above bay openings (documented)
    s.box(-5.74,-5.56,-0.75,0.75,2.88,3.08,mat='trim')
    s.box(-3.5,-2.0,-5.74,-5.56,2.88,3.08,mat='trim'); s.box(-3.5,-2.0,5.56,5.74,2.88,3.08,mat='trim')
    # Stage 3: materials/refinement
    # west flanking porches + south/north porches (open, as originally)
    for v0,v1 in ((-5.4,-1.2),(1.2,5.4)):
        s.box(-6.7,-5.6,v0,v1,0.25,0.45,mat='trim'); s.box(-6.8,-5.5,v0-0.1,v1+0.1,2.75,2.95,mat='roof')
        for v in (v0+0.3,(v0+v1)/2,v1-0.3): s.column(-6.55,v,0.45,2.75,0.08)
    s.box(0.2,5.3,-3.8,-2.6,0.25,0.45,mat='trim'); s.box(0.1,5.4,-3.9,-2.5,2.75,2.95,mat='roof')
    s.box(0.2,5.3,2.6,3.8,0.25,0.45,mat='trim'); s.box(0.1,5.4,2.5,3.9,2.75,2.95,mat='roof')
    for u in (0.6,2.8,5.0): s.column(u,-3.65,0.45,2.75,0.08); s.column(u,3.65,0.45,2.75,0.08)
    # concrete-block foundation following cross plan (stage-3 rectangular band
    # floated across the re-entrant corners)
    s.prism([(u*1.015-0.02,v*1.015) for u,v in pts],0,0.45,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Cross-plan prism with angled bay corners inside rectangular ML envelope, hipped bay roof + main-axis hip, four open porches, tall sash windows/multiple doors. Eave 3.4 m, total 5.6 m from photos.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
