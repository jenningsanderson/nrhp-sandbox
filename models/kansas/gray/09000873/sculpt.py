#!/usr/bin/env python3
"""Gray County Courthouse (Old) (09000873), 117 S. Main, Cimarron.
Evidence read/viewed: NPS nomination Section 7 + photos embedded in Text PDF / Photos PDF (see README). Two-story brick, rectangular massing, flat roof sloping gently E-W, symmetrical east front 56 ft wide, building extends ~100 ft west to alley (Lots 8-9). Two cast-iron storefronts recessed with angled entries, plate glass, covered transoms, metal shed awnings with scalloped aprons, flanking centre stair bay door; second floor five bays separated by brick pilasters, single 1/1 wood windows, cast-iron sills/lintels, brick corbelling, dentilled sheet-metal cornice with paired eave brackets at piers; party walls N/S; south second floor parged with 3 partly enclosed windows at west, two chimneys at south roof end; rear west cantilevered enclosed sleeping porch on 3 brick piers, multi-pane windows, exposed stair, 2 man doors + 4 windows at first floor. Photo 1 front + Photo 2 storefront viewed (embedded in Text PDF; Photos PDF is placeholder).
MATCH: identity_held merged footprint: point-in-footprint score 90.0 but area 2553.6 m2 / 39x95 m is the whole Main-St block row merged, not this 56x~100 ft (17.1x30.5 m) building. Modelled only the documented building segment offset within merged polygon: east face at merged east edge, centre at NRHP-point latitude; anchor remains footprint vertex-mean so stage-5 segment verified in deep north lobe (see build()), plan centre ~(10.5,33.2) m from anchor, rotated -6.5deg to Main St frontage. footprintProblem: merged. No separate footprint exists (next candidate 52 m away, 603 m2). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u depth 30.0m at -6.5deg (Main St frontage), v width 17.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000873"; NAME="Gray County Courthouse (Old)"; GERS="f0c22136-e999-4f22-ae48-39f7e84e3786"
# ANG -6.5deg = Main St frontage line (merged polygon east edge)
ANG=-6.5; EAVE=7.8; TOTAL=8.2; W=30.0; D=17.0
WALL=[0.60,0.42,0.34,1]; ROOF=[0.40,0.38,0.36,1]; ACCENT=[0.30,0.32,0.34,1]; TEXTURE="brick"
ANCHOR=(-100.34883776000001,37.80632431)
FOOTPRINTS=[
 {'gersId': 'f0c22136-e999-4f22-ae48-39f7e84e3786', 'version': 1, 'outline': [[-100.3485298, 37.8067174], [-100.3489104, 37.8067514], [-100.34894, 37.8065441], [-100.348756, 37.8065277], [-100.3487851, 37.8063244], [-100.3489418, 37.8063383], [-100.3489732, 37.8061179], [-100.3489325, 37.8061142], [-100.3489606, 37.8059178], [-100.3486482, 37.8058899], [-100.3485298, 37.8067174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009c2bef4f4e1659c09c0e098442e74240fe4e498c541659c049803fa143e742400a117008551659c011244ad63ce742402992af04521659c0b768b74c3ce742404175bd7e521659c0c1fb4fa335e7424046cdfc0f551659c09101ea1736e742408d4bb093551659c02f9c10df2ee74240bd00fbe8541659c0adeb06c02ee74240ec25d75e551659c0d421815028e74240cb338a40501659c09e56766627e742409c2bef4f4e1659c09c0e098442e74240",-100.34883776000001,37.80632431)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 (judge fix): segment position verified against merged polygon + nomination.
    # Polygon (plan m rel anchor): deep north lobe v~22.5..47.2, east frontage edge
    # (16.7,-48)->(27.1,43.5); south of v~23 the merged mass shallows to x<~7 (the
    # documented one-story south neighbour), while this building is ~100 ft deep with
    # party walls and a two-story north neighbour. So the 30x17 m segment sits in the
    # deep lobe, south wall at the depth jog, east face on the frontage line, axes
    # rotated -6.5deg to Main St: u -8.3..21.7, v 25.7..42.7 (plan centre ~(10.5,33.2)).
    # Stage-3 segment (v 16.1..33.1, unrotated) put its SE quarter outside the polygon.
    U0,U1,V0,V1=-8.3,21.7,25.7,42.7
    s.walls(U0,U1,V0,V1,0,7.8)
    s.roof_shed_u(U0,U1,V0,V1,8.2,7.9,over=0.25)  # flat roof sloping gently E-W
    E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0)); S=((U0,V0),(U1,V0))
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(E,t,1.0,4.6,6.9)  # five second-floor bays
    s.win(E,0.22,4.6,0.3,3.4); s.win(E,0.78,4.6,0.3,3.4)  # two storefronts
    s.win(E,0.5,1.3,0.2,3.2,'door')  # centre stair bay
    for t in (0.2,0.4,0.6,0.8): s.win(Wd,t,1.0,4.6,6.8)
    s.win(Wd,0.3,1.1,0.2,2.6,'door'); s.win(Wd,0.7,1.1,0.2,2.6,'door')
    for t in (0.08,0.16,0.24): s.win(S,t,0.9,4.6,6.8)  # south-west windows
    s.band(U0,U1,V0,V1,7.35,7.85,mat='accent',off=0.12)  # dentilled metal cornice
    for v in (V0+0.3,V0+3.9,V0+7.3,V0+9.7,V0+13.1,V1-0.3):
        s.box(U1-0.05,U1+0.22,v-0.28,v+0.28,3.6,7.4,mat='wall')  # front pilasters/piers
    s.box(U1,U1+1.1,V0+0.5,V0+7.1,3.35,3.55,mat='accent')
    s.box(U1,U1+1.1,V0+9.9,V1-0.5,3.35,3.55,mat='accent')  # storefront awnings
    s.box(U0-2.2,U0,V0+4.9,V0+11.9,3.6,6.6,mat='trim')  # rear enclosed sleeping porch
    for v in (V0+5.5,V0+8.4,V0+11.3): s.box(U0-2.1,U0-1.6,v-0.25,v+0.25,0,3.6,mat='wall')  # porch piers
    s.chimney(U0+4.0,V0+1.9,7.8,9.0,0.7); s.chimney(U0+12.0,V0+1.9,7.8,9.0,0.7)  # south-end chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Offset 30x17 m two-story brick block inside merged footprint, flat shed roof, 5-bay front over twin storefronts + centre door, awnings, pilasters, cornice, rear sleeping porch on piers, 2 chimneys. Eave 7.8 m by storefront+second-floor proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
