#!/usr/bin/env python3
"""Saint Mary's Catholic Church (86001166), Third and Spring Sts., Kingman.
Evidence: 1906-07 Saint Mary's Catholic Church, Mission Revival influence, 1 story 65x30ft, local tufa stone rusticated cut, stone foundation, gable composition-shingle roof boxed eaves, round-arched windows with mullions dividing top in two, 2/2 fixed below, central double doors divided with round-arched window over doors, cross atop round-arched belfry on roof at front gable end, cameo window above entry; stone from Metcalfe Quarry (inventory pp.1-2, photo NE). Text not digitized.
MATCH: score53.6 d10.5m area1511.8 named Saint Mary Catholic Church; footprint is merged modern church complex far larger than 65x30ft historic church, model historic block only, identity_held merged/too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.8m at 85.3deg, v depth 9.1m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001166"; NAME="Saint Mary's Catholic Church"; GERS="5f5432ed-2c70-446f-aa09-2cf026e28777"
ANG=85.35; EAVE=4.6; TOTAL=9.95; W=9.1; D=19.8; CU=0.0; CV=0.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.42, 0.33, 0.26, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stone"
ANCHOR=(-114.05382927,35.19209997)
FOOTPRINTS=[
 {'gersId': '5f5432ed-2c70-446f-aa09-2cf026e28777', 'version': 2, 'outline': [[-114.0540639, 35.1922437], [-114.0541177, 35.191959], [-114.0540709, 35.1919561], [-114.053962, 35.1919492], [-114.0539216, 35.1919466], [-114.05392, 35.1919532], [-114.0539192, 35.1919604], [-114.0536743, 35.191944], [-114.0536702, 35.1919618], [-114.053572, 35.1919543], [-114.0535663, 35.1920205], [-114.0535506, 35.1921534], [-114.0536288, 35.1921621], [-114.0536247, 35.1921945], [-114.053697, 35.1922044], [-114.0536903, 35.1922444], [-114.0538685, 35.192266], [-114.0538731, 35.1922353], [-114.0539569, 35.1922722], [-114.0540027, 35.1922746], [-114.0540639, 35.1922437]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000003b996ec875835cc0572e0a719b984140a0e815aa76835cc02096cd1c9298414094cacae575835cc044e2790492984140834e081d74835cc0273f98ca919841401223957373835cc009cac8b4919841406c26df6c73835cc0682e26ec919841401828846973835cc044108c2892984140afc854666f835cc0eb54f99e91984140447122556f835cc0688a4a3492984140cefe40b96d835cc0cd6960f591984140bcaa58a16d835cc0aed4b3209498414098eb7e5f6d835cc059688c7b98984140eb877da76e835cc0ed8387c49898414080304b966e835cc04cfc51d4999841402cb98ac56f835cc0db125e279a98414032a770a96f835cc0696be9769b9841403672dd9472835cc0fd101b2c9c98414096a828a872835cc08151932a9b9841403039a40774835cc009771d609c9841405399bdc774835cc0fd6c3f749c9841403b996ec875835cc0572e0a719b984140",-114.05382927,35.19209997)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_v roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.22, 0.78], door t=0.5, 4 side bays/floor)
    s.win(F,0.22,0.95,1.00,2.70,'arch')
    s.win(F,0.78,0.95,1.00,2.70,'arch')
    s.win(Lf,0.20,0.9,1.00,2.70,'arch')
    s.win(Lf,0.40,0.9,1.00,2.70,'arch')
    s.win(Lf,0.60,0.9,1.00,2.70,'arch')
    s.win(Lf,0.80,0.9,1.00,2.70,'arch')
    s.win(Rt,0.20,0.9,1.00,2.70,'arch')
    s.win(Rt,0.40,0.9,1.00,2.70,'arch')
    s.win(Rt,0.60,0.9,1.00,2.70,'arch')
    s.win(Rt,0.80,0.9,1.00,2.70,'arch')
    s.win(Bk,0.3,0.9,1.00,2.70,'arch'); s.win(Bk,0.7,0.9,1.00,2.70,'arch')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(CU-0.9,CU+0.9,V1-0.5,V1+0.3,6.8,8.6,mat='wall')  # round-arched belfry
    s.win(F,0.5,0.9,7.2,8.3,'arch')
    s.column(CU,V1-0.1,8.6,9.7,0.06,mat='trim')  # cross stem
    s.box(CU-0.45,CU+0.45,V1-0.16,V1-0.04,9.25,9.4,mat='trim')  # cross arm
    s.win(F,0.5,0.8,4.9,5.7,'disc')  # cameo window
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): plan un-swapped to 30ft-wide x 65ft-deep nave (gable front, no broken valley), tall arched nave windows, belfry/cross and arched entry enlarged; merged complex footprint remains
    for _t in (0.18,0.38,0.62,0.82):
        s.win(Lf,_t,1.15,1.15,3.65,'arch'); s.win(Rt,_t,1.15,1.15,3.65,'arch')  # tall round-arched nave windows
    s.win(F,0.5,2.1,0.2,3.4,'door'); s.win(F,0.5,1.25,3.55,4.85,'arch')  # double doors + arched window over
    s.box(CU-1.05,CU+1.05,V1-0.55,V1+0.35,6.7,8.75,mat='wall')  # belfry on front gable
    s.win(((CU-1.05,V1+0.36),(CU+1.05,V1+0.36)),0.5,1.05,7.05,8.45,'arch')
    s.column(CU,V1-0.1,8.75,9.95,0.07,mat='trim'); s.box(CU-0.5,CU+0.5,V1-0.18,V1-0.02,9.5,9.68,mat='trim')  # cross
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
