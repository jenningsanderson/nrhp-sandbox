#!/usr/bin/env python3
"""Otterbein Church (Co Rd. 87/11, near jct. with WV 5, Evans).
Evidence: Gothic Vernacular church 1896, one-story clapboard with vertical wainscoting, two front doors flanking centre three-angle bay, pointed transoms over 2/2 sash, shingled bay gable with dentil trim, circular plaque above bay, square tower with vents, brackets and hipped-pyramidal roof with finial, gabled asphalt roof, stone piers, three windows each long side, rear blank. Photos: white church, front bay and tower, Gothic side windows.
MATCH: Dist 3.3 m score 36.7, 166.6 m2 rectangle incl. front bay/tower zone; accepted.
Frame u at 43 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000286"; NAME='Otterbein Church'; GERS="1e372535-9642-4314-8c38-0001326dd3bc"
ANG=43; EAVE=4.4; TOTAL=9.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.24, 0.28, 1]; TEXTURE="siding"
ANCHOR=(-81.7933067, 38.8317668)
FOOTPRINTS=[
 {'gersId': '1e372535-9642-4314-8c38-0001326dd3bc', 'version': 4, 'outline': [[-81.7932794, 38.8318507], [-81.7934157, 38.8317501], [-81.793334, 38.8316829], [-81.7931977, 38.8317835], [-81.7932794, 38.8318507]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cbe5f516c57254c0cdd36f157a6a434082e8a452c77254c0edf88ac9766a43408333f8fbc57254c03b12d495746a4340cb3049c0c37254c01cedb8e1776a4340cbe5f516c57254c0cdd36f157a6a4340",-81.7933067,38.8317668)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-8.1,8.1,-5.1,5.1,0,0.5,mat='trim')
    s.walls(-8.1,5.8,-5.1,5.1,0.5,4.4)
    s.roof_gable(-8.1,5.8,-5.1,5.1,4.4,7.2,axis='u',over=0.4)
    s.prism([(5.8,-2.2),(7.6,-1.4),(8.1,0),(7.6,1.4),(5.8,2.2)],0.5,4.4)
    s.walls(5.8,8.1,-2.2,2.2,4.4,7.6)
    s.pyramid(6.95,0,1.45,1.45,7.6,9.2)
    W(((-8.1,5.1),(5.8,5.1)),[0.25,0.5,0.75],0.95,1.4,3.9,'gothic')
    W(((5.8,-5.1),(-8.1,-5.1)),[0.25,0.5,0.75],0.95,1.4,3.9,'gothic')
    W(((5.8,2.2),(5.8,5.1)),[0.5],1.0,0.5,3.2,'door'); W(((5.8,-5.1),(5.8,-2.2)),[0.5],1.0,0.5,3.2,'door')
    W(((8.1,-1.4),(8.1,1.4)),[0.5],1.0,1.4,4.0,'gothic')
    W(((7.6,1.4),(5.8,2.2)),[0.5],0.8,1.4,4.0,'gothic'); W(((5.8,-2.2),(7.6,-1.4)),[0.5],0.8,1.4,4.0,'gothic')
    W(((8.1,-2.2),(8.1,2.2)),[0.5],0.8,5.0,5.8,'disc')
    W(((8.1,-2.2),(8.1,2.2)),[0.5],0.85,6.2,7.3)
    s.band(-8.1,5.8,-5.1,5.1,0.5,1.25,mat='trim',off=0.05)
    s.band(5.8,8.1,-2.2,2.2,7.25,7.6,mat='trim',off=0.08)
    s.brackets(((8.2,-2.2),(8.2,2.2)),7.25,n=5)
    s.cyl(6.95,0,0.07,9.2,9.7,mat='accent',seg=6)
    s.steps(((5.8,2.2),(5.8,5.1)),0.5,w=1.5,top=0.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4 m / total 9.2 m from nomination description + photo proportion; Overture height 2.8931567668914795 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
