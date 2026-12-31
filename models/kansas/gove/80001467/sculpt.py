#!/usr/bin/env python3
"""Grainfield Opera House (80001467), Main and 3rd Sts., Grainfield.
Evidence: 1887 two-story brick opera house, SW corner Main/3rd facing east, 50x100ft, stone foundation/water table, ornate Mesker Bros cast/galvanized-iron front: double storefront (double doors, display windows, cast-iron columns), five-bay upper front with fleur-de-lis motif and arched heads, central pedimented parapet tablet 'OPERA'; nearly-flat metal roof behind parapet, pitched on three sides; south enclosed exterior stair to auditorium, small upper windows stone lintels/sills, 2 chimneys S wall; rear cellar/ground entrances, open stair, hoist beam, brick-arch windows; north paired openings stone lintels/keystones, full-size upper windows, 3 chimneys N wall. Photos PDF viewed (east front).
MATCH: score 90.0 point-in-footprint, dist 0, area 516.3m2, margin 61.9 over 1150m2 merged southern neighbour (rejected); 16.7x30.8m vs documented 15.2x30.5m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.7m at -90deg, v depth 30.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001467"; NAME="Grainfield Opera House"; GERS="4e1f6cc5-83c3-48dc-8c7f-3900fbf48e03"
ANG=-90; EAVE=8.6; TOTAL=11.15; W=16.7; D=30.8
WALL=[0.62, 0.42, 0.32, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-100.4657399, 39.1133571)
FOOTPRINTS=[{'gersId': '4e1f6cc5-83c3-48dc-8c7f-3900fbf48e03', 'version': 2, 'outline': [[-100.4655619, 39.1132812], [-100.4655612, 39.113432], [-100.4659179, 39.113433], [-100.4659186, 39.1132822], [-100.4655619, 39.1132812]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dfb023c4cb1d59c036a094ff7f8e4340561234c1cb1d59c0f22895f0848e4340bec74f99d11d59c0c2a4f8f8848e434047663f9cd11d59c0061cf807808e4340dfb023c4cb1d59c036a094ff7f8e4340",-100.4657399,39.1133571)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-8.35,8.35,-15.4,15.4,0,EAVE)
    s.roof_hip(-8.0,8.0,-15.0,14.6,EAVE,8.95,7.0,over=0.15)  # stage5: nearly-flat metal roof behind parapet
    s.box(-8.35,8.35,15.15,15.55,0,9.5,mat='accent')  # ornamental iron front plane
    # Stage 2
    F=((-8.35,15.55),(8.35,15.55)); Bk=((8.35,-15.4),(-8.35,-15.4)); Lf=((-8.35,-15.4),(-8.35,15.4)); Rt=((8.35,15.4),(8.35,-15.4))
    for cu in (-6.68,-3.34,0,3.34,6.68):  # five bays, paired sash under arched heads (stage5)
        for du in (-0.48,0.48): s.win(F,(cu+du+8.35)/16.7,0.78,4.85,7.85,'arch')
    for cu in (-6.68,-3.34,0,3.34,6.68): s.win(F,(cu+8.35)/16.7,0.42,8.22,8.64,'disc',mat='trim')  # fleur-de-lis motif medallions on frieze
    for t in (0.14,0.36,0.64,0.86): s.win(F,t,2.6,0.5,3.6)  # storefront display windows
    s.win(F,0.25,1.7,0.2,3.4,'door'); s.win(F,0.75,1.7,0.2,3.4,'door')  # double storefront doors
    for t in (0.15,0.32,0.5,0.68,0.85): s.win(Lf,t,1.0,5.2,7.6); s.win(Rt,t,1.2,5.0,7.8)  # S small / N full-size upper
    for t in (0.25,0.55,0.8): s.win(Lf,t,1.0,1.2,3.2); s.win(Rt,t,1.1,1.0,3.4)
    s.win(Bk,0.3,1.2,0.2,2.8,'door'); s.win(Bk,0.62,1.2,4.6,7.0,'door')  # rear ground + upper doors
    for t in (0.15,0.48,0.82): s.win(Bk,t,1.1,5.0,7.6,'arch')
    # Stage 3
    s.box(-8.5,8.5,15.4,15.82,8.12,8.68,mat='trim')  # proud iron-front cornice (stage5)
    s.box(-8.5,8.5,15.4,15.8,4.02,4.62,mat='trim')   # proud storefront entablature
    for u in (-8.05,-5.01,-1.67,1.67,5.01,8.05): s.box(u-0.15,u+0.15,15.5,15.74,4.62,8.12,mat='trim')  # iron pilasters between bays
    s.box(-2.6,2.6,15.15,15.72,9.5,10.35,mat='accent')  # central pedimented parapet tablet
    s.box(-2.2,2.2,15.72,15.86,9.68,10.18,mat='trim')  # 'OPERA' inscription panel (lettering not modelled)
    s.pyramid(0,15.44,2.78,0.4,10.35,TOTAL,mat='accent')  # pediment cap
    for u in (-8.1,-4.9,-1.65,1.65,4.9,8.1): s.column(u,15.62,0.2,4.15,0.14,mat='trim')  # cast-iron storefront columns
    for v in (-8,4): s.chimney(-7.9,v,8.2,10.3,0.75)  # 2 south-wall chimneys
    for v in (-10,0,10): s.chimney(7.9,v,8.2,10.3,0.75)  # 3 north-wall chimneys
    s.box(-9.3,-8.35,2,12,0,4.6,mat='wall')  # south enclosed exterior stair to auditorium (stage5, was landing only)
    s.roof_shed_u(-9.3,-8.35,2,12,4.25,5.0,over=0.15)
    s.win(((-9.3,12),(-9.3,2)),0.5,0.8,2.2,3.9)  # stair window, south face
    s.win(((-9.3,1.8),(-8.35,1.8)),0.5,1.0,0.15,2.35,'door')  # stair entry (plane offset out of stair box)
    s.steps(Bk,0.62,w=1.4,top=4.6,n=8)  # rear open stair to upper door
    s.box(1.8,2.0,-16.3,-15.4,7.6,7.85,mat='trim')  # rear hoist beam
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/parapet 9.5m/total 11.15m pediment (stage5) from two-story form + photo proportion vs 16.7m front; Overture height 5.98m rejected as too low for two stories+parapet.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
