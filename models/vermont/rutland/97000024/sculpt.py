#!/usr/bin/env python3
"""Kidder, Asahel, House (97000024), Fair Haven, Rutland County, VT.
Evidence: Asahel Kidder House c.1843: Greek Revival sidehall pavilion 26x32 ft 3x5 bays 2.5 stories, clapboard, slate roof, pedimented gable, full entablature, corner pilasters, flanking ells c.1870/c.1880, front porch along south ell, pedimented north-ell entry.
Match: Chosen 32107feb score 90.0, dist 0.0m, area 408m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 03b02a4f (0, 165m), 43286464 (0, 43m).
Footprint problem: ells merged in footprint; barn/garage separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 92 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Pavilion-and-ells composition rebuilt within the merged outline: central Greek Revival pavilion (documented 26x32 ft) with pedimented gable front (ridge turned to face front), full entablature, corner pilasters, triangular attic vent and three-bay front with shutters; flanking ells as lower gabled masses with regular sash, a front porch along one ell and a pedimented entry on the other, replacing the single 29.5x23.3 m rectangle and its five-bay front.
"""
import math, sys
from pathlib import Path
REF="97000024"; NAME='Kidder, Asahel, House'; GERS="32107feb-4c9e-4a7f-970f-a702468ad477"
ANG=92; EAVE=6.8; TOTAL=10.4; FRONT="N"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-73.26353991666666, 43.57406683333334)
FOOTPRINTS=[{'gersId': '32107feb-4c9e-4a7f-970f-a702468ad477', 'version': 1, 'outline': [[-73.263384, 43.573995], [-73.263387, 43.574071], [-73.263497, 43.574069], [-73.263501, 43.574204], [-73.263625, 43.574202], [-73.263622, 43.574137], [-73.263679, 43.574136], [-73.263676, 43.574059], [-73.263602, 43.574061], [-73.263598, 43.573936], [-73.263453, 43.573939], [-73.263455, 43.573993], [-73.263384, 43.573995]]}]
U0,U1,V0,V1=(-14.37, 15.17, -12.34, 11.0)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.9), (4.1, 6.1)]; BAYS_FRONT=3; BAYS_SIDE=5; KIND="rect"  # pavilion 3x5 bays
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000008a929048db5052c0a4880cab78c9454042cc2555db5052c0804a95287bc9454006668522dd5052c0df52ce177bc94540a75d4c33dd5052c0bf9d44847fc945401d5a643bdf5052c01ea67d737fc945406420cf2edf5052c037363b527dc945401669e21de05052c067bad7497dc945405e2f4d11e05052c0bb7cebc37ac94540414aecdade5052c05c74b2d47ac94540a05225cade5052c0a0ff1ebc76c945401ec2f869dc5052c0117349d576c94540ee3d5c72dc5052c00491459a78c945408a929048db5052c0a4880cab78c94540",-73.26353991666666,43.57406683333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(uc-4.0,uc+4.0,v1-9.8,v1,0,EAVE)  # 26x32 ft pavilion
    s.roof_gable(uc-4.0,uc+4.0,v1-9.8,v1,EAVE,TOTAL,axis='v')  # pedimented gable front
    s.walls(u0,uc-4.0,v1-7.2,v1,0,5.2); s.roof_gable(u0,uc-4.0,v1-7.2,v1,5.2,7.3,axis='u')  # west ell
    s.walls(uc+4.0,u1,v1-7.2,v1,0,5.2); s.roof_gable(uc+4.0,u1,v1-7.2,v1,5.2,7.3,axis='u')  # east ell


    # generic porch removed stage-5; ell porch below
    # openings / identity features
    segs={'N':((uc-4.0,v1),(uc+4.0,v1)),'S':((uc+4.0,v1-9.8),(uc-4.0,v1-9.8)),'E':((uc+4.0,v1-9.8),(uc+4.0,v1)),'W':((uc-4.0,v1),(uc-4.0,v1-9.8))}  # pavilion only
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # materials / refinement
    s.band(uc-4.0,uc+4.0,v1-9.8,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(uc-4.0,uc+4.0,v1-9.8,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.chimney(uc,vc+2.2,TOTAL-1.8,TOTAL+0.55,w=0.8,mat='accent')  # pavilion chimney
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: pedimented pavilion front, entablature, pilasters, ell porches/entries
    s.band(uc-4.0,uc+4.0,v1-9.8,v1,EAVE-0.62,EAVE-0.28,mat='trim',off=0.15)  # full entablature
    for du in (-3.82,3.82):  # corner pilasters
        s.box(uc+du-0.2,uc+du+0.2,v1-0.22,v1+0.06,0,EAVE-0.25,mat='trim')
    s.win(((uc-1.6,v1+0.28),(uc+1.6,v1+0.28)),0.5,1.55,EAVE+0.75,TOTAL-0.85,'arch',mat='accent')  # attic vent
    for i in range(3):  # shutters on three-bay pavilion front
        uu=uc-4.0+8.0*(i+0.5)/3
        for h0,h1 in BANDS:
            for du in (-0.82,0.82):
                s.win(((uu+du-0.21,v1),(uu+du+0.21,v1)),0.5,0.42,h0,h1,'rect',mat='accent')
    # ell fronts: regular sash + doors; porch along east ell, pedimented entry west ell
    for a,b in [(u0,uc-4.0),(uc+4.0,u1)]:
        n=max(2,int((b-a)//3.4))
        for i in range(n):
            uu=a+(b-a)*(i+0.5)/n
            s.win(((uu-1.1,v1),(uu+1.1,v1)),0.5,0.88,1.15,2.8,'rect')
            s.win(((uu-1.1,v1),(uu+1.1,v1)),0.5,0.82,3.75,5.05,'rect')
    s.box(uc+4.0,u1,v1,v1+1.85,0,0.35,mat='trim')  # ell front porch deck
    s.box(uc+3.9,u1+0.1,v1-0.05,v1+2.0,2.95,3.28,mat='roof')
    for i in range(5): s.column(uc+4.4+(u1-uc-4.8)*i/4,v1+1.62,0.35,2.95,r=0.13)
    s.win(((u0+2.2,v1),((uc-4.0)-0.6,v1)),0.5,1.2,0.12,2.75,'door')
    s.roof_gable((u0+uc-4.0)/2-1.35,(u0+uc-4.0)/2+1.35,v1-0.5,v1+0.75,3.05,4.15,axis='v')  # pedimented ell entry
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.4m from documented stories/roof form in Section 7; Overture height 8.8 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
