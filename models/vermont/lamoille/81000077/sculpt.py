#!/usr/bin/env python3
"""Cambridge Meetinghouse (81000077), Jeffersonville, Lamoille County, VT.
Evidence: 1826 Federal brick meetinghouse, gabled front, central entrance, projecting central pavilion with pediment+fan louvre, slate roof, molded box cornice (Sec.7) Brick belltower, large rectangular louvres all four sides, molded cornice, octagonal domed cupola (photo 1 front/east viewed) Panelled double doors, pilaster+entablature surround; 20/15 first-story and 9/6 second-story sash; several front windows bricked in; east side door with transom, west doors + iron fire escape 1901 Colonial Revival shed-like rear stage projection + small ell with corniced parapet
Match: Chosen 6f10d52d score44.3 dist20.7m name-sim 1.00 'Cambridge Meetinghouse'; nearer 3c09a377 (18.1m, Smugglers Notch Inn) explicitly rejected by name/size, aceb3c7a shed rejected.
Footprint: footprint includes 1901 rear stage shed (north) and SE ell in one L polygon; main 1826 block identified and modelled full height, shed/ell lower
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).
Sculptor pass only — pending independent judge, no score claimed."""
import math, sys
from pathlib import Path
REF="81000077"; NAME="Cambridge Meetinghouse"; GERS="6f10d52d-87af-4d64-a131-1b36a842c8a4"
ANG=0; EAVE=8.6; TOTAL=19.6
WALL=[0.55, 0.28, 0.2]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.2, 0.24, 0.28]; TEXTURE="brick"
ANCHOR=(-72.83133113333334, 44.64355415)
FOOTPRINTS=[
 {'gersId': '6f10d52d-87af-4d64-a131-1b36a842c8a4', 'version': 1, 'outline': [[-72.83127, 44.6434983], [-72.8312467, 44.6437051], [-72.8314141, 44.6437147], [-72.8314431, 44.6434571], [-72.8313093, 44.6434495], [-72.8313036, 44.6435002], [-72.83127, 44.6434983]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000057091687333552c00bc4fc265e5246401bda5b25333552c05b62c0ed64524640bb3b7ce3353552c02b3a483e6552464008bf1e5d363552c0837060cd5c5246401517ec2b343552c054909f8d5c52464003c30314343552c017fcec365e52464057091687333552c00bc4fc265e524640",-72.83133113333334,44.64355415)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-8.5,4.8,-11,9,0,8.6)
    s.roof_gable(-8.5,4.8,-11,9,8.6,12.0,axis="v")
    s.walls(-7,4,9,17.4,0,6.5)  # 1901 rear stage shed
    s.roof_shed_v(-7,4,9,17.4,7.6,6.5)
    s.walls(-4.6,0.6,-12.3,-11,0,8.6)  # central pavilion
    s.roof_gable(-4.6,0.6,-12.3,-10.6,8.6,10.4,axis="v")
    s.walls(-4.4,0.4,-11,-6.2,8.6,15.5)  # belltower
    # STAGE2-BEGIN
    for x in (-8.5,4.8):
        for v in (-7,-3,1,5):
            s.win(((x,-11),(x,9)),(v+11)/20,1.2,1.0,4.2); s.win(((x,-11),(x,9)),(v+11)/20,1.2,4.9,7.6)
    for u in (-6.8,2.8):
        s.win(((-8.5,-11),(4.8,-11)),(u+8.5)/13.3,1.2,4.9,7.6)
        s.box(u-0.7,u+0.7,-11.12,-11.0,1.0,4.2,mat="wall")  # bricked-in front windows
    s.win(((-4.6,-12.3),(0.6,-12.3)),0.5,1.9,0.15,3.4,"door")
    s.win(((-4.6,-12.3),(0.6,-12.3)),0.5,1.0,9.0,9.9,"disc")  # fan louvre
    for seg in (((-4.4,-11),(0.4,-11)),((-4.4,-6.2),(0.4,-6.2)),((-4.4,-11),(-4.4,-6.2)),((0.4,-11),(0.4,-6.2))):
        s.win(seg,0.5,1.5,12.2,14.8)
    s.win(((4.8,-11),(4.8,9)),0.18,1.2,0.15,3.0,"door")
    s.steps(((-4.6,-12.3),(0.6,-12.3)),0.5,w=2.6,top=0.45,n=3)
    # STAGE2-END
    # STAGE3-BEGIN
    s.band(-8.5,4.8,-11,9,0,0.8,mat="accent",off=0.05)
    s.band(-8.5,4.8,-11,9,8.15,8.6,mat="trim",off=0.12)
    s.band(-4.4,0.4,-11,-6.2,15.0,15.5,mat="trim",off=0.14)
    s.cyl(-2.0,-8.6,2.15,15.5,17.7,mat="trim",seg=8)  # octagonal cupola
    for i in range(8):
        a=i*math.pi/4; s.box(-2.0+1.9*math.cos(a)-0.35,-2.0+1.9*math.cos(a)+0.35,-8.6+1.9*math.sin(a)-0.12,-8.6+1.9*math.sin(a)+0.12,15.9,17.3,mat="accent")
    s.cone(-2.0,-8.6,2.55,17.7,19.6,mat="trim",seg=8)  # domed cupola cap
    s.box(-3.3,-0.7,-12.55,-12.3,3.4,3.85,mat="trim")  # entrance entablature
    for u in (-3.1,-0.9): s.box(u-0.18,u+0.18,-12.5,-12.3,0,3.4,mat="trim")
    # STAGE3-END
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, ridge 12.0m, tower to 15.5m, cupola/dome 19.6m from photo proportions; Overture height 10.3m between eave and ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
