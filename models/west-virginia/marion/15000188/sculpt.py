#!/usr/bin/env python3
""" Dunbar School (103 High St., Fairmont).
Evidence: Section7: 1928 Dunbar School Colonial Revival buff brick Flemish Garden Wall, rectangular flat roof rolled asphalt 3 vents, stone watertable, projecting rectangular vestibule center fanlight stone surround balustrade top, large window above entry, 9/9 sash stone sills decorative brick lintels, gymnasium large openings 6 square windows, basement. Photos PDF small; text embedded photos labelled. Footprint 1223m2 rectangle 47x26m; model 2-story+basement flat block + vestibule.
MATCH: Top candidate score 90.0, dist 0.0m, area 1223.5m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: photos small/text-embedded.
Frame u at -64 deg from east, v 90 deg CCW, front read on +v (stage-5: visible long face; orientation inference) (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="15000188"; NAME='Dunbar School'; GERS="7509758c-c9af-49b5-915c-0840205a6290"
ANG=-64; EAVE=9.0; TOTAL=10.5
WALL=[0.76, 0.64, 0.48, 1]; ROOF=[0.62, 0.62, 0.60, 1]; ACCENT=[0.24, 0.3, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-80.14664551999999, 39.48679468)
FOOTPRINTS=[
 {'gersId': '7509758c-c9af-49b5-915c-0840205a6290', 'version': 5, 'outline': [[-80.1464412, 39.4866824], [-80.1466772, 39.4870643], [-80.146952, 39.4869631], [-80.146716, 39.4865812], [-80.1464412, 39.4866824]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005e32e94a5f0954c0f7c4df9b4bbe43406844c428630954c04ac67b1f58be43403c855ca9670954c0ec6d8ece54be4340327381cb630954c09a6cf24a48be43405e32e94a5f0954c0f7c4df9b4bbe4340",-80.14664551999999,39.48679468)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-26.86,17.44,-14.47,9.3,0,9.0)
    for _rv in range(-142,91,23):  # flat roof: long strips + parapet (stage-6, reads flat not hip)
        s.box(-26.66,17.24,_rv/10,min(_rv/10+2.3,9.1),9.0,9.55,mat='roof')
    s.band(-26.86,17.44,-14.47,9.3,9.0,9.7,mat='wall',off=0.05)
    s.walls(-8.25,-1.17,9.3,11.1,0,4.6)  # projecting vestibule
    s.box(-8.25,-1.17,9.3,11.1,4.6,4.85,mat='trim')
    # --- openings/features ---
    W(((-26.86,9.3),(17.44,9.3)),[0.0646, 0.1368, 0.209, 0.2813, 0.3535, 0.4257, 0.5702, 0.6424, 0.7147],1.1,1.45,4.3)  # classroom 9/9 sash story 1
    W(((17.44,-14.47),(-26.86,-14.47)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,1.2,4.2)  # rear bays
    W(((17.44,9.3),(17.44,-14.47)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,4.2)  # side bays
    W(((-26.86,-14.47),(-26.86,9.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,4.2)  # side bays
    W(((-26.86,9.3),(17.44,9.3)),[0.0646, 0.1368, 0.209, 0.2813, 0.3535, 0.4257, 0.5702, 0.6424, 0.7147, 0.5],1.1,5.45,8.3)  # classroom 9/9 sash story 2 (center replaced by large window below)
    W(((17.44,-14.47),(-26.86,-14.47)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,5.2,8.4)  # rear bays
    W(((17.44,9.3),(17.44,-14.47)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.2,8.4)  # side bays
    W(((-26.86,-14.47),(-26.86,9.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.2,8.4)  # side bays
    W(((-8.25,11.1),(-1.17,11.1)),[0.5],2.1,0.15,3.7,'arch')  # vestibule stone arch surround
    W(((-8.25,11.1),(-1.17,11.1)),[0.5],1.8,0.15,3.15,'door')  # entry doors
    W(((-8.25,11.25),(-1.17,11.25)),[0.5],1.7,3.25,4.45,'disc')  # fanlight
    # --- materials/refinement ---
    s.band(-26.86,17.44,-14.47,9.3,8.58,9.0,mat='trim',off=0.07)  # cornice/eave band
    s.band(-26.86,17.44,-14.47,9.3,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-26.86,17.44,-14.47,9.3,9.0,9.7,mat='trim',off=0.09)  # parapet coping
    s.band(-26.86,17.44,-14.47,9.3,4.7,4.98,mat='trim',off=0.05)  # floor band
    # --- stage-5 fix: explicit vestibule/fanlight/balustrade, gym vs classroom ---
    s.box(-6.75,-6.15,11.09,11.28,0,4.6,mat='trim'); s.box(-3.27,-2.67,11.09,11.28,0,4.6,mat='trim'); s.box(-6.75,-2.67,11.09,11.28,4.05,4.6,mat='trim')  # stone entry surround frame (stage-6: was solid panel)
    for _u in (-8.25,-1.17):
        s.box(_u-0.22,_u+0.22,10.88,11.28,0,4.85,mat='trim')  # vestibule corner piers
    s.rail(((-8.1,10.93),(-1.32,10.93)),4.85,5.5,n=10)  # balustrade atop vestibule
    s.rail(((-8.1,10.93),(-8.1,9.45)),4.85,5.5,n=3)
    s.rail(((-1.32,10.93),(-1.32,9.45)),4.85,5.5,n=3)
    s.steps(((-8.25,11.1),(-1.17,11.1)),0.5,w=3.0,top=0.3,n=3)
    s.box(-6.65,-2.77,9.29,9.45,5.25,8.65,mat='trim')  # large window stone surround above entry
    W(((-26.86,9.45),(17.44,9.45)),[0.5],3.1,5.45,8.45,'arch')  # large window above entry
    for _u in (-24,-20.8,-17.6,-14.4,-11.2,-8,-1.6,1.6,4.8):  # stone sills + brick lintels
        for _h in (1.32,5.32):
            s.box(_u-0.72,_u+0.72,9.28,9.46,_h,_h+0.14,mat='trim')
            s.box(_u-0.72,_u+0.72,9.28,9.44,_h+3.0,_h+3.22,mat='wall')
    # gymnasium end (east): six large square openings front (3+3), three on end wall
    W(((-26.86,9.3),(17.44,9.3)),[0.845,0.912,0.979],2.35,1.9,4.3)  # gym square windows lower
    W(((-26.86,9.3),(17.44,9.3)),[0.845,0.912,0.979],2.35,5.7,8.1)  # gym square windows upper
    W(((17.44,9.3),(17.44,-14.47)),[0.25,0.5,0.75],2.35,2.6,6.4)  # gym end large openings
    s.box(6.6,6.95,9.28,9.5,0,9.0,mat='trim')  # pilaster dividing classroom/gymnasium
    s.brackets(((-26.86,9.3),(17.44,9.3)),9.0,n=30)  # cornice dentils
    for _u in (-18,-4.7,10):
        s.cyl(_u,-2.5,0.42,9.7,10.45,mat='trim',seg=10)  # 3 roof vents
    # --- stage-6 fix: fanlight/balustrade legibility, sash rails, gym grid ---
    s.win(((-8.25,11.32),(-1.17,11.32)),0.5,2.2,3.15,4.55,"disc",mat="trim")  # fanlight stone ring
    s.win(((-8.25,11.40),(-1.17,11.40)),0.5,1.75,3.22,4.48,"disc")  # fanlight glass
    for _du in (-0.55,0,0.55):  # fanlight spokes
        s.box(-4.71+_du-0.06,-4.71+_du+0.06,11.34,11.46,3.3,4.35,mat='trim')
    s.box(-8.35,-1.07,10.92,11.22,5.42,5.62,mat='trim')  # balustrade top rail (front)
    s.box(-8.35,-8.05,9.35,11.22,5.42,5.62,mat='trim'); s.box(-1.37,-1.07,9.35,11.22,5.42,5.62,mat='trim')
    for _k in range(13):  # balusters
        _u=-8.05+_k*0.56; s.box(_u-0.07,_u+0.07,10.98,11.16,4.85,5.42,mat='trim')
    for _u in (-24,-20.8,-17.6,-14.4,-11.2,-8,-1.6,1.6,4.8):  # 9/9 meeting rails
        for _h in (2.87,6.87):
            s.box(_u-0.58,_u+0.58,9.30,9.50,_h,_h+0.14,mat='trim')
    for _u in (10.55,13.55,16.5):  # gymnasium square-window mullion grids
        for _h0,_h1 in [(1.9,4.3),(5.7,8.1)]:
            s.box(_u-0.09,_u+0.09,9.30,9.52,_h0,_h1,mat='trim')
            for _h in (_h0+0.8,_h0+1.6):
                s.box(_u-1.18,_u+1.18,9.30,9.52,_h,_h+0.14,mat='trim')
    s.band(-26.86,17.44,-14.47,9.3,9.55,9.85,mat='trim',off=0.15)  # parapet coping over flat roof
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Basement+2 stories flat roof; Overture h7.03 low.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
