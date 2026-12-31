#!/usr/bin/env python3
"""Brown House (82001626), 268 S. 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from east). 1893 one-story brick cottage, rectangular plan 35x65 ft, symmetrical about long axis, main building front + rear kitchen/dining + enclosed breezeway, shed-roof porch across full front facade, main roof truncated hip with attached gables centred front and sides, elevated site.
MATCH: Score 39.6, dist 0.4 m, area 246.4 m2; footprint 25.1x11.7 m vs documented 19.8x10.7 m incl. porch/rear elements, width convergence good. Note rival claim: same GERS is 2nd candidate for Methodist Episcopal Church (82001645) south-adjacent lot; assigned here by distance/address sequence 248/256/268/281 S 1st Ave. Identity probable.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -13.0..8.5, v -5.5..6.0 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001626"; NAME="Brown House"; GERS="4f26b596-3e1e-4a29-ae99-efbaf5f6c651"
ANG=0; EAVE=3.6; TOTAL=6.0
U0=-11.0; U1=8.5; V0=-5.5; V1=6.0; CU=-1.25; CV=0.25
WALL=[0.5, 0.26, 0.18, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-114.62112514,32.72226422)
FOOTPRINTS=[
 {'gersId': '4f26b596-3e1e-4a29-ae99-efbaf5f6c651', 'version': 2, 'outline': [[-114.6211971, 32.7223206], [-114.6212762, 32.7223199], [-114.6212752, 32.7222338], [-114.6211962, 32.7222345], [-114.6211962, 32.7222286], [-114.6210432, 32.7222299], [-114.6210431, 32.7222216], [-114.6210083, 32.7222219], [-114.6210087, 32.7222534], [-114.6210297, 32.7222532], [-114.6210306, 32.7223273], [-114.6211972, 32.7223259], [-114.6211971, 32.7223206]]},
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
PTS=footprint_from_wkb("0103000000010000000d000000af377bb1c1a75cc0121d5d00755c40401f3240fdc2a75cc000e07dfa745c404037740ef9c2a75cc06c883b28725c404091d9b4adc1a75cc07ec51a2e725c404091d9b4adc1a75cc0319e9cfc715c4040ce59fa2bbfa75cc0c0588407725c404003fa8e2bbfa75cc07e3be4c1715c4040dac29899bea75cc03d7a68c4715c40400442469bbea75cc06036a6cc725c40400fd65af3bea75cc036b7f8ca725c40402d3421f7bea75cc006419138755c40407997e6b1c1a75cc0e2c6d22c755c4040af377bb1c1a75cc0121d5d00755c4040",-114.62112514,32.72226422)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=E
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-4.0,8.5,-5.5,6.0,0,3.6)
    FR.hip(s.B,-4.0,8.5,-5.5,6.0,3.6,6.0,inset=3.2,over=0.4)
    s.walls(-11.0,-4.0,-4.5,5.0,0,3.2)  # stage-5: rear shortened toward documented 65 ft plan  # rear kitchen/dining + breezeway
    FR.hip(s.B,-11.0,-4.0,-4.5,5.0,3.2,5.0,inset=2.6,over=0.35)
    # Stage 2: openings/features
    s.win(F,0.5,1.15,0.15,2.7,'door')
    for t in (0.16,0.32,0.68,0.84):
        s.win(F,t,0.9,0.9,2.8)
    for t in (0.2,0.42,0.64,0.86):
        s.win(((-4.0,6.0),(8.5,6.0)),t,0.9,0.9,2.8); s.win(((8.5,-5.5),(-4.0,-5.5)),t,0.9,0.9,2.8)
    s.win(((-11.0,5.0),(-11.0,-4.5)),0.5,0.95,0.15,2.6,'door')  # on modelled rear wall
    # Stage 3: materials/refinement
    s.box(8.5,11.0,-5.7,6.2,0,0.28,mat='trim')  # porch deck, full front
    for v in (-5.2,-2.6,0.0,2.6,5.6):
        s.column(10.65,v,0.28,3.05,0.11)
    s.roof_shed_u(8.3,11.05,-5.7,6.2,3.55,3.05,over=0.15)
    # Stage 5: attached centre gables as intersecting gable roofs whose
    # gable walls sit in the facade planes (not generic dormers)
    FR.gable(s.B,5.5,8.65,-1.3,1.8,3.6,5.9,axis='u',over=0.15)
    s.win(((8.65,-1.3),(8.65,1.8)),0.5,0.65,4.35,5.15)  # front gable ventilator
    FR.gable(s.B,0.5,3.5,3.0,6.15,3.6,5.9,axis='v',over=0.15)
    s.win(((0.5,6.15),(3.5,6.15)),0.5,0.65,4.35,5.15)
    FR.gable(s.B,0.5,3.5,-5.65,-2.5,3.6,5.9,axis='v',over=0.15)
    s.win(((3.5,-5.65),(0.5,-5.65)),0.5,0.65,4.35,5.15)
    s.band(-4.0,8.5,-5.5,6.0,3.38,3.6,mat='trim',off=0.06)
    s.steps(F,0.5,w=2.2,top=0.42,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + truncated hip from sheet/photo; Overture height 6.1 m consistent with total.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
