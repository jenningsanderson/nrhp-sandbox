#!/usr/bin/env python3
"""White Pine County Courthouse (Campton St., Ely).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1908-09 Italianate Survival 2-story 8-bay coursed ashlar courthouse raised concrete basement, shallow hipped roof low parapet dentil cornice entablature, corner pilasters, central projecting pavilion pedimented gable, single-story cupola shallow dome flagpole, recessed double entry open porch piers balustrade flat roof, 1925 jail addition rear (not modelled separately).
MATCH: score 115 point-in-footprint name exact. Chosen GERS 13b43bd6-7454-42cb-8b2d-f3c720f2d1f2 v3, 587.6 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'White Pine County Courthouse'"].
Anchor = footprint ring vertex-mean (-114.88895286666667, 39.24757948333333), never NRHP point.
Frame u at -79 deg (footprint long axis), front -v. Heights eave 8.6 /
total 12.9 m from text/photos/Overture height 7.33438777923584.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="86001958"; NAME="White Pine County Courthouse"; GERS="13b43bd6-7454-42cb-8b2d-f3c720f2d1f2"
ANG=-79; EAVE=8.6; TOTAL=12.9
WALL=[0.74, 0.62, 0.46, 1]; ROOF=[0.38, 0.34, 0.30, 1]; ACCENT=[0.24, 0.30, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-114.88895286666667, 39.24757948333333)
FOOTPRINTS=[
 {'gersId': '13b43bd6-7454-42cb-8b2d-f3c720f2d1f2', 'version': 3, 'outline': [[-114.8889436, 39.2475319], [-114.8888159, 39.2475513], [-114.8888683, 39.2477583], [-114.8891156, 39.2477208], [-114.8890467, 39.2474482], [-114.8889271, 39.2474664], [-114.8889436, 39.2475319]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000447fb273e4b85cc0be9b1320af9f43408caa155ce2b85cc088cad0c2af9f4340dfbcdd37e3b85cc002e8418bb69f434042171e45e7b85cc0fd44af50b59f434078472124e6b85cc01f3af361ac9f4340cdc17d2ee4b85cc0ef6d9ffaac9f4340447fb273e4b85cc0be9b1320af9f4340",-114.88895286666667,39.24757948333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: L footprint respected (main + south wing), shallow hip, raised
    # cupola/dome/flagpole over entrance pavilion, pedimented pavilion, porch.
    s.box(-17.95,5.25,-10.75,10.95,0,1.40,mat='trim')  # raised basement
    s.box(5.0,12.65,-10.75,-0.25,0,1.40,mat='trim')
    s.walls(-17.7,5.0,-10.5,10.7,1.40,8.60)  # ashlar main block
    s.walls(5.0,12.4,-10.5,-0.5,1.40,7.90)  # south/rear jail wing, lower
    s.roof_hip(-17.7,5.0,-10.5,10.7,8.60,10.15,6.2,over=0.55)  # shallow hipped roof
    s.roof_hip(5.0,12.4,-10.5,-0.5,7.90,9.15,3.4,over=0.45)
    s.band(-17.7,5.0,-10.5,10.7,8.02,8.42,mat='trim',off=0.13)  # dentil cornice/entablature
    for i in range(24): s.box(-17.2+i*0.95,-16.85+i*0.95,-10.72,-10.55,7.78,8.02,mat='trim')  # dentils front
    for u in (-17.7,5.0): s.box(u-0.30,u+0.30,-10.78,-10.48,1.40,8.60,mat='trim')  # corner pilasters
    s.box(-9.85,-2.85,-11.35,-10.45,1.40,8.60,mat='wall')  # central projecting pavilion
    s.roof_gable(-9.85,-2.85,-11.45,-9.85,8.60,9.95,axis='v',over=0.25)  # pedimented gable
    for u in (-9.85,-2.85): s.box(u-0.28,u+0.28,-11.55,-11.30,1.40,8.60,mat='trim')
    s.box(-9.55,-3.15,-12.65,-10.50,0.90,1.40,mat='trim')  # porch deck
    for u in (-9.25,-6.35,-3.45): s.box(u-0.24,u+0.24,-12.55,-12.07,1.40,4.62,mat='trim')  # porch piers
    s.box(-9.75,-2.95,-12.85,-10.45,4.62,4.98,mat='trim')  # flat porch roof + cornice
    s.rail(((-9.55,-12.70),(-3.15,-12.70)),4.98,5.62,n=13)  # balustrade on porch roof
    fr(-11.37,-6.35,2.0,1.40,4.05,'door')  # recessed double entry
    s.steps(((12,-12.65),(-18,-12.65)),(12+6.35)/30,w=3.6,top=1.40,n=5)
    for u in (-15.9,-13.1,-10.3,-2.4,0.4,3.2,6.9,9.7):  # 8-bay rhythm front
        fr(-10.52,u,1.1,2.05,4.15); fr(-10.52,u,1.1,5.25,7.55)
        fr(-10.77,u,0.85,0.45,1.15)
    fr(-11.37,-8.3,1.1,5.25,7.55); fr(-11.37,-4.4,1.1,5.25,7.55)
    for u in (-14,-9,-4,1): bk(10.72,u,1.1,2.05,4.15); bk(10.72,u,1.1,5.25,7.55)
    for v in (-6,0,6): lf(-17.72,v,1.1,2.05,4.15); lf(-17.72,v,1.1,5.25,7.55)
    cu,cv=-6.35,-6.4  # single-story cupola above entrance pavilion
    s.box(cu-2.15,cu+2.15,cv-2.15,cv+2.15,9.35,9.75,mat='trim')
    s.walls(cu-1.75,cu+1.75,cv-1.75,cv+1.75,9.75,11.45,mat='trim')
    fr(cv-1.77,cu,1.15,10.05,11.15,'arch'); bk(cv+1.77,cu,1.15,10.05,11.15,'arch')
    lf(cu-1.77,cv,1.15,10.05,11.15,'arch'); rt(cu+1.77,cv,1.15,10.05,11.15,'arch')
    s.band(cu-1.85,cu+1.85,cv-1.85,cv+1.85,11.45,11.72,mat='trim',off=0.08)
    s.cyl(cu,cv,1.72,11.72,12.05,mat='roof',seg=16); s.cone(cu,cv,1.82,12.05,12.90,mat='roof',seg=16)  # shallow dome
    s.column(cu,cv,12.90,14.30,0.055)  # flagpole
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6/total 12.9 m from Section 7/photos; Overture height 7.33438777923584. Match: score 115 point-in-footprint name exact",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
