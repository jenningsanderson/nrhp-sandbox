#!/usr/bin/env python3
"""Riverside (71000272), 100 Vibbert Ave., Fort Benning, Georgia.
Evidence: Riverside / Quarters No.1 Fort Benning: moved meeting-house nucleus with c.1910-19 additions, large porch all the way around, 2 kitchens, upstairs bedrooms, 3 chimneys (living room, dining room, between kitchens). Photo 1 viewed: two-story white house, full-width two-story porch with slender columns, central one-story portico with balcony above, broad hipped/gabled roof behind porch roof, dark shutters/openings, symmetrical bays.
MATCH: Chosen ee083de4 score 90.0 point-in-footprint, dist 0.0m, area 571.7m2, height 6.18m, margin 61.5. Irregular outline modelled as main block + north bump; porch modelled inside footprint edge.
Frame: u at 5.3deg, explicit dimensions/features from evidence; no generator."""
import sys
from pathlib import Path
REF="71000272"; NAME="Riverside"; GERS="ee083de4-8354-4aba-abf3-7acf48d8b2bb"
ANG=5.3; EAVE=7.4; TOTAL=10.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.3, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-84.95930063,32.36713909)
FOOTPRINTS=[{'gersId': 'ee083de4-8354-4aba-abf3-7acf48d8b2bb', 'version': 4, 'outline': [[-84.9592825, 32.3670825], [-84.9592793, 32.3670533], [-84.9590931, 32.367068], [-84.9591101, 32.3672221], [-84.9592032, 32.3672147], [-84.9592067, 32.3672462], [-84.9593184, 32.3672373], [-84.9593142, 32.3672001], [-84.959394, 32.3671938], [-84.9593873, 32.3671332], [-84.9594924, 32.3671249], [-84.959483, 32.3670395], [-84.9593208, 32.3670523], [-84.9593238, 32.3670793], [-84.9592825, 32.3670825]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000002486de2643d55c08b37328ffc2e4040b54e01d5643d55c0c7b13f9afb2e40406f9406c8613d55c03eb48f15fc2e4040da30540f623d55c029ef3e22012f4040fd8dd195633d55c0238e2be4002f4040a9a67fa4633d55c0464a69ec012f4040de9c0079653d55c088afc0a1012f4040a8e56267653d55c0414bb269002f4040a27e17b6663d55c0a125d934002f4040a86cfd99663d55c04ea37f38fe2e4040adb0cf52683d55c00d86dff2fd2e40405a84622b683d55c08b6b7c26fb2e4040d8971183653d55c0f635dc91fb2e404091d1a68f653d55c0f0445a74fc2e404002486de2643d55c08b37328ffc2e4040",-84.95930063,32.36713909)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-15,15,-6.5,6.0,0,EAVE)
    s.walls(-4,8,6.0,10.0,0,6.8)                 # north addition bump
    s.roof_hip(-15,15,-6.5,6.0,EAVE,TOTAL,4.5,over=0.4)
    s.roof_hip(-4,8,6.0,10.0,6.8,8.8,3.0,over=0.35)

    F=((-15,-6.5),(15,-6.5)); Bk=((15,6.0),(-15,6.0))
    for t in (0.08,0.2,0.32,0.68,0.8,0.92):
        s.win(F,t,1.25,0.9,3.3); s.win(F,t,1.25,4.3,6.7)
    s.win(F,0.5,1.8,0.15,3.4,'door'); s.win(F,0.5,1.5,4.2,6.8,'door')
    for t in (0.15,0.35,0.65,0.85):
        s.win(Bk,t,1.2,0.9,3.3); s.win(Bk,t,1.2,4.3,6.7)
    for seg in (((-15,6.0),(-15,-6.5)),((15,-6.5),(15,6.0))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.2,0.9,3.3); s.win(seg,t,1.2,4.3,6.7)

    # stage-5: substantial gallery - thick decks/floors, sturdy columns, rails
    # (porch extends beyond main-wall footprint, as in photo; see README)
    s.box(-16.2,16.2,-9.6,-6.4,0,0.3,mat='trim'); s.box(-18.0,-14.9,-9.6,6.0,0,0.3,mat='trim'); s.box(14.9,18.0,-9.6,6.0,0,0.3,mat='trim')
    s.box(-16.2,16.2,-9.6,-6.4,3.6,3.95,mat='roof')
    s.box(-16.2,16.2,-9.6,-6.4,7.05,7.4,mat='roof')
    s.box(-18.0,-14.9,-9.6,6.0,3.6,3.95,mat='roof'); s.box(14.9,18.0,-9.6,6.0,3.6,3.95,mat='roof')
    s.box(-18.0,-14.9,-9.6,6.0,7.05,7.4,mat='roof'); s.box(14.9,18.0,-9.6,6.0,7.05,7.4,mat='roof')
    for u in range(-16,17,4):
        s.column(u,-9.3,0.3,3.6,0.27); s.column(u,-9.3,3.95,7.05,0.23)
    for v in (-5,-1,3,5.8):
        s.column(-17.7,v,0.3,3.6,0.27); s.column(17.7,v,0.3,3.6,0.27)
        s.column(-17.7,v,3.95,7.05,0.23); s.column(17.7,v,3.95,7.05,0.23)
    s.rail(((-16,-9.35),(-4.2,-9.35)),0.3,1.15,n=15); s.rail(((4.2,-9.35),(16,-9.35)),0.3,1.15,n=15)
    s.rail(((-16,-9.35),(16,-9.35)),3.95,4.8,n=25)
    for sx in (-17.75,17.75):
        s.rail(((sx,-9.3),(sx,5.9)),0.3,1.15,n=16); s.rail(((sx,-9.3),(sx,5.9)),3.95,4.8,n=16)
    for t in (0.08,0.2,0.32,0.68,0.8,0.92):  # dark shutters flanking front bays (photo)
        cu=-15+30*t
        for du in (-0.95,0.95):
            s.box(cu+du-0.22,cu+du+0.22,-6.62,-6.52,0.9,3.3,mat='accent')
            s.box(cu+du-0.22,cu+du+0.22,-6.62,-6.52,4.3,6.7,mat='accent')
    # central one-story portico + balcony (photo), enlarged
    s.box(-4.0,4.0,-12.0,-9.4,0,0.3,mat='trim')
    s.box(-4.0,4.0,-12.0,-9.4,3.85,4.2,mat='trim')
    for u in (-3.7,-1.25,1.25,3.7): s.column(u,-11.7,0.3,3.85,0.25)
    s.rail(((-3.9,-11.85),(3.9,-11.85)),4.2,5.05,n=13)
    s.rail(((-3.9,-11.85),(-3.9,-9.5)),4.2,5.05,n=4); s.rail(((3.9,-11.85),(3.9,-9.5)),4.2,5.05,n=4)
    for u,v in ((-9,0),(0,1),(9,0)): s.chimney(u,v,8.2,10.2,0.85)  # capped at total height
    s.steps(((-2,-12.0),(2,-12.0)),0.5,w=3.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.2m from nomination/photo proportion; Overture height 6.182581901550293.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ga2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
