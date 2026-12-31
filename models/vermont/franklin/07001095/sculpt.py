#!/usr/bin/env python3
"""Billado Block (07001095), Enosburg, Franklin County, VT.
Evidence: Italianate flat-roof three-story 4x6-bay brick commercial block c.1885, granite foundation, stretcher-bond red brick (Section 7).
Evidence: Segmental 2/2 upper windows with hood moldings/keystones, stepped quoins, corbelled cornice and belt course.
Evidence: East cast-iron storefront with plate glass, recessed entries and Doric columns; Photos PDF placeholder.
Match: confident: footprint 5.3m, plan front projection matches storefront/attached store. Chosen 3e637668-80e3-427e-8260-6b3683712628 score 34.7 dist 5.3m.
Footprint problem: merged: footprint includes front projection/attached one-story store; main block + projection modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 72.7 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.50 HELD): cast-iron storefront with plate glass, Doric columns and recessed entries, stepped quoins, corbelled cornice, belt course, hood moldings."""
import sys
from pathlib import Path
REF="07001095"; NAME='Billado Block'; GERS="3e637668-80e3-427e-8260-6b3683712628"
ANG=72.7; EAVE=10.4; TOTAL=12.0
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-72.8044709625, 44.9099837125)
FOOTPRINTS=[
 {'gersId': '3e637668-80e3-427e-8260-6b3683712628', 'version': 1, 'outline': [[-72.8044274, 44.9100509], [-72.8045297, 44.9100733], [-72.8045914, 44.9099318], [-72.8044891, 44.9099094], [-72.8044692, 44.9099549], [-72.8044191, 44.9099439], [-72.8043958, 44.9099973], [-72.804446, 44.9100082], [-72.8044274, 44.9100509]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000067c00fbd7b3352c00299428c7c744640498a236a7d3352c03d3b2a487d7446402569ed6c7e3352c0934b2da578744640439fd9bf7c3352c057a945e977744640ea28626c7c3352c0e02af46679744640c7b13f9a7b3352c0ecd8ad0a797446408b8285387b3352c06279a1ca7a7446407959130b7c3352c0c10b11267b74464067c00fbd7b3352c00299428c7c744640",-72.8044709625,44.9099837125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-8.3,8.1,-1.1,7.4,0,10.4)
    s.box(-8.3,8.1,-1.1,7.4,10.4,10.9,mat='roof')
    s.walls(-3.0,3.2,-5.2,-1.1,0,3.8)
    s.box(-3.0,3.2,-5.2,-1.1,3.8,4.2,mat='roof')
    W(((-8.3,-1.1),(8.1,-1.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.4,'arch')
    W(((8.1,7.4),(-8.3,7.4)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.4,'arch')
    W(((-8.3,7.4),(-8.3,-1.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.0,6.4,'arch')
    W(((8.1,-1.1),(8.1,7.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.0,6.4,'arch')
    W(((-8.3,-1.1),(8.1,-1.1)),[0.125, 0.375, 0.625, 0.875],1.05,7.6,10.0,'arch')
    W(((8.1,7.4),(-8.3,7.4)),[0.125, 0.375, 0.625, 0.875],1.05,7.6,10.0,'arch')
    W(((-8.3,7.4),(-8.3,-1.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,7.6,10.0,'arch')
    W(((8.1,-1.1),(8.1,7.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,7.6,10.0,'arch')
    W(((-3.0,-5.2),(3.2,-5.2)),[0.25, 0.75],1.05,0.6,3.3,'arch')
    W(((3.2,-1.1),(-3.0,-1.1)),[0.25, 0.75],1.05,0.6,3.3,'arch')
    W(((-3.0,-1.1),(-3.0,-5.2)),[0.5],1.05,0.6,3.3,'arch')
    W(((3.2,-5.2),(3.2,-1.1)),[0.5],1.05,0.6,3.3,'arch')
    s.win(((-8.3,-1.1),(8.1,-1.1)),0.32,1.25,0.25,2.85,'door')
    for t in (0.14,0.38,0.62,0.86): s.win(((-8.3,-1.1),(8.1,-1.1)),t,2.3,0.5,3.5)
    s.win(((-8.3,-1.1),(8.1,-1.1)),0.68,1.5,0.3,3.5,'door'); s.band(-8.3,8.1,-1.1,7.4,3.65,4.0,mat='trim',off=0.1)
    s.band(-8.3,8.1,-1.1,7.4,10.0,10.55,mat='trim',off=0.12); s.chimney(-6,5,10.6,12.0,w=0.7,mat='wall')
    # east cast-iron storefront on the front projection: plate glass + Doric columns
    for t in (0.2,0.5,0.8): s.win(((-3.0,-5.2),(3.2,-5.2)),t,1.7,0.45,3.35)
    for u in (-2.85,-1.0,0.85,2.7):
        s.column(u,-5.42,0,3.55,r=0.15)
    s.box(-3.25,3.45,-5.55,-5.05,3.55,3.95,mat='trim')  # storefront entablature
    s.win(((-3.0,-5.2),(3.2,-5.2)),0.5,1.35,0.2,3.3,'door')  # recessed entry
    s.band(-8.3,8.1,-1.1,7.4,0,0.7,mat='roof',off=0.06)  # granite foundation
    s.band(-8.3,8.1,-1.1,7.4,9.7,10.02,mat='wall',off=0.11)  # corbelled cornice, lower step
    for u,v in ((-8.3,-1.1),(8.1,-1.1),(-8.3,7.4),(8.1,7.4)):  # stepped quoins
        for k in range(8): s.box(u-0.36,u+0.36,v-0.36,v+0.36,0.5+k*1.2,1.05+k*1.2,mat='trim')
    for u in (-6.2,-2.1,2.0,6.1):  # hood moldings + keystones, front upper windows
        for h in (6.48,10.08):
            s.box(u-0.72,u+0.72,-1.34,-1.06,h,h+0.24,mat='trim'); s.box(u-0.14,u+0.14,-1.38,-1.04,h,h+0.42,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.4m/flat 10.9m three stories; Overture height 8.2m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
