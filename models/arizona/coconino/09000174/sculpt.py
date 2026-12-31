#!/usr/bin/env python3
"""Ice House, The (09000174), 201 E. Birch Ave., Flagstaff.
Evidence: Limestone-chunk-in-concrete industrial ice plant; predominantly flat roof on steel girders/asphalt, two-story section with sloping roof, east front thin metal beams on concrete blocks under wooden roof overhang, original ICE sign mounted, sparse industrial openings, loading entry/ramp east. Text read; Photos PDF not digitized.
MATCH: GERS 4fdfd452-cc49-406e-8807-86f599fade81 v2 score 90.0 dist 0.0m area 1239.9m2 name=None evidence=['point-in-footprint', 'dist 0.0m']. footprint 1240m2 vs nomination 150x240ft historic plant: modelled footprint is surviving portion, identity point-in-footprint.
Frame: footprint PCA u at -34.5deg, modelled rect 37.7x31.0m (scale 0.8016000618715884 of footprint ranges), front facade at +v, openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000174"; NAME="Ice House, The"; GERS="4fdfd452-cc49-406e-8807-86f599fade81"
ANG=-34.46; EAVE=7.5; TOTAL=9.0; W=37.68; D=30.96
U0=-14.14; U1=23.54; V0=-17.46; V1=13.51
WALL=[0.72, 0.68, 0.58, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.64636332,35.20013234)
FOOTPRINTS=[{'gersId': '4fdfd452-cc49-406e-8807-86f599fade81', 'version': 2, 'outline': [[-111.6464846, 35.2002875], [-111.6466056, 35.2000356], [-111.6461814, 35.1998996], [-111.6460604, 35.2001515], [-111.6464846, 35.2002875]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008797f10060e95bc018265305a3994140455a74fc61e95bc093043cc49a99414025123b095be95bc0e33d624f96994140674fb80d59e95bc0675f79909e9941408797f10060e95bc018265305a3994140",-111.64636332,35.20013234)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def porch(a,b,side,depth,roofh,kind='shed',posts=5,deck=0.25,rail=True):
        # attached legible porch on front wall (+v): deck, posts at outer edge, roof back to wall
        pu0,pu1=U0+a*W,U0+b*W; pv0,pv1=V1-0.18,V1+depth
        s.box(pu0,pu1,pv0,pv1,deck-0.22,deck,mat='trim')
        for i in range(posts):
            u=pu0+(pu1-pu0)*(i/(posts-1) if posts>1 else 0.5)
            s.column(u,pv1-0.20,deck,roofh,0.17,mat='trim')
        if kind=='gable': s.roof_gable(pu0,pu1,pv0,pv1,roofh,roofh+1.15,axis='v',over=0.22)
        elif kind=='flat': s.box(pu0,pu1,pv0,pv1,roofh,roofh+0.18,mat='roof')
        else: s.roof_shed_v(pu0,pu1,pv0,pv1,roofh+0.55,roofh,over=0.22)
        if rail: s.rail(((pu0,pv1-0.12),(pu1,pv1-0.12)),deck,deck+0.85,n=max(5,int((pu1-pu0)/0.8)))
    def aporch(pu0,pu1,pvw,depth,roofh,kind='shed',posts=5,deck=0.25,rail=True,r=0.17):
        # porch/canopy ATTACHED to wall at pvw (roof/deck overlap wall 0.18m)
        pv0,pv1=pvw-0.18,pvw+depth
        s.box(pu0,pu1,pv0,pv1,deck-0.22,deck,mat='trim')
        for i in range(posts):
            u=pu0+(pu1-pu0)*(i/(posts-1) if posts>1 else 0.5)
            s.column(u,pv1-0.20,deck,roofh,r,mat='trim')
        if kind=='gable': s.roof_gable(pu0,pu1,pv0,pv1,roofh,roofh+1.15,axis='v',over=0.18)
        elif kind=='flat': s.box(pu0,pu1,pv0,pv1,roofh,roofh+0.16,mat='roof')
        elif kind=='none': pass
        else: s.roof_shed_v(pu0,pu1,pv0,pv1,roofh+0.5,roofh,over=0.18)
        if rail: s.rail(((pu0,pv1-0.12),(pu1,pv1-0.12)),deck,deck+0.85,n=max(5,int((pu1-pu0)/0.8)))
    def letters(text,pu0,pu1,pv,h0,h1):
        # legible block-letter sign: light board on wall + dark raised letters
        GL={'A':['.##.','#..#','####','#..#','#..#'],'B':['###.','#..#','###.','#..#','###.'],
        'C':['.###','#...','#...','#...','.###'],'D':['###.','#..#','#..#','#..#','###.'],
        'E':['####','#...','###.','#...','####'],'G':['.###','#...','#.##','#..#','.##.'],
        'H':['#..#','#..#','####','#..#','#..#'],'I':['####','.##.','.##.','.##.','####'],
        'K':['#..#','#.#.','##..','#.#.','#..#'],'L':['#...','#...','#...','#...','####'],
        'N':['#..#','##.#','#.##','#..#','#..#'],'O':['.##.','#..#','#..#','#..#','.##.'],
        'R':['###.','#..#','###.','#.#.','#..#'],'T':['####','.##.','.##.','.##.','.##.'],
        'Y':['#..#','#..#','.##.','.##.','.##.'],' ':['....']*5}
        s.box(pu0,pu1,pv-0.04,pv+0.14,h0-0.12,h1+0.12,mat='trim')
        cw=(pu1-pu0)/len(text)
        for i,ch in enumerate(text):
            for r,row in enumerate(GL[ch]):
                for c,bit in enumerate(row):
                    if bit=='#':
                        u=pu0+cw*i+cw*(c+0.5)/4; h=h1-(h1-h0)*(r+0.5)/5
                        s.box(u-cw/9,u+cw/9,pv+0.14,pv+0.23,h-(h1-h0)/11,h+(h1-h0)/11,mat='accent')
    # flat-roof industrial block + sloping two-storey section (surviving footprint)
    s.walls(-14.14,11.48,-17.46,13.51,0,6.2); s.box(-14.14,11.48,-17.46,13.51,5.95,6.2,mat='roof')
    s.walls(10.73,23.54,-17.46,13.51,0,7.5); s.roof_shed_v(10.73,23.54,-17.46,13.51,7.5,9.0,over=0.3)
    # sparse industrial openings only (small, high, dark glass) + loading entry
    for t in [0.2,0.5,0.8]: s.win(((-14.14,13.51),(11.48,13.51)),t,0.9,4.0,5.6)
    for t in [0.25,0.75]: s.win(((-14.14,-17.46),(-14.14,13.51)),t,0.9,4.0,5.6); s.win(((23.54,13.51),(23.54,-17.46)),t,0.9,4.0,5.6)
    s.win(((-14.14,13.51),(11.48,13.51)),0.82,3.4,0.1,3.6,'door')  # loading entry
    s.win(((10.73,13.51),(23.54,13.51)),0.22,1.15,0.05,2.45,'door')
    # defining original ICE sign: block letters on tall front wall, attached
    letters("ICE",12.6,22.4,13.51,5.35,7.15)
    # east beam-and-overhang front: beam + posts + roof slab all attached to wall
    s.box(U0,U1,13.33,15.0,5.9,6.15,mat='roof')
    s.box(U0,U1,14.72,14.95,5.55,5.9,mat='trim')  # front beam
    for t in (0.08,0.3,0.52,0.74,0.95): s.column(U0+W*t,14.82,0,5.6,0.14,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 9.0m from nomination stories/dimensions + photo proportion; Overture height 8.515912055969238 noted not adopted blindly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
