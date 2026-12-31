#!/usr/bin/env python3
"""Augustine Beach Hotel (1919 Augustine Beach Rd., Port Penn).
Evidence: 2016 additional documentation Sec.7 (Text pp. Sec.7 pp.4-8) + 1973 text + Photos pp.1-2 viewed. 'two-and-a-half-story, six-bay, brick section (c.1816)' + 'one-story, four-bay shingle-sheathed, frame dance hall addition (c.1870)'; 'full-length porch, one story with a hipped-roof' with seven chamfered columns; door 'fourth bay from the south'; 'two gabled dormers' front and rear; dance hall 'three gables' with gable widths 22ft1/18ft5/20ft5 on NE elevation, cedar shakes, corrugated metal roof, raised first floor; 'two-story, brick flounder service ell' to NW with sloping roofline; SW gable 3 bays + attic 3 windows + fanlight; one surviving large chimney. Photo p.1 front (SE) + SW gable, p.2 north side triple gables + flounder ell.
MATCH: Top candidate accepted: name 'Augustine Tavern' (current bar use), point-in-footprint, score 104.9. Footprint 659 m2 is the whole complex (brick main + dance hall + flounder ell + porch), modelled as those three phases; no separate dependency modelled.
Form: Brick main u[-15,1] v[-15,-2] (u=NE along SE front, v=NW), dance hall u[1,16.8] v[-15,1.7] as three gable sections along v, flounder ell u[-4.4,4.2] v[-2,14.6] shed roof sloping NE-high to SW-low, porch v[-17.3,-15] across front with columns/benches.
Uncertainties: Split between brick main and dance hall at u=1 and ell junction inferred from footprint notches + gable widths; porch continuation across dance hall front follows Photo p.1 (2016 text says porch spans Period I); rear openings irregular per text, approximated; anchor unverified.
Frame u at 66 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000537"; NAME="Augustine Beach Hotel"; GERS="b1c97d09-5a4f-4869-a14e-fc993ff11eb8"
ANG=66; EAVE=8.2; TOTAL=11.2
# whitewashed brick (wall) vs dark weathered cedar shake (accent)
WALL=[0.87, 0.83, 0.75, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.24, 0.19, 0.15, 1]; TEXTURE="brick"; TEXTURE="brick"
ANCHOR=(-75.57952298181819, 39.50774411818182)
FOOTPRINTS=[
 {'gersId': 'b1c97d09-5a4f-4869-a14e-fc993ff11eb8', 'version': 3, 'outline': [[-75.5795217, 39.5077844], [-75.5796612, 39.5078279], [-75.5796848, 39.5077817], [-75.579556, 39.5077362], [-75.5795668, 39.5077093], [-75.5795324, 39.5076996], [-75.579578, 39.5076085], [-75.5794091, 39.5075526], [-75.5792589, 39.5078155], [-75.5794622, 39.5078852], [-75.5795217, 39.5077844]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000a1342fe216e552c0a1b54714ffc04340a6304a2b19e552c0893f2f8100c14340407f468e19e552c0ef80a1fdfec04340d68c0c7217e552c066fff27ffdc043403bf6589f17e552c002b04b9efcc043403c3e100f17e552c09d18ed4cfcc04340cade52ce17e552c0f855b950f9c043404fe0e70915e552c0f8ffcc7bf7c04340afdaeb9312e552c071732a1900c143402a919fe815e552c0ab0fda6102c14340a1342fe216e552c0a1b54714ffc04340",-75.57952298181819,39.50774411818182)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-15.2,16.9,-17.5,-1.8,0,0.5,mat='trim'); s.box(-4.6,4.4,-2,14.8,0,0.5,mat='trim')  # raised basement plinths, L plan
    s.walls(-15,1,-15,-2,0,8.2)  # Period I brick main, 6 bays, 2.5 story
    s.roof_gable(-15,1,-15,-2,8.2,11.2,axis="u",over=0.4)
    # Period III dance hall: three gable sections side by side along v (NE gable widths in text)
    for v0,v1 in ((-15,-8.8),(-8.8,-3.2),(-3.2,1.7)):
        s.walls(1,16.8,v0,v1,0,4.3,mat='accent')  # one-story cedar-shake dance hall, dark vs whitewashed brick (Photos pp.1-2)
        s.roof_gable(1,16.8,v0,v1,4.3,5.9,axis="u",over=0.3,gable='accent')
    s.walls(-4.4,4.2,-2,14.6,0,4.9)  # Period II/IV flounder service ell, 2 story, low (Photo p.2)
    s.roof_shed_u(-4.4,4.2,-2,14.6,4.9,6.0,over=0.3)  # sloping NE-high to SW-low (u+ high)
    # full-length front porch, stepping down over the dance hall (Photo p.1)
    s.box(-15,16.8,-17.3,-15,1.55,1.8,mat='trim')
    s.roof_hip(-15,1,-17.3,-14.8,4.6,5.4,2.2,over=0.25)
    s.roof_hip(1,16.8,-17.3,-14.8,3.6,4.2,2.2,over=0.25)
    for u in range(-14,2,4): s.column(u,-17.05,1.8,4.6,0.11)
    for u in range(2,17,4): s.column(u,-17.05,1.8,3.6,0.11)
def openings(s):
    bays=[-13.7,-11.1,-8.5,-5.9,-3.3,-0.7]  # six bays, door 4th from south (u- end)
    for i,u in enumerate(bays):
        if i==3: s.win(((u-0.6,-15),(u+0.6,-15)),0.5,1.2,1.8,4.3,"door")
        else: s.win(((u-0.55,-15),(u+0.55,-15)),0.5,1.1,2.3,4.6)
        s.win(((u-0.55,-15),(u+0.55,-15)),0.5,1.1,5.4,7.7)
    for u in (3.2,6.8,10.4,14.0):  # dance hall 4 front windows
        s.win(((u-0.55,-15),(u+0.55,-15)),0.5,1.1,2.2,3.9)
    for v in (-11.9,-6.0,0.2):  # NE gable ends: paired windows + vent
        for dv in (-1.4,1.4): s.win(((16.8,v+dv-0.5),(16.8,v+dv+0.5)),0.5,1.0,2.2,3.8)
        s.win(((16.8,v-0.35),(16.8,v+0.35)),0.5,0.7,4.6,5.2)
    s.win(((16.8,-6.6),(16.8,-5.4)),0.5,1.1,0.2,2.2,"door")  # basement door, center section
    for v in (-12,-5): s.win(((-15,v-0.5),(-15,v+0.5)),0.5,1.0,2.3,4.6)  # SW gable: 3 bays, door centre
    s.win(((-15,-9.1),(-15,-7.9)),0.5,1.15,1.8,4.3,"door")
    for v in (-12,-8.5,-5): s.win(((-15,v-0.5),(-15,v+0.5)),0.5,1.0,5.4,7.7)
    for v in (-11,-8.5,-6): s.win(((-15,v-0.45),(-15,v+0.45)),0.5,0.9,8.6,10.0)  # attic
    s.win(((-15,-9.0),(-15,-8.0)),0.5,0.9,10.2,10.9,"arch")  # garret fanlight
    for u in (-12,-8,-4):  # rear (NW) main windows, irregular per text
        s.win(((u-0.5,-2),(u+0.5,-2)),0.5,1.0,2.4,4.5); s.win(((u-0.5,-2),(u+0.5,-2)),0.5,1.0,5.5,7.6)
    for v in (1,5,9,13):  # flounder ell SW face bays
        s.win(((-4.4,v-0.5),(-4.4,v+0.5)),0.5,1.0,1.2,3.0); s.win(((-4.4,v-0.5),(-4.4,v+0.5)),0.5,1.0,3.4,4.6)
    for v in (2,7,12): s.win(((4.2,v-0.5),(4.2,v+0.5)),0.5,1.0,2.0,3.8)
    for u in (-2,1.5): s.win(((u-0.5,14.6),(u+0.5,14.6)),0.5,1.0,1.4,3.2)
def refine(s):
    for u in (-9.8,-4.6): s.dormer(u,-14.2,"S",8.5,w=1.5,h=1.4,depth=1.6)  # front dormers between bays
    for u in (-9.8,-4.6): s.dormer(u,-2.8,"N",8.5,w=1.5,h=1.4,depth=1.6)  # rear dormers
    s.chimney(-2.2,-8.5,9.5,12.0,w=1.0)  # sole surviving large chimney
    s.band(-15,1,-15,-2,7.85,8.15,mat='trim',off=0.08)
    s.rail(((-14.5,-17.05),(16.3,-17.05)),1.8,2.55,n=28)  # porch benches/balustrade line
    s.steps(((-15,-9.1),(-15,-7.9)),0.5,w=1.6,top=1.8,n=5)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Brick eave 8.2/ridge 11.2 m: first floor raised 5ft10in (2016 Sec.7), 2.5 stories, Photos pp.1-2 proportions; dance hall eave 4.3/ridge 5.9, flounder ell to 6.0 (stage-5 lowering, Photos pp.1-2). Overture height 5.49 m is below brick ridge, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # wall factor so whitewash reads vs dark shake
if __name__=="__main__":
    main()
