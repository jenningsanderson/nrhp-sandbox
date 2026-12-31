#!/usr/bin/env python3
"""Van Marter Building (86001174), 423--427 Beale St., Kingman.
Evidence: 1921 Van Marter Building, Mission Revival commercial, 1 story, concrete/hollow tile, flat sloping rolled roof, shaped Mission Revival parapet, plate-glass original wood storefronts, 3 bays flush original configuration, original doors (3 single entries) with brass hardware, metal awning may be original, raised embossing on shaped parapet, original clock/inscription replaced but parapet form unaltered (inventory pp.1-2, photo N). Text not digitized.
MATCH: score90 point-in-footprint area311.4 named Time Was Antiques; depth includes rear addition, model main block, identity_held too-big depth. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.7m at 173.7deg, v depth 24.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001174"; NAME='Van Marter Building'; GERS="a78ff940-61e8-4d38-9f1e-332a4efdec08"
ANG=173.69; EAVE=4.6; TOTAL=8.85; W=13.7; D=15.0; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05177353,35.18983908)
FOOTPRINTS=[
 {'gersId': 'a78ff940-61e8-4d38-9f1e-332a4efdec08', 'version': 1, 'outline': [[-114.0518567, 35.1898095], [-114.0518737, 35.1896823], [-114.051724, 35.1896689], [-114.0516917, 35.1899093], [-114.0516831, 35.1899737], [-114.0517394, 35.1899787], [-114.051753, 35.189877], [-114.0517734, 35.1898789], [-114.0517836, 35.189803], [-114.0518567, 35.1898095]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000006a5c39e51835cc02d7c7dad4b984140714111e651835cc0a690758247984140c51a2e724f835cc0be480d1247984140613eb4ea4e835cc0665aacf24e9841406110a2c64e835cc0d14ce60e519841408abac5b24f835cc0e2b7d73851984140139ed0eb4f835cc09da1b8e34d98414060f3604150835cc0a8d9a8f34d984140061e296c50835cc062d7f6764b98414006a5c39e51835cc02d7c7dad4b984140",-114.05177353,35.18983908)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (flat roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE-0.25,EAVE+0.15,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.25,mat='trim',off=0.07)
    # Stage 2: openings/features on modelled walls (front bays [0.18, 0.5, 0.82], door t=0.5, 4 side bays/floor)
    s.win(F,0.18,0.95,1.00,2.70,'rect')
    s.win(F,0.5,0.95,1.00,2.70,'rect')
    s.win(F,0.82,0.95,1.00,2.70,'rect')
    s.win(Lf,0.20,0.9,1.00,2.70,'rect')
    s.win(Lf,0.40,0.9,1.00,2.70,'rect')
    s.win(Lf,0.60,0.9,1.00,2.70,'rect')
    s.win(Lf,0.80,0.9,1.00,2.70,'rect')
    s.win(Rt,0.20,0.9,1.00,2.70,'rect')
    s.win(Rt,0.40,0.9,1.00,2.70,'rect')
    s.win(Rt,0.60,0.9,1.00,2.70,'rect')
    s.win(Rt,0.80,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.50,3.50,V1,V1+1.1,0,0.28,mat='trim')  # porch deck
    s.column(-3.25,V1+0.8500000000000001,0.28,3.15,0.13)
    s.column(-1.08,V1+0.8500000000000001,0.28,3.15,0.13)
    s.column(1.08,V1+0.8500000000000001,0.28,3.15,0.13)
    s.column(3.25,V1+0.8500000000000001,0.28,3.15,0.13)
    s.box(-3.75,3.75,V1-0.2,V1+1.35,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.box(CU-2.4,CU+2.4,V1,V1+0.3,4.6,6.1,mat='wall')  # shaped Mission parapet centre
    s.win(F,0.5,1.0,4.9,5.8,'disc')  # clock/inscription roundel (lettering not modelled)
    s.win(F,0.18,1.1,0.25,2.6,'door')
    s.win(F,0.82,1.1,0.25,2.6,'door')
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): depth cut (rear addition excluded), stepped shaped parapet full width, three wide plate-glass storefronts/entries, metal awning
    s.box(U0,U1,V1-0.15,V1+0.35,EAVE,EAVE+0.85,mat='wall')  # shaped Mission parapet across front
    s.box(CU-3.4,CU+3.4,V1-0.15,V1+0.4,EAVE+0.85,EAVE+1.55,mat='wall')
    s.pyramid(CU,V1+0.12,1.9,0.36,EAVE+1.55,EAVE+2.25,mat='wall')
    for _t in (0.18,0.5,0.82):
        s.win(F,_t,3.1,0.75,3.35,'rect'); s.win(F,_t,1.15,0.2,2.75,'door')  # 3 plate-glass storefront bays, 3 entries
    s.box(U0+0.3,U1-0.3,V1,V1+1.55,3.42,3.62,mat='accent')  # metal awning
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
