#!/usr/bin/env python3
"""Portal State Bank (c.1903 Classical Revival), 19 Main St, Portal. Section 7 +
Photos #1-2 viewed: rectangular one-story yellow/beige brick, front SE, stepped
parapet hiding slight tar/gravel roof slope, chimney behind parapet NW; front
pediment full width on three sandstone Ionic columns on tall pedestals, corbeled
architrave, frieze carved name (lettering not modelled), dentils, metal
acroteria peak+south corner; large front window 8x5ft5in leaded transom, recessed
entrance transom/sidelights, four sandstone steps, 30in concrete water table;
small top-hinged two-lite window SW and NE sides, rear five-panel door +
double-hung window with grate, jack-arch lintels, stone/concrete foundation.
Match: certain by form/position: nearest rectangular 7.8x11.8m footprint, front SE per nomination; irregular pentagon NW rejected as neighbouring commercial building, margin noted. Chosen f7df6ec3-4ced-4f00-a65b-b077cdc02f9d v3 score 35.7 4.3m 91.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -45 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; separate judge follows, sculptor does not self-judge)."""
import sys
from pathlib import Path
REF="96001067"; NAME='Portal State Bank'; GERS="f7df6ec3-4ced-4f00-a65b-b077cdc02f9d"
ANG=-45; EAVE=5.4; TOTAL=7.6
WALL=[0.78, 0.68, 0.5, 1]; ROOF=[0.4, 0.37, 0.33, 1]; ACCENT=[0.32, 0.3, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-102.54887775,48.9960887)
FOOTPRINTS=[
 {"gersId": "f7df6ec3-4ced-4f00-a65b-b077cdc02f9d", "version": 3, "outline": [[-102.5488578, 48.9960269], [-102.5487833, 48.9960764], [-102.5488977, 48.9961505], [-102.5489722, 48.996101], [-102.5488578, 48.9960269]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e349777c20a359c0d7b738cf7d7f4840d285fd431fa359c0a128756e7f7f48406096d12321a359c070b20ddc817f4840715a4b5c22a359c0a741d13c807f4840e349777c20a359c0d7b738cf7d7f4840",-102.54887775,48.9960887)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-5.9,5.9,-3.9,3.9,0,5.4)                    # rectangular bank, front +u (SE)
    s.box(-6.05,6.05,-4.05,4.05,5.4,5.85,mat="wall")    # stepped parapet
    s.roof_shed_u(-5.9,5.9,-3.9,3.9,5.55,5.95,over=0.15)     # slight hidden roof slope
    s.box(5.9,6.35,-3.9,3.9,5.85,6.25,mat="trim")       # pediment base/architrave

def identity(s):
    s.win(((5.9,-3.9),(5.9,3.9)),0.30,1.25,0.55,3.7,"door")  # recessed entrance SW of front
    s.win(((5.9,-3.9),(5.9,3.9)),0.72,2.45,1.15,3.75)        # large front window
    s.win(((-5.9,-3.9),(5.9,-3.9)),0.55,0.95,2.6,3.9)        # SW side window
    s.win(((5.9,3.9),(-5.9,3.9)),0.45,0.95,2.6,3.9)          # NE side window
    s.win(((-5.9,3.9),(-5.9,-3.9)),0.32,1.1,0.4,2.9,"door")  # rear door
    s.win(((-5.9,3.9),(-5.9,-3.9)),0.68,1.1,1.5,3.4)         # rear window
    for v in (-3.45,0.0,3.45):                          # three Ionic columns + pedestals
        s.box(6.05,6.55,v-0.42,v+0.42,0,1.15,mat="trim")
        s.column(6.32,v,1.15,5.85,r=0.27,mat="trim")

def finish(s):
    s.box(5.95,6.4,-4.0,4.0,6.25,6.7,mat="wall")        # pediment tympanum, stepped
    s.box(5.95,6.4,-2.7,2.7,6.7,7.15,mat="wall")
    s.box(5.95,6.4,-1.35,1.35,7.15,7.6,mat="wall")
    s.box(5.95,6.45,-4.1,4.1,5.85,6.25,mat="trim")      # frieze (name not lettered)
    for v in (-3.9,0.0):                                # surviving acroteria
        s.box(6.05,6.4,v-0.16,v+0.16,6.9 if v else 7.6,7.35 if v else 8.05,mat="accent")
    s.band(-5.9,5.9,-3.9,3.9,0,0.76,mat="accent",off=0.06)   # concrete water table
    s.chimney(-4.6,2.6,5.4,7.0,0.65,mat="wall")         # chimney behind NW parapet
    s.steps(((5.9,-3.9),(5.9,3.9)),0.30,w=1.9,top=0.55,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story eave 5.4m/pediment peak 7.6m from photo. Frame u SE (front +u), v NE.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
