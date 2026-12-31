#!/usr/bin/env python3
"""Champlin, Peleg, House (82000016), New Shoreham, Washington County, RI.
Evidence: c.1820 simple shingled story-and-a-half gabled centre-chimney house, slightly later one-storey gable ell at western corner of north (rear) side; barn outbuilding not modelled. Exterior walls and roofs shingled, plain painted corner/ridge boards, rubblestone foundations, central brick chimney rebuilt.
Evidence: South facade central doorway flanked by two pairs of windows, simply molded surround, four-pane transom; gable ends two bays deep, pair of windows upper and lower; 6/6 sash replaced 2/2 first storey. Ell: pair of windows + doorway east facade, three windows + door west. Photo 1 viewed: south front + east gable, rear ell, Y gutters.
Match: No candidates in matches file: Block Island was excluded by the candidates fetch latitude cutoff (min lat 41.304). Re-fetched Overture 2026-12-16.0 Block Island buildings into cache-washington-5/overture-block-island.json (2,802 rows). Chosen 678d7166 v2, area ~140 m2, ~47 m east of NPS point, house+ell shape with 7ef08d45 small building south (barn/outbuilding); published coords 41.19000,-71.59389 are ~88 m west, so identity provisional, held. Mapillary 300 m: 0 panoramas.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 10 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-9 final fix iteration (candidate)."""
import sys
from pathlib import Path
REF="82000016"; NAME="Champlin, Peleg, House"; GERS="678d7166-dae8-49b1-a569-849cf3bf8eb0"
ANG=10; EAVE=3.3; TOTAL=5.55
WALL=[0.52, 0.45, 0.36]; ROOF=[0.38, 0.34, 0.29]; ACCENT=[0.50, 0.28, 0.20]; TEXTURE="shingle"  # shingled walls / shingled roof+glass / brick chimney; trim=painted corner boards
ANCHOR=(-71.59287895, 41.1902368375)
FOOTPRINTS=[
 {'gersId': '678d7166-dae8-49b1-a569-849cf3bf8eb0', 'version': 2, 'outline': [[-71.5929637, 41.1902613], [-71.5929859, 41.1902022], [-71.5928082, 41.1901644], [-71.592786, 41.1902235], [-71.5928292, 41.1902327], [-71.5928159, 41.1902679], [-71.5929147, 41.190289], [-71.592928, 41.1902537], [-71.5929637, 41.1902613]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c5cd041ef3e551c0e498767b5a9844404edf217bf3e551c04a50b28b589844403df3cd91f0e551c0866e9b4e57984440b5e1b034f0e551c020b75f3e599844404987e2e9f0e551c09d908c8b5998444020c319b2f0e551c043fdd3b25a98444054747f50f2e551c0efe4d3635b9844407e384888f2e551c0b4b8b53b5a984440c5cd041ef3e551c0e498767b5a984440",-71.59287895,41.1902368375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=T(-1.25,-1.5)  # stage-5: openings proud; outward from main-house centre (one front pair was hidden)
    # stage-1 massing: story-and-a-half main block + legible one-storey rear ell
    s.band(-7.0,4.5,-6.0,3.0,0,3.3,mat='wall',off=0.015); s.roof_gable(-7.0,4.5,-6.0,3.0,3.3,5.55,axis='u',over=0.22)  # stage-7: main roof trimmed
    s.band(-7.0,-2.8,3.0,6.8,0,2.45,mat='wall',off=0.015); s.roof_gable(-7.0,-2.8,3.0,6.8,2.45,3.45,axis='v',over=0.2)  # stage-7: ell subordinated well below main ridge
    s.box(-1.68,-0.82,-1.93,-1.07,4.3,5.95,mat='accent'); s.box(-1.74,-0.76,-1.99,-1.01,5.95,6.09,mat='accent')  # central brick chimney, photo proportions
    # stage-2 identity/openings
    s.win(((-1.8,-6.0),(-0.7,-6.0)),0.5,1.02,0.15,2.42,'door')  # centred south doorway, four-pane transom above
    s.box(-1.72,-0.78,-6.15,-6.0,0.18,2.4,mat='trim')  # light painted door, no undocumented red-brown; s.box(-1.86,-0.64,-6.16,-6.0,2.42,2.72,mat='trim')
    for u in (-5.65,-3.95,1.45,3.15):  # two pairs of windows flanking the door, symmetric about u=-1.25
        s.win(((u-0.55,-6.0),(u+0.55,-6.0)),0.5,0.98,0.9,2.6,mat='roof')
    for v in (-3.9,0.9):  # gable ends two bays deep, paired lower windows
        s.win(((4.5,v-0.55),(4.5,v+0.55)),0.5,0.95,0.9,2.6,mat='roof')
        s.win(((-7.0,v-0.55),(-7.0,v+0.55)),0.5,0.95,0.9,2.6,mat='roof')
    # stage-9: upper gable windows inset toward the ridge centre (v=-1.5) and
    # resized so the whole sash sits inside the gable triangle (roof line
    # h=5.55-0.5*|v+1.5|; outer corners v=-3.55/0.55 give h=4.53 > top 4.35),
    # instead of protruding through the roof slope at v=-3.9/0.9, top 4.95
    for v in (-3.15,0.15):
        s.win(((4.5,v-0.4),(4.5,v+0.4)),0.5,0.72,3.55,4.35,mat='roof')
        s.win(((-7.0,v-0.4),(-7.0,v+0.4)),0.5,0.72,3.55,4.35,mat='roof')
    s.win(((-7.0,-1.81),(-7.0,-1.19)),0.5,0.5,4.5,5.15,mat='roof')  # stage-9: garret sash shrunk inside west gable triangle
    for v in (4.1,5.9): s.win(((-2.8,v-0.5),(-2.8,v+0.5)),0.5,0.88,0.85,2.2,mat='roof')  # ell east pair
    s.win(((-2.8,4.65),(-2.8,5.55)),0.5,0.88,0.15,2.3,'door')
    for v in (3.7,4.9,6.1): s.win(((-7.0,v-0.45),(-7.0,v+0.45)),0.5,0.82,0.85,2.2,mat='roof')  # ell west three windows
    s.win(((-7.0,5.35),(-7.0,6.25)),0.5,0.88,0.15,2.3,'door')
    s.win(((-5.35,6.8),(-4.45,6.8)),0.5,0.85,0.9,2.25,mat='roof')  # ell north gable-end window
    for u in (-5.5,2.8): s.win(((u-0.55,3.0),(u+0.55,3.0)),0.5,0.95,0.9,2.6,mat='roof')
    # stage-3 materials/refinement
    s.band(-7.0,4.5,-6.0,3.0,0,0.55,mat='roof',off=0.035); s.band(-7.0,-2.8,3.0,6.8,0,0.5,mat='roof',off=0.035)  # rubblestone foundations
    s.band(-7.0,4.5,-6.0,3.0,3.18,3.36,mat='trim',off=0.04)
    for _u,_v in ((-7.0,-6.0),(4.5,-6.0),(-7.0,3.0),(4.5,3.0)): s.box(_u-0.13,_u+0.13,_v-0.13,_v+0.13,0.4,3.3,mat='trim')  # stage-7: corner boards legibilised  # plain painted corner boards
    s.box(-7.15,4.65,-1.62,-1.38,5.51,5.65,mat='trim')  # ridge board
    s.steps(((-1.8,-6.0),(-0.7,-6.0)),0.5,w=1.6,top=0.35,n=2)
    s.box(4.52,4.68,-1.72,-1.5,2.55,3.32,mat='trim'); s.box(4.52,4.68,-1.52,-1.28,1.95,2.62,mat='trim'); s.box(4.52,4.68,-1.3,-1.06,1.35,2.0,mat='trim')  # Y-gutter, east gable
    s.box(2.9,4.1,-6.55,-6.0,0,0.75,mat='roof')  # bulkhead
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.3m/total 5.55m from documented storeys/form and nomination photos; Overture height 3.0508534908294678.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-9 (texture/colour from stage-5): explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
