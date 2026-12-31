#!/usr/bin/env python3
"""Fourth Avenue Junior High School (82001633), 450 S. 4th Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front facade from east). 1920 three-story brick Neo-Classical Revival grammar/junior high school, roughly rectangular 215 ft wide x 85 ft deep, symmetrical transverse axis, projecting frontispiece flanked by long wings, six two-story Ionic columns portico supporting entablature continuing around entire structure, main entry second story reached by broad stairway, windows grouped in large rectangular openings.
MATCH: Score 37.1, dist 2.9 m, area 1591 m2, footprint 28.4x64.4 m vs documented 25.9x65.5 m: strong dimension convergence, front east to 4th Ave. Identity probable. Overture height 20.6 m rejected as erroneous.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -13.0..8.0, v -31.5..31.5 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001633"; NAME="Fourth Avenue Junior High School"; GERS="da364ff6-2153-467b-b6a3-597778273535"
ANG=0; EAVE=11.0; TOTAL=12.2
U0=-13.0; U1=8.0; V0=-31.5; V1=31.5; CU=-2.5; CV=0.0
WALL=[0.54, 0.3, 0.21, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.24, 0.26, 0.29, 1]; TEXTURE="brick"
ANCHOR=(-114.62521260,32.71882117)
FOOTPRINTS=[
 {'gersId': 'da364ff6-2153-467b-b6a3-597778273535', 'version': 2, 'outline': [[-114.6251067, 32.7190132], [-114.6251065, 32.7191157], [-114.6253537, 32.719116], [-114.625354, 32.7189735], [-114.6254092, 32.7189736], [-114.6254098, 32.7186668], [-114.6253491, 32.7186667], [-114.6253494, 32.718534], [-114.6251155, 32.7185337], [-114.6251153, 32.7186232], [-114.6251299, 32.7186232], [-114.6251297, 32.7187517], [-114.6251117, 32.7187517], [-114.6251114, 32.7188912], [-114.625125, 32.7188913], [-114.6251247, 32.7190132], [-114.6251067, 32.7190132]]},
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
PTS=footprint_from_wkb("01030000000100000011000000ac4088bf01a85cc037b2e19f085c40401781b1be01a85cc024c5b6fb0b5c4040b07b86cb05a85cc0e2033bfe0b5c40400f9bc8cc05a85cc06798da52075c404086274fb406a85cc0fc57b153075c40404466d3b606a85cc0495c1146fd5b404050453bb805a85cc0b49c3a45fd5b4040b0647db905a85cc033880fecf85b4040412e71e401a85cc075498be9f85b4040ac6e9ae301a85cc0cd1253d8fb5b40401d10d72002a85cc0cd1253d8fb5b40408850002002a85cc0e2b8420e005c404035f680d401a85cc0e2b8420e005c4040d5d63ed301a85cc0ecb078a0045c40405eba490c02a85cc081704fa1045c4040ff9a070b02a85cc037b2e19f085c4040ac4088bf01a85cc037b2e19f085c4040",-114.62521260,32.71882117)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((8.0,-31.5),(8.0,31.5))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-13.0,8.0,-31.5,31.5,0,11.0)
    FR.hip(s.B,-13.0,8.0,-31.5,31.5,11.0,12.2,inset=5.0,over=0.4)
    s.walls(8.0,10.0,-8.0,8.0,0,11.0)  # projecting frontispiece
    FR.slab(s.B,7.9,10.1,-8.1,8.1,11.0,11.35,mat='roof')
    # Stage 2: openings/features
    for v in (-27.5,-21.5,-15.5,15.5,21.5,27.5):  # grouped wing windows as regular pairs
        for h0 in (1.0,4.6,8.0):
            for dv in (-0.95,0.95):
                s.win(((8.0,v+dv-0.8),(8.0,v+dv+0.8)),0.5,1.35,h0,h0+2.5)
    for v in (-27.5,-21.5,-15.5,-8.0,0.0,8.0,15.5,21.5,27.5):
        for h0 in (1.0,4.6,8.0):
            for dv in (-0.9,0.9):
                s.win(((-13.0,v+dv+0.8),(-13.0,v+dv-0.8)),0.5,1.3,h0,h0+2.5)  # rear long wall
    for seg in (((-13.0,31.5),(8.0,31.5)),((8.0,-31.5),(-13.0,-31.5))):  # wing end walls
        for t in (0.3,0.55,0.8):
            for h0 in (1.0,4.6,8.0):
                s.win(seg,t,1.35,h0,h0+2.5)
    s.win(((10.0,-8.0),(10.0,8.0)),0.5,2.2,4.2,7.2,'door')  # second-story main entry
    s.win(((10.0,-8.0),(10.0,8.0)),0.2,2.4,8.0,10.5); s.win(((10.0,-8.0),(10.0,8.0)),0.8,2.4,8.0,10.5)
    s.win(((10.0,-8.0),(10.0,8.0)),0.2,2.4,1.0,3.5); s.win(((10.0,-8.0),(10.0,8.0)),0.8,2.4,1.0,3.5)
    # Stage 3: materials/refinement
    # Stage 5: portico at full two-story scale, clear of the frontispiece
    for v in (-7.5,-4.5,-1.5,1.5,4.5,7.5):
        s.column(12.1,v,3.95,10.1,0.55)  # six two-story Ionic columns
    FR.slab(s.B,9.8,12.85,-8.8,8.8,10.1,11.05,mat='trim')  # portico entablature
    FR.slab(s.B,9.8,12.85,-8.8,8.8,3.55,3.95,mat='trim')  # portico deck
    s.band(-13.0,8.0,-31.5,31.5,10.15,11.0,mat='trim',off=0.16)  # entablature around structure
    s.band(-13.0,8.0,-31.5,31.5,0.0,0.9,mat='trim',off=0.1)
    s.steps(((12.85,-4.0),(12.85,4.0)),0.5,w=7.0,top=3.55,n=9)  # broad stairway
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three story + entablature from sheet/photo; Overture height 20.6 m rejected.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
