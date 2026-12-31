#!/usr/bin/env python3
"""Golconda School (Jct. of Morrison and Fourth Sts., Golconda).
Evidence: Golconda School (1888, rear wing 1929), Morrison/Fourth Sts, Golconda. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed. One-story wood-frame vernacular, bevel-board siding, wood-shingle roofs, oriented N-S entrance north, three masses: square entry porch flanked shed additions, intermediate hipped roof flared eaves transitioning to stepped-back belfry tower (hipped roof+pole, paired 2/2 windows north with curved head trim, fish-scale shingles above/sides, segmental-arch infilled side openings), central roughly square block parallel double-gable roof two classrooms joined by linking cross gable, lower gable rear addition, two brick chimneys, 2/2 double-hung windows. Concrete-block fire-storage building SE lot NOT modelled.
MATCH: REASSIGNED by name/size: nearest ML rectangle 61942a41 (145 m2, 23.2 m, score 46.8) rejected as too small/single-mass for three-mass school+belfry; chosen 9ee3248b named 'Golconda School' (409 m2, 218.4 m N, name-sim score 25) T-shaped N-S outline converging with entry+central+rear masses; NRHP point appears offset south to Morrison/Fourth corner. Anchor unverified, identity flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001651"; NAME="Golconda School"; GERS="9ee3248b-79a0-4452-95cb-c8b8a05b9c36"
ANG=0; EAVE=4.6; TOTAL=12.0
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-117.48906055833334, 40.95469525833334)
FOOTPRINTS=[
 {'gersId': '9ee3248b-79a0-4452-95cb-c8b8a05b9c36', 'version': 1, 'outline': [[-117.4891076, 40.9547759], [-117.489168, 40.9547837], [-117.4891938, 40.9546691], [-117.4891186, 40.9546594], [-117.4891448, 40.9545429], [-117.4890551, 40.9545314], [-117.4890287, 40.9546484], [-117.4889456, 40.9546377], [-117.4889211, 40.9547466], [-117.4889752, 40.9547535], [-117.4889673, 40.9547887], [-117.4891009, 40.9548058], [-117.4891076, 40.9547759]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000678ef6894d5f5dc026c1c018367a4440fc8f4c874e5f5dc07f202f5a367a4440fb1983f34e5f5dc03980d998327a444061b719b84d5f5dc0d4e87a47327a44408bc0fd254e5f5dc0831035762e7a44404a1cc3ad4c5f5dc0a700bd152e7a44408c53083f4c5f5dc0e19634eb317a44407a617ce24a5f5dc0ab837291317a4440c2b4b97b4a5f5dc0cd7bf722357a44408623a35e4b5f5dc0eb1ed95c357a44400f94803d4b5f5dc0918b2084367a44406d7cdc6d4d5f5dc0fc839213377a4440678ef6894d5f5dc026c1c018367a4440",-117.48906055833334,40.95469525833334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-10,10,-17,12,0,0.5,mat='trim')
    s.walls(-4,4,7,12,0.5,4.0)  # entry porch block north
    s.roof_hip(-4,4,7,12,4.0,5.6,2.4,over=0.55)
    s.walls(-10,-4,6,11,0.5,3.4); s.roof_shed_u(-10,-4,6,11,3.4,4.1,over=0.35)  # west shed addition
    s.walls(4,10,6,11,0.5,3.4); s.roof_shed_u(4,10,6,11,4.1,3.4,over=0.35)  # east shed addition
    s.walls(-9,9,-6,7,0.5,4.6)  # central square block
    s.roof_gable(-9,0,-6,7,4.6,7.2,axis='v',over=0.5); s.roof_gable(0,9,-6,7,4.6,7.2,axis='v',over=0.5)  # parallel double gable
    s.walls(-5,5,-17,-6,0.5,3.9)  # rear addition south
    s.roof_gable(-5,5,-17,-6,3.9,6.0,axis='v',over=0.5)
    W((-4,12),(4,12),[0.5],1.7,0.55,3.4,'door')
    W((-10,11),(-4,11),[0.5],1.1,1.3,3.0); W((4,11),(10,11),[0.5],1.1,1.3,3.0)
    W((-9,7),(-9,-6),[0.22,0.5,0.78],1.1,1.4,3.8); W((9,-6),(9,7),[0.22,0.5,0.78],1.1,1.4,3.8)
    W((-5,-6),(-5,-17),[0.3,0.65],1.05,1.3,3.3); W((5,-17),(5,-6),[0.3,0.65],1.05,1.3,3.3)
    W((-5,-17),(5,-17),[0.5],1.1,1.3,3.3)
    s.box(-2.1,2.1,7.4,11.6,5.3,8.6,mat='wall')  # belfry tower
    s.roof_hip(-2.1,2.1,7.4,11.6,8.6,10.5,1.5,over=0.4)
    W((-2.1,11.6),(2.1,11.6),[0.32,0.68],0.85,6.1,8.2)  # paired belfry windows
    W((-2.1,11.6),(-2.1,7.4),[0.5],0.9,6.2,8.1,'arch'); W((2.1,7.4),(2.1,11.6),[0.5],0.9,6.2,8.1,'arch')
    s.box(-0.09,0.09,9.4,9.6,10.5,12.0,mat='accent')  # belfry pole
    s.chimney(0,0,6.8,8.2,0.75,mat='accent'); s.chimney(0,-16,5.6,7.0,0.7,mat='accent')
    s.steps(((-4,12),(4,12)),0.5,w=2.2,top=0.5,n=3)
    s.band(-9,9,-6,7,4.35,4.6,mat='trim',off=0.06)
    # stage-5: strengthen entry porch, belfry fishscale/paired lights, shed doors
    for u in (-3.4,-1.15,1.15,3.4): s.column(u,11.65,0.5,4.0,0.16); s.box(u-0.24,u+0.24,11.45,11.85,3.78,4.02,mat='trim')
    s.box(-4.35,4.35,11.45,12.05,3.95,4.25,mat='trim')  # porch entablature
    s.band(-2.1,2.1,7.4,11.6,7.55,8.6,mat='trim',off=0.05)  # belfry fishscale band
    s.band(-2.1,2.1,7.4,11.6,5.3,5.75,mat='trim',off=0.06)
    W((-10,11),(-4,11),[0.82],0.95,0.55,2.9,'door'); W((4,11),(10,11),[0.18],0.95,0.55,2.9,'door')
    for u in (-9,9): s.box(u-0.14,u+0.14,6.8,7.15,0.5,4.6,mat='trim')  # corner boards
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6/ridge 7.2, belfry top 10.8 m from Photos 1-4 proportion (tallest structure in town); no Overture height on named footprint.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
