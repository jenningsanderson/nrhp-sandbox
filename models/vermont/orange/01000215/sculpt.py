#!/usr/bin/env python3
"""South Tunbridge Methodist Episcopal Church (01000215), Tunbridge, Orange County, VT.
Evidence: 1833 Late Federal 1.5-story 3x3-bay brick church, American common bond, stone foundation, boxed cornice with partial returns, 8/12 gray slate roof, square hipped-roof clapboard belfry above east facade (Sec.7). Front (east): two 9-panel doors flanking central 6/6 windows main+second floor, windows over doors capped by elliptical green wooden fans with sunburst/diamond motif, larger fan in gable. Sides: three recessed 6/6 windows equidistant. Belfry louvered opening all sides except west, each fan-capped. Photos 1-4 viewed (front+side looking NW, rear, fan detail); community house to south is separate candidate, not modelled.
Match: score 38.5, 1.5m from NRHP point, nearest; 3x4-bay community house candidate 2ec89641 (17.6m, 272m2) explicitly rejected as the 1920 community house south of church.
Footprint problem: none.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 155.7 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='01000215'; NAME='South Tunbridge Methodist Episcopal Church'; GERS='198fa3d6-bff0-4d97-8350-e152300dfee3'
ANG=155.7; EAVE=5.2; TOTAL=12.2
WALL=[0.52, 0.27, 0.2]; ROOF=[0.32, 0.34, 0.38]; ACCENT=[0.16, 0.3, 0.22]; TEXTURE='brick'
ANCHOR=(-72.50155330000001, 43.856757775)
FOOTPRINTS=[
 {'gersId': '198fa3d6-bff0-4d97-8350-e152300dfee3', 'version': 2, 'outline': [[-72.5014565, 43.856811], [-72.5015632, 43.8568453], [-72.5016501, 43.8567045], [-72.5015434, 43.8566703], [-72.5014565, 43.856811]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000077f700dd172052c031ed9bfbabed45402338899c192052c09c9d561baded4540406205091b2052c003eb387ea8ed454094217d49192052c02dfa545fa7ed454077f700dd172052c031ed9bfbabed4540',-72.50155330000001,43.856757775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.7,4.7,-8.6,8.6,0,5.2)
    s.roof_gable(-4.7,4.7,-8.6,8.6,5.2,8.6,axis="v")
    s.walls(-1.5,1.5,-8.2,-5.2,8.0,10.6,mat="trim")
    for u in (-2.8,2.8):
        s.win(((-4.7,-8.6),(4.7,-8.6)),(u+4.7)/9.4,1.25,0.15,2.4,"door")
        s.win(((-4.7,-8.6),(4.7,-8.6)),(u+4.7)/9.4,1.1,3.1,4.7)
    s.win(((-4.7,-8.6),(4.7,-8.6)),0.5,1.1,0.9,2.7); s.win(((-4.7,-8.6),(4.7,-8.6)),0.5,1.1,3.1,4.7)
    for x in (-4.7,4.7):
        for v in (-5.2,0,5.2):
            s.win(((x,-8.6),(x,8.6)),(v+8.6)/17.2,1.05,1.15,3.35)  # recessed 6/6 sash, not arched
            s.win(((x,-8.6),(x,8.6)),(v+8.6)/17.2,1.1,3.62,4.22,"disc",mat="accent")  # green elliptical fan over
    # belfry louvered opening all sides EXCEPT west (rear, v=-5.2 face blank)
    for seg in (((-1.5,-8.2),(1.5,-8.2)),((-1.5,-8.2),(-1.5,-5.2)),((1.5,-8.2),(1.5,-5.2))):
        s.win(seg,0.5,0.85,8.7,10.05,"arch")
        s.win(seg,0.5,0.95,10.08,10.55,"disc",mat="accent")  # fan cap
    s.steps(((-4.7,-8.6),(4.7,-8.6)),0.2,w=1.7,top=0.45,n=3); s.steps(((-4.7,-8.6),(4.7,-8.6)),0.8,w=1.7,top=0.45,n=3)

    s.band(-4.7,4.7,-8.6,8.6,0,0.55,mat="accent",off=0.05)
    s.band(-4.7,4.7,-8.6,8.6,4.85,5.2,mat="trim",off=0.1)
    for u in (-2.8,0,2.8): s.win(((-4.7,-8.6),(4.7,-8.6)),(u+4.7)/9.4,1.35,4.72,5.35,"disc",mat="accent")
    s.win(((-4.7,-8.6),(4.7,-8.6)),0.5,1.7,6.1,7.3,"disc",mat="accent")
    s.pyramid(0,-6.7,1.85,1.85,10.6,12.2,mat="roof")
    s.box(-0.12,0.12,-6.82,-6.58,12.2,12.75,mat="accent")

    # --- stage-5 fix: rear elevation, fan sunburst/diamond, belfry louvers ---
    for u in (-2.4,2.4): s.win(((-4.7,8.6),(4.7,8.6)),(u+4.7)/9.4,1.05,1.15,3.35)  # rear 2 windows, no fans
    s.box(-0.38,0.38,8.5,8.95,0,8.75,mat="wall"); s.box(-0.5,0.5,8.42,9.02,8.55,8.85,mat="accent")  # rear brick chimney
    for u in (-2.8,0,2.8):  # sunburst rays + diamond on front fans
        s.box(u-0.045,u+0.045,-8.78,-8.62,4.78,5.3,mat="trim")
        for sg in (-1,1):
            for i in range(3): s.box(u+sg*(0.14+i*0.17)-0.05,u+sg*(0.14+i*0.17)+0.05,-8.78,-8.62,4.82+i*0.15,4.94+i*0.15,mat="trim")
        s.box(u-0.11,u+0.11,-8.8,-8.62,4.93,5.15,mat="trim")
    s.box(-0.05,0.05,-8.78,-8.62,6.15,7.25,mat="trim")  # gable fan rays/diamond
    for sg in (-1,1):
        for i in range(4): s.box(sg*(0.18+i*0.19)-0.055,sg*(0.18+i*0.19)+0.055,-8.78,-8.62,6.25+i*0.2,6.4+i*0.2,mat="trim")
    s.box(-0.14,0.14,-8.8,-8.62,6.56,6.84,mat="trim")
    for u in (-3.65,3.65): s.box(u-0.09,u+0.09,-8.78,-8.62,6.35,6.75,mat="accent")  # diamond iron plates flanking attic fan
    for h in (9.0,9.35,9.7): s.box(-0.42,0.42,-8.34,-8.2,h,h+0.09,mat="trim")  # belfry louver slats, front
    for x in (-1.5,1.5):
        for h in (9.0,9.35,9.7): s.box(x-0.07,x+0.07,-7.12,-6.28,h,h+0.09,mat="trim")
    for x in (-4.7,4.7):  # recessed side-window trim jambs/sills
        o=0.1 if x>0 else -0.1
        for v in (-5.2,0,5.2):
            s.box(x+o-0.06,x+o+0.06,v-0.66,v-0.52,1.05,3.45,mat="trim"); s.box(x+o-0.06,x+o+0.06,v+0.52,v+0.66,1.05,3.45,mat="trim")
            s.box(x+o-0.08,x+o+0.08,v-0.7,v+0.7,1.0,1.16,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, ridge 8.6m (8/12 slate), hipped belfry to 12.2m from photo proportions; Overture height 3.7m is below eave and not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
