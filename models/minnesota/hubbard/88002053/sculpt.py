#!/usr/bin/env python3
"""Park Rapids Jail (88002053), 205 W. Second St., Park Rapids.
Evidence: One-and-half-story common-bond buff brick jail, high-pitched hip roof composition shingles, brick chimney SW corner, south facade wide segmental-arch entrance flanked by round-headed windows with rowlock sills, centered brick-fronted gable with projecting cap, blocky ears, centered roundel, corbelled cornice/piers framing signage block, rear similar brickwork with siding-covered gable; one-story flat-roof white concrete-block addition west (non-contributing, false mansard), abuts larger brick commercial building east. Section 7 + Photos viewed (south front, rear).
MATCH: score 38.7, dist 1.3m, margin 8.2; chosen 28.0x8.2m/231.1m2 is a merged commercial row strip (adjacent 28x6.8m strip north), far wider than the jail in photos. Modelled jail portion only (~13m wide, centered near NRHP point east of footprint centroid, depth extending into north strip). identity_held, footprint too-big/merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.2deg, U (-1, 12), V (-4.1, 6.9) (m rel. anchor). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88002053"; NAME="Park Rapids Jail"; GERS="8c696b2f-6e4a-4f43-9d36-1b0a1861f314"
ANG=0.2; EAVE=4.3; TOTAL=6.9; U0,U1=(-1, 12); V0,V1=(-4.1, 6.9); W=U1-U0; D=V1-V0
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-95.0604397, 46.921216825)
FOOTPRINTS=[{'gersId': '8c696b2f-6e4a-4f43-9d36-1b0a1861f314', 'version': 1, 'outline': [[-95.0602554, 46.9211802], [-95.0602558, 46.9212544], [-95.060624, 46.9212534], [-95.0606236, 46.9211793], [-95.0602554, 46.9211802]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000131a7739dbc357c0835c983be97547403c99243bdbc357c0e7a507aaeb75474093567c43e1c357c0162aa4a1eb75474069d7ce41e1c357c047a00b34e9754740131a7739dbc357c0835c983be9754740",-95.0604397,46.921216825)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # jail portion only, inside merged-row footprint (U/V offset from anchor)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=4.2,over=0.35)
    s.box(U0-4.6,U0,V0+0.4,V1-1.2,0,3.2,mat='trim')  # west concrete-block addition
    s.box(U0-4.6,U0,V0+0.4,V0+1.1,2.5,3.45,mat='roof')  # its false mansard
    # Stage 2: openings/features
    # south front (Bk): segmental-arch entrance flanked by round-headed windows
    s.win(Bk,0.5,2.0,0.15,3.15,'arch')
    s.win(Bk,0.18,1.25,1.0,3.35,'arch'); s.win(Bk,0.82,1.25,1.0,3.35,'arch')
    s.win(F,0.30,1.1,1.0,3.2,'arch'); s.win(F,0.70,1.1,1.0,3.2,'arch')
    s.win(F,0.5,1.0,0.15,2.6,'door')
    s.win(((U0-4.6,V0+0.4),(U0,V0+0.4)),0.35,0.95,0.15,2.5,'door')
    s.win(((U0-4.6,V0+0.4),(U0,V0+0.4)),0.72,1.1,1.0,2.5)
    # Stage 3: materials/refinement
    # centered front gable with roundel + signage block, corbelled cornice
    s.box(3.9,7.1,V0-0.35,V0+1.4,EAVE-0.15,5.85,mat='wall')
    s.roof_gable(3.9,7.1,V0-0.35,V0+1.4,5.85,6.65,axis='v',over=0.18)
    s.win(Bk,0.5,0.6,5.05,5.65,'disc')
    s.box(4.15,6.85,V0-0.48,V0-0.30,3.65,4.65,mat='accent')  # signage block, lettering not modelled
    s.band(U0,U1,V0,V1,3.95,4.3,mat='accent',off=0.09)
    s.chimney(U0+0.75,V0+0.9,4.6,7.55,0.75,mat='wall')  # SW corner chimney
    s.steps(Bk,0.5,w=2.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3/total 6.9m from photo proportion (1.5 story, high hip).",photo_credit="NRHP nomination Text/Photos PDFs (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
