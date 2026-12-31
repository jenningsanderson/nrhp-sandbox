#!/usr/bin/env python3
"""Bartlett Roundhouse (15000664), S. of US 302 between Pine St. & Albany Ave., Bartlett.
Evidence: text+embedded photos (Photos PDF not digitized). 1887 single-story wood-frame roundhouse, polygonal segment-of-circle plan (4 surviving stalls, 2 southern removed c1950), mono-pitch built-up asphalt roof sloping down to north, slight eave overhang exposed rafters, deteriorated green clapboard, concrete frostwall. East facade 4 sets vertical-board double doors with 4x2-light panels; south c1950 wall multi-light upper windows + lower windows/doorway (gray clapboard section); north wall 7 boarded windows (4 original 8/8 east, 3 larger 12/12 west 1913); west rear 4 windows. Embedded Photos 1-3 viewed: green walls, dark mono-pitch roof, open stall doors east.
MATCH confident: 1ef36af5-7ba6-4042-8319-fbafcebe9f47 v2 score 115.0 dist 0.0m area 645.2m2 name=Bartlett Roundhouse evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Bartlett Roundhouse'"]. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.28731899999997, 44.07668300000006].
Frame: u at 0deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="15000664"; NAME="Bartlett Roundhouse"; GERS="1ef36af5-7ba6-4042-8319-fbafcebe9f47"
ANG=0; EAVE=4.2; TOTAL=6.0
WALL=[0.36, 0.44, 0.38, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.24, 0.3, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-71.28739775, 44.076698125)
FOOTPRINTS=[{'gersId': '1ef36af5-7ba6-4042-8319-fbafcebe9f47', 'version': 2, 'outline': [[-71.2872147, 44.0767933], [-71.2876172, 44.0768335], [-71.2876271, 44.076675], [-71.2874698, 44.076682], [-71.2874481, 44.076645], [-71.2874105, 44.0765814], [-71.2871852, 44.0766508], [-71.2872094, 44.076724], [-71.2872147, 44.0767933]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000008ddbc3b961d251c0a506e45cd409464018f1f85168d251c05dde1caed50946405ffc7e7b68d251c0ddb5847cd00946409c65bbe765d251c08f183db7d00946400833b78c65d251c07233dc80cf094640ba8102ef64d251c0af3d586bcd0946404b79083e61d251c02b9b83b1cf094640a40689a361d251c0be688f17d20946408ddbc3b961d251c0a506e45cd4094640",-71.28739775,44.076698125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    OUT=[(14.6,10.5),(-17.6,15.0),(-18.3,-2.6),(-5.8,-1.8),(-4.0,-5.9),(-1.0,-12.9),(17.0,-5.2),(15.1,2.9)]
    # stage5: ONE mono-pitch plane h=6.0 at south edge sloping down to 4.1 at north.
    # Walls rise to meet the plane on every edge (no flat 4.2 top / floating south
    # edge); roof polygon is the footprint outline pushed out ~0.35m for the eave
    # overhang, triangulated from an interior point ON the same plane, so every
    # facet is coplanar - a single shed plane, not a pyramidal fan.
    def rh(v): return 6.0-(v+12.9)*0.068
    for i in range(len(OUT)):
        a=OUT[i]; b=OUT[(i+1)%len(OUT)]
        s.B.g.quad('wall',P(s.T(*a),0),P(s.T(*b),0),P(s.T(*b),rh(b[1])-0.04),P(s.T(*a),rh(a[1])-0.04))
    cu,cv=-1.0,1.0
    ROOF=[(cu+(u-cu)*1.022,cv+(v-cv)*1.028) for u,v in OUT]
    for i in range(len(ROOF)):
        a=ROOF[i]; b=ROOF[(i+1)%len(ROOF)]
        s.B.g.triangle('roof',P(s.T(cu,cv),rh(cv)),P(s.T(*a),rh(a[1])),P(s.T(*b),rh(b[1])))

    E1=((17.0,-5.2),(15.1,2.9)); E2=((15.1,2.9),(14.6,10.5))
    for seg in (E1,E2):
        for t in (0.27,0.73): s.win(seg,t,3.4,0.3,3.9,'door')  # 4 stall double doors
    N=((-17.6,15.0),(14.6,10.5))
    for t in (0.1,0.24,0.38): s.win(N,t,1.3,1.5,3.8)  # larger 12/12 west
    for t in (0.55,0.68,0.81,0.93): s.win(N,t,1.05,1.7,3.6)  # original 8/8 east
    S=((-1.0,-12.9),(17.0,-5.2))
    for t in (0.18,0.38,0.58,0.78,0.92): s.win(S,t,1.4,2.7,4.0)  # multi-light upper
    for t in (0.28,0.68): s.win(S,t,1.0,0.9,2.3)
    s.win(S,0.48,1.1,0.3,2.6,'door')
    W=((-18.3,-2.6),(-17.6,15.0))
    for t in (0.18,0.42,0.66,0.88): s.win(W,t,1.0,1.6,3.5)

    for i in range(len(OUT)):  # concrete frostwall following the polygonal plan
        s.seg(OUT[i],OUT[(i+1)%len(OUT)],0,0.45,mat='accent',off=0.04)
    # stage5: undocumented roof vent stacks and floating east fascia removed

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.0m mono-pitch (north edge 4.4m) from 1-story stall form + photos.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
