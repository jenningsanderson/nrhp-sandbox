#!/usr/bin/env python3
"""Dimond Hill Farm (07000155), 314 Hopkinton Rd., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
1892 2.5-story side-gable 5x3-bay clapboard house, rear ell, central entry porch with 2.5-story pedimented pavilion, 2/2 sash, 2 ridge chimneys, east angular bay; attached 50ft 1-story gable shed; 1882 90x40ft gable-front bank barn, metal roof, square ventilator. Photo 1 (looking NW) viewed: barn center, house left, shed right.
MATCH: REJECTED top candidates 020554b0/5fa20d97 (178/182m2, polygon-overlap only in 112-acre farm parcel, isolated houses NE). REASSIGNED 57951f59 722m2 merged complex: barn sub-block 13.9x28.5m = 40x90ft barn exactly, house+shed west. identity_held assumptive (merged footprint, dist 179m from NRHP point, inside NRHP polygon).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -13deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000155"; NAME="Dimond Hill Farm"; GERS="57951f59-2bbd-49f7-98ff-a08316a78fd6"
ANG=-13; EAVE=7.0; TOTAL=10.5
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.3, 0.3, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.617502950,43.191091150)
FOOTPRINTS=[{'gersId': '57951f59-2bbd-49f7-98ff-a08316a78fd6', 'version': 4, 'outline': [[-71.6176115, 43.1909546], [-71.6175866, 43.1910354], [-71.617243, 43.1909791], [-71.6171655, 43.1912304], [-71.6173315, 43.1912576], [-71.6173848, 43.1910845], [-71.6174538, 43.1910958], [-71.6174343, 43.1911591], [-71.6175109, 43.1911716], [-71.6175327, 43.1911009], [-71.6176425, 43.1911189], [-71.6176637, 43.19105], [-71.6177275, 43.1910604], [-71.617753, 43.1909778], [-71.6176115, 43.1909546]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000008b8862f286e751c0a802493371984540a95cf28986e751c06bb015d973984540d6abc8e880e751c0195cce00729845400caeb9a37fe751c02100dd3c7a9845409ad2fa5b82e751c0448e08217b9845400a43893b83e751c0e222f774759845409f72f15c84e751c094b3c1d3759845406f7b270b84e751c0996ac1e6779845401b1b704c85e751c045f69c4f789845407aaddfa785e751c03bde89fe75984540a987687487e751c0e19288957698454049db53cd87e751c04df38e5374984540c095ecd888e751c0c4c7ccaa749845406000e14389e751c08aa1e6f5719845408b8862f286e751c0a802493371984540",-71.617502950,43.191091150)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-17.0,23.3,-7.4,21.2
F=((-17.0,-7.4),(-5.0,-7.4))  # Stage-5: five-bay front on house block only, not house+shed
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-17,-5,-7.4,5,0,7); s.roof_gable(-17,-5,-7.4,5,7,9.6,axis='u',over=0.35)
    s.walls(-5,9.4,-7.4,1.4,0,3.4); s.roof_gable(-5,9.4,-7.4,1.4,3.4,5.2,axis='u',over=0.3)
    s.walls(9.4,23.3,-7.3,21.2,0,7); s.roof_gable(9.4,23.3,-7.3,21.2,7,10.5,axis='v',over=0.35)
    for t in (0.12,0.3,0.7,0.88): s.win(F,t,0.9,1.2,3.1); s.win(F,t,0.9,4.2,6.1)
    s.win(F,0.5,1.4,0.4,3.0,'door'); s.win(F,0.5,1.0,4.2,6.1)
    for t in (0.2,0.45,0.7,0.9): s.win(((-5,-7.4),(9.4,-7.4)),t,0.9,1.1,2.6)
    s.win(((9.4,-7.3),(23.3,-7.3)),0.5,2.6,0.2,4.2,'door')
    for t in (0.25,0.75): s.win(((9.4,-7.3),(23.3,-7.3)),t,0.9,4.8,6.4)
    # Stage-5: central entry porch + full-depth 2.5-storey pedimented pavilion
    s.box(-12.7,-9.3,-9.3,-7.4,0,0.4,mat='trim')
    s.box(-12.7,-9.3,-9.3,-7.4,3.2,3.45,mat='trim')
    for u in (-12.4,-9.6): s.column(u,-9.0,0.4,3.2,0.1)
    s.walls(-12.6,-9.4,-8.7,-7.3,3.45,7.4)  # pavilion body, 1.4m deep (was 0.4 slab)
    s.roof_gable(-12.6,-9.4,-8.7,-7.3,7.4,8.9,axis='v',over=0.18)  # pediment
    s.win(((-12.6,-8.7),(-9.4,-8.7)),0.5,1.0,4.3,6.2); s.win(((-12.6,-8.7),(-9.4,-8.7)),0.5,0.8,6.5,7.25)
    # Stage-5: east angular bay at SE house corner, glazed front+sides, hip cap
    bay=[(-7.3,-7.4),(-5.0,-7.4),(-4.35,-8.25),(-5.15,-9.05),(-6.65,-9.05),(-7.45,-8.25)]
    s.prism(bay,0,6.3,mat='wall',cap='roof')
    s.win(((-6.65,-9.05),(-5.15,-9.05)),0.5,0.95,1.1,3.0); s.win(((-6.65,-9.05),(-5.15,-9.05)),0.5,0.95,4.1,6.0)
    s.win(((-7.45,-8.25),(-6.65,-9.05)),0.5,0.6,1.1,3.0); s.win(((-5.15,-9.05),(-4.35,-8.25)),0.5,0.6,1.1,3.0)
    s.win(((-7.45,-8.25),(-6.65,-9.05)),0.5,0.6,4.1,6.0); s.win(((-5.15,-9.05),(-4.35,-8.25)),0.5,0.6,4.1,6.0)
    s.chimney(-14.5,-1,8.5,10.4,0.8,mat='accent'); s.chimney(-7.5,-1,8.5,10.4,0.8,mat='accent')
    for seg in (((23.3,-7.3),(23.3,21.2)),((9.4,21.2),(9.4,-7.3))):
        for t in (0.18,0.38,0.58,0.78,0.92): s.win(seg,t,0.85,2.2,4.2)  # regular barn side openings
    for t in (0.25,0.5,0.75): s.win(((-5,1.4),(9.4,1.4)),t,0.9,1.1,2.6)  # shed rear windows
    s.box(15.2,17.5,5.8,8.1,10.1,11.9,mat='wall'); s.pyramid(16.35,6.95,1.45,1.45,11.9,13.0)  # enlarged centred ventilator
    s.column(16.35,6.95,13.0,13.9,0.035,mat='accent'); s.box(15.95,16.75,6.9,7.0,13.75,13.95,mat='accent')  # cow weathervane silhouette/arrow
    s.steps(F,0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.5m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
