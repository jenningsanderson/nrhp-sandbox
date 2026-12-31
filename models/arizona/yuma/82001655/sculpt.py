#!/usr/bin/env python3
"""Roosevelt School (82001655), 201 6th St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Single-story brick school, red tile gabled roofs with projecting eaves, H-shaped plan 150x168ft overall, large groups of wood-framed windows, main entry portico resembling cut stone in broken course with Spanish Baroque profile and semicircular arch repeated in rear arcades. Photo: distant view across lawns.
MATCH: point-in-footprint; footprint 63x45m is H-plan with later links, modelled as three gabled masses within footprint, openings on modelled walls. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 62.6m at 179.9deg, v depth 45.4m, front facade at +v (front S). Modelled main mass u -30.1..-12.6, v -29.4..14.2; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Entry portico moved from the west-wing front line to the central mass front in the H recess (cap, profile band, columns, arch on central wall, steps); single sparse openings replaced with documented large window groups (triples) and rear arcade extended to five arches.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001655"; NAME="Roosevelt School"; GERS="e260e425-ec5f-4ee8-b662-10ddee7f1824"
ANG=179.93; EAVE=3.9; TOTAL=5.9; W=62.57; D=45.43
WALL=[0.6, 0.4, 0.33, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-114.62641626,32.71825752)
U0,U1,V0,V1=-30.14,-12.62,-29.37,14.24  # modelled main mass
FOOTPRINTS=[
 {'gersId': 'e260e425-ec5f-4ee8-b662-10ddee7f1824', 'version': 2, 'outline': [[-114.6265675, 32.7185275], [-114.626707, 32.7185277], [-114.6267075, 32.7181968], [-114.6267493, 32.7181969], [-114.6267494, 32.7181383], [-114.6267065, 32.7181382], [-114.6267066, 32.7181208], [-114.6265668, 32.7181206], [-114.6265667, 32.7182129], [-114.6264156, 32.7182126], [-114.6262676, 32.7182124], [-114.6262678, 32.7181216], [-114.6261246, 32.7181214], [-114.6261246, 32.7181389], [-114.6260813, 32.7181388], [-114.6260812, 32.718197], [-114.6261241, 32.7181971], [-114.6261236, 32.7185311], [-114.626268, 32.7185313], [-114.6262681, 32.7184128], [-114.6265676, 32.7184132], [-114.6265675, 32.7185275]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000224f92ae19a85cc069e388b5f85b4040274badf71ba85cc0936236b7f85b40401b2ac6f91ba85cc0c20b6cdfed5b40409e9218a91ca85cc057cb42e0ed5b404068f283a91ca85cc0a540b0f4eb5b4040336c94f51ba85cc01081d9f3eb5b4040fecbfff51ba85cc0e749e361eb5b40409ab0a2ab19a85cc0bdca3560eb5b4040cf5037ab19a85cc05c887a66ee5b404012ed743117a85cc09e49f663ee5b4040d822b3c414a85cc074ca4862ee5b40406ce289c514a85cc08e469968eb5b4040260eea6c12a85cc064c7eb66eb5b4040260eea6c12a85cc022beb8f9eb5b4040c7084db711a85cc08dfee1f8eb5b4040fda8e1b611a85cc0ec8a19e1ed5b4040322fd16a12a85cc0804af0e1ed5b40403e50b86812a85cc057d4bbd3f85b404001a260c614a85cc0815369d5f85b4040cc01ccc614a85cc08f835cf3f45b4040edaefdae19a85cc0e281b7f6f45b4040224f92ae19a85cc069e388b5f85b4040",-114.62641626,32.71825752)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-30.14,-12.62,-29.37,14.24,0,3.9); s.roof_gable(-30.14,-12.62,-29.37,14.24,3.9,5.9,axis='v',over=0.32)
    s.walls(12.41,29.93,-29.37,14.24,0,3.9);  s.roof_gable(12.41,29.93,-29.37,14.24,3.9,5.9,axis='v',over=0.32)
    s.walls(-12.62,12.41,-16.65,2.43,0,4.1);  s.roof_gable(-12.62,12.41,-16.65,2.43,4.1,6.0,axis='u',over=0.32)
    # large grouped windows: triples on central front, wing fronts, outer sides
    for c in (-7.5,7.5):
        for d in (-1.5,0,1.5): s.win(((c-2.2,2.43),(c+2.2,2.43)),0.5+d/4.4,1.15,1.0,3.3,'rect')
    for c in (-21.38,21.17):
        for d in (-2.4,0,2.4): s.win(((c-3.6,14.24),(c+3.6,14.24)),0.5+d/7.2,1.5,1.0,3.3,'rect')
    for v in (-20,-7,6):
        for d in (-1.8,0,1.8):
            s.win(((-30.14,v-2.7),(-30.14,v+2.7)),0.5+d/5.4,1.25,1.0,3.3,'rect')
            s.win(((29.93,v+2.7),(29.93,v-2.7)),0.5+d/5.4,1.25,1.0,3.3,'rect')
    for t in (0.14,0.32,0.5,0.68,0.86):  # rear arcade, five arches
        s.win(((12.41,-16.65),(-12.62,-16.65)),t,1.7,0.4,3.3,'arch')
    # entry portico on the CENTRAL mass front (v=2.43), in the H recess
    s.box(-2.4,2.4,2.43,4.35,3.55,4.0,mat='trim')
    s.box(-2.4,2.4,4.2,4.38,2.9,3.55,mat='trim')  # Spanish Baroque profile band
    s.column(-2.0,4.1,0,3.55,0.17); s.column(2.0,4.1,0,3.55,0.17)
    s.win(((-2.4,2.43),(2.4,2.43)),0.5,1.9,0.15,3.35,'arch')
    s.steps(((-2.4,4.35),(2.4,4.35)),0.5,w=3.2,top=0.35,n=2)
    s.band(-12.62,12.41,-16.65,2.43,3.7,4.1,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 5.9m from nomination form, story count and photo proportion; Overture height 6.097552299499512 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
