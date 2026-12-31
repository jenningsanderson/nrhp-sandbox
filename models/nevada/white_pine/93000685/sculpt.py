#!/usr/bin/env python3
"""Ely L. D. S. Stake Tabernacle (900 Aultman St., Ely).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1927-28 Ely LDS Stake Tabernacle T-shaped 2-story brick Colonial Revival, gable roof base of T hip across top, main entry gable end Palladian doorway hexagonal multi-lite window above, alternating concrete/brick quoins cornice returns dentiled cornice asphalt shingles, arched+rectangular multi-lite sash keystones, gallery row rear (Photo 1).
MATCH: score 34.5 at 5.5m margin 16.4. Chosen GERS 0baa75d3-3042-47cb-b2d0-71d01041267a v3, 411.7 m2,
dist 5.5 m, score 34.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 5.5m'].
Anchor = footprint ring vertex-mean (-114.88854702500001, 39.24896955), never NRHP point.
Frame u at -170 deg (footprint long axis), front -v. Heights eave 6.8 /
total 9.8 m from text/photos/Overture height 5.610398769378662.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="93000685"; NAME="Ely L. D. S. Stake Tabernacle"; GERS="0baa75d3-3042-47cb-b2d0-71d01041267a"
ANG=-170; EAVE=6.8; TOTAL=9.8
WALL=[0.58, 0.30, 0.22, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.24, 0.30, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-114.88854702500001, 39.24896955)
FOOTPRINTS=[
 {'gersId': '0baa75d3-3042-47cb-b2d0-71d01041267a', 'version': 3, 'outline': [[-114.888616, 39.248972], [-114.8885838, 39.248837], [-114.8884424, 39.2488572], [-114.8884743, 39.2489908], [-114.888428, 39.2489974], [-114.8884495, 39.2490877], [-114.8887017, 39.2490515], [-114.8886805, 39.2489628], [-114.888616, 39.248972]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f3aca415dfb85cc053cf8250de9f43405930968edeb85cc073840ce4d99f43404e18833ddcb85cc0e4af7f8dda9f434089754fc3dcb85cc0a08037eede9f434072361d01dcb85cc0ffe49425df9f434071a94a5bdcb85cc0fdaa121be29f43409359187de0b85cc087c267ebe09f4340f3052d24e0b85cc0d6f55503de9f4340f3aca415dfb85cc053cf8250de9f4340",-114.88854702500001,39.24896955)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: true T massing from footprint -- hip across top bar, gable along
    # stem, Palladian entry + hexagonal window on stem gable end (+v).
    s.box(-10.55,11.55,-11.35,-1.05,0,0.4,mat='trim'); s.box(-6.65,5.75,-1.3,13.85,0,0.4,mat='trim')
    s.walls(-10.3,11.3,-11.1,-1.3,0.4,6.80)  # top of T
    s.walls(-6.4,5.5,-1.3,13.6,0.4,6.80)  # stem of T
    s.roof_hip(-10.3,11.3,-11.1,-1.3,6.80,9.15,3.4,over=0.5)
    s.roof_gable(-6.4,5.5,-1.3,13.6,6.80,9.80,axis='v',over=0.5)
    s.band(-10.3,11.3,-11.1,-1.3,6.28,6.64,mat='trim',off=0.11)  # dentiled cornice
    s.band(-6.4,5.5,-1.3,13.6,6.28,6.64,mat='trim',off=0.11)
    for i in range(18): s.box(-5.9+i*0.62,-5.62+i*0.62,13.62,13.80,6.02,6.28,mat='trim')  # dentils, entry front
    for cu in (-6.4,5.5):  # alternating concrete/brick quoins, entry corners
        for i in range(11): s.box(cu-0.34,cu+0.34,13.34,13.72,0.45+i*0.57,0.92+i*0.57,mat='trim' if i%2 else 'wall')
    bk(13.62,-0.45,1.9,0.4,3.25,'door')  # Palladian doorway
    bk(13.62,-2.15,0.85,0.85,3.05,'arch'); bk(13.62,1.25,0.85,0.85,3.05,'arch')
    s.box(-2.95,2.05,13.60,13.92,3.32,3.72,mat='trim'); s.steps(((-10,13.65),(10,13.65)),(-0.45+10)/20,w=3.6,top=0.6,n=3)
    bk(13.62,-0.45,1.7,4.55,6.25,'disc')  # hexagonal multi-lite window (disc approx.)
    for v in (1.5,5.0,8.5,12.0):  # stem side sash, keystones via arch upper
        lf(-6.42,v,1.05,3.95,5.95,'arch'); lf(-6.42,v,1.05,1.05,3.05)
        rt(5.52,v,1.05,3.95,5.95,'arch'); rt(5.52,v,1.05,1.05,3.05)
    for u in (-8.5,-5.5,-2.5,0.5,3.5,6.5,9.5):  # gallery row rear (bar -v face)
        fr(-11.12,u,0.95,4.15,5.95,'arch'); fr(-11.12,u,0.95,1.05,3.05)
    rt(11.32,-6.2,1.5,0.4,3.05,'door'); rt(11.32,-6.2,0.95,3.95,5.95,'arch')  # west-wing 2nd entrance
    lf(-10.32,-6.2,1.05,3.95,5.95,'arch'); lf(-10.32,-6.2,1.05,1.05,3.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8/total 9.8 m from Section 7/photos; Overture height 5.610398769378662. Match: score 34.5 at 5.5m margin 16.4",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
