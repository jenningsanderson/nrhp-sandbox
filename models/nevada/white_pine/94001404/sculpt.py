#!/usr/bin/env python3
"""American Legion Hall (24 Fourth St., McGill).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
c.1918 American Legion Hall 1-story balloon-frame shiplap, hipped asphalt (orig wood shingle) roof exposed curved rafter ends flared eaves, shed porch central main facade square posts crossed-plank balustrade 4 steps W, central S door transom, 5x 6/6 sash E/W walls (Photo 1).
MATCH: score 39.5 at 0.5m margin 15.9. Chosen GERS 7c8a0a76-2bea-4800-8c12-23cfa3e08c81 v2, 200.4 m2,
dist 0.5 m, score 39.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.5m'].
Anchor = footprint ring vertex-mean (-114.7790248, 39.4037124), never NRHP point.
Frame u at 69 deg (footprint long axis), front -v. Heights eave 3.6 /
total 5.4 m from text/photos/Overture height 5.206631183624268.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="94001404"; NAME="American Legion Hall"; GERS="7c8a0a76-2bea-4800-8c12-23cfa3e08c81"
ANG=69; EAVE=3.6; TOTAL=5.4
WALL=[0.86, 0.80, 0.68, 1]; ROOF=[0.38, 0.32, 0.26, 1]; ACCENT=[0.30, 0.36, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-114.7790248, 39.4037124)
FOOTPRINTS=[
 {'gersId': '7c8a0a76-2bea-4800-8c12-23cfa3e08c81', 'version': 2, 'outline': [[-114.7790311, 39.4038174], [-114.7791201, 39.4036374], [-114.7790185, 39.4036074], [-114.7789295, 39.4037874], [-114.7790311, 39.4038174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000484442a5dbb15cc02347df49b0b34340004a8d1addb15cc0a338ec63aab34340a81e6970dbb15cc038b64368a9b34340f0181efbd9b15cc0b8c4364eafb34340484442a5dbb15cc02347df49b0b34340",-114.7790248,39.4037124)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: central shed porch only, crossed-plank balustrade, flared eaves,
    # 5x 6/6 sash on E/W end walls only, undocumented chimney removed.
    s.box(-10.55,10.55,-4.55,4.55,0,0.32,mat='trim')  # plank crawl-space skirt
    s.walls(-10.4,10.4,-4.4,4.4,0.32,3.60)  # shiplap hall
    s.roof_hip(-10.4,10.4,-4.4,4.4,3.38,3.85,1.6,over=0.95)  # flared eave skirt
    s.roof_hip(-10.4,10.4,-4.4,4.4,3.60,5.40,3.1,over=0.70)
    s.brackets(((-10.4,-5.15),(10.4,-5.15)),3.48,n=15); s.brackets(((-10.4,5.15),(10.4,5.15)),3.48,n=15)  # curved rafter ends
    for v in (-3.52,-1.76,0,1.76,3.52):  # five 6/6 sash, E and W walls only
        lf(-10.42,v,0.95,1.05,2.95); rt(10.42,v,0.95,1.05,2.95)
    fr(-4.42,0,1.25,0.32,2.72,'door'); fr(-4.42,0,1.25,2.78,3.22)  # central S door + 3-light transom
    s.box(-3.1,3.1,-6.75,-4.4,0.30,0.58,mat='trim')  # central porch deck
    s.roof_shed_v(-3.1,3.1,-6.75,-4.4,3.02,3.62,over=0.30)  # shed porch roof
    for u in (-2.85,0,2.85): s.box(u-0.14,u+0.14,-6.62,-6.34,0.58,3.02,mat='trim')  # square posts
    s.rail(((-2.85,-6.58),(2.85,-6.58)),0.62,1.52,n=11)
    for i in range(9):  # crossed-plank balustrade (stepped diagonals)
        u=-2.55+i*0.64; s.box(u-0.30,u+0.30,-6.66,-6.50,0.72+ (i%3)*0.26,0.94+(i%3)*0.26,mat='trim')
        s.box(u-0.30,u+0.30,-6.66,-6.50,1.24-(i%3)*0.26,1.46-(i%3)*0.26,mat='trim')
    s.steps(((-3.1,-6.75),(-3.1,-4.4)),0.5,w=1.9,top=0.58,n=4)  # 4 steps, west end of porch
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6/total 5.4 m from Section 7/photos; Overture height 5.206631183624268. Match: score 39.5 at 0.5m margin 15.9",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
