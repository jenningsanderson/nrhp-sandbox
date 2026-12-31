#!/usr/bin/env python3
"""Travelers Hotel (1909), 121 Main St, Noonan. Section 7 read (Photos not digitized): 2-story rectangular brick hotel, 5000sqft total, grey pressed sandstone brick exterior over red brick, poured concrete foundation, segmented-arch windows, stepped cornice across front, shed roof sloping front-to-back hidden by built-up brick front/side parapet walls, 2 large picture windows originally front (now smaller), lobby entry with sidelights, 12 rooms upstairs double-hung windows. Lots 50x140ft facing Main St (east). Match: assumptive+merged: nearest footprint 8.7m, score 31.3 (<34), 755m2 merged block vs 2500sqft/floor hotel; hotel block modelled within footprint, identity held. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="10000423"; NAME='Travelers Hotel'; GERS="c45575e2-a2ca-4e5e-bc84-3c07c20a9100"
ANG=0; EAVE=7.6; TOTAL=8.8
WALL=[0.56, 0.54, 0.51, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-103.00868465833332,48.890273075)
FOOTPRINTS=[
 {"gersId": "c45575e2-a2ca-4e5e-bc84-3c07c20a9100", "version": 4, "outline": [[-103.0085397, 48.8903494], [-103.0085544, 48.8904131], [-103.0089661, 48.8903722], [-103.0089462, 48.890286], [-103.0089031, 48.8900981], [-103.0086094, 48.8901273], [-103.008624, 48.8901911], [-103.0085794, 48.8901955], [-103.0085996, 48.8902834], [-103.0086704, 48.8902764], [-103.0086839, 48.890335], [-103.0085397, 48.8903494]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000ee0d19ea8bc059c0b18119f8f6714840290fc1278cc059c00a37740ef971484073918ce692c059c040225cb7f77148401a1b159392c059c0180b43e4f471484050d54ede91c059c0aadd0abcee7148400bdc700e8dc059c06e63fdb0ef7148407c7dad4b8dc059c05bd82ec8f1714840d69a9c908cc059c0efc517edf17148408e3056e58cc059c0fa9573cef47148405e1c4b0e8ec059c04733bb93f47148401ca0ea468ec059c0f9bd4d7ff6714840ee0d19ea8bc059c0b18119f8f6714840",-103.00868465833332,48.890273075)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,T,_th)



def massing(s):
    s.walls(-7.6,7.6,-7.6,7.6,0,7.6)             # 2500 sq ft/floor hotel block within merged footprint
    s.walls(7.6,8.05,-7.6,7.6,7.6,8.8)
    s.walls(-7.6,7.6,7.6,8.0,7.6,8.5); s.walls(-7.6,7.6,-8.0,-7.6,7.6,8.5)
    s.walls(-8.0,-7.6,-7.6,7.6,7.6,8.3)
    s.roof_shed_u(-7.6,7.6,-7.6,7.6,7.1,8.15)
def identity(s):
    for v in (-5.6,-2.8,0,2.8,5.6):
        s.win(((7.6,-7.6),(7.6,7.6)),(v+7.6)/15.2,1.05,4.7,6.95,"arch")  # segmental-arch upstairs
    for v in (-4.6,4.6): s.win(((7.6,-7.6),(7.6,7.6)),(v+7.6)/15.2,2.7,0.8,3.6)  # picture windows
    s.win(((7.6,-7.6),(7.6,7.6)),0.5,1.7,0.15,3.4,"door")
    for v in (-1.55,1.55): s.win(((7.6,-7.6),(7.6,7.6)),(v+7.6)/15.2,0.55,0.8,3.4)  # lobby sidelights
    for u in (-5,-2.5,0,2.5,5):
        s.win(((-7.6,-7.6),(7.6,-7.6)),(u+7.6)/15.2,1.0,4.7,6.95,"arch")
        s.win(((7.6,7.6),(-7.6,7.6)),(7.6-u)/15.2,1.0,4.7,6.95,"arch")
        s.win(((-7.6,-7.6),(7.6,-7.6)),(u+7.6)/15.2,1.0,1.3,3.5,"arch")
        s.win(((7.6,7.6),(-7.6,7.6)),(7.6-u)/15.2,1.0,1.3,3.5,"arch")
    for v in (-5,-2.5,2.5,5): s.win(((-7.6,7.6),(-7.6,-7.6)),(7.6-v)/15.2,1.0,4.7,6.95,"arch")
def finish(s):
    for i,v in enumerate((-6.5,-3.9,-1.3,1.3,3.9,6.5)):  # stepped cornice, pronounced steps
        s.box(7.5,8.25,v-1.28,v+1.28,8.8,9.02+(0.3 if i%2 else 0),mat="trim")
    s.band(-7.6,7.6,-7.6,7.6,3.95,4.25,mat="trim",off=0.08)
    s.band(-7.6,7.6,-7.6,7.6,0,0.6,mat="roof",off=0.06)  # poured concrete foundation
    s.box(7.62,7.88,-2.4,2.4,3.6,4.2,mat="trim")  # sign board only
    s.steps(((7.6,-7.6),(7.6,7.6)),0.5,w=2.4,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/parapet 8.8m from 2-story form; Overture height 4.04m is merged-block mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
