#!/usr/bin/env python3
"""Crowley Cheese Factory (79000226), Healdville, Rutland County, VT.
Evidence: 1881-82 Crowley Cheese Factory: wood-frame clapboard 30x40 ft, gable roof, center chimney, 3-bay south gable front 2.5 stories, vertical succession of three loading doorways under hoisting boom, loading dock, 1-story shed wing east, ell west, 6/6 sash.
Match: Chosen bb781d58 score 36.9, dist 22.5m, area 206m2, named 'Crowley Cheese'; evidence ['dist 22.5m', "name-sim 0.78 'Crowley Cheese'"]. Rejected neighbours: 72e195de (0, 239m), aeebb9f7 (0, 222m).
Footprint problem: named footprint; shed wing/ell merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 43 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Factory massing partitioned: documented main block (east 12.2 m of the merged outline, full 2.5-story gable with stacked loading doors and hoisting boom on the gable front) separated from a lower west shed/ell wing with its own lower gable roof and partition strip; loading dock platform with posts added at the front, side fenestration confined to the main block's four regular 6/6 bays.
"""
import math, sys
from pathlib import Path
REF="79000226"; NAME='Crowley Cheese Factory'; GERS="bb781d58-5abd-4e47-a7a4-5db7c837368b"
ANG=43; EAVE=6.4; TOTAL=9.8; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.24, 0.17, 0.13, 1]; TEXTURE="clapboard"  # dark loading doors/glazing
ANCHOR=(-72.78664906666667, 43.424136466666674)
FOOTPRINTS=[{'gersId': 'bb781d58-5abd-4e47-a7a4-5db7c837368b', 'version': 1, 'outline': [[-72.7865129, 43.424161], [-72.7866181, 43.424243], [-72.7867954, 43.424123], [-72.7867243, 43.4240676], [-72.7866389, 43.4241254], [-72.7866048, 43.4240988], [-72.7865129, 43.424161]]}]
U0,U1,V0,V1=(-9.67, 9.9, -5.52, 6.98)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.8), (4.0, 5.8)]; BAYS_FRONT=3; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000075d8333a563252c08c9e5be84ab64540447c71f3573252c0494739984db645402be917db5a3252c09f3d97a949b64540fcdde0b0593252c088a5dcd847b64540bb50af4a583252c09333b9bd49b645401bb8a8bb573252c0ed2296de48b6454075d8333a563252c08c9e5be84ab64540",-72.78664906666667,43.424136466666674)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    main_u0=u1-12.2  # documented 30x40 ft main block within merged outline
    s.walls(main_u0,u1,v0,v1,0,EAVE)
    s.roof_gable(main_u0,u1,v0,v1,EAVE,TOTAL,axis='u')
    s.walls(u0,main_u0,v0+1.5,v1-1.5,0,3.6)  # lower shed/ell wing
    s.roof_gable(u0,main_u0,v0+1.5,v1-1.5,3.6,5.1,axis='u')



    # openings / identity features
    segs={'N':((main_u0,v1),(u1,v1)),'S':((u1,v0),(main_u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1-1.5),(u0,v0+1.5))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for h0,h1 in [(0.2,2.6),(3.2,5.4),(6.4,8.2)]: s.win(segs[FRONT],0.5,1.7,h0,h1,'door')  # stacked loading doors
    s.box(u1-0.1,u1+1.25,vc-0.08,vc+0.08,TOTAL-0.55,TOTAL-0.36,mat='trim')  # hoisting boom over loading doors
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if False:  # stacked loading doors / bespoke entry instead of generic door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # materials / refinement
    s.band(main_u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(main_u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.chimney((main_u0+u1)/2,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')

    # stage-5 fix: loading dock at gable front; wing partition strip
    s.box(u1-0.1,u1+2.2,vc-2.6,vc+2.6,0,0.85,mat='trim')  # loading dock platform
    for vv in (vc-2.4,vc,vc+2.4): s.column(u1+2.0,vv,0,0.85,r=0.12)
    s.box(main_u0-0.14,main_u0+0.14,v0-0.08,v1+0.08,0,EAVE,mat='trim')  # main/wing partition
    for i in range(3):  # regular sash on lower west wing, both sides
        uu=u0+(main_u0-u0)*(i+0.5)/3
        s.win(((uu-1.1,v1-1.5),(uu+1.1,v1-1.5)),0.5,0.85,1.15,2.65,'rect')
        s.win(((uu+1.1,v0+1.5),(uu-1.1,v0+1.5)),0.5,0.85,1.15,2.65,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.8m from documented stories/roof form in Section 7; Overture height 9.9 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
