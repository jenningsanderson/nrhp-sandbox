#!/usr/bin/env python3
"""Blow-Me-Down Grange (01000205), 1071 NH 12-A, Plainfield.
Evidence: 1839 Greek Revival brick gable-front hall 40x54ft on granite foundation, wood gable walls, standing-seam metal roof, two-stage square wooden tower at west front, two central front doorways with 6/6 window above each, end bays bricked-in behind louvered blinds, flushed-board tympanum with tablet. Photo: west+south facades, tall shuttered side windows.
MATCH: confident score35.5 dist4.5m area254m2 (ML outline 20.4x12.6m vs nomination 16.5x12.2m, length oversize); second candidate 168m2 at 20.9m rejected as smaller/nearer road fragment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -24.9deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="01000205"; NAME="Blow-Me-Down Grange"; GERS="dbcd3e27-b6d5-422a-b4ea-20ad4e73343d"
ANG=-24.9; EAVE=5.4; TOTAL=13.2
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.15, 0.25, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-72.3562416,43.533836475)
FOOTPRINTS=[{'gersId': 'dbcd3e27-b6d5-422a-b4ea-20ad4e73343d', 'version': 4, 'outline': [[-72.3563218, 43.5339267], [-72.3563887, 43.533824], [-72.3561614, 43.5337462], [-72.3560945, 43.533849], [-72.3563218, 43.5339267]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008576f3f9cd1652c0097bc9b557c445407eca8c12cf1652c0f3e8465854c445403f462f59cb1652c0a1aea4cb51c4454045f29540ca1652c04b00fe2955c445408576f3f9cd1652c0097bc9b557c44540",-72.3562416,43.533836475)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.25,8.25,-6.1,6.1,0,EAVE)  # stage5: 54ft=16.5m nomination length, inside oversize ML outline
    s.roof_gable(-8.25,8.25,-6.1,6.1,EAVE,8.2,axis='u',over=0.35)
    s.walls(-8.7,-5.7,-1.6,1.6,5.0,9.4,mat='trim')
    s.walls(-8.3,-6.1,-1.15,1.15,9.4,12.0,mat='trim')
    s.pyramid(-7.2,0,1.45,1.45,12.0,TOTAL,mat='roof')
    s.band(-8.25,8.25,-6.1,6.1,0,0.7,mat='accent',off=0.08)
    F=((-8.25,-6.1),(-8.25,6.1))
    for t in (0.38,0.62):
        s.win(F,t,1.1,0.4,2.9,'door'); s.win(F,t,0.95,3.4,5.0)
    for v in (-4.34,4.34):  # stage5: end bays bricked-in behind louvered blinds, not glazed
        s.box(-8.4,-8.24,v-0.48,v+0.48,1.2,3.6,mat='accent')
        for h in (1.7,2.2,2.7,3.2): s.box(-8.46,-8.4,v-0.42,v+0.42,h,h+0.12,mat='trim')
    for seg in (((-8.25,6.1),(8.25,6.1)),((8.25,-6.1),(-8.25,-6.1))):
        for t in (0.2,0.42,0.64,0.86): s.win(seg,t,1.0,1.3,4.4)
    for v in (-6.18,6.18):  # stage5: shutters on tall side windows, regular bay rhythm kept
        for u in (-4.95,-1.32,2.31,5.94):
            s.box(u-0.82,u-0.55,v-0.06,v+0.06,1.3,4.4,mat='accent'); s.box(u+0.55,u+0.82,v-0.06,v+0.06,1.3,4.4,mat='accent')
    for seg in (((-8.3,-1.15),(-6.1,-1.15)),((-8.3,1.15),(-6.1,1.15)),((-8.3,-1.15),(-8.3,1.15))):
        s.win(seg,0.5,0.85,9.8,11.6,'arch')
    s.band(-8.7,-5.7,-1.6,1.6,9.15,9.45,mat='trim',off=0.12)
    s.band(-8.25,8.25,-6.1,6.1,5.0,5.4,mat='trim',off=0.1)
    s.box(-8.5,-8.2,-0.7,0.7,6.2,7.0,mat='trim')
    s.steps(((-8.25,-2),(-8.25,2)),0.5,w=3.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 13.2m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
