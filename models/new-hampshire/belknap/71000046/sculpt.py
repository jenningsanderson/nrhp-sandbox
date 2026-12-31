#!/usr/bin/env python3
"""Belknap--Sulloway Mill (71000046), Mill St., Laconia, NH.
Evidence: Text + Photos viewed: 1823/28 brick textile mill (Belknap-Sulloway), 3 stories + attic monitor roof, bell cupola reproduction with original bell, chimneys at roof ends in 1859 view, central stair tower altered with door each story pre-1875, regular multi-light sash bays, granite sills, later turbine power house at rear (inside footprint north projection, modelled low). Photo exterior: 4+4 bays flanking tower, monitor windows, cupola/weathervane.
MATCH: Confident: 4807b6f0 score133.2 point-in-footprint, OSM name 'Belknap Mill', area475.9m2. Busiel mill across river is separate candidate f84992c0 (see 71000047).
Frame: u at 13 deg from east, explicit dimensions rooted in Overture footprint
4807b6f0-3c93-4d42-b30e-af1a2ba8f0c5 v2 area 475.9 m2 score 133.2 dist 0.0 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="71000046"; NAME="Belknap--Sulloway Mill"; GERS="4807b6f0-3c93-4d42-b30e-af1a2ba8f0c5"
ANG=13; EAVE=10.4; TOTAL=13.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="brick"
ANCHOR=(-71.468500857,43.527592936)
FOOTPRINTS=[{'gersId': '4807b6f0-3c93-4d42-b30e-af1a2ba8f0c5', 'version': 2, 'outline': [[-71.4683278, 43.5275142], [-71.468359, 43.5276876], [-71.4684732, 43.5276755], [-71.4684839, 43.5277032], [-71.4685388, 43.5276999], [-71.4685563, 43.5276988], [-71.4685509, 43.5276672], [-71.4686742, 43.5276477], [-71.468628, 43.5275196], [-71.4685409, 43.5275275], [-71.4685329, 43.5274829], [-71.468482, 43.527486], [-71.4684313, 43.5274891], [-71.4684328, 43.5275019], [-71.4683278, 43.5275142]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000b0332a15f9dd51c07a96d69585c3454063f20698f9dd51c09b406c448bc345405c430477fbdd51c042b3ebde8ac34540f64ce5a3fbdd51c04dff48c78bc345400eba298afcdd51c01e4d9aab8bc345406d3590d3fcdd51c0b91160a28bc34540ba00eabcfcdd51c001964b998ac34540a75e12c2fedd51c0a2a7b7f589c345405a7f4b00fedd51c0dfff22c385c34540a895f892fcdd51c0cd1e680586c3454067a66a71fcdd51c08159468f84c34540f030ed9bfbdd51c0878c47a984c345400f7b46c7fadd51c08cbf48c384c34540eb1791cdfadd51c0f789a82e85c34540b0332a15f9dd51c07a96d69585c34540",-71.468500857,43.527592936)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12.3,13.5,-6.0,9.0,0,10.4)
    s.roof_gable(-12.3,13.5,-6.0,9.0,10.4,12.6,axis='u',over=0.25)
    s.walls(-8.0,9.0,-1.2,4.2,11.2,13.0)
    s.roof_gable(-8.0,9.0,-1.2,4.2,13.0,13.6,axis='u',over=0.2)
    s.walls(-5.3,3.1,-12.2,-6.0,0,11.6)
    s.roof_gable(-5.3,3.1,-12.2,-6.0,11.6,13.4,axis='v',over=0.22)
    s.walls(-2.1,4.2,9.0,12.3,0,5.5)
    s.roof_shed_v(-2.1,4.2,9.0,12.3,6.2,5.5,over=0.15)
    # Openings/features
    for u in (-10.5,-8.0,-5.5,5.5,8.0,10.5,12.3):
        for h0,h1 in ((1.2,3.2),(4.2,6.4),(7.4,9.6)):
            s.win(((-12.3,-6.0),(13.5,-6.0)),(u+12.3)/25.8,1.15,h0,h1)
    for h0,h1 in ((0.3,2.6),(3.6,5.8),(6.8,9.0),(9.8,11.2)):
        s.win(((-5.3,-12.2),(3.1,-12.2)),0.5,1.3,h0,h1,'door' if h0<1 else 'rect')
    for u in (-9.0,-5.0,-1.0,3.0,7.0,11.0):
        for h0,h1 in ((1.2,3.2),(4.2,6.4),(7.4,9.6)):
            s.win(((13.5,9.0),(-12.3,9.0)),(13.5-u)/25.8,1.15,h0,h1)
    for t in (0.15,0.3,0.45,0.6,0.75,0.9):
        s.win(((-8.0,-1.2),(9.0,-1.2)),t,1.6,11.5,12.8)
        s.win(((9.0,4.2),(-8.0,4.2)),t,1.6,11.5,12.8)
    # Materials/refinement
    s.cyl(0.5,1.5,1.15,13.4,15.2,mat='trim',seg=8)
    s.cone(0.5,1.5,1.45,15.2,16.9,mat='roof',seg=8)
    s.box(0.42,0.58,1.42,1.58,16.9,17.9,mat='accent')
    s.chimney(-11.3,1.5,11.0,13.8,w=0.95,mat='wall')
    s.chimney(12.5,1.5,11.0,13.8,w=0.95,mat='wall')
    s.band(-12.3,13.5,-6.0,9.0,9.95,10.4,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 13.6m from nomination form/photo proportion (Overture height 9.780656814575195 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
