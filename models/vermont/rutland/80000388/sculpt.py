#!/usr/bin/env python3
"""St. Peter's Church and Mount St. Joseph Convent Complex (80000388), Rutland, Rutland County, VT.
Evidence: St. Peter's Church (1868-73, Keely): Gothic Revival rock-faced limestone, marble trim, steep polychrome slate gable roof, asymmetrical tower + spire matching 150-ft length, 71-ft width, half-octagonal apse, pointed-arch stained glass, triangular dormers on aisle slopes, 5-bay north gable front.
Match: Chosen c0caef6a score 90.0, dist 0.0m, area 975m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: b79eac32 (17, 23m), 25c6a954 (15, 25m).
Footprint problem: point-in footprint is the church (150x71 ft); other 5 complex buildings separate footprints, not modelled; Overture height ignores spire
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 96 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Half-octagonal apse built at the west end (prism within the footprint bounds, cap roof, tall gothic apse windows) replacing the rectangular end; generic dormer boxes on the gable front removed and triangular dormers placed on both aisle (north/south) roof slopes; stepped buttresses added between the side bays, marble trim bands at foundation/eave, and limestone walls with dark stained-glass accent and slate-blue polychrome roof colour.
"""
import math, sys
from pathlib import Path
REF="80000388"; NAME="St. Peter's Church and Mount St. Joseph Convent Complex"; GERS="c0caef6a-b843-438a-a97c-f80d569bb5e0"
ANG=96; EAVE=11.0; TOTAL=19.5; FRONT="E"
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.34, 0.42, 0.5, 1]; ACCENT=[0.16, 0.22, 0.34, 1]; TEXTURE="ashlar"  # limestone / polychrome slate / stained glass
ANCHOR=(-72.98569542222222, 43.60242723333333)
FOOTPRINTS=[{'gersId': 'c0caef6a-b843-438a-a97c-f80d569bb5e0', 'version': 2, 'outline': [[-72.9856146, 43.6026113], [-72.9856194, 43.6026441], [-72.9857708, 43.6026325], [-72.9857688, 43.6026189], [-72.9858281, 43.6026143], [-72.985819, 43.6025522], [-72.9857845, 43.6025549], [-72.9857945, 43.6025339], [-72.9857608, 43.6022854], [-72.985806, 43.6022822], [-72.9857977, 43.602221], [-72.985703, 43.6022277], [-72.9857017, 43.6022176], [-72.9856043, 43.6022245], [-72.9855602, 43.6022628], [-72.9855644, 43.6022917], [-72.9854864, 43.6022977], [-72.9855334, 43.6026175], [-72.9856146, 43.6026113]]}]
U0,U1,V0,V1=(-23.06, 23.2, -15.26, 10.58)  # footprint bounds in frame (m)
BANDS=[(2.0, 8.6)]; BAYS_FRONT=5; BAYS_SIDE=8; KIND="gothic"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000735d424f143f52c09bd9f85d22cd454067536463143f52c04d501e7123cd454083d668de163f52c0dc80cf0f23cd4540b35a05d6163f52c0cbb9b99d22cd4540953ebece173f52c00c4d237722cd4540a13193a8173f52c00191346e20cd4540d619df17173f52c0b4c5da8420cd4540e884d041173f52c09c9db1d41fcd4540716b77b4163f52c0dced1fb017cd4540d68c0c72173f52c041fb479517cd4540367e3c4f173f52c072fbe59315cd45406c2409c2153f52c0661f1acc15cd4540254795bc153f52c0ae89607715cd454002d30e24143f52c0cb2c42b115cd45404fcf166b133f52c077cc8af216cd45408586b47c133f52c07d13f9e417cd4540c7a98c35123f52c05ffa4d1718cd45406787aefa123f52c0a73ffb9122cd4540735d424f143f52c09bd9f85d22cd4540",-72.98569542222222,43.60242723333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0+3.2,u1,v0,v1,0,EAVE)  # nave east of half-octagonal apse
    s.roof_gable(u0+2.6,u1,v0,v1,EAVE,TOTAL,axis='u')
    # tower + belfry openings
    tu,tv=u0+(u1-u0)*0.9,v0+(v1-v0)*0.78
    s.walls(tu-2.6,tu+2.6,tv-2.6,tv+2.6,0,24.0)
    s.band(tu-2.6,tu+2.6,tv-2.6,tv+2.6,23.5,24.0,mat='trim',off=0.1)
    s.cone(tu,tv,3.7439999999999998,24.0,38.0,seg=8)
    s.win(((tu-2.6,tv+2.6),(tu+2.6,tv+2.6)),0.5,1.1,21.4,23.3,'arch')
    s.win(((tu+2.6,tv-2.6),(tu+2.6,tv+2.6)),0.5,1.1,21.4,23.3,'arch')


    # openings / identity features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,1.05,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.95,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.95,h0,h1,KIND)
    # materials / refinement
    s.band(u0+3.2,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0+3.2,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    # triangular aisle dormers added in stage-5 block below
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: half-octagonal apse, triangular aisle dormers, buttresses
    apse=[(u0+3.4,vc-5.2),(u0+1.6,vc-5.2),(u0+0.35,vc-3.4),(u0+0.1,vc),(u0+0.35,vc+3.4),(u0+1.6,vc+5.2),(u0+3.4,vc+5.2)]
    s.prism(apse,0,EAVE-1.2,mat='wall',cap='roof')
    s.win(((u0+0.35,vc-3.4),(u0+0.1,vc)),0.5,0.95,2.2,8.2,'gothic')
    s.win(((u0+0.1,vc),(u0+0.35,vc+3.4)),0.5,0.95,2.2,8.2,'gothic')
    s.win(((u0+1.6,vc-5.2),(u0+0.35,vc-3.4)),0.5,0.85,2.2,7.6,'gothic')
    s.win(((u0+0.35,vc+3.4),(u0+1.6,vc+5.2)),0.5,0.85,2.2,7.6,'gothic')
    for i in range(6):  # triangular dormers on both aisle slopes
        uu=u0+7.0+i*6.4
        if uu<u1-4:
            s.dormer(uu,v1-1.15,'N',EAVE-1.9,w=1.05,h=1.75,depth=1.7)
            s.dormer(uu,v0+1.15,'S',EAVE-1.9,w=1.05,h=1.75,depth=1.7)
    for i in range(7):  # stepped buttresses between side bays
        uu=u0+5.5+i*6.4
        if uu<u1-2:
            for sgn,pv in [(1,v1),(-1,v0)]:
                s.box(uu-0.42,uu+0.42,min(pv,pv+sgn*0.85),max(pv,pv+sgn*0.85),0,4.2,mat='wall')
                s.box(uu-0.34,uu+0.34,min(pv,pv+sgn*0.55),max(pv,pv+sgn*0.55),4.2,7.4,mat='wall')
                s.box(uu-0.46,uu+0.46,min(pv,pv+sgn*0.9),max(pv,pv+sgn*0.9),4.2,4.5,mat='trim')
    s.band(u0,u1,v0,v1,0,1.05,mat='trim',off=0.13)  # marble water table
    s.band(u0,u1,v0,v1,EAVE-0.75,EAVE-0.45,mat='trim',off=0.13)  # marble eave trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m/total 19.5m from documented stories/roof form in Section 7; Overture height 6.2469258308410645 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
