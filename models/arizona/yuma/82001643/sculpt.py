#!/usr/bin/env python3
"""Marable, George, House (82001643), 482 Orange Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from east). 1906 one-story frame Georgian Revival-influenced house, symmetrical massing irregular plan about 35 ft wide x 50 ft deep, main roof hipped centre gable front and side facades, round-headed ventilator keystone detailing each gable, wide clapboard walls, double-hung windows, central main entry, window bays flank entry, porch turned columns ties elevation together.
MATCH: Point-in-footprint score 90.0 but footprint 1119.8 m2 (42.9x42.0 m) is merged complex also nearest candidate for Removed Fredley Apartments/House (82001634/35, not sculpted); house subset modelled near NRHP point at east side, rest not modelled. Duplicate GERS flagged. Identity held: merged.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u 11.0..24.0, v 7.0..17.0 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001643"; NAME="Marable, George, House"; GERS="e94119d2-884c-4195-b273-75b6cd5e1f5b"
ANG=0; EAVE=3.5; TOTAL=5.8
U0=7.0; U1=24.0; V0=7.0; V1=17.0; CU=15.5; CV=12.0
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.43, 0.39, 0.35, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="clapboard"
ANCHOR=(-114.62254721,32.71931403)
FOOTPRINTS=[
 {'gersId': 'e94119d2-884c-4195-b273-75b6cd5e1f5b', 'version': 4, 'outline': [[-114.6225609, 32.71951], [-114.6227081, 32.719507], [-114.6227108, 32.7191545], [-114.622688, 32.7191317], [-114.6226555, 32.7191302], [-114.6222523, 32.7193662], [-114.6222549, 32.7193986], [-114.6225609, 32.71951]]},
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
PTS=footprint_from_wkb("010300000001000000080000002c51ac09d8a75cc08e9257e7185c4040131d1373daa75cc01d1f2dce185c40406c37667edaa75cc0b82231410d5c404025e7c41edaa75cc02982ee810c5c40402b4b7496d9a75cc0714859750c5c404017974ffbd2a75cc0856c0f31145c4040a6513706d3a75cc0e3e4d940155c40402c51ac09d8a75cc08e9257e7185c4040",-114.62254721,32.71931403)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((22.2,7.0),(22.2,17.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(7.0,22.2,7.0,17.0,0,3.5)  # stage-5 depth toward documented 50 ft
    FR.hip(s.B,7.0,22.2,7.0,17.0,3.5,5.8,inset=3.4,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.5,1.1,0.15,2.7,'door')
    s.win(F,0.16,1.55,0.85,2.7); s.win(F,0.84,1.55,0.85,2.7)  # window bays
    for t in (0.28,0.72):
        s.win(((7.0,17.0),(22.2,17.0)),t,1.15,0.85,2.7); s.win(((22.2,7.0),(7.0,7.0)),t,1.15,0.85,2.7)  # modelled side walls
    s.win(((7.0,17.0),(7.0,7.0)),0.5,0.95,0.15,2.65,'door')
    # Stage 3: materials/refinement
    # Stage 5: centre gables in facade planes with round-headed
    # keystone ventilators (not generic dormers)
    FR.gable(s.B,19.2,22.35,10.2,13.8,3.5,6.0,axis='u',over=0.15)
    s.win(((22.35,10.2),(22.35,13.8)),0.5,0.8,4.5,5.45,'arch')
    FR.gable(s.B,12.8,16.4,14.0,17.15,3.5,6.0,axis='v',over=0.15)
    s.win(((12.8,17.15),(16.4,17.15)),0.5,0.8,4.5,5.45,'arch')
    FR.gable(s.B,12.8,16.4,6.85,10.0,3.5,6.0,axis='v',over=0.15)
    s.win(((16.4,6.85),(12.8,6.85)),0.5,0.8,4.5,5.45,'arch')
    FR.slab(s.B,22.2,24.0,6.9,17.1,0,0.26,mat='trim')  # porch
    for v in (7.6,9.9,12.2,14.5,16.6):
        s.column(23.75,v,0.26,3.1,0.1)  # turned columns approx
    s.roof_shed_u(22.0,24.1,6.85,17.15,3.5,3.1,over=0.1)
    s.band(7.0,22.2,7.0,17.0,3.28,3.5,mat='trim',off=0.06)
    s.steps(((24.0,7.0),(24.0,17.0)),0.5,w=1.9,top=0.36,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + hip/centre gables from sheet/photo; Overture height 3.8 m is merged-complex value.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
