#!/usr/bin/env python3
"""Thomas Sipple House (N. Bedford & New Sts., Georgetown).
Evidence: NPS Text Sec.7 + Photos 1-3 viewed (facade, north side, rear with milkhouse). 1861 Greek Revival/Italianate, wood weatherboard, corner pilasters, brick foundation, balanced five-bay facade, six-over-six sash with pedimented lintels, central four-panel door with transom/sidelights/pilaster surround, single-tier full-facade porch (standing-seam flat roof, box cornice, round Doric columns, brick floor), panelled shutters first/louvered second, moulded box cornices with partial returns + Italianate frieze brackets, brick chimneys at NW/SE ends and rear-ell ridge; two-story rear ell two rooms long, enclosed SE porch/sleeping porch, rear porch connecting outbuildings.
MATCH: Top candidate chosen (score 36.1, dist 3.9 m, 234.1 m2): L-shaped outline reads as five-bay front core (SW) + rear ell/porches extending NE, in the Bedford St row. Area is large because ell, enclosed porches and rear connecting porch/outbuilding are merged into one ML outline; modelled as core+ell+porches within the outline. Identity probable-confident.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002007"; NAME="Thomas Sipple House"; GERS="9a1fd48d-1798-4b4f-851f-273db5e605c5"
ANG=-45; EAVE=5.8; TOTAL=8.3
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.43, 0.45, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.388940375, 38.6930772125)
FOOTPRINTS=[
 {'gersId': '9a1fd48d-1798-4b4f-851f-273db5e605c5', 'version': 4, 'outline': [[-75.388999, 38.6929471], [-75.3889167, 38.6929981], [-75.3889506, 38.6930315], [-75.3888222, 38.693111], [-75.3888988, 38.6931863], [-75.388934, 38.6931645], [-75.3889131, 38.6931439], [-75.3890886, 38.6930353], [-75.388999, 38.6929471]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000004fcb0f5ce5d852c0d42d967db258434091d7de02e4d852c056d86729b45843409db00e91e4d852c085cc9541b55843405d3d8276e2d852c0babf7adcb758434009ddcab7e3d852c083442454ba5843405c936e4be4d852c0c51f459db95843401a5fc5f3e3d852c001f676f0b8584340c50fdfd3e6d852c09d3c7661b55843404fcb0f5ce5d852c0d42d967db2584340",-75.388940375,38.6930772125)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.0,6.4,-13.0,-3.8,0,0.4,mat='trim')
    s.walls(-5.8,6.2,-12.8,-4.0,0,5.8)  # five-bay main core, front SW
    s.roof_gable(-5.8,6.2,-12.8,-4.0,5.8,7.6,axis="u",over=0.45)
    s.walls(-5.8,2.8,-4.0,6.5,0,5.4)  # two-story rear ell
    s.roof_gable(-5.8,2.8,-4.0,6.5,5.4,7.2,axis="v",over=0.4)
    s.walls(2.8,4.6,-4.0,6.0,0,5.0); s.roof_shed_u(2.8,4.6,-4.0,6.0,5.6,4.9)  # enclosed SE porch/sleeping porch
    s.box(-5.8,6.2,-14.7,-12.8,0,0.35,mat='trim')  # porch brick floor
    s.box(-6.0,6.4,-14.9,-12.7,3.35,3.62,mat='roof')  # flat standing-seam porch roof
    s.box(-4.4,0.4,6.4,12.1,0,0.35,mat='trim')  # foundation under connector + outbuilding (not floating)
    s.walls(-4.2,0.2,6.5,9.3,0,2.85)  # enclosed rear porch connecting house to outbuilding (Sec.7)
    s.roof_shed_v(-4.2,0.2,6.5,9.3,3.35,2.95,over=0.2)
    s.walls(-4.2,0.2,9.3,12.0,0,2.9); s.pyramid(-2.0,10.65,2.45,1.6,2.9,4.25,mat='roof')  # milkhouse, pyramidal roof (Photo 3)
def openings(s):
    F=((-5.8,-12.8),(6.2,-12.8))
    for u in (-4.6,-2.3,2.7,5.0): s.win(F,(u+5.8)/12.0,1.0,0.95,2.85)
    s.win(F,(0.2+5.8)/12.0,1.15,0.1,2.9,"door",mat='trim')
    for u in (-4.6,-2.3,0.2,2.7,5.0): s.win(F,(u+5.8)/12.0,0.95,3.7,5.4)
    for seg in (((-5.8,-4.0),(-5.8,-12.8)),((6.2,-12.8),(6.2,-4.0))):
        for t in (0.3,0.7): s.win(seg,t,0.9,0.95,2.8); s.win(seg,t,0.9,3.7,5.4)
    for seg in (((-5.8,6.5),(-5.8,-4.0)),((4.6,-4.0),(4.6,6.0))):
        for t in (0.22,0.52,0.82): s.win(seg,t,0.9,0.95,2.8); s.win(seg,t,0.9,3.55,5.15)
    s.win(((-5.8,6.5),(2.8,6.5)),0.35,0.9,3.55,5.15); s.win(((-5.8,6.5),(2.8,6.5)),0.7,1.05,0.1,2.7,"door",mat='trim')
    for v in (7.4,8.5):  # connector windows, both sides
        s.win(((0.2,6.5),(0.2,9.3)),(v-6.5)/2.8,0.8,0.95,2.4)
        s.win(((-4.2,9.3),(-4.2,6.5)),(9.3-v)/2.8,0.8,0.95,2.4)
    s.win(((-4.2,12.0),(0.2,12.0)),0.5,0.85,0.95,2.4); s.win(((0.2,9.3),(0.2,12.0)),0.5,0.85,0.95,2.4)  # milkhouse windows
def refine(s):
    for u in (-5.4,-2.7,0.2,3.1,5.8): s.column(u,-14.55,0.35,3.35,0.14)  # round Doric porch columns
    s.band(-5.8,6.2,-12.8,-4.0,5.35,5.82,mat='trim',off=0.13)
    s.brackets(((-5.8,-12.8),(6.2,-12.8)),5.35,n=12)
    for u in (-5.8,6.2):
        for v in (-12.8,-4.0): s.box(u-0.24,u+0.24,v-0.24,v+0.24,0,5.8,mat='trim')
    for u in (-4.6,-2.3,2.7,5.0):  # dark shutters, front first floor
        s.box(u-0.82,u-0.55,-12.92,-12.8,0.95,2.85,mat='accent'); s.box(u+0.55,u+0.82,-12.92,-12.8,0.95,2.85,mat='accent')
    for u in (-4.6,-2.3,0.2,2.7,5.0):
        s.box(u-0.8,u-0.53,-12.92,-12.8,3.7,5.4,mat='accent'); s.box(u+0.53,u+0.8,-12.92,-12.8,3.7,5.4,mat='accent')
        s.box(u-0.65,u+0.65,-12.95,-12.8,5.42,5.62,mat='trim')  # pedimented lintel suggestion
    # exterior brick end stacks NW/SE, ground to above ridge (Sec.7), + rear-ell ridge stack
    s.chimney(-6.05,-8.4,0,8.3,1.0,mat='accent'); s.chimney(6.45,-8.4,0,8.3,1.0,mat='accent')
    s.chimney(-1.5,1.5,5.4,7.9,0.8,mat='accent')
    s.box(-6.0,6.4,-14.95,-14.78,3.08,3.36,mat='trim')  # porch box-cornice/frieze (Sec.7), not a plain slab
    s.box(-6.02,-5.85,-14.9,-12.7,3.08,3.36,mat='trim'); s.box(6.25,6.42,-14.9,-12.7,3.08,3.36,mat='trim')
    s.steps(((-5.8,-14.7),(6.2,-14.7)),0.5,w=2.2,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8/ridge 7.6 m main core, chimneys to 8.0 m from Photos 1-3 proportions (two-story, low-pitched gable); Overture height 4.47 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
