#!/usr/bin/env python3
"""McGill Drug Store (11 4th St., McGill).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
McGill Drug Store rectangular wood-frame vernacular commercial, corrugated steel walls N/S/E + shallow gable corrugated roof, concrete foundation, false front W aluminum siding 1962 shed addition N, corrugated awning, oval Rexall neon sign, recessed entry display windows, brick chimney E, cement-block furnace addition rear (Photos 1-2).
MATCH: score 110 point-in-footprint name-sim 0.80 McGill Drugstore Museum. Chosen GERS c41d23d3-f72c-4310-abf4-f5eb9fc7079a v2, 176.0 m2,
dist 0.0 m, score 110.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.80 'McGill Drugstore Museum'"].
Anchor = footprint ring vertex-mean (-114.77869927500001, 39.404544525), never NRHP point.
Frame u at 159 deg (footprint long axis), front -v. Heights eave 4.2 /
total 6.3 m from text/photos/Overture height 3.685206651687622.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="97001301"; NAME="McGill Drug Store"; GERS="c41d23d3-f72c-4310-abf4-f5eb9fc7079a"
ANG=159; EAVE=4.2; TOTAL=6.3
WALL=[0.62, 0.63, 0.60, 1]; ROOF=[0.50, 0.51, 0.48, 1]; ACCENT=[0.72, 0.20, 0.16, 1]; TEXTURE="metal"
ANCHOR=(-114.77869927500001, 39.404544525)
FOOTPRINTS=[
 {'gersId': 'c41d23d3-f72c-4310-abf4-f5eb9fc7079a', 'version': 2, 'outline': [[-114.7786222, 39.4044748], [-114.778581, 39.404557], [-114.7787767, 39.4046143], [-114.7788172, 39.404532], [-114.7786222, 39.4044748]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000223c35f2d4b15cc030078bd4c5b343405e126745d4b15cc0162f1686c8b34340c1583a7ad7b15cc039ffc066cab34340fde31824d8b15cc0be175fb4c7b34340223c35f2d4b15cc030078bd4c5b34340",-114.77869927500001,39.404544525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: false front as full-width west parapet, shallow corrugated gable,
    # corrugated walls/roof (metal texture), awning, oval sign, additions.
    s.box(-9.0,9.0,-4.85,4.85,0,0.35,mat='trim')  # concrete foundation
    s.walls(-8.8,8.8,-4.7,4.7,0.35,4.20)  # corrugated-steel walls N/S/E
    s.roof_gable(-8.8,8.8,-4.7,4.7,4.20,5.05,axis='u',over=0.28)  # shallow corrugated gable
    s.box(8.68,9.18,-4.85,4.85,0.35,6.30,mat='trim')  # false front, aluminum siding, full width
    s.box(8.58,9.28,-4.95,4.95,6.30,6.48,mat='roof')
    rt(9.20,-3.35,2.3,0.75,3.05,m='roof'); rt(9.20,0.75,2.3,0.75,3.05,m='roof')  # display windows
    rt(9.20,-1.30,1.15,0.35,2.95,'door',m='roof')  # recessed offset entry
    s.roof_shed_u(9.18,10.75,-4.65,2.05,3.38,3.08,over=0.12,mat='roof')  # corrugated awning
    for v in (-4.4,1.8): s.column(10.55,v,0,3.10,0.06)
    rt(9.20,-0.55,1.65,4.35,6.00,'disc',m='accent')  # oval Rexall sign (no lettering)
    s.box(9.18,10.45,-0.68,-0.42,4.45,5.90,mat='accent')
    bk(4.72,0,1.7,2.45,3.65,m='roof')  # 12-pane window, centre south facade, high
    bk(4.72,-5.2,1.7,2.75,3.55,m='roof'); bk(4.72,5.2,1.7,2.75,3.55,m='roof')  # 6x6 sliders
    fr(-4.72,-4.0,1.4,2.6,3.6,m='roof')
    s.walls(3.2,8.8,-6.35,-4.7,0.35,3.15,mat='trim')  # 1962 shed addition, north
    s.roof_shed_v(3.2,8.8,-6.35,-4.7,2.95,3.55,over=0.22,mat='roof')
    s.walls(-10.35,-8.8,-1.6,1.6,0.35,3.05,mat='trim')  # cement-block furnace addition, rear
    s.box(-10.35,-8.8,-1.6,1.6,3.05,3.28,mat='roof')
    s.chimney(-8.95,3.05,3.4,5.85,0.72,mat='accent')  # exterior brick chimney, east
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2/total 6.3 m from Section 7/photos; Overture height 3.685206651687622. Match: score 110 point-in-footprint name-sim 0.80 McGill Drugstore Museum",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
