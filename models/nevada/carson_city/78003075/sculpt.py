#!/usr/bin/env python3
"""Meder, Lew M., House (308 N. Nevada St., Carson City).
Evidence: Lew M. Meder House, 308 N Nevada. NPS Text Section 7 + Photos viewed. Irregular plan, major axis E-W, front entry E, overall 60x28 ft, square bay S wall, similar bay E front, ashlar foundation, wood frame shiplap, false wood quoins, cornice frieze/double brackets/dentils, 2/2 double-hung, door transom + two round-headed fixed panels, hipped roof over centre, gabled over entry, shed roof + false front over rear (W) addition.
MATCH: Top score 39.3 (>=34), dist 0.7 m, margin 4.4 over adjacent 15a6a2d6 to N (duplicate-adjacent flag). Accepted assumptive-adjacent.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78003075"; NAME="Meder, Lew M., House"; GERS="f6e152e8-bac2-41b0-bcfa-0159b2edac2b"
ANG=0; EAVE=4.8; TOTAL=7.4
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-119.76890948,39.16540247)
FOOTPRINTS=[
 {'gersId': 'f6e152e8-bac2-41b0-bcfa-0159b2edac2b', 'version': 2, 'outline': [[-119.7689688, 39.1654521], [-119.7690396, 39.1654523], [-119.7690402, 39.1653423], [-119.7688244, 39.1653417], [-119.7688243, 39.1653607], [-119.7688348, 39.1653607], [-119.7688346, 39.1653989], [-119.7688798, 39.165399], [-119.7688795, 39.1654584], [-119.7689688, 39.1654586], [-119.7689688, 39.1654521]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003de9e9c836f15dc0fb46cf882d9543400dd5def137f15dc024c67c8a2d954340cc1363f437f15dc09d92bdef299543407a97416b34f15dc02015b5ea29954340b037d66a34f15dc09745178a2a954340b581e09634f15dc09745178a2a95434021c2099634f15dc0ae2589ca2b95434085e39e5335f15dc043e55fcb2b95434026c45c5235f15dc09b6ca8bd2d9543403de9e9c836f15dc0c5eb55bf2d9543403de9e9c836f15dc0fb46cf882d954340",-119.76890948,39.16540247)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-9.4,8.6,-5.8,4.6,0,0.6,mat='trim')
    s.walls(-6.5,6.0,-4.2,4.2,0.6,4.8)
    s.walls(-9.2,-6.5,-3.8,3.8,0.6,4.0)  # rear W addition, false front
    s.walls(6.0,8.2,-2.2,2.2,0.6,4.8)  # E entry/bay portion
    s.walls(-0.5,2.5,-5.5,-4.2,0.6,4.2,sides='ESW')  # S square bay
    s.roof_hip(-6.5,3.5,-4.2,4.2,4.8,7.4,3.0,over=0.45)  # hipped centre, separated (stage 5)
    s.roof_gable(3.5,8.2,-2.6,2.6,4.8,7.05,axis='u',over=0.4)  # gabled entry only
    s.roof_shed_u(-9.2,-6.5,-3.8,3.8,4.9,4.05,over=0.3)  # shed rear, high at false front
    s.roof_hip(-0.5,2.5,-5.5,-4.2,4.2,4.9,0.9,over=0.25)
    # Round 2: openings / identity features
    W((8.2,-2.2),(8.2,2.2),[0.5],1.25,0.7,3.3,'door'); W((8.2,-2.2),(8.2,2.2),[0.5],1.25,3.4,3.85)
    W((8.2,-2.2),(8.2,2.2),[0.14,0.86],0.55,1.2,3.2,'arch')  # round-headed fixed panels
    W((-6,-4.2),(6,-4.2),[0.12,0.68,0.9],1.0,1.3,3.7); W((6,4.2),(-6,4.2),[0.15,0.45,0.75],1.0,1.3,3.7)
    W((-0.5,-5.5),(2.5,-5.5),[0.25,0.5,0.75],0.85,1.2,3.6)
    W((-9.2,-3.8),(-9.2,3.8),[0.3,0.7],1.0,1.3,3.5)
    s.win(((8.2,-2.2),(8.2,2.2)),0.5,0.85,5.4,6.6)
    s.steps(((8.2,-2.2),(8.2,2.2)),0.5,w=2.0,top=0.6,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-6.5,6.0,-4.2,4.2,4.35,4.8,mat='trim',off=0.12)
    s.brackets(((-6.5,-4.55),(6,-4.55)),4.35,n=12); s.brackets(((6,4.55),(-6.5,4.55)),4.35,n=12)
    for u,v in ((6,-4.2),(6,4.2),(-6.5,-4.2),(-6.5,4.2)): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0.6,4.8,mat='trim')  # false quoins
    s.chimney(-2,0,6.6,8.2,0.75,mat='accent')
    # Stage 5: ornate S/E bay cornices, brackets/dentils, false quoins, false front
    s.band(-0.5,2.5,-5.5,-4.2,3.85,4.2,mat='trim',off=0.14)
    s.brackets(((-0.5,-5.7),(2.5,-5.7)),3.85,n=7); s.brackets(((-0.5,-5.62),(2.5,-5.62)),3.55,n=13)  # dentils
    s.band(6.0,8.2,-2.2,2.2,4.35,4.8,mat='trim',off=0.13)
    s.brackets(((8.45,-2.2),(8.45,2.2)),4.35,n=6)
    for u,v in ((-0.5,-5.5),(2.5,-5.5),(8.2,-2.2),(8.2,2.2)):
        for h in (1.1,2.1,3.1): s.box(u-0.24,u+0.24,v-0.24,v+0.24,h,h+0.55,mat='trim')  # false quoin blocks
    s.box(-9.45,-9.15,-3.8,3.8,4.0,5.05,mat='trim')  # rear false front
    s.box(-0.6,2.6,-5.62,-5.42,1.02,1.2,mat='trim')  # S bay sill
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m / ridge 7.4 m 1.5-story photo proportion; Overture 4.58 m ML close to eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
