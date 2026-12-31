#!/usr/bin/env python3
"""East Ely Depot (11th St., East Ely).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
East Ely Depot 2-story rectangular high-pitch hipped asbestos roof overhang molded cornice curved rafters, rusticated tan stone ground floor, plaster 2nd, white belt course, Mission curvilinear gables N/S triple arched vent 'East Ely' lettering, shed canopy N on brackets, 2-story slanted bay N, 2/2 sash (Photo 1 south).
MATCH: score 39.4 at 0.6m name Nevada Northern Railway Museum; margin vs distant namesake only. Chosen GERS 9dc5d578-a728-4551-9850-17fac1203aba v2, 386.7 m2,
dist 0.6 m, score 39.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.6m'].
Anchor = footprint ring vertex-mean (-114.869082425, 39.2593227), never NRHP point.
Frame u at 21 deg (footprint long axis), front -v. Heights eave 7.4 /
total 10.9 m from text/photos/Overture height 6.292586803436279.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="84002082"; NAME="East Ely Depot"; GERS="9dc5d578-a728-4551-9850-17fac1203aba"
ANG=21; EAVE=7.4; TOTAL=10.9
WALL=[0.72, 0.58, 0.40, 1]; ROOF=[0.40, 0.36, 0.32, 1]; ACCENT=[0.24, 0.30, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-114.869082425, 39.2593227)
FOOTPRINTS=[
 {'gersId': '9dc5d578-a728-4551-9850-17fac1203aba', 'version': 2, 'outline': [[-114.8689744, 39.259428], [-114.869254, 39.2593421], [-114.8691907, 39.2592174], [-114.8689106, 39.2593033], [-114.8689744, 39.259428]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000eb43cd469db75cc056d5cbef34a14340b37a87dba1b75cc0ecfc361f32a14340319f07d2a0b75cc0eec627092ea143407589343b9cb75cc0589fbcd930a14340eb43cd469db75cc056d5cbef34a14340",-114.869082425,39.2593227)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: Mission gables as solid stepped parapets over N/S entrances (long
    # sides), stone ground/plaster upper split, N canopy + slanted bay.
    s.box(-12.85,12.95,-7.35,7.35,0,0.4,mat='trim')
    s.walls(-12.7,12.8,-7.15,7.15,0.4,3.90)  # rusticated tan stone ground floor
    s.walls(-12.7,12.8,-7.15,7.15,3.90,7.40,mat='trim')  # plaster upper floor
    s.band(-12.7,12.8,-7.15,7.15,3.82,4.14,mat='trim',off=0.14)  # white belt course
    s.roof_hip(-12.7,12.8,-7.15,7.15,7.40,10.60,4.8,over=0.65)  # high-pitch hip, overhang
    s.brackets(((-12.7,-7.65),(12.8,-7.65)),7.32,n=14); s.brackets(((-12.7,7.65),(12.8,7.65)),7.32,n=14)
    for sgn in (-1,1):  # curvilinear Mission gables, solid stepped parapet form
        v0,v1=(7.02,7.62) if sgn>0 else (-7.62,-7.02)
        for hw,a,b in [(3.1,7.40,8.55),(2.45,8.55,9.45),(1.65,9.45,10.25),(0.85,10.25,10.90)]:
            s.box(-hw,hw,v0,v1,a,b,mat='trim')
        s.box(-3.25,3.25,v0-0.06,v1+0.06,8.48,8.66,mat='wall')
        for u in (-1.25,0,1.25):
            (bk if sgn>0 else fr)(sgn*7.64,u,0.58,7.85,9.15,'arch')  # triple arched vents
    for u in (-10.5,-7.5,-4.5,4.5,7.5,10.5):
        fr(-7.17,u,1.05,1.05,3.35); fr(-7.17,u,1.05,4.55,6.85)
        bk(7.17,u,1.05,1.05,3.35); bk(7.17,u,1.05,4.55,6.85)
    fr(-7.17,0,1.8,0.4,3.15,'door'); fr(-7.17,0,1.05,4.55,6.85)
    for v in (-4.2,0,4.2): lf(-12.72,v,1.05,1.05,3.35); lf(-12.72,v,1.05,4.55,6.85); rt(12.82,v,1.05,1.05,3.35); rt(12.82,v,1.05,4.55,6.85)
    s.prism([(-1.9,7.15),(1.9,7.15),(1.25,8.55),(-1.25,8.55)],0.4,6.55,mat='trim',cap='roof')  # 2-story slanted bay N
    bk(8.57,0,1.15,1.05,3.35); bk(8.57,0,1.15,4.55,6.25)
    s.roof_shed_v(-11.0,11.0,7.15,9.25,4.05,3.42,over=0.25)  # N shed canopy
    s.brackets(((-11.0,9.05),(11.0,9.05)),3.42,n=12)
    s.box(-11.5,11.5,7.15,9.35,0,0.52,mat='trim')  # north platform
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4/total 10.9 m from Section 7/photos; Overture height 6.292586803436279. Match: score 39.4 at 0.6m name Nevada Northern Railway Museum; margin vs distant namesake only",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
