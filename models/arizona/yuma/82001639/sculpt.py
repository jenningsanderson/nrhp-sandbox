#!/usr/bin/env python3
"""Hotel del Ming (82001639), 300 Gila St., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, north and east facades). 1926 three-story reinforced-concrete Spanish Colonial Revival hotel, about 160 ft wide x 70 ft deep x 35 ft high, rectangular first floor, upper two floors E-plan light wells between three residential wings, north/east facades rectangular and round-topped openings, short towers red-tiled hip roofs terminating main elevations.
MATCH: Point-in-footprint score 105.7 with name similarity Hotel Del Sol (Disused), area 1106.4 m2, footprint 51.1x32.1 m vs documented 48.8x21.3 m, south notches = E-plan light wells. Identity certain/probable.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -23.0..27.0, v -2.0..17.0 m about anchor, front north and east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001639"; NAME="Hotel del Ming"; GERS="dce91931-2b84-4490-a23e-3ee09923c07d"
ANG=0; EAVE=9.8; TOTAL=10.7
U0=-23.0; U1=27.0; V0=-2.0; V1=17.0; CU=2.0; CV=7.5
WALL=[0.89, 0.84, 0.74, 1]; ROOF=[0.62, 0.31, 0.23, 1]; ACCENT=[0.28, 0.3, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-114.61644257,32.72256853)
FOOTPRINTS=[
 {'gersId': 'dce91931-2b84-4490-a23e-3ee09923c07d', 'version': 2, 'outline': [[-114.6161958, 32.7227481], [-114.6166934, 32.7226739], [-114.6166843, 32.722561], [-114.6166646, 32.7225634], [-114.6166487, 32.7224581], [-114.6165343, 32.7224722], [-114.6165461, 32.7225668], [-114.6164988, 32.7225738], [-114.6164778, 32.7224804], [-114.6163661, 32.7224951], [-114.6163809, 32.7225894], [-114.6163301, 32.7225955], [-114.6163114, 32.722504], [-114.6161477, 32.7225254], [-114.6161586, 32.7227209], [-114.6161958, 32.7227481]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame, install_panelization
from manual_lib import Builder
# Stage-5 fix: panelize large wall/roof planes (<=2.4 m) so openings/features
# are not hidden/twisted by single-quad painter sorting in renders/viewers.
PANEL=[True,2.4]
if not getattr(Builder,'_nrhp_panelized',False):
    install_panelization(Builder,PANEL); Builder._nrhp_panelized=True
FR=Frame(0,0,ANG,panel=PANEL)
PTS=footprint_from_wkb("01030000000100000010000000af3b82c06fa75cc0815f7e02835c40402e2a98e777a75cc01d160f94805c40403a1d6dc177a75cc0ba2efce07c5c40407566cc6e77a75cc0ae241ef57c5c4040bde71b2c77a75cc07a1dcc81795c40402fd7474c75a75cc074a213f8795c40407cfec57d75a75cc07396a3117d5c40407d0162b774a75cc025f95b4c7d5c4040716d4d5f74a75cc02100dd3c7a5c40403c77cc8a72a75cc098022db87a5c404042d8dfc872a75cc0d7b738cf7d5c404096c2cdf371a75cc04e5e64027e5c4040bac95ea571a75cc0569dd5027b5c40405c40c3f66ea75cc0c1c359b67b5c40408c097b246fa75cc05ed1521e825c4040af3b82c06fa75cc0815f7e02835c4040",-114.61644257,32.72256853)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=N
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-23.0,27.0,-2.0,17.0,0,9.8)
    FR.slab(s.B,-23.2,27.2,-2.2,17.2,9.8,10.05,mat='accent')  # stage-5 dark flat roof, panelized
    for u0,u1 in ((-20.0,-10.0),(-3.0,7.0),(14.0,24.0)):  # three E-plan wings south
        s.walls(u0,u1,-11.0,-2.0,0,9.8)
        FR.slab(s.B,u0-0.2,u1+0.2,-11.2,-1.8,9.8,10.05,mat='accent')
    # Stage 2: openings/features
    for u in range(-20,26,5):
        s.win(((u-1.4,17.0),(u+1.4,17.0)),0.5,1.35,6.9,9.2,'arch')
        s.win(((u-1.4,17.0),(u+1.4,17.0)),0.5,1.35,3.7,6.0,'arch')
        s.win(((u-1.4,17.0),(u+1.4,17.0)),0.5,1.5,0.7,3.0)
    for v in range(0,16,4):
        s.win(((27.0,v-1.3),(27.0,v+1.3)),0.5,1.35,6.9,9.2,'arch')
        s.win(((27.0,v-1.3),(27.0,v+1.3)),0.5,1.35,3.7,6.0,'arch')
        s.win(((27.0,v-1.3),(27.0,v+1.3)),0.5,1.5,0.7,3.0)
    s.win(F,0.52,2.4,0.15,3.3,'door')
    # Stage 5: opening rhythm on south wing ends, light-well faces, west facade
    for u0,u1 in ((-20.0,-10.0),(-3.0,7.0),(14.0,24.0)):
        for u in (u0+2.5,(u0+u1)/2,u1-2.5):
            s.win(((u+1.2,-11.0),(u-1.2,-11.0)),0.5,1.25,6.9,9.2,'arch')
            s.win(((u+1.2,-11.0),(u-1.2,-11.0)),0.5,1.25,3.7,6.0,'arch')
            s.win(((u+1.2,-11.0),(u-1.2,-11.0)),0.5,1.35,0.7,3.0)
        for v in (-8.5,-5.0):
            s.win(((u0,v+1.1),(u0,v-1.1)),0.5,1.15,6.9,9.2,'arch')
            s.win(((u1,v-1.1),(u1,v+1.1)),0.5,1.15,6.9,9.2,'arch')
            s.win(((u0,v+1.1),(u0,v-1.1)),0.5,1.15,3.7,6.0,'arch')
            s.win(((u1,v-1.1),(u1,v+1.1)),0.5,1.15,3.7,6.0,'arch')
    for v in range(0,16,4):  # west facade
        s.win(((-23.0,v+1.3),(-23.0,v-1.3)),0.5,1.25,6.9,9.2,'arch')
        s.win(((-23.0,v+1.3),(-23.0,v-1.3)),0.5,1.25,3.7,6.0,'arch')
        s.win(((-23.0,v+1.3),(-23.0,v-1.3)),0.5,1.35,0.7,3.0)
    # Stage 3: materials/refinement
    for u0,u1,v0,v1 in ((23.0,27.6,12.8,17.4),(-23.6,-19.0,12.8,17.4),(23.0,27.6,-2.4,2.2)):
        s.walls(u0,u1,v0,v1,0,11.9)  # short terminating towers, enlarged stage-5
        FR.hip(s.B,u0-0.35,u1+0.35,v0-0.35,v1+0.35,11.9,13.9,inset=max(u1-u0,v1-v0)/2+0.35,over=0)  # red-tile hip caps
        s.win(((u1,v0),(u1,v1)),0.5,1.15,7.6,10.4,'arch')
        s.win(((u0,v1),(u1,v1)),0.5,1.15,7.6,10.4,'arch')
        s.win(((u1,v0),(u0,v0)),0.5,1.15,7.6,10.4,'arch')
    s.band(-23.0,27.0,-2.0,17.0,9.35,9.8,mat='trim',off=0.14)
    s.band(-23.0,27.0,-2.0,17.0,3.35,3.65,mat='trim',off=0.1)
    s.steps(F,0.52,w=3.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Documented 35 ft = 10.7 m total; eave 9.8 m below towers/parapet.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
