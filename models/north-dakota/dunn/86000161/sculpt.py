#!/usr/bin/env python3
"""Saints Peter and Paul Church (86000161), New Hradec, Dunn County, ND.
Evidence: 1917 church/school 46x110ft rectangle: school east 38ft, church west 72ft; poured-concrete foundation 4ft incised as cut stone; buff/medium-brown brick, Gothic/Tudor arched tracery, buttresses, brick label molding, asphalt-shingled gable roof.
Evidence: Church entrance oak doors in corbelled Tudor arch, triple Tudor windows above in semi-elliptical arch, circular motif at gable peak/ends; bell tower louver windows, wood-shingled octagonal spire over brick dentils.
Evidence: East school end projecting gabled bays/gablets; enclosed wood entry to basement on south.
Match: Chosen 58a652a6 score61.6, 3.4m, name-sim 1.00; footprint 37.6x12.3m vs documented 33.5x14.0m.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="86000161"; NAME="Saints Peter and Paul Church"; GERS="58a652a6-78e5-4bd2-9e83-f87fd18cb7a6"
ANG=1; EAVE=7.5; TOTAL=19.2
WALL=[0.78, 0.62, 0.45]; ROOF=[0.38, 0.36, 0.34]; ACCENT=[0.35, 0.22, 0.15]; TEXTURE="brick"
ANCHOR=(-102.8838668, 47.00050481666667)
FOOTPRINTS=[
 {'gersId': '58a652a6-78e5-4bd2-9e83-f87fd18cb7a6', 'version': 2, 'outline': [[-102.8835469, 47.0005744], [-102.8840414, 47.0005679], [-102.884039, 47.0004831], [-102.8840153, 47.0004834], [-102.8840145, 47.0004569], [-102.8835437, 47.0004632], [-102.8835469, 47.0005744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dcfe4b088cb859c07f9b6ad212804740d853612294b859c0b5f6e39b12804740de58501894b859c0b05989d40f80474079aae8b493b859c06f980dd70f80474026ac8db193b859c05e47c1f80e8047408f05e0fa8bb859c0fe6c9a2d0f804740dcfe4b088cb859c07f9b6ad212804740",-102.8838668,47.00050481666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-13.2,24.4,-5.0,7.2,0,7.5); s.roof_gable(-13.2,24.4,-5.0,7.2,7.5,11.5,axis="u",over=0.45)
    s.band(-13.2,24.4,-5.0,7.2,0,1.25,mat="accent",off=0.06)
    s.walls(-13.2,-9.4,-5.0,-0.6,0,12.0)
    s.walls(19.5,24.4,-6.1,-5.0,0,6.4); s.roof_gable(19.5,24.4,-6.1,-3.4,6.4,8.6,axis="v",over=0.35)
    s.walls(-2.0,1.5,-6.3,-5.0,0,2.7); s.roof_hip(-2.0,1.5,-6.3,-4.6,2.7,3.6,1.0,over=0.25)

    for u in (-6.0,-0.5,5.0,10.0): s.win(((-13.2,-5.0),(24.4,-5.0)),(u+13.2)/37.6,1.55,2.3,6.3,"arch")
    for u in (15.5,20.5):
        s.win(((-13.2,-5.0),(24.4,-5.0)),(u+13.2)/37.6,1.7,1.7,3.9); s.win(((-13.2,-5.0),(24.4,-5.0)),(u+13.2)/37.6,1.7,4.7,6.8)
    for u in (-6.0,0,6.0,12.0,18.0,22.0): s.win(((24.4,7.2),(-13.2,7.2)),(24.4-u)/37.6,1.5,2.4,6.2,"arch")
    s.win(((-13.2,-5.0),(-13.2,7.2)),0.22,2.0,0.2,3.4,"door")
    for v in (-3.6,-2.2,-0.8): s.win(((-13.2,-5.0),(-13.2,7.2)),(v+5.0)/12.2,0.95,4.6,7.6,"arch")
    for v in (-2.0,1.1,4.2):
        s.win(((24.4,-5.0),(24.4,7.2)),(v+5.0)/12.2,1.4,1.8,4.0); s.win(((24.4,-5.0),(24.4,7.2)),(v+5.0)/12.2,1.4,4.8,6.8)
    s.win(((-13.2,-5.0),(-9.4,-5.0)),0.5,1.25,8.6,11.3,"arch")
    s.win(((-13.2,-5.0),(-13.2,-0.6)),0.5,1.25,8.6,11.3,"arch")

    s.cone(-11.3,-2.8,1.95,12.0,19.2,seg=8)  # stage-5 slim tall spire
    s.band(-13.2,-9.4,-5.0,-0.6,11.55,12.0,mat="accent",off=0.14)
    for u in (-8.8,-3.2,2.2,7.5,12.8):
        s.box(u-0.46,u+0.46,-6.05,-5.0,0,3.4,mat="wall"); s.box(u-0.42,u+0.42,-5.8,-5.0,3.4,6.7,mat="wall"); s.box(u-0.5,u+0.5,-5.9,-5.0,3.3,3.6,mat="trim"); s.box(u-0.5,u+0.5,-5.85,-5.0,6.7,7.05,mat="trim")
        s.box(u-0.42,u+0.42,7.2,7.9,0,6.7,mat="wall")
    s.win(((-13.2,-5.0),(-13.2,7.2)),0.22,0.8,9.2,10.1,"disc")
    s.win(((24.4,-5.0),(24.4,7.2)),0.5,0.8,8.7,9.6,"disc")
    s.box(-11.38,-11.22,-2.88,-2.72,19.2,20.0,mat="trim"); s.box(-11.62,-10.98,-2.88,-2.72,19.6,19.75,mat="trim")
    s.steps(((-13.2,-5.0),(-13.2,7.2)),0.22,w=2.4,top=0.55,n=4)
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for v in (-3.4,0.6,4.6):                                # east school gablets
        s.walls(24.4,25.3,v-1.15,v+1.15,0,6.6)
        s.roof_gable(24.4,25.3,v-1.15,v+1.15,6.6,8.9,axis="u",over=0.3)
        s.win(((25.3,v-1.15),(25.3,v+1.15)),0.5,1.05,1.8,4.0,"arch")
        s.win(((25.3,v-1.15),(25.3,v+1.15)),0.5,1.05,4.7,6.3,"arch")
    s.walls(19.5,24.4,-6.6,-5.0,0,6.4)                      # south school bay, deeper
    for u in (20.6,22.0,23.4):
        s.win(((19.5,-6.6),(24.4,-6.6)),(u-19.5)/4.9,0.95,1.7,3.9,"arch")
        s.win(((19.5,-6.6),(24.4,-6.6)),(u-19.5)/4.9,0.95,4.7,6.2,"arch")
    s.roof_gable(19.5,24.4,-6.6,-3.4,6.4,8.8,axis="v",over=0.35)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m/ridge 11.5m/spire 17.5m from photos + 46ft width; Overture height 6.67m is eave-scale ML.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
