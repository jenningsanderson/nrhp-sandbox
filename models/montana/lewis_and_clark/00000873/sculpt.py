#!/usr/bin/env python3
"""Bespoke rebuild: Wick-Seiler House, Helena (00000873). FOOTPRINT MISMATCH: index GERS is a garage rectangle 22m south; house footprint GERS 1adbf887 not in anchor registry, so candidate rooted on index anchor with inferred square-plan dims, flagged unverified. Evidence index+docstring."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'9ea0efbd-3ad6-4412-86c1-479ae23f4e7f','version':2,
  'outline':[[-112.028191,46.589298],[-112.028191,46.58922],[-112.028071,46.58922],[-112.028071,46.589298],[-112.028191,46.589298]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="00000873"; NAME="Wick--Seiler House"; GERS="9ea0efbd-3ad6-4412-86c1-479ae23f4e7f"
ANCHOR_LON=-112.028143; ANCHOR_LAT=46.5892668  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
PHI_DEG=0  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.45, 0.52, 0.46, 1]; ROOF=[0.28, 0.25, 0.22, 1]; ACCENT=[0.13, 0.25, 0.18, 1]; TEXTURE="stucco"
EAVE=7.0; TOTAL=8.6
README=r"""# 00000873 Wick--Seiler House — sculpting candidate (rebuild from scratch)

729 11th Ave., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story, stucco-clad brick residence with a low, hipped, shake-shingled roof";
  one-story kitchen south, enclosed shed-roofed rear porch.
- "plain cornice band below the wide boxed eaves. Dentils accent the cornice";
  "primary windows are tall, arched one-over-one and double hung, both paired and singly".
- "square one-story bay with four windows on the north facade and a two-story projection
  of the south half of the east facade"; two hip-roof porches, "solid brick balustrades
  and heavy square wooden support posts", "small pediment with king's post Stick-style
  detailing"; "gray-green with sand and dark green trim"; ten-foot ceilings.
- "two-story section of the south elevation is flat and planar with no windows" (kept blank).
- 1932 garage: clapboard, gable, trifold doors east, contributing (modeled SE).

## Materials
Gray-green stucco (plain texture), sand trim, dark-green accent, dark shake roof;
brick balustrades approximated with roof material (writer limit).

## Anchor / footprint — MISMATCH, unverified
Index GERS 9ea0efbd-3ad6-4412-86c1-479ae23f4e7f is a 9.18x8.62 m garage rectangle at
516 N. Raleigh, 22 m south of the house; anchor (-112.028143, 46.5892668) is marked
verified=False in county index.yaml anchor. House footprint GERS 1adbf887-387f-498d-a7df-
2631feae4226 (OSM w833401334) is not in the anchor registry / local cache, so this
candidate is rooted on the index anchor with inferred square-plan dimensions
(main 10x10 m). Coordinator must rematch and re-anchor before publishing. Heights:
eave 7.0 / hip top 8.6 from ten-foot ceilings + photo ratio (ML 4.58/4.90 rejected).

## Stages / improvements
1. Massing: main hip block, north bay, east projection, kitchen leg, garage.
2. Openings: arched windows, hip porches, doors, trifold garage doors.
3. Refinement: dentil cornice, brick balustrades, king-post pediments, west chimney.

## Gaps
Dimensions inferred (no house footprint available); kitchen/porch/garage zone split
inferred; stenciled window insets and wrought-iron fence not modeled.
"""

B=None
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


MAIN=(-5.0,5.0,-1.0,9.0)     # square-plan main block (inferred dims, see README)
NBAY=(-1.6,1.6,9.0,10.6)     # square one-story bay, north facade
EPROJ=(5.0,6.6,-1.0,4.0)     # two-story projection, south half of east facade
KITCH=(-3.5,2.5,-6.5,-1.0)   # one-story kitchen south + enclosed shed porch
GAR=(3.2,8.4,-8.6,-3.4)      # 1932 clapboard garage SE (contributing)
def stage1():  # massing
    walls(MAIN,0,7.0); B.hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],7.0,8.6,2.6,over=0.55)
    walls(NBAY,0,3.4); B.hip(NBAY[0],NBAY[1],NBAY[2],NBAY[3],3.4,4.3,0.9,over=0.3)
    walls(EPROJ,0,7.0); B.hip(EPROJ[0],EPROJ[1],EPROJ[2],EPROJ[3],7.0,8.2,1.0,over=0.4)
    walls(KITCH,0,3.2); slab((KITCH[0]-0.2,KITCH[1]+0.2,KITCH[2]-0.2,KITCH[3]+0.2),3.2,3.45,"roof")
    walls(GAR,0,2.9); B.gable(GAR[0],GAR[1],GAR[2],GAR[3],2.9,4.6,axis="x",over=0.3)
def stage2():  # openings: tall arched 1/1 windows, porches, doors
    for t in (0.25,0.75):
        W("N",MAIN,t,1.0,4.2,6.5,"arch")
    for t in (0.25,0.5,0.75): W("N",NBAY,t,0.85,0.9,2.9,"arch")  # bay: four windows (3N+side approx)
    W("E",NBAY,0.5,0.85,0.9,2.9,"arch")
    for t in (0.3,0.7):
        W("E",EPROJ,t,1.0,0.9,3.1,"arch"); W("E",EPROJ,t,1.0,4.2,6.5,"arch")
    W("E",MAIN,0.82,0.95,0.9,3.1,"arch"); W("E",MAIN,0.82,0.8,4.4,6.2,"arch")
    # south two-story wall windowless per text; west pair upper + single lower
    for t in (0.3,0.55): W("W",MAIN,t,0.95,4.2,6.5,"arch")
    W("W",MAIN,0.4,0.95,0.9,3.1,"arch"); W("W",MAIN,0.85,0.7,2.2,3.2)
    W("S",KITCH,0.35,0.9,1.0,2.5); D("S",KITCH,0.75,0.95,0.1,2.3)
    porch((-5.0,-2.6,7.2,9.0),0.5,3.5,"N",posts=2,hip=True,rail=False)   # NW hip porch recess
    porch((5.0,6.6,4.0,7.4),0.5,3.5,"E",posts=2,hip=True,rail=False)     # east hip porch recess
    D("N",MAIN,0.12,1.1,0.5,2.8); D("E",MAIN,0.62,1.1,0.5,2.8)
    for t in (0.25,0.5,0.75): W("E",GAR,t,1.3,0.1,2.4)   # trifold doors east
def stage3():  # refinement: dentil cornice band, brick balustrades, king-post pediments, chimney
    band(MAIN,6.55,7.0,"trim",0.14)
    for i in range(28):  # dentils under wide boxed eaves (north+east)
        x=-4.8+i*0.36; B.box("trim",x,x+0.16,8.98,9.14,6.35,6.55)
        y=-0.8+i*0.36
        if y<8.8: B.box("trim",4.98,5.14,y,y+0.16,6.35,6.55)
    slab((-5.0,-2.6,8.75,9.0),0.5,1.35,"roof")           # solid brick balustrade approx (roof mat)
    slab((6.35,6.6,4.0,7.4),0.5,1.35,"roof")
    B.gable(-4.6,-3.0,8.2,9.15,3.9,4.6,axis="y",over=0.1)  # king-post pediment, NW porch
    B.gable(5.6,6.75,5.0,6.4,3.9,4.6,axis="x",over=0.1)    # east porch pediment
    chimney(-5.15,4.0,0,9.0,0.75)                        # west chimney bisecting elevation


# ===== STAGE 6 (fix round 6): REMATCH to house footprint =====
# Latest Overture 2026-12-16.0 (STAC range-read 2026-12-29): 729 11th Ave
# address point (-112.028172,46.589464) lies in house GERS
# 1adbf887-387f-498d-a7df-2631feae4226 (OSM w833401334, house, 211 m2,
# bbox 12.1x25.7 m, centroid -112.028192,46.589465); index GERS 9ea0efbd is
# the garage-class rectangle containing the 516 N Raleigh address point.
# Polygon (local m rel footprint centroid, x=E,y=N) decomposes as: main
# two-storey block x[-3.2,3.8] y[0.5,12.2] + NE bay/east projection
# x[3.8,6.8] y[5.4,12.3] + south leg x[-5.2,2.6] y[-13.3,0.9] (one-storey
# kitchen north, 1932 garage south, merged in one L polygon). Satellite
# (Esri World Imagery) confirms hip main roof north, lower south leg.
GERS="1adbf887-387f-498d-a7df-2631feae4226"
ANCHOR_LON=-112.028192; ANCHOR_LAT=46.589465  # footprint area centroid, sculpt origin
STAGE6_README=r"""

## Stage 6 fix round (2026-12-29) — rematched, candidate for judge
Latest Overture 2026-12-16.0 via STAC: house GERS
1adbf887-387f-498d-a7df-2631feae4226 (OSM w833401334) contains the
729 11th Avenue address point; former index GERS 9ea0efbd contains the
516 North Raleigh Street address point and is classed garage. Candidate
rebuilt rooted on the house polygon (211 m2, 12.1x25.7 m bbox, centroid
-112.028192,46.589465 = sculpt origin): main block + NE square bay +
two-storey east projection (south half of east facade per text; polygon
places it NE, labelled), NW and east hip porches in the recesses, south
leg split kitchen (north) / 1932 clapboard garage with east trifold doors
(south) inside the merged L polygon, blank two-storey south wall, west
chimney, dentil cornice, arched windows. Nomination text + photos read/
viewed this round. Held flag retained pending independent judge; index
and models-by-gers untouched. Gaps: kitchen/garage split point inferred
from roof break in satellite imagery; porch decks inside polygon line.
"""
STAGE7_README=r"""

## Stage 7 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Judge items addressed: wall material now carries gray-green baseColorFactor
(was beige: WALL never reached glTF); east dentil row clipped to the real
NE-projection cornice run (y 5.4-12.3, no floating row over porch recess);
east porch pulled west inside the polygon line (deck/posts x<=5.9);
one-storey north bay given its own read (separate hip cap + sand band at
first-floor head over the north strip, four bay windows) distinct from the
two-storey east projection behind it; arched windows rebuilt as tall sash
with proud sand arch trim so they read as openings, not shards; south
kitchen/garage leg differentiated (kitchen shed roof vs garage gable +
clapboard courses + trim break at the split); brick balustrade slabs and
king-post pediments retained and thickened. Held flag retained pending
independent judge; index/models-by-gers untouched.
"""
STAGE8_README=r"""

## Stage 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: two-panel render verifying north bay + principal facade;
strengthen fenestration; south leg roof mass oversized. Stage 8: belt
course + foundation plinths decompose the L polygon into main / NE
projection+bay / kitchen / garage zones with junction strips at x=3.8
and the kitchen-garage split y=-5; north-bay corner posts and cap ridge
trim separate the one-storey bay from the two-storey projection behind;
paired sash + sill bands strengthen N/E/W fenestration; garage gable
lowered (4.7->4.35) and kitchen roof edge trimmed so the south leg
subordinates to the main hip; solid balustrade slabs thickened on both
porches. `iteration-8.png` is a two-panel standard+opposite render.
Held pending independent judge; JUDGE.md, index.yaml and models-by-gers
untouched. Rematch evidence (house GERS 1adbf887) unchanged.
"""
STAGE=6
def stage6():
    MAIN6=(-3.2,3.8,0.5,12.2); NE6=(3.8,6.8,5.4,12.3)
    KIT6=(-5.2,2.6,-5.0,0.9); GAR6=(-5.2,2.6,-13.3,-5.0)
    walls(MAIN6,0,7.0); B.hip(MAIN6[0],MAIN6[1],MAIN6[2],MAIN6[3],7.0,8.6,2.4,over=0.45)
    walls(NE6,0,7.0); B.hip(NE6[0],NE6[1],NE6[2],NE6[3],7.0,8.3,1.1,over=0.35)
    if STAGE>=7:
        # one-storey north bay read: own hip cap + band over north strip
        BAY6=(3.8,6.8,9.2,12.3)
        B.hip(BAY6[0],BAY6[1],BAY6[2],BAY6[3],3.45,4.35,0.9,over=0.22)
        band(BAY6,3.15,3.45,"trim",0.10)
    walls(KIT6,0,3.3); slab((KIT6[0]-0.15,KIT6[1]+0.15,KIT6[2]-0.15,KIT6[3]+0.15),3.3,3.6,"roof")
    walls(GAR6,0,2.9); B.gable(GAR6[0],GAR6[1],GAR6[2],GAR6[3],2.9,4.35 if STAGE>=8 else 4.7,axis="y",over=0.3)
    # porches in NW and east recesses, inside polygon line
    porch((-3.2,-0.4,9.6,12.2),0.5,3.5,"N",posts=3,hip=True,rail=True)
    if STAGE>=7:  # east porch inside polygon line (was ~1.2 m east in bay)
        porch((3.8,5.9,0.5,5.4),0.5,3.5,"E",posts=3,hip=True,rail=True)
        slab((5.62,5.9,0.5,5.4),0.5,1.35,"roof")  # brick balustrade approx
    else:
        porch((3.8,6.8,0.5,5.4),0.5,3.5,"E",posts=3,hip=True,rail=True)
    # openings per text/photos
    def W7(face,r,t,w,h0,h1):
        if STAGE>=7:  # tall sash + proud arch trim (reads, not shards)
            W(face,r,t,w,h0,h1-0.45)
            a,b=edge(face,r); B.disc(a,b,t,w+0.24,h1-0.45,"trim",0.10,ring=False,seg=12)
            B.disc(a,b,t,w-0.06,h1-0.45,"accent",0.12,ring=False,seg=12)
        else:
            W(face,r,t,w,h0,h1,"arch")
    for t in (0.55,0.85): W7("N",MAIN6,t,1.0,4.3,6.5)
    for t in (0.22,0.5,0.78): W7("N",NE6,t,0.8,0.9,2.95)  # bay: four windows
    W7("E",NE6,0.88,0.8,0.9,2.95)
    for t in (0.3,0.62): W7("N",NE6,t,0.9,4.3,6.5)
    for t in (0.3,0.7): W7("E",NE6,t,1.0,0.9,3.1); W7("E",NE6,t,1.0,4.3,6.5)
    W7("E",MAIN6,0.18,0.95,0.9,3.1)            # window onto east porch
    for t in (0.35,0.6): W7("W",MAIN6,t,0.95,4.3,6.5)
    W7("W",MAIN6,0.45,0.95,0.9,3.1)
    D("N",MAIN6,0.14,1.1,0.5,2.8); D("N",NE6,0.5,0.0,0.5,2.8) if False else None
    D("E",MAIN6,0.35,1.05,0.5,2.8)                   # Raleigh entry via east porch
    W("E",KIT6,0.5,0.8,1.2,2.4)                      # kitchen casement (text)
    W("S",KIT6,0.5,1.6,1.0,2.3)                      # enclosed porch multi-light band
    for t in (0.25,0.5,0.75): W("E",GAR6,t,1.5,0.1,2.4)  # trifold garage doors east
    band(MAIN6,6.55,7.0,"trim",0.12); band(NE6,6.55,7.0,"trim",0.12)
    for i in range(22):                              # dentils N+E
        x=-3.0+i*0.42
        if x<6.6: B.box("trim",x,x+0.18,12.15,12.32,6.32,6.55)
        y=0.8+i*0.42
        if STAGE>=7:  # clip east row to NE projection cornice only
            if 5.6<y<12.0: B.box("trim",6.75,6.92,y,y+0.18,6.32,6.55)
        elif y<12.0: B.box("trim",6.75,6.92,y,y+0.18,6.32,6.55)
    if STAGE>=7:
        # south leg: kitchen/garage break + garage clapboard courses
        band(GAR6,2.55,2.9,"trim",0.08)
        for h in (0.7,1.3,1.9): band(GAR6,h,h+0.10,"trim",0.05)
        slab((-5.35,2.75,-5.15,-4.85),3.3,3.62,"trim")  # split trim break
    B.gable(-2.6,-1.0,11.2,12.25,3.85,4.55,axis="y",over=0.1)  # king-post pediment NW
    if STAGE>=7:
        B.gable(4.9,6.0,2.2,3.7,3.85,4.55,axis="x",over=0.1)   # east pediment, pulled in
    else:
        B.gable(5.6,6.85,2.2,3.7,3.85,4.55,axis="x",over=0.1)  # east porch pediment
    chimney(-3.35,6.0,0,9.0,0.75)                    # west chimney bisecting elevation
    if STAGE>=8:
        # footprint decomposition made legible: foundation plinths per zone
        for r in (MAIN6,NE6,KIT6,GAR6): band(r,0.0,0.42,"trim",0.09)
        slab((3.72,3.88,0.5,12.3),0.0,3.3,"trim")    # main|NE junction strip
        slab((-5.35,2.75,-5.18,-4.82),0.0,3.3,"trim")  # kitchen|garage split
        band(MAIN6,3.38,3.66,"trim",0.10); band(NE6,3.38,3.66,"trim",0.10)  # belt course
        # one-storey north bay: corner posts + cap ridge, distinct from NE proj
        for x in (3.85,6.75): B.box("trim",x-0.13,x+0.13,12.05,12.38,0.5,3.45)
        slab((4.6,6.0,10.55,10.85),4.30,4.48,"trim")
        # fenestration read: sill bands under paired sash, extra W ground sash
        for face,r,ts in (("N",MAIN6,(0.55,0.85)),("N",NE6,(0.3,0.62)),("E",NE6,(0.3,0.7))):
            a,b=edge(face,r); B.strip(a,b,4.08,4.30,"trim",0.09)
        W7("W",MAIN6,0.72,0.95,0.9,3.1)
        # porches: solid brick balustrade slabs (roof mat) both recesses
        slab((-3.2,-0.4,11.92,12.2),0.5,1.35,"roof")
        slab((5.55,5.9,0.5,5.4),0.5,1.35,"roof")
        slab((-5.35,2.75,-0.05,1.05),3.28,3.52,"trim")  # kitchen roof edge trim

def build(stage):
    global B, STAGE; STAGE=stage
    B=Builder([[-1,-1],[1,-1],[1,1],[-1,1]])
    if stage>=6: stage6()
    else:
        stage1()
        if stage>=2: stage2()
        if stage>=3: stage3()
    # rotate local frame into plan (glTF x=east, z=-north), origin = anchor
    th=math.radians(PHI_DEG); c,s=math.cos(th),math.sin(th)
    for bucket in B.g.materials.values():
        p=bucket["positions"]; n=bucket["normals"]
        for i in range(0,len(p),3):
            u,v=p[i],-p[i+2]; p[i]=u*c-v*s; p[i+2]=-(u*s+v*c)
            nu,nv=n[i],-n[i+2]; n[i]=nu*c-nv*s; n[i+2]=-(nu*s+nv*c)
    return B

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'See sculpting README.md; candidate rebuild, not yet published to models-by-gers/index.', photo_credit='NRHP nomination (see README.md)')
def write(stage, slug):
    return write_model(SPEC, build(stage).g, HERE, slug, stage=stage,
                       wall_color_from_stage=7,
                       extras={"held": True, "stage": stage,
                               "overtureBuildingId": GERS,
                               "overtureRelease": "2026-12-16.0",
                               "sculptOriginLonLat": [ANCHOR_LON, ANCHOR_LAT],
                               "stage6": "rematch 1adbf887 house contains 729 11th Ave address; former 9ea0efbd is 516 N Raleigh garage; held pending judge",
                               "stage7": "gray-green wall baseColorFactor; dentils clipped to NE cornice; east porch inside polygon; one-storey north bay separated; sash+arch-trim windows; held pending judge",
                               "stage8": "belt course + per-zone foundation plinths + junction strips decompose L polygon (main/NE bay-projection/kitchen/garage); north-bay posts+cap ridge; sill bands + extra W sash; garage gable lowered, south leg subordinated; two-panel iteration-8; held pending judge",
                               "footprintDecomposition": {"main": "x[-3.2,3.8] y[0.5,12.2]", "neBayProjection": "x[3.8,6.8] y[5.4,12.3], one-storey bay y[9.2,12.3]", "kitchen": "x[-5.2,2.6] y[-5.0,0.9]", "garage1932": "x[-5.2,2.6] y[-13.3,-5.0]", "porches": "NW + east recesses inside polygon"},
                               "inference": "manual bespoke sculpt; no photo textures; unseen elevations inferred from nomination text/photos"},
                       extras_mode="setdefault_update")

if __name__=="__main__":
    run_rect_stages(REF, NAME, HERE, REPO, (8,), 8, write, readme=README+STAGE6_README+STAGE7_README+STAGE8_README)
