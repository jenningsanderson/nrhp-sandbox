#!/usr/bin/env python3
"""Deseret Relief Society Hall (4365 S. 4000 W., Deseret).
Evidence: Modest wood-frame Victorian Eclectic Relief Society Hall, stone foundation, entrance porch west gable end cornice returns + Queen Anne lathe-turned columns spindled brackets, paneled door transom flanked windows, three windows each side, rear double doors, simple gable roof narrow cornice. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 22.7m score 17.3, 161.5m2 13x14m; <=25m size/address convergence, identity held. Larger 534m2 candidate rejected as church/complex south.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="95001431"; NAME='Deseret Relief Society Hall'; GERS="0fa09d93-0aca-4f2c-a2d9-17e889123e75"
ANG=0; EAVE=4.4; TOTAL=7.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.65310304999998, 39.28994281666667)
FOOTPRINTS=[
 {'gersId': '0fa09d93-0aca-4f2c-a2d9-17e889123e75', 'version': 5, 'outline': [[-112.6531817, 39.2899948], [-112.6531817, 39.2898698], [-112.6530287, 39.2898698], [-112.6530287, 39.2899639], [-112.6530987, 39.2899638], [-112.6530988, 39.2899948], [-112.6531817, 39.2899948]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000020f69dbacd295cc04a01b38c1ea5434020f69dbacd295cc08d8c1f741aa543405c76e338cb295cc08d8c1f741aa543405c76e338cb295cc0a3c27d891da54340d9637d5ecc295cc00f03a7881da54340a3c3e85ecc295cc04a01b38c1ea5434020f69dbacd295cc04a01b38c1ea54340",-112.65310304999998,39.28994281666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.8,6.4,-8.1,5.7  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c,d,0,0.5,mat='trim'); s.walls(a+2,b,c,d,0.5,4.4)
    s.roof_gable(a+2,b,c,d,4.4,7.4,axis='u',over=0.45)
    # identity: openings/features

    W(((a+2,c),(a+2,d)),[.5],1.2,0.5,3.3,'door'); W(((a+2,c),(a+2,d)),[.16,.84],0.95,1.4,3.7)
    for seg in [((a+2,d),(b,d)),((b,c),(a+2,c))]: W(seg,[.22,.5,.78],0.95,1.4,3.7)
    W(((b,c),(b,d)),[.5],1.7,0.5,3.3,'door')
    # materials/refinement

    s.roof_gable(a-0.2,a+2.4,c+2,d-2,3.8,5.2,axis='u',over=0.3)
    for v in (c+2.6,d-2.6): s.column(a+0.3,v,0.5,3.8,0.12)
    s.band(a+2,b,c,d,4.1,4.4,off=0.13)
    s.steps(((a+2,c),(a+2,d)),0.5,w=1.8,top=0.5,n=3)
    # Stage 5: Queen Anne porch columns/brackets, cornice returns, 3-window sides, rear doors
    for v in (c+2.45,c+4.6,d-4.6,d-2.45): s.column(a+0.25,v,0.5,3.8,0.14)
    s.brackets(((a+0.05,c+2.4),(a+0.05,d-2.4)),3.75,n=10)
    s.rail(((a+0.25,c+2.45),(a+0.25,d-2.45)),0.5,1.4,n=10)
    s.box(a+1.65,a+2.35,c-0.25,d+0.25,4.35,4.85,mat='trim'); s.box(b-0.35,b+0.3,c-0.25,d+0.25,4.35,4.85,mat='trim')
    W(((a+2,c),(a+2,d)),[.5],1.05,3.35,3.85)  # transom
    for seg in [((a+2,d),(b,d)),((b,c),(a+2,c))]: W(seg,[.36,.64],0.92,1.4,3.7)
    W(((b,c),(b,d)),[.5],1.85,0.5,3.35,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m, ridge 7.4 from photos; Overture ML 4.0 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
