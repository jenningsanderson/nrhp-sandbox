#!/usr/bin/env python3
"""Puppy Creek Plantation (76001329), NW of Rockfish on SR 1409, Rockfish.
Evidence: NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NARA nomination text read via catalog.archives.gov search extract, no photos viewed. McGregor-Lamont House, ca.1821 two-story frame Federal house, four bays wide x two bays deep (nomination text; secondary summaries say three-bay - nomination followed), plain weatherboard, gable roof with composition shingles, high brick pier foundation infilled with cinder block, exterior end brick chimneys 1-to-5 common bond with single stepped shoulder and molded cap, one-story shed porch across main (south) facade, corresponding rear shed section, twentieth-century one-story rear ell; main facade two entrances (six-panel doors, molded mitered surrounds) with 6/9 sash window on each side of the doors, flush sheathing under porch, identical windows upper main facade/rear and flanking chimneys at first story, NO second-level end windows, boxed eaves with molded cornices, tapered beaded rake boards, porch on chamfered posts with slim rectangular baluster railing and center-bay entrance. Wall color not in extract - pale weatherboard is inference.
MATCH: score 34.8 (>=34) margin 34.8 over next candidates, dist 5.2m, area 339.4m2 including porch/rear shed/ell footprint extents; identity by proximity + house-scale footprint, no name/address corroboration in Overture - flagged. Chosen GERS 49d1a164-7aab-428c-bdfc-27f5d0482883 v4, score 34.8, dist 5.2m, area 339.4m2, margin 34.8. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, dimensions explicit in build() from footprint extents + evidence.
No procedural generator; individual specification."""
import math, sys
from pathlib import Path
REF="76001329"; NAME="Puppy Creek Plantation"; GERS="49d1a164-7aab-428c-bdfc-27f5d0482883"
ANG=0; EAVE=6.4; TOTAL=8.8
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.42, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-79.12902725000001, 35.02111123)
FOOTPRINTS=[{'gersId': '49d1a164-7aab-428c-bdfc-27f5d0482883', 'version': 4, 'outline': [[-79.1289744, 35.0210229], [-79.1289706, 35.0210897], [-79.1288796, 35.0210862], [-79.1288731, 35.0212002], [-79.1290755, 35.021208], [-79.1290788, 35.021151], [-79.1291216, 35.0211526], [-79.1291253, 35.021088], [-79.1290851, 35.0210864], [-79.1290885, 35.0210273], [-79.1289744, 35.0210229]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005c81d71d41c853c0c9fbdde0b08241405049e70d41c853c027e43911b3824140c8c738903fc853c0ceb2ddf3b28241406375f5743fc853c097d52ab0b6824140c0cde2c542c853c0f03499f1b6824140d826bad342c853c08ca37213b5824140434d3e8743c853c0d99cde20b58241408425c39643c853c0452bf702b3824140a8b926ee42c853c0f8318bf5b28241408a7269fc42c853c05ee9c605b18241405c81d71d41c853c0c9fbdde0b0824140",-79.12902725000001,35.02111123)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage1 massing: two-story main block, south porch zone, rear shed + east 1-story ell in footprint
    s.walls(-8.8,5.2,-6,4.6,0,EAVE)
    s.walls(5.2,14,-2.8,10,0,3.6,mat='wall')  # twentieth-century rear ell
    s.roof_gable(-8.8,5.2,-6,4.6,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_hip(5.2,14,-2.8,10,3.6,5.0,2.2,over=0.3)
    s.roof_shed_v(-8.8,5.2,-9.8,-6,3.15,3.85)  # front shed porch roof
    s.roof_shed_v(-8.8,5.2,4.6,7.6,3.85,3.15)  # rear shed section roof (approx. in footprint)
    s.walls(-8.8,5.2,4.6,7.6,0,3.15,sides='NEW')
    # STAGE2
    F=((-8.8,-6),(5.2,-6))
    for i,t in enumerate((0.125,0.375,0.625,0.875)):
        s.win(F,t,1.15,3.85,5.95)  # upper four bays
        if i in (1,2): s.win(F,t,1.05,0.95,3.25,'door')  # two entrances
        else: s.win(F,t,1.15,1.25,3.35)  # 6/9 sash beside doors
    for u in (-8.8,5.2):
        seg=((u,4.6),(u,-6)) if u<0 else ((u,-6),(u,4.6))
        for t in (0.27,0.73):
            s.win(seg,t,1.1,1.25,3.35)  # first-story windows flanking chimneys; no second-level end windows
    RB=((5.2,7.6),(-8.8,7.6))
    for t in (0.2,0.5,0.8): s.win(RB,t,1.05,1.2,2.85)
    EF=((14,-2.8),(14,10)); ES=((14,-2.8),(5.2,-2.8))
    for t in (0.25,0.55,0.85): s.win(EF,t,1.05,1.15,2.95)
    for t in (0.3,0.7): s.win(ES,t,1.05,1.15,2.95)
    # STAGE3
    s.band(-8.8,5.2,-6,4.6,0,0.95,mat='accent',off=0.08)  # high brick pier foundation, infilled
    s.band(-8.8,5.2,-6,4.6,6.05,6.42,mat='trim',off=0.12)  # boxed eave / molded cornice
    for u in (-8.45,-4.9,-1.8,1.8,4.85): s.box(u-0.11,u+0.11,-9.75,-9.53,0.55,3.15,mat='trim')  # chamfered porch posts
    s.box(-8.8,5.2,-9.85,-9.45,0,0.55,mat='trim')
    s.rail(((-8.45,-9.64),(-0.9,-9.64)),0.55,1.35,n=14); s.rail(((0.9,-9.64),(4.85,-9.64)),0.55,1.35,n=8)
    s.steps(((-0.9,-9.85),(0.9,-9.85)),0.5,w=1.8,top=0.55,n=3)
    for u in (-9.25,5.65):  # exterior end brick chimneys, stepped shoulder + cap
        s.box(u-0.45,u+0.45,-1.15,0.15,0,7.6,mat='accent')
        s.box(u-0.34,u+0.34,-0.95,-0.05,7.6,9.35,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m inferred from two stories on high pier foundation; ridge 8.8m inferred gable; Overture height 3.40m inconsistent, not used.",photo_credit="NRHP nomination substitute text (NC HPO/NARA; NPS PDF not digitized, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
