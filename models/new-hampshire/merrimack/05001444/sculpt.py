#!/usr/bin/env python3
"""Bridges, H. Styles, House (05001444), 21 Mountain Rd., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Bridges House c.1835, two-and-a-half-story brick dwelling 40x23ft, symmetrical five-bay facade centre doorway eight-panel door pilasters/sidelights, 9/6 sash both stories, ogee eaves cornices, east+west end brick chimneys through ridge, east end two windows/story flanking chimney with triangular gable recess/raking cornice, west end door+window, one-story flat-roof sun porch west end, rear kitchen wing north 20ft to barn, hip dining extension, four rear second-story windows, centre north-slope gable dormer, American-bond brick, split granite foundation. Photo viewed (front five-bay brick, shutters, white door).
MATCH: Polygon candidate set: chosen 13ebf0bd 343.3m2 SW complex (house southern strip depth 6.9m = 23ft, kitchen connector, barn north block) despite polygon-overlap 0.00/score0.1, dist120.3m from polygon centroid. REJECTED shed 2fe47182 9.5m2, c958b26d 74.8m2 square east building, 24348ee0 166.7m2 east building as neighbours/outbuildings not 40x23ft brick house+wing+barn. identity_held: assumptive complex convergence.
Anchor = footprint ring vertex-mean (-71.5377945,43.2388507), never NRHP point [-71.53888226532948, 43.23975095499092].
Frame: u at 47.2deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="05001444"; NAME="Bridges, H. Styles, House"; GERS="13ebf0bd-8dc2-4f44-8c15-466fe11c67e8"
ANG=47.2; EAVE=6.4; TOTAL=9.2
WALL=[0.58, 0.27, 0.2, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.94, 0.93, 0.9, 1]; TEXTURE="brick"
ANCHOR=(-71.5377945,43.2388507)
FOOTPRINTS=[
 {'gersId': '13ebf0bd-8dc2-4f44-8c15-466fe11c67e8', 'version': 1, 'outline': [[-71.537611, 43.238863], [-71.537688, 43.238915], [-71.537713, 43.238896], [-71.537832, 43.238976], [-71.537967, 43.23887], [-71.537887, 43.238816], [-71.537846, 43.238849], [-71.537791, 43.238812], [-71.537836, 43.238776], [-71.537774, 43.238734], [-71.537611, 43.238863]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000012bef73768e251c0bb9c1210939e4540e8dced7a69e251c00dc347c4949e45409468c9e369e251c09692e524949e454081afe8d66be251c0b343fcc3969e4540f1d4230d6ee251c06dffca4a939e4540637c98bd6ce251c07ae1ce85919e45403412a1116ce251c056d7a19a929e45405245f12a6be251c039f24064919e454022a7afe76be251c0ec884336909e4540e7a8a3e36ae251c0bd38f1d58e9e454012bef73768e251c0bb9c1210939e4540",-71.5377945,43.2388507)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u NE along facade, v NW; SE front v=-10.0, house strip v-10..-3.1 (6.9m=23ft)
    s.walls(-4.0,8.2,-10.0,-3.1,0,6.4)  # brick main house 12.2x6.9m
    s.roof_gable(-4.0,8.2,-10.0,-3.1,6.4,9.2,axis='u',over=0.35)
    s.walls(-8.3,-4.0,-10.0,-3.1,0,3.2)  # west sun porch
    s.box(-8.45,-3.9,-10.15,-2.95,3.2,3.45,mat='roof')  # flat porch roof
    s.walls(-1.0,4.0,-3.1,2.9,0,3.4)  # rear kitchen wing north
    s.roof_gable(-1.0,4.0,-3.1,2.9,3.4,5.4,axis='v',over=0.25)
    s.walls(4.0,8.2,-3.1,1.0,0,3.2)  # hip dining extension
    s.roof_hip(4.0,8.2,-3.1,1.0,3.2,4.8,1.8,over=0.25)
    # Stage-5: barn separated in massing+material from brick house: smaller,
    # lower, set inside footprint, pale board walls (accent) not house brick.
    # Identity remains assumptive (polygon overlap 0) -- geometry cannot fix
    # that; house itself is modelled at documented 40x23ft.
    s.walls(-6.4,6.4,4.1,11.1,0,4.0,mat='accent')  # barn north block, distinct
    s.roof_gable(-6.4,6.4,4.1,11.1,4.0,6.5,axis='u',over=0.3)
    s.band(-6.4,6.4,4.1,11.1,0,0.5,mat='trim',off=0.05)

    F=((-4.0,-10.0),(8.2,-10.0))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.95,1.1,3.0); s.win(F,t,0.95,4.1,5.9)
    s.win(F,0.5,1.35,0.15,3.1,'door')
    for seg in (((8.2,-10.0),(8.2,-3.1)),((-4.0,-3.1),(-4.0,-10.0))):
        for t in (0.28,0.72):
            s.win(seg,t,0.9,1.1,3.0); s.win(seg,t,0.9,4.1,5.9)
    for t in (0.18,0.42,0.66,0.88): s.win(((8.2,-3.1),(-4.0,-3.1)),t,0.9,4.1,5.9)
    s.dormer(2.1,-2.2,'N',7.0,w=1.1,h=1.4,depth=1.4)
    for t in (0.25,0.5,0.75): s.win(((-8.3,-10.0),(-4.0,-10.0)),t,1.1,0.9,2.8)
    s.win(((-6.4,11.1),(6.4,11.1)),0.5,2.8,0.1,3.4,'door')  # barn opening
    for t in (0.18,0.82): s.win(((-6.4,11.1),(6.4,11.1)),t,0.8,1.4,2.7)
    for seg in (((6.4,4.1),(6.4,11.1)),((-6.4,11.1),(-6.4,4.1))):
        for t in (0.3,0.7): s.win(seg,t,0.8,1.4,2.7)  # regular barn side windows
    for t in (0.3,0.7): s.win(((-1.0,2.9),(4.0,2.9)),t,0.85,1.1,2.7)  # kitchen link fenestration

    s.chimney(-3.6,-6.55,8.2,10.3,w=0.95,mat='wall'); s.chimney(7.8,-6.55,8.2,10.3,w=0.95,mat='wall')
    s.band(-4.0,8.2,-10.0,-3.1,6.05,6.4,mat='accent',off=0.1)  # ogee cornice band
    s.band(-4.0,8.2,-10.0,-3.1,0,0.6,mat='accent',off=0.05)  # granite foundation
    s.box(1.25,2.95,-10.18,-10.0,3.1,3.4,mat='accent')  # door panel/entablature
    for u in (-2.55,-0.25,4.45,6.75):
        s.box(u-0.75,u-0.55,-10.14,-10.0,1.05,3.05,mat='accent'); s.box(u+0.55,u+0.75,-10.14,-10.0,1.05,3.05,mat='accent')
    s.steps(F,0.5,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/ridge 9.2m from 2.5-story 40x23ft form and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
