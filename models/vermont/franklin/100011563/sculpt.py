#!/usr/bin/env python3
"""H.H. Mower General Store (100011563), Sheldon, Franklin County, VT.
Evidence: Substitute sources: rebuilt early 1930s after 1932 fire; general store + post office first floor, open hall second, town clerk basement.
Evidence: Now Sheldon Historical Society Museum; footprint named Sheldon Historical Society, rectangle 13.4x9.8m.
Evidence: Messenger describes yellow building and restored storefront under later board facade; NPS Text/Photos placeholders.
Match: confident: point-in named Sheldon Historical Society footprint. Chosen af2d4bf0-6b78-4684-86d3-5296235b27e2 score 90.0 dist 0.0m.
Footprint problem: none material for rectangle; storefront rhythm inferred from substitute description
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 12.2 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.60 HELD): yellow clapboard, restored storefront with two display windows and board-facade sign band, regular second-story hall windows, store/post-office entries."""
import sys
from pathlib import Path
REF="100011563"; NAME='H.H. Mower General Store'; GERS="af2d4bf0-6b78-4684-86d3-5296235b27e2"
ANG=12.2; EAVE=6.4; TOTAL=10.0
WALL=[0.92, 0.72, 0.28, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.942330225, 44.881545450000004)
FOOTPRINTS=[
 {'gersId': 'af2d4bf0-6b78-4684-86d3-5296235b27e2', 'version': 1, 'outline': [[-72.9422608, 44.8816014], [-72.9424261, 44.881576], [-72.9423996, 44.8814895], [-72.9422344, 44.8815149], [-72.9422608, 44.8816014]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000061133e004e3c52c0cd8d8e50d870464066998fb5503c52c021787c7bd7704640dd706946503c52c03a22dfa5d4704640a34a83914d3c52c0e637f17ad570464061133e004e3c52c0cd8d8e50d8704640",-72.942330225,44.881545450000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-6.7,6.7,-4.9,4.9,0,6.4)
    s.roof_gable(-6.7,6.7,-4.9,4.9,6.4,9.2,axis='v')
    W(((-6.7,-4.9),(6.7,-4.9)),[0.167, 0.5, 0.833],1.25,1.0,3.3,'rect')
    W(((6.7,4.9),(-6.7,4.9)),[0.167, 0.5, 0.833],1.25,1.0,3.3,'rect')
    W(((-6.7,4.9),(-6.7,-4.9)),[0.125, 0.375, 0.625, 0.875],1.25,1.0,3.3,'rect')
    W(((6.7,-4.9),(6.7,4.9)),[0.125, 0.375, 0.625, 0.875],1.25,1.0,3.3,'rect')
    W(((-6.7,-4.9),(6.7,-4.9)),[0.167, 0.5, 0.833],1.25,4.5,6.1,'rect')
    W(((6.7,4.9),(-6.7,4.9)),[0.167, 0.5, 0.833],1.25,4.5,6.1,'rect')
    W(((-6.7,4.9),(-6.7,-4.9)),[0.125, 0.375, 0.625, 0.875],1.25,4.5,6.1,'rect')
    W(((6.7,-4.9),(6.7,4.9)),[0.125, 0.375, 0.625, 0.875],1.25,4.5,6.1,'rect')
    # restored storefront under board facade: display windows, centre door, sign band
    for t in (0.2,0.8): s.win(((-6.7,-4.9),(6.7,-4.9)),t,3.1,0.55,3.35)
    for u in (-5.9,-2.6,2.6,5.9): s.box(u-0.12,u+0.12,-5.06,-4.82,0,3.5,mat='trim')  # storefront piers/mullions
    s.win(((-6.7,-4.9),(6.7,-4.9)),0.5,1.5,0.2,3.35,'door')
    s.box(-6.9,6.9,-5.3,-4.88,3.5,4.25,mat='trim')  # board facade / sign band
    s.steps(((-6.7,-4.9),(6.7,-4.9)),0.5,w=1.9,top=0.45,n=2)
    s.win(((6.7,-4.9),(6.7,4.9)),0.24,1.25,0.25,2.85,'door')  # post-office side entry
    s.band(-6.7,6.7,-4.9,4.9,6.05,6.4,mat='trim',off=0.09); s.chimney(3.5,0,8.4,10.0,w=0.65,mat='wall')
    for t in (0.14,0.38,0.62,0.86):  # regular second-story hall windows, front
        s.win(((-6.7,-4.9),(6.7,-4.9)),t,1.15,4.55,6.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.2m two-story store/hall; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
