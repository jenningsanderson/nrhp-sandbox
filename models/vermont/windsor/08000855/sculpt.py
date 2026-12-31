#!/usr/bin/env python3
"""Pollard Block (08000855), Cavendish, Windsor County, VT.
Evidence: 1895 three-story 4x8-bay Italianate wood-frame commercial block, cream clapboard, deep-red trim, flat roof, storefront facade + bracketed awning (Section 7).
Evidence: Mansard-roofed four-story elevator tower at southeast corner projecting from south wall; dentiled frieze, bracketed cornice, paneled corner pilasters.
Evidence: Large two-story 1990s ell south, flat roof, compatible clapboard. Photos PDF placeholder; text only.
Match: confident (named, point-in-footprint, score 115). Chosen b36131eb-c42d-4322-aad8-f92f25468a13 score 115.0 dist 0.0m.
Footprint problem: footprint merges main block + ell + tower; modelled as sub-blocks, Overture height 3.1m is ML error ignored
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 41.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="08000855"; NAME='Pollard Block'; GERS="b36131eb-c42d-4322-aad8-f92f25468a13"
ANG=41.1; EAVE=10.2; TOTAL=10.6
WALL=[0.9, 0.85, 0.72]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.45, 0.16, 0.14]; TEXTURE="clapboard"
ANCHOR=(-72.63802904166667, 43.38260771666666)
FOOTPRINTS=[
 {'gersId': 'b36131eb-c42d-4322-aad8-f92f25468a13', 'version': 2, 'outline': [[-72.6380852, 43.3827665], [-72.6383191, 43.3826171], [-72.638241, 43.3825526], [-72.6381369, 43.3826191], [-72.6379998, 43.3825056], [-72.6379365, 43.3825461], [-72.6379248, 43.3825365], [-72.6378797, 43.3825653], [-72.6379019, 43.3825837], [-72.6378891, 43.3825919], [-72.6380215, 43.3827014], [-72.638013, 43.3827068], [-72.6380852, 43.3827665]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000f2834e63d62852c090c01f7efeb0454061ba5a38da2852c0f7b1dd98f9b04540d87dc7f0d82852c0f8ffcc7bf7b04540bcf7263cd72852c098a9a4a9f9b04540b1f61cfdd42852c0b84489f1f5b045402e1b9df3d32852c02e5b4645f7b04540ab538ac2d32852c05e83bef4f6b0454011926005d32852c0cf0a56e6f7b045409aa37d62d32852c0c8bdaf80f8b0454064becd2cd32852c0751b79c5f8b0454045292158d52852c01491065cfcb04540105b7a34d52852c079fa5289fcb04540f2834e63d62852c090c01f7efeb04540",-72.63802904166667,43.38260771666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat='roof')
    # stage-1 massing/footprint lock
    s.walls(-17.0,8.2,6.7,16.2,0,10.2)
    s.box(-17.0,8.2,6.7,16.2,10.2,10.6,mat='roof')
    s.walls(-5.6,7.4,-11.5,6.7,0,6.4)
    s.box(-5.6,7.4,-11.5,6.7,6.4,6.8,mat='roof')
    # stage-2 identity/openings
    W(((-17.0,6.7),(8.2,6.7)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,0.6,3.4)
    W(((8.2,16.2),(-17.0,16.2)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,0.6,3.4)
    W(((-17.0,16.2),(-17.0,6.7)),[0.125, 0.375, 0.625, 0.875],1.05,0.6,3.4)
    W(((8.2,6.7),(8.2,16.2)),[0.125, 0.375, 0.625, 0.875],1.05,0.6,3.4)
    W(((-17.0,6.7),(8.2,6.7)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.2,6.4)
    W(((8.2,16.2),(-17.0,16.2)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,4.2,6.4)
    W(((-17.0,16.2),(-17.0,6.7)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((8.2,6.7),(8.2,16.2)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.4)
    W(((-17.0,6.7),(8.2,6.7)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,7.4,9.6)
    W(((8.2,16.2),(-17.0,16.2)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,7.4,9.6)
    W(((-17.0,16.2),(-17.0,6.7)),[0.125, 0.375, 0.625, 0.875],1.05,7.4,9.6)
    W(((8.2,6.7),(8.2,16.2)),[0.125, 0.375, 0.625, 0.875],1.05,7.4,9.6)
    W(((-5.6,-11.5),(7.4,-11.5)),[0.125, 0.375, 0.625, 0.875],1.05,0.8,3.0)
    W(((7.4,6.7),(-5.6,6.7)),[0.125, 0.375, 0.625, 0.875],1.05,0.8,3.0)
    W(((-5.6,6.7),(-5.6,-11.5)),[0.167, 0.5, 0.833],1.05,0.8,3.0)
    W(((7.4,-11.5),(7.4,6.7)),[0.167, 0.5, 0.833],1.05,0.8,3.0)
    W(((-5.6,-11.5),(7.4,-11.5)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,6.0)
    W(((7.4,6.7),(-5.6,6.7)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,6.0)
    W(((-5.6,6.7),(-5.6,-11.5)),[0.167, 0.5, 0.833],1.05,3.8,6.0)
    W(((7.4,-11.5),(7.4,6.7)),[0.167, 0.5, 0.833],1.05,3.8,6.0)
    s.win(((-17.0,16.2),(-17.0,6.7)),0.5,1.25,0.25,2.85,'door')
    s.box(5.6,8.4,-11.9,-7.1,0,12.8,mat='wall'); s.roof_hip(5.6,8.4,-11.9,-7.1,12.8,15.4,1.15)
    for t in (0.2,0.4,0.6,0.8): s.win(((-17.0,16.2),(-17.0,6.7)),t,2.2,0.3,3.4,'door')
    # stage-3 materials/refinement
    s.band(-17.0,8.2,6.7,16.2,9.6,10.2,mat='accent',off=0.14); s.band(-17.0,8.2,6.7,16.2,6.7,7.1,mat='accent',off=0.1)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: mansard elevator tower, storefront/awning/dentils/pilasters, ell detail
    s.band(5.6,8.4,-11.9,-7.1,12.35,12.8,mat='accent',off=0.14)  # tower crown
    for h0 in (1.2,4.6,8.0,10.6):
        s.win(((5.6,-11.9),(8.4,-11.9)),0.5,1.0,h0,h0+1.9,'arch')
        s.win(((8.4,-11.9),(8.4,-7.1)),0.5,1.0,h0,h0+1.9,'arch')
    s.roof_shed_u(-18.35,-16.85,6.6,16.3,3.5,4.0)  # bracketed storefront awning
    s.brackets(((-17.95,7.0),(-17.95,15.9)),3.55,n=10)
    for v in (6.9,9.3,11.65,14.0,16.0):  # paneled corner/bay pilasters
        s.box(-17.28,-17.0,v-0.28,v+0.28,0,10.2,mat='trim')
        s.box(-17.34,-17.0,v-0.36,v+0.36,9.55,10.2,mat='accent')
    for i in range(24):  # dentiled frieze under the cornice
        v=7.0+i*0.39; s.box(-17.3,-17.0,v,v+0.2,9.15,9.5,mat='trim')
    for t in (0.2,0.4,0.6,0.8):  # storefront plate glass + transoms
        s.win(((-17.0,16.2),(-17.0,6.7)),t,2.3,0.35,3.35,mat='roof')
    s.roof_shed_v(-5.6,7.4,-12.6,-11.4,3.1,3.55)  # ell awning
    for u in (-4,0,4): s.column(u,-12.4,0,3.1,r=0.1)
    for t in (0.2,0.5,0.8): s.win(((-5.6,-11.5),(7.4,-11.5)),t,2.4,0.4,2.9,mat='roof')
    s.band(-5.6,7.4,-11.5,6.7,6.05,6.4,mat='accent',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2m flat from 3 stories, tower 14.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
