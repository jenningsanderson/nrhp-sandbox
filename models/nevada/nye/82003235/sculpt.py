#!/usr/bin/env python3
"""McDonald, Irving, House (191 Booker, Tonopah).
Evidence: 1906 1.5-story cut/dressed stone, rectangular ~30x38ft with rear south addition, hipped asphalt roof bellcast at eaves, cross gable N-S with shiplap dormers/tall windows, hipped porch along north+east on box columns with wood deck/low railing, tall double-hung stone-facade windows, smaller casements in porch infill, rear west extension+garage (survey+photo facing north viewed).
MATCH: Top candidate 2.5m, score37.5, 96m2 vs documented ~106m2.
Frame u at 54.59 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -5.43..5.43 m, V -4.40..4.40 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003235"; NAME='McDonald, Irving, House'; GERS="507e9fd1-25a5-4dad-b8ac-3d9861a48c5e"
ANG=54.59; EAVE=4.6; TOTAL=7.4
U0,U1,V0,V1=-5.43,5.43,-4.40,4.40
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.74, 0.68, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-117.23264069999999, 38.065006350000004)
FOOTPRINTS=[
 {'gersId': '507e9fd1-25a5-4dad-b8ac-3d9861a48c5e', 'version': 4, 'outline': [[-117.2326461, 38.0650691], [-117.2327176, 38.0649894], [-117.2326353, 38.0649436], [-117.2325638, 38.0650233], [-117.2326461, 38.0650691]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000afc277ace34e5dc0763d2c2f54084340084d5cd8e44e5dc018cb9992510843404a592b7fe34e5dc0d10a671250084340f1ce4653e24e5dc02f7df9ae52084340afc277ace34e5dc0763d2c2f54084340",-117.23264069999999,38.065006350000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.8,over=0.45)
    #2
    W(F,[0.25,0.75],1.0,1.1,3.4); W(B,[0.3,0.7],1.0,1.1,3.4); W(L,[0.5],1.0,1.1,3.4); W(R,[0.5],1.0,1.1,3.4)
    s.roof_gable(-1.8,1.8,V0,V1,EAVE-0.4,TOTAL-0.3,axis='v',over=0.4)
    pass  # stage-5 cross-gable dormer fronts below
    s.box(U0-0.2,U1+0.2,V0-1.9,V0,0.2,0.45,mat='trim')
    for u in (U0+0.4,0,U1-0.4): s.column(u,V0-1.65,0.45,3.3,0.18)
    s.roof_hip(U0-0.4,U1+0.4,V0-2.1,V0+0.3,3.3,4.3,1.4,over=0.2); W(F,[0.5],1.2,0.45,2.85,'door')
    #3
    s.band(U0,U1,V0,V1,EAVE-0.25,EAVE-0.02); s.rail(((U0,V0-1.9),(U1,V0-1.9)),0.45,1.2,n=14); s.chimney(U1-1.3,V1-1.2,EAVE+1.0,TOTAL+0.4,0.75)

    # stage 5 fix: tall shiplap cross-gable dormer fronts, porch infill casements,
    # east porch wrap, rear addition/garage
    for _v,_face in [(V0,'S'),(V1,'N')]:
        _d=1.7 if _face=='S' else -1.7
        s.walls(-1.55,1.55,min(_v,_v+_d),max(_v,_v+_d),EAVE-0.4,6.55,sides='SEW' if _face=='S' else 'NEW',mat='accent')
        s.roof_gable(-1.55,1.55,min(_v,_v+_d),max(_v,_v+_d),6.55,7.4,axis='v',over=0.25)
        s.win(((-1.55,_v),(1.55,_v)),0.5,1.25,4.75,6.35,mat='roof')
        for _h in [5.0,5.6,6.2]: s.band(-1.55,1.55,min(_v,_v+_d),max(_v,_v+_d),_h,_h+0.08,mat='trim',off=0.04)
    for _u in [-3.6,-1.8,1.8,3.6]: s.win(((_u-0.45,V0-0.02),(_u+0.45,V0-0.02)),0.5,0.8,1.25,2.45,mat='roof')
    s.box(U1,U1+1.8,V0-1.9,V1-1.2,0.2,0.45,mat='trim')
    for _v in [V0-1.5,-1.2,1.2,V1-1.6]: s.column(U1+1.55,_v,0.45,3.3,0.18)
    s.roof_hip(U1-0.3,U1+2.0,V0-2.1,V1-1.0,3.3,4.25,1.2,over=0.2)
    s.rail(((U1+1.8,V0-1.9),(U1+1.8,V1-1.2)),0.45,1.2,n=14)
    s.walls(U0,U0+3.6,V1-2.9,V1,0,2.85,mat='accent'); s.roof_shed_v(U0,U0+3.6,V1-2.9,V1,2.85,3.35)
    s.win(((U0,V1),(U0+3.6,V1)),0.5,2.2,0.15,2.35,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories; heights inferred from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
