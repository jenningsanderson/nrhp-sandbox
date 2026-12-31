#!/usr/bin/env python3
"""Nevada Northern Railway--McGill Depot (1 N. Ave. K, McGill).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
Combination depot 1.5-story rectangular concrete-block (alternating courses), dual-pitched hipped roof wide eaves knee brackets on cast plinths, gabled dormers E/W pair 2/2 sash, dark green standing-seam roof, freight platform S half, large freight doors, hopper windows freight room. Photos PDF not digitized (placeholder); Text photos embedded.
MATCH: score 90 point-in-footprint. Chosen GERS c3afd6bc-4084-40d8-a7ae-7a02a197d128 v1, 523.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-114.774658425, 39.403633400000004), never NRHP point.
Frame u at -106 deg (footprint long axis), front -v. Heights eave 4.4 /
total 7.0 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="15000010"; NAME="Nevada Northern Railway--McGill Depot"; GERS="c3afd6bc-4084-40d8-a7ae-7a02a197d128"
ANG=-106; EAVE=4.4; TOTAL=7.0
WALL=[0.80, 0.76, 0.68, 1]; ROOF=[0.14, 0.28, 0.22, 1]; ACCENT=[0.24, 0.30, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-114.774658425, 39.403633400000004)
FOOTPRINTS=[
 {'gersId': 'c3afd6bc-4084-40d8-a7ae-7a02a197d128', 'version': 1, 'outline': [[-114.7745192, 39.4037622], [-114.7746914, 39.4037993], [-114.7747977, 39.4035046], [-114.7746254, 39.4034675], [-114.7745192, 39.4037622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f187fab891b15cc0362ed27aaeb3434084df3c8b94b15cc0e8d209b2afb3434006a1174996b15cc08d64ea09a6b34340a9e9697693b15cc0dbbfb2d2a4b34340f187fab891b15cc0362ed27aaeb34340",-114.774658425,39.403633400000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: freight (south/+u) vs passenger (north/-u) differentiated; enlarged
    # E/W dormers, knee brackets on cast plinths, platform south half only.
    s.box(-16.95,16.95,-7.75,7.75,0,0.4,mat='trim')
    s.walls(-16.7,16.7,-7.5,7.5,0.4,4.40)  # concrete-block depot
    s.roof_hip(-16.7,16.7,-7.5,7.5,4.40,5.95,5.2,over=0.85)  # dual-pitch hip, wide eaves
    s.roof_hip(-11.2,11.2,-4.9,4.9,5.80,7.00,4.2,over=0.35)
    for v,face in ((-6.85,'S'),(6.85,'N')):
        s.dormer(0.0,v,face,4.55,w=2.7,h=1.55,depth=2.3)  # E/W gabled dormers, paired sash
    fr(-6.87,-0.72,0.78,4.85,5.95); fr(-6.87,0.72,0.78,4.85,5.95)
    bk(6.87,-0.72,0.78,4.85,5.95); bk(6.87,0.72,0.78,4.85,5.95)
    for v in (-7.95,7.95):
        s.brackets(((-16.7,v),(16.7,v)),4.32,n=17)  # knee brackets
        for i in range(9): s.box(-15.6+i*3.9-0.28,-15.6+i*3.9+0.28,v-0.42 if v<0 else v+0.05,v-0.05 if v<0 else v+0.42,3.55,3.98,mat='trim')  # cast plinths
    for u in (-14.2,-10.6,-7.0,-3.4):  # passenger half 2/2 sash both sides
        fr(-7.52,u,1.05,1.15,3.45); bk(7.52,u,1.05,1.15,3.45)
    fr(-7.52,-12.4,1.15,0.4,3.15,'door'); bk(7.52,-5.2,1.15,0.4,3.15,'door')
    lf(-16.72,0,2.6,1.5,3.5)  # Chicago window, north end
    lf(-16.72,-4.5,1.05,1.15,3.45); lf(-16.72,4.5,1.05,1.15,3.45)
    for u in (5.5,12.0):  # freight half: large freight doors + hopper windows
        fr(-7.52,u,3.1,0.92,3.65,'door'); bk(7.52,u,3.1,0.92,3.65,'door')
        fr(-7.52,u-3.4,1.25,3.55,4.15); bk(7.52,u-3.4,1.25,3.55,4.15)
    rt(16.72,0,3.1,0.92,3.65,'door'); rt(16.72,-4.8,1.25,3.55,4.15); rt(16.72,4.8,1.25,3.55,4.15)
    s.box(-0.5,17.6,-9.15,-7.5,0,0.92,mat='trim'); s.box(-0.5,17.6,7.5,9.15,0,0.92,mat='trim')  # freight platform S half
    s.box(16.7,18.35,-9.15,9.15,0,0.92,mat='trim')
    s.box(-2.2,-0.5,-9.15,-7.5,0,0.55,mat='trim'); s.box(-2.2,-0.5,7.5,9.15,0,0.55,mat='trim')  # ramps approx.
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4/total 7.0 m from Section 7/photos; Overture height None. Match: score 90 point-in-footprint",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
