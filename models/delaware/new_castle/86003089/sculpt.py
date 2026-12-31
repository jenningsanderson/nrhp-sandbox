#!/usr/bin/env python3
"""Lindsay, J., Barn (Middleton Rd. near Mermaid-Stoney Batter Rd., Newark).
Evidence: Text Sec.7 + Photo 5 (view from south) viewed. Two contributing buildings: 1820s stone barn + stone outbuilding (not modelled). Barn: 'large stone building with very finely laid, dark fieldstone walls accented by round-arched doorways and windows with cut stone voussoirs. Large rectangular and square quoins anchor the corners. The datestone in the southwest gable reads: J & S L 182 . Two gable cupolas sit atop the gable roof.' Centre-bay driveway, 'unusually large winnowing door, also arched, opposes the large double door entrance'; 'three doors on the southwest gable end, and three doors and a double door entrance on the southeast elevation.' Photo 5: dark stone, arched SE winnowing door and lower arches, arched SW gable louver, two louvered cupolas, dark roof.
MATCH: Top candidate chosen: score 60.5, dist 1.0 m, name 'J. Lindsay Barn', class barn, 254.6 m2. Main rectangle ~19.3x12.3 m plus NW protrusion read as bridge/ramp-house addition. Stone outbuilding candidate e095d37c (40.1 m2) is the other contributing building, not modelled. Identity confident for barn.
Frame u at 38 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Uncertainties: NW protrusion function/form inferred from footprint (bridge/ramp house); NE gable openings inferred by symmetry; datestone lettering not modelled."""
import math, sys
from pathlib import Path
REF="86003089"; NAME="Lindsay, J., Barn"; GERS="4be771f1-57d0-4620-8e5a-30489f4a5a4a"
ANG=38; EAVE=7.8; TOTAL=12.5
WALL=[0.42, 0.38, 0.34, 1]; ROOF=[0.26, 0.26, 0.28, 1]; ACCENT=[0.14, 0.14, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-75.68790517777778, 39.75124878888889)
FOOTPRINTS=[
 {'gersId': '4be771f1-57d0-4620-8e5a-30489f4a5a4a', 'version': 2, 'outline': [[-75.6879513, 39.7512443], [-75.6880023, 39.7512165], [-75.6879165, 39.7511258], [-75.6877405, 39.751233], [-75.6878264, 39.7513196], [-75.6878854, 39.7512876], [-75.6879041, 39.7513041], [-75.6879688, 39.7512639], [-75.6879513, 39.7512443]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000067afe36407ec52c039e7f1c528e04340a884cc3a08ec52c098dbbddc27e043403e78edd206ec52c04617e5e324e043409fe8baf003ec52c08656276728e04340d454055905ec52c0026c9b3d2be0434056197c5006ec52c0f6f12b312ae043403212eb9e06ec52c0e46c95bb2ae04340c62a4aae07ec52c02c955c6a29e0434067afe36407ec52c039e7f1c528e04340",-75.68790517777778,39.75124878888889)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-9.1,10.1,-10.1,2.2,0,7.8)  # dark fieldstone barn, ridge NE-SW (u)
    s.roof_gable(-9.1,10.1,-10.1,2.2,7.8,11.0,axis="u",over=0.4)
    s.walls(-3.4,4.0,2.2,4.8,0,5.6)  # NW bridge/ramp protrusion in footprint
    s.roof_gable(-3.4,4.0,2.2,4.8,5.6,7.4,axis="v",over=0.3)
    for u in (-4.0,5.4):  # two louvered cupolas
        s.box(u-0.85,u+0.85,-4.8,-3.1,10.9,11.9,mat='accent')
        s.pyramid(u,-3.95,1.05,1.05,11.9,12.5,mat='roof')
def openings(s):
    s.win(((3.4,-10.1),(6.2,-10.1)),0.5,2.4,4.1,6.9,"arch")  # large arched winnowing door, SE
    for u in (-6.2,-1.2,3.4):  # three SE doors
        s.win(((u-0.6,-10.1),(u+0.6,-10.1)),0.5,1.1,0.15,2.7,"arch")
    s.win(((6.8,-10.1),(9.2,-10.1)),0.5,2.2,0.15,3.1,"door")  # SE double door
    for v in (-8.0,-3.95,0.1):  # three SW gable doors
        s.win(((-9.1,v+0.6),(-9.1,v-0.6)),0.5,1.1,0.15,2.7,"arch")
    s.win(((-9.1,-3.35),(-9.1,-4.55)),0.5,1.0,6.0,8.6,"arch")  # SW arched louver, Photo 5
    s.win(((-1.4,4.8),(2.0,4.8)),0.5,3.2,2.9,6.3,"door")  # NW double entrance opposing winnowing door
    for v in (-7.5,-0.5):  # NE gable, inferred
        s.win(((10.1,v-0.6),(10.1,v+0.6)),0.5,1.1,0.15,2.7,"arch")
    s.win(((10.1,-4.55),(10.1,-3.35)),0.5,1.0,6.0,8.6,"arch")
    for u in (-6.5,7.5):  # NW long-wall arched windows
        s.win(((u+0.5,2.2),(u-0.5,2.2)),0.5,0.9,3.8,5.8,"arch")
def refine(s):
    for u,v in ((-9.1,-10.1),(-9.1,2.2),(10.1,-10.1),(10.1,2.2)):  # large quoins
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,7.8,mat='trim')
    s.band(-9.1,10.1,-10.1,2.2,7.5,7.85,mat='trim',off=0.09)  # eave course
    for u in (-4.0,5.4):  # cupola louvers
        s.win(((u-0.5,-4.82),(u+0.5,-4.82)),0.5,0.8,11.1,11.75,"arch")
        s.win(((u-0.5,-3.08),(u+0.5,-3.08)),0.5,0.8,11.1,11.75,"arch")

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8/ridge 11.0 m, cupolas to 12.5 m total from Photo 5 proportions; Overture height 6.08 m below eave, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
