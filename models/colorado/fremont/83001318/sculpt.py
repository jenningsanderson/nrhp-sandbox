#!/usr/bin/env python3
"""Sculpt Canon City Municipal Building (83001318), 612 Royal Gorge Blvd., Canon City.
Evidence (text+photos): The building is somewhat severe in appearance and given a formality by a twostory terra cotta portico supported by four reeded piers enclosing the recessed entrance area.The cornice of the entablature (with dentils in the center section) extends around the advanced pavilions, giving the building a classical feeling. The brick surface of the pavilions is relieved by three ornamental terra-cotta rectangular blocks placed just under the cornice and set on a terra cotta band which extends across the slightly raised center section. The slightly sloping hipped roofs of the projecting pavilions relieve the flatness of the roofline. Original lighting fixtures, wrought iron work and arched passages still remain in these public spaces. Designed by Eugene Groves (listed in the Denver business directories for the period 1914-1940s) and erected in 1927, the low brick building is classical in composition, but Moderne in its plain surfaces and two dimensional detailing. The flanking pavilions are cubic units punctuated by a single bay.
MATCH: REJECT 56m2 top slice (too small for municipal building in photo); chosen largest near footprint, footprint fragmented; chosen GERS cb6fba43-e89b-424b-99de-1ebee6c02fad v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 11.1m at 89.5deg, v depth 14.2m, front facade at +v (street side inference where not documented).
Form: 1-story flat roof, brick/stone; municipal building columned entry. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001318'; NAME='Canon City Municipal Building'; GERS='cb6fba43-e89b-424b-99de-1ebee6c02fad'
ANG=89.5; EAVE=3.6; TOTAL=4.3; W=11.1; D=14.2
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/stone'
ANCHOR=(-105.23853452,38.44925128)
FOOTPRINTS=[{"gersId":'cb6fba43-e89b-424b-99de-1ebee6c02fad',"version":2,"outline":[[-105.2386311, 38.4492931], [-105.2386323, 38.4491923], [-105.2385733, 38.4491919], [-105.2385731, 38.4492087], [-105.2384417, 38.4492078], [-105.2384412, 38.449254], [-105.2384841, 38.4492543], [-105.2384834, 38.4493089], [-105.2385424, 38.4493093], [-105.2385426, 38.4492925], [-105.2386311, 38.4492931]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000bf9360bb454f5ac0c368b16f823943403c1169c0454f5ac0b90e1f227f394340b94cf2c8444f5ac06610c41e7f394340248d1bc8444f5ac012cab1ab7f3943402be0f9a0424f5ac0d70d25a47f3943403701e19e424f5ac071ccb227813943406c87d052434f5ac02f0b372a81394340e4e8e04f434f5ac09fa63bf48239434066ad5747444f5ac0f3a496f782394340fb6c2e48444f5ac046eba86a82394340bf9360bb454f5ac0c368b16f82394340',-105.23853452,38.44925128)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.05,D2),(3.05,D2),(3.05,D2+1.9),(-3.05,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.05,D2),(3.05,D2),(3.05,D2+1.9),(-3.05,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.8,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.8,D2+1.65,0.45,2.95,0.12)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
