#!/usr/bin/env python3
"""Governor's Mansion (606 Mountain St., Carson City).
Evidence: Governor's Mansion, 606 Mountain (1908-09, Ferris; restored 1967-68). NPS Text Section 7 + Photos pp.1-3 viewed (head-on W view, i.e. E front). 16-room two-story white frame neo-Classical/Georgian rectangle, massive Jeffersonian portico E with full pediment on six Ionic columns grouped in 3s at corners, smaller Ionic columns support upper/lower galleries wrapping front (E), south and rear, stone base/full basement, slate low-pitch roof, wide classical eaves, corner Ionic pilasters, stone fireplace rear W. Carriage house/bungalow/garage separate, NOT modelled.
MATCH: Assumptive flagged: top score 27.2, dist 12.8 m (<=25 m), margin only 2.4 over overlapping ML polygon 6ff6471f (573 m2, S) - duplicate/overlap flag; chosen 712 m2 polygon covers mansion+galleries. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76002242"; NAME="Governor's Mansion"; GERS="923cd61c-f871-4c00-9ef6-52dee2413b90"
ANG=0; EAVE=8.6; TOTAL=13.4
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.3, 0.3, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-119.77348286666667,39.167769299999996)
FOOTPRINTS=[
 {'gersId': '923cd61c-f871-4c00-9ef6-52dee2413b90', 'version': 4, 'outline': [[-119.7733628, 39.1678094], [-119.7733624, 39.1678377], [-119.7735716, 39.1678392], [-119.7735711, 39.1678808], [-119.7737441, 39.1678821], [-119.7737469, 39.1676575], [-119.7735753, 39.1676563], [-119.7735747, 39.1677028], [-119.7733628, 39.1677012], [-119.7733625, 39.1677283], [-119.7732806, 39.1677276], [-119.7732796, 39.1678087], [-119.7733628, 39.1678094]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005a7cafc67ef15dc00f7b46c77a95434030fd01c57ef15dc09744acb47b95434052c7743282f15dc0507e41c17b9543405ee85b3082f15dc02bd0381e7d954340453ef90585f15dc0ba8a20297d95434069b8b71185f15dc0edb60bcd75954340949ff94182f15dc0f3bbfac275954340d560753f82f15dc04cb90c49779543405a7cafc67ef15dc0ffbfa03b77954340fb5c6dc57ef15dc08d8ef51e7895434067e8e96d7df15dc07b511619789543407e2ab8697df15dc0fd3d67c17a9543405a7cafc67ef15dc00f7b46c77a954340",-119.77348286666667,39.167769299999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-16.5,15.5,-11.5,11.5,0,0.9,mat='trim')  # stone base
    s.walls(-14,8,-9,9,0.9,8.6)  # rectangular main block
    s.roof_hip(-14,8,-9,9,8.6,11.2,5.5,over=0.45)  # stage 5: unwarped low-pitch slate roof
    # Stage 5: wrap galleries as perimeter decks only (was solid slabs warping roof)
    for h0,h1 in ((0.62,0.9),(4.25,4.5),(8.35,8.6)):
        s.box(-16.2,10.5,-11.2,-9.0,h0,h1,mat='trim'); s.box(-16.2,10.5,9.0,11.2,h0,h1,mat='trim')
        s.box(-16.2,-14.0,-9.0,9.0,h0,h1,mat='trim'); s.box(8.0,10.5,-9.0,9.0,h0,h1,mat='trim')
    # Round 2: openings / identity features
    for v in (-6.9,-5.6,-4.3,4.3,5.6,6.9):
        s.box(13.35,14.25,v-0.45,v+0.45,0.9,1.35,mat='trim'); s.column(13.8,v,1.35,10.35,0.42)  # six Ionic grouped in 3s
        s.box(13.35,14.25,v-0.45,v+0.45,10.35,10.8,mat='trim')  # capitals
    s.box(8.0,14.6,-8.0,8.0,10.55,10.95,mat='trim')  # portico entablature
    s.roof_gable(8.0,15.0,-7.9,7.9,10.95,13.4,axis='u',over=0.3)  # full pediment
    for u in range(-14,9,4):
        s.column(u,-10.9,0.9,4.25,0.16); s.column(u,-10.9,4.5,8.35,0.14)
        s.column(u,10.9,0.9,4.25,0.16); s.column(u,10.9,4.5,8.35,0.14)
    for v in range(-8,9,4):
        s.column(-15.9,v,0.9,4.25,0.16); s.column(-15.9,v,4.5,8.35,0.14)
    W((8,-9),(8,9),[0.5],1.8,1.0,4.0,'door'); W((8,-9),(8,9),[0.16,0.32,0.68,0.84],1.15,1.4,3.9); W((8,-9),(8,9),[0.16,0.32,0.5,0.68,0.84],1.15,5.2,7.9)
    W((-13,-9),(7,-9),[0.12,0.3,0.5,0.7,0.88],1.15,1.4,3.9); W((-13,-9),(7,-9),[0.12,0.3,0.5,0.7,0.88],1.15,5.2,7.9)
    W((7,9),(-13,9),[0.12,0.3,0.5,0.7,0.88],1.15,1.4,3.9); W((7,9),(-13,9),[0.12,0.3,0.5,0.7,0.88],1.15,5.2,7.9)
    W((-14,9),(-14,-9),[0.25,0.5,0.75],1.15,1.4,3.9); W((-14,9),(-14,-9),[0.25,0.5,0.75],1.15,5.2,7.9)
    s.rail(((13.8,-8.0),(13.8,8.0)),4.5,5.45,n=20)
    s.steps(((15.2,-8.2),(15.2,8.2)),0.5,w=4.0,top=0.9,n=4)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-14,8,-9,9,8.05,8.6,mat='trim',off=0.16)
    for u,v in ((8,-9),(8,9),(-14,-9),(-14,9)): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0.9,8.6,mat='trim')  # corner pilasters
    s.chimney(-13.4,0,9.4,12.2,1.1,mat='accent')  # stone fireplace W
    s.rail(((-15.9,-10.9),(10.2,-10.9)),4.5,5.45,n=26); s.rail(((10.2,10.9),(-15.9,10.9)),4.5,5.45,n=26)
    # Stage 5: lower-gallery + west/east railings so wrap galleries read
    s.rail(((-15.9,-10.9),(10.2,-10.9)),0.9,1.85,n=26); s.rail(((10.2,10.9),(-15.9,10.9)),0.9,1.85,n=26)
    s.rail(((-15.9,10.9),(-15.9,-10.9)),4.5,5.45,n=20); s.rail(((-15.9,-10.9),(-15.9,10.9)),0.9,1.85,n=20)
    s.rail(((10.2,-10.9),(10.2,-8.0)),4.5,5.45,n=4); s.rail(((10.2,8.0),(10.2,10.9)),4.5,5.45,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6 m, portico pediment total 13.4 m from photo (two stories + galleries + pediment); Overture 4.26 m ML rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
