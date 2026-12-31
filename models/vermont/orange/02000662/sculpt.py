#!/usr/bin/env python3
"""West Fairlee Center Church (02000662), West Fairlee, Orange County, VT.
Evidence: 1855 Greek Revival two-story church, 40x50ft, 3 bays gable front and eave sides, standing-seam metal roof, clapboard, rubblestone foundation, pedimented gable/full entablature/24in paneled corner pilasters, triangular louvered pediment fan (Sec.7). Paired paneled entry doors either side of gable front (south), classical surrounds; 20/20 sash 9ft1.5x50in with louvered shutters on eave sides, 8/8 over doors + 20/20 between on facade. Paneled block steeple, louvered octagonal belfry, hexagonal spire (1973) with ball+weathervane. Cement-block chimney with gabled cricket on west slope. Photos 1-3 viewed.
Match: named 'West Fairlee Center Church', score 38.9, 26.1m; nearer unnamed 43e5f421 (25.1m, 89m2) and 0698e563 rejected by name/size (40x50ft=186m2 vs chosen 224m2 inflated ML outline).
Footprint problem: ML outline inflated ~20% over documented 40x50ft; modelled at documented dimensions inside footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -34.3 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='02000662'; NAME='West Fairlee Center Church'; GERS='a0862393-9e4b-40f5-980f-3bc52e2ac5e2'
ANG=-34.3; EAVE=5.6; TOTAL=19.5
WALL=[0.93, 0.92, 0.88]; ROOF=[0.42, 0.45, 0.48]; ACCENT=[0.14, 0.16, 0.15]; TEXTURE='clapboard'
ANCHOR=(-72.225352575, 43.942926299999996)
FOOTPRINTS=[
 {'gersId': 'a0862393-9e4b-40f5-980f-3bc52e2ac5e2', 'version': 2, 'outline': [[-72.2253406, 43.9428305], [-72.2252254, 43.9429557], [-72.2253646, 43.9430221], [-72.2254797, 43.9428969], [-72.2253406, 43.9428305]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000081ddfafa6b0e52c0ee9579abaef84540a0cecb176a0e52c0d489bac5b2f8454046aba45f6c0e52c0df73bbf2b4f845405c5a68426e0e52c0f97f7ad8b0f8454081ddfafa6b0e52c0ee9579abaef84540',-72.225352575,43.942926299999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-7.6,7.6,0,5.6)
    s.roof_gable(-6.1,6.1,-7.6,7.6,5.6,9.2,axis="v")
    s.walls(-1.7,1.7,-7.3,-3.9,8.6,12.4,mat="trim")
    for u in (-3.9,3.9):
        s.win(((-6.1,-7.6),(6.1,-7.6)),(u+6.1)/12.2,1.2,0.15,2.6,"door")
        s.win(((-6.1,-7.6),(6.1,-7.6)),(u+6.1)/12.2,1.15,3.3,5.1)
        s.steps(((-6.1,-7.6),(6.1,-7.6)),(u+6.1)/12.2,w=1.6,top=0.5,n=3)
    s.win(((-6.1,-7.6),(6.1,-7.6)),0.5,1.3,0.8,3.6)
    for x in (-6.1,6.1):
        for v in (-4.6,0,4.6):
            s.win(((x,-7.6),(x,7.6)),(v+7.6)/15.2,1.3,0.8,3.6)
            s.box(x-0.06,x+0.06,v-1.05,v-0.72,0.8,3.6,mat="accent"); s.box(x-0.06,x+0.06,v+0.72,v+1.05,0.8,3.6,mat="accent")
    for seg in (((-1.7,-7.3),(1.7,-7.3)),((-1.7,-3.9),(1.7,-3.9)),((-1.7,-7.3),(-1.7,-3.9)),((1.7,-7.3),(1.7,-3.9))):
        s.win(seg,0.5,1.0,10.2,12.0,"arch")

    s.band(-6.1,6.1,-7.6,7.6,0,0.45,mat="accent",off=0.05)
    s.band(-6.1,6.1,-7.6,7.6,5.15,5.6,mat="trim",off=0.12)
    for u in (-5.85,5.85): s.box(u-0.3,u+0.3,-7.75,-7.55,0,5.6,mat="trim")
    for i,w in enumerate((1.7,1.3,0.9,0.5)):  # triangular louvered pediment fan (stepped)
        s.box(-w/2,w/2,-7.78,-7.6,6.55+i*0.3,6.82+i*0.3,mat="accent")
    s.band(-1.7,1.7,-7.3,-3.9,12.05,12.4,mat="trim",off=0.14)
    s.cyl(0,-5.6,1.55,12.4,14.6,mat="trim",seg=8)
    for i in range(8):
        a=i*math.pi/4; s.box(1.45*math.cos(a)-0.32,1.45*math.cos(a)+0.32,-5.6+1.45*math.sin(a)-0.1,-5.6+1.45*math.sin(a)+0.1,12.8,14.2,mat="accent")
    s.cone(0,-5.6,1.5,14.6,19.2,mat="trim",seg=6)
    s.box(-0.07,0.07,-5.67,-5.53,19.2,19.85,mat="accent")
    s.chimney(-4.6,1.5,6.8,8.6,w=0.7,mat="accent")

    # --- stage-5 fix: legible gable front, shutters/muntins, rear attic window ---
    for u in (-3.9,3.9):  # classical door surrounds: paneled pilasters + entablature
        for du in (-0.85,0.85): s.box(u+du-0.14,u+du+0.14,-7.82,-7.6,0.1,2.75,mat="trim")
        s.box(u-1.05,u+1.05,-7.86,-7.6,2.75,3.05,mat="trim"); s.box(u-0.9,u+0.9,-7.8,-7.62,0.05,0.2,mat="accent")
        for h in (0.75,1.45,2.1): s.box(u-0.55,u+0.55,-7.74,-7.62,h,h+0.08,mat="trim")  # door panels
    for u,w,h0,h1 in ((-3.9,1.15,3.3,5.1),(3.9,1.15,3.3,5.1),(0,1.3,0.8,3.6)):  # 8/8 over doors, 20/20 between
        for du in (-(w/2+0.3),w/2+0.3):  # louvered shutters
            s.box(u+du-0.26,u+du+0.26,-7.76,-7.6,h0,h1,mat="accent")
            for i in range(6): s.box(u+du-0.24,u+du+0.24,-7.8,-7.74,h0+0.25+i*(h1-h0-0.4)/6,h0+0.32+i*(h1-h0-0.4)/6,mat="trim")
        for i in range(1,5): s.box(u-w/2,u+w/2,-7.74,-7.64,h0+i*(h1-h0)/5,h0+i*(h1-h0)/5+0.05,mat="trim")  # muntin bars
        s.box(u-0.03,u+0.03,-7.74,-7.64,h0,h1,mat="trim")
    for x in (-6.1,6.1):  # eave-side 20/20: shutter slats + muntin grid
        o=0.12 if x>0 else -0.12
        for v in (-4.6,0,4.6):
            for i in range(1,6): s.box(x+o-0.05,x+o+0.05,v-0.65,v+0.65,0.8+i*2.8/6,0.85+i*2.8/6,mat="trim")
            s.box(x+o-0.05,x+o+0.05,v-0.03,v+0.03,0.8,3.6,mat="trim")
            for dv in (-0.88,0.88):
                for i in range(7): s.box(x+o-0.06,x+o+0.06,v+dv-0.15,v+dv+0.15,1.0+i*0.36,1.07+i*0.36,mat="trim")
    s.win(((-6.1,7.6),(6.1,7.6)),0.5,0.55,6.1,7.7)  # small 2x8 north attic window
    s.box(-0.75,0.75,-7.8,-7.62,5.25,5.5,mat="trim")  # entablature band under pediment
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m, ridge 9.2m, steeple/belfry/spire to 19.5m from photos; Overture height 3.3m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
