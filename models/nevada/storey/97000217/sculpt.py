#!/usr/bin/env python3
"""Piper's Opera House (97000217), 1, 3, and 5 N. B St., Virginia City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1885 opera house incorporating 1862 two-story arched masonry office, rectangular 50x125ft staggered three-story into slope, stone foundation masonry facade wood side/rear clipped gable roof, primary B St facade six-part arched masonry arcade + wood addition cast-iron pilasters Egyptian Revival lotus capitals wood arch north end, second story six masonry arched 4/4 windows divided transoms, wood addition two rectangular windows bracketed lintels, third level rear three windows signage below clipped gable, shiplap sides board-batten rear, three 6/6 second-level side windows fire doors, originally buff/white later gray/white red doors. Photo 1 viewed.
MATCH: score114.3 name-sim0.97 point-in-footprint; Stage-5: footprint 17.3x45.7m includes full complex/slope extent vs text 50x125ft (15.2x38.1m); model shrunk to 15.4x38.6m anchored at B-St front line (v=22.6, rear pulled to v=-16.0), auditorium recolored gray/buff shiplap, clipped gable, side windows respaced on auditorium only. Same GERS rejected for Piper-Beebe 93000684. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.4m at -106.0deg, v depth 38.6m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000217"; NAME="Piper's Opera House"; GERS="c2954d54-383c-43ca-a0d1-788bbb862553"
ANG=-106.0; EAVE=7.6; TOTAL=11.6; W=15.4; D=38.6
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="ashlar"  # accent=dark glass
ANCHOR=(-119.650416675,39.31109255)
FOOTPRINTS=[
 {'gersId': 'c2954d54-383c-43ca-a0d1-788bbb862553', 'version': 4, 'outline': [[-119.6501889, 39.3109612], [-119.6501337, 39.3111117], [-119.6506444, 39.3112239], [-119.6506997, 39.3110734], [-119.6501889, 39.3109612]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000396ee7b19ce95dc097299c93cda74340c2e160ca9be95dc094731882d2a74340d6d46828a4e95dc0e61d4c2fd6a7434017c15a10a5e95dc0e8d3cf40d1a74340396ee7b19ce95dc097299c93cda74340",-119.650416675,39.31109255)
T,_th=uv_transform(ANG)
W2=W/2; V0,V1=-16.0,22.6; VF=12.6  # auditorium V0..VF, masonry front VF..V1
F=((-W2,V1),(W2,V1)); Bk=((W2,V0),(-W2,V0)); Lf=((-W2,V0),(-W2,VF)); Rt=((W2,VF),(W2,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def pt(u,v,h):
        x,y=s.T(u,v); return [x,h,-y]
    # Stage 5 (largest first): gray/buff shiplap auditorium (trim, not red
    # accent), plan shrunk toward 50x125ft, clipped gable, front roof fixed.
    s.walls(-W2,W2,V0,VF,0,9.6,mat='trim')  # auditorium, weathered gray/buff shiplap
    # Clipped gable: full slopes between clip lines, sloped clip ends
    for a,b,c,d in [((W2,-13.5,9.6),(W2,10.5,9.6),(0,10.5,TOTAL),(0,-13.5,TOTAL)),
                    ((-W2,10.5,9.6),(-W2,-13.5,9.6),(0,-13.5,TOTAL),(0,10.5,TOTAL))]:
        s.B.roof_quad('roof',(s.T(a[0],a[1]),a[2]),(s.T(b[0],b[1]),b[2]),(s.T(c[0],c[1]),c[2]),(s.T(d[0],d[1]),d[2]))
    for vend,vclip in ((VF,10.5),(V0,-13.5)):
        s.B.g.triangle('roof',pt(-W2,vend,9.6),pt(W2,vend,9.6),pt(0,vclip,TOTAL))
        s.B.g.triangle('trim',pt(-W2,vend,9.55),pt(0,vclip,TOTAL-0.05),pt(W2,vend,9.55))
    s.walls(-W2,W2,VF,V1,0,EAVE)  # 1862 masonry front block
    s.box(-W2-0.25,W2+0.25,VF-0.2,V1+0.25,EAVE,7.9,mat='roof')  # low front-block roof/cornice cap
    s.band(-W2,W2,VF,V1,7.25,7.6,mat='trim',off=0.1)
    # Six-part arcade + six upper windows, regular rhythm; pilasters+capitals
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(F,t,1.45,0.2,3.4,'arch'); s.win(F,t,1.1,4.5,7.1,'arch')
    for u in (-6.9,-4.35,-1.8,0.75,3.3,5.85,7.35):
        s.column(u,V1+0.18,0.2,3.55,0.14,mat='trim')
        s.box(u-0.3,u+0.3,V1+0.02,V1+0.34,3.35,3.62,mat='trim')  # flared capital (Egyptian Revival approx.)
    # Side windows respaced on auditorium depth only; fire doors below
    for seg in (Lf,Rt):
        for v in (-10.0,-2.0,6.0):
            t=(v-V0)/(VF-V0) if seg is Lf else 1-(v-V0)/(VF-V0)
            s.win(seg,t,1.0,5.2,7.8)
        for v in (-6.0,2.0):
            t=(v-V0)/(VF-V0) if seg is Lf else 1-(v-V0)/(VF-V0)
            s.win(seg,t,1.0,0.2,3.2,'door')
    # Wood addition north end (-u side, near front): arch + two rect windows
    s.win(((-W2,VF),(-W2,V1)),0.25,1.1,0.2,3.4,'arch')
    s.win(((-W2,VF),(-W2,V1)),0.45,0.9,4.6,6.8); s.win(((-W2,VF),(-W2,V1)),0.75,0.9,4.6,6.8)
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.0,5.2,7.8)
    s.box(-4.2,4.2,VF+0.05,VF+0.28,10.15,10.75,mat='trim')  # signage board below clipped gable (lettering not modelled)
    s.chimney(3.5,V0+3.5,10.4,12.0,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
