#!/usr/bin/env python3
"""Nagle-Warren Mansion, 222 E. 17th St, Cheyenne (76001955), 3 contributing
buildings: mansion, carriage house north/rear, small smoke house west of it.
Evidence read/seen: NPS nomination Section 7 + continuation sheets + Photos
fetched to shared Wyoming NPS cache 2026-12-31 (south face looking NW with
SE octagonal spire and semicircular turret, turret window detail, stained
glass, stone outbuilding wall north). 2-1/2 story Romanesque mansion
c.1888, roughly 45x63 ft, rough-hewn grey sandstone later stucco-covered
(pilasters/finials partly removed), massive walls, steeply gabled roof,
octagonal spire on buttress-like SE extension, steeply pitched triangular
pediments intersecting roof on east/west/south, semicircular roof turret,
rectangular/arched windows some flanked by half-round columns, stained/
cut/beveled glass, original massive south portico replaced by a simple
porch (modelled as the simple porch, not the lost portico). Carriage house
and smoke house keep original stonework; carriage house remodelled as
clubhouse/Y Playhouse.
Match: wyoming-matches.json top candidate 962a2e6b v1 named
"Nagle-Warren Mansion" (OSM, 230.7 m2, score 115, point-in-footprint,
name-sim 1.00); outline 14.5x19.3 m in local frame vs documented
45x63 ft (13.7x19.2 m). Carriage house = candidate a27f3387 v1
(142.3 m2, 18.7 m from NRHP point, immediately north/rear as described,
15.0x9.6 m). Smoke house has NO candidate footprint in the matches file
(checked: five candidates, none west of the carriage house) --
footprintProblem recorded in README; modelled small at the
nomination-described relative position west of the carriage house,
placement inferred/unverified, no GERS claimed for it.
Local frame u ENE along 17th St grid (26.5 deg), v NW to rear; south
front v<0, east u>0. Origin = mansion footprint ring vertex-mean,
never NRHP point. Stages 1 massing, 2 openings/features, 3 materials, 5 fix round
(domed turret cap, narrower octagonal spire, clubhouse carriage-house
openings, stronger exposed-stone coursing; smoke house remains
provisional with no footprint/GERS claimed);
candidate.gltf == rounds/stage-5.gltf. No generic generator, no photo
textures, no Mapillary. Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': '962a2e6b-052c-4f04-a6f9-c64e8a13d718', 'version': 1, 'outline': [[-104.8128386, 41.1349475], [-104.8128227, 41.134987], [-104.8128296, 41.134998], [-104.8128387, 41.1350014], [-104.8129007, 41.1350962], [-104.8129266, 41.1350865], [-104.8129385, 41.1351047], [-104.8129991, 41.1350818], [-104.8129774, 41.1350492], [-104.8130409, 41.1350256], [-104.8129638, 41.1349078], [-104.8129092, 41.1349282], [-104.8128956, 41.1349447], [-104.8128637, 41.13494], [-104.8128386, 41.1349475]]}, {'gersId': 'a27f3387-ea5b-43cc-a0fe-025a230af7a2', 'version': 1, 'outline': [[-104.8129199, 41.1351655], [-104.8129682, 41.1352437], [-104.8131288, 41.1351875], [-104.8130805, 41.1351093], [-104.8129199, 41.1351655]]}]
import sys
from pathlib import Path
REF="76001955"; NAME="Nagle-Warren Mansion"
GERS="962a2e6b-052c-4f04-a6f9-c64e8a13d718"
ANG=26.5; EAVE=9.6; TOTAL=17.2
WALL=[0.78,0.75,0.68,1]; ROOF=[0.32,0.30,0.29,1]; ACCENT=[0.18,0.30,0.32,1]
TEXTURE="ashlar"
ANCHOR=(-104.8129104, 41.135007)
WKB="0103000000010000000f0000004bfb308c05345ac0a796adf545914440927c804905345ac04d31074147914440214e716605345ac041834d9d47914440155b9c8c05345ac005f5d2b9479144405059a89006345ac02d6810d54a9144401a434afd06345ac0c8d0b1834a91444032ca332f07345ac098045e1c4b9144405b8b602d08345ac075a4445c4a914440c6585cd207345ac0ecaccc4a49914440def3b2dc08345ac0b70fd484489144403e75519907345ac0d77ca6a84491444086274fb406345ac07127c75345914440fd43447b06345ac05fa230de45914440c1e677f505345ac00c76c3b6459144404bfb308c05345ac0a796adf545914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
MAIN=(-3.0,5.3,-7.0,10.7)    # east/main block, outline u -8.9..5.6 v -8.6..10.7
WEST=(-8.9,-3.0,-7.8,6.7)    # west block
CARR=(-7.7,7.3,16.2,25.8)    # carriage house footprint a27f3387
SMOKE=(-12.6,-9.4,19.2,22.8) # inferred, no footprint (see docstring)

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1 massing: main + west blocks, SE octagonal tower, semicircular
    # south turret, steep roofs with intersecting pediments; carriage house
    # and smoke house to the rear.
    s.B.c=s.T(-1.5,1.5)
    for (u0,u1,v0,v1),h in [(MAIN,EAVE),(WEST,9.0)]:
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,h,mat="wall")
    s.roof_hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE,13.8,4.2,over=0.35)
    s.roof_gable(WEST[0],WEST[1],WEST[2],WEST[3],9.0,12.6,axis="v",over=0.35)
    # South triangular pediment (east of turret) and east pediment.
    s.box(0.2,3.0,-7.3,-5.4,EAVE,11.0,"wall")
    s.roof_gable(0.2,3.0,-7.3,-5.4,11.0,13.2,axis="v",over=0.25)
    s.box(3.6,5.5,0.0,4.0,EAVE,11.0,"wall")
    s.roof_gable(3.6,5.5,0.0,4.0,11.0,13.0,axis="u",over=0.25)
    # SE octagonal tower + spire; semicircular turret on the south face.
    # Stage 5: spire and turret cap are lathed profiles, not generic
    # cones -- the photo shows a narrower octagonal spire with finial
    # and a distinctly domed (rounded) turret cap.
    import math as _m
    def lathe(cu,cv,prof,seg,mat="roof"):
        for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
            for i in range(seg):
                a0=2*_m.pi*i/seg; a1=2*_m.pi*(i+1)/seg
                pts=[(cu+r0*_m.cos(a0),cv+r0*_m.sin(a0),h0),
                     (cu+r0*_m.cos(a1),cv+r0*_m.sin(a1),h0),
                     (cu+r1*_m.cos(a1),cv+r1*_m.sin(a1),h1),
                     (cu+r1*_m.cos(a0),cv+r1*_m.sin(a0),h1)]
                xyz=[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts]
                s.B.g.quad(mat,*xyz)
    s.cyl(4.3,-6.0,2.3,0,11.2,mat="wall",seg=8)
    s.cyl(4.3,-6.0,2.58,11.0,11.38,mat="trim",seg=8)  # spire eave ring
    lathe(4.3,-6.0,[(2.52,11.3),(2.06,12.6),(1.56,14.0),(1.0,15.4),
                    (0.46,16.6),(0.12,16.98)],8)
    s.cone(4.3,-6.0,0.17,16.85,TOTAL,mat="trim",seg=8)  # finial
    s.cyl(-1.6,-7.3,1.9,0,8.6,mat="wall",seg=14)
    s.cyl(-1.6,-7.3,2.04,8.32,8.62,mat="trim",seg=14)  # turret cornice
    lathe(-1.6,-7.3,[(2.1,8.58),(2.04,9.12),(1.8,9.74),(1.34,10.28),
                     (0.74,10.68),(0.2,10.92)],14)  # domed cap
    # Carriage house (original stonework) and smoke house.
    s.B.c=s.T(0,21.0)
    s.prism([(CARR[0],CARR[2]),(CARR[1],CARR[2]),(CARR[1],CARR[3]),(CARR[0],CARR[3])],
            0,4.6,mat="wall")
    s.roof_gable(CARR[0],CARR[1],CARR[2],CARR[3],4.6,7.4,axis="u",over=0.35)
    s.B.c=s.T(-11.0,21.0)
    s.prism([(SMOKE[0],SMOKE[2]),(SMOKE[1],SMOKE[2]),(SMOKE[1],SMOKE[3]),(SMOKE[0],SMOKE[3])],
            0,3.0,mat="wall")
    s.pyramid(-11.0,21.0,1.9,2.1,3.0,5.0,mat="roof")
    if stage<2: return s
    # Stage 2 openings/features.
    s.B.c=s.T(-1.5,1.5)
    def winS(u,v,w,h0,h1,kind="arch"):
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
    def winN(u,v,w,h0,h1,kind="rect"):
        s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
    def winE(u,v,w,h0,h1,kind="arch"):
        s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
    def winW(u,v,w,h0,h1,kind="arch"):
        s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
    # South front: tall arched windows both main floors, attic lights,
    # simple replacement porch entry on the west block.
    for u in (-7.6,-5.6):
        winS(u,WEST[2],1.15,1.2,3.9); winS(u,WEST[2],1.15,5.0,7.7)
        winS(u,WEST[2],0.8,8.1,8.8,"rect")
    for u in (0.9,2.4):
        winS(u,MAIN[2],1.05,1.2,3.9); winS(u,MAIN[2],1.05,5.0,7.7)
    winS(1.6,-7.3,1.2,9.7,10.8)  # south pediment window
    # Turret windows (stained/curved glass abstracted as accent arch).
    winS(-1.6,-9.2,1.5,1.4,4.2); winS(-1.6,-9.2,1.5,5.2,7.9)
    # Entry door + steps under the simple porch (stage 3 canopy).
    s.win(((-3.6,WEST[2]),(-4.8,WEST[2])),0.5,1.15,0.35,3.1,"door")
    s.steps(((-3.4,WEST[2]-0.1),(-5.0,WEST[2]-0.1)),0.5,w=1.9,top=0.35,n=2)
    # Tower windows south and east, stacked to the spire.
    for h0,h1 in [(1.6,4.0),(5.4,7.8),(9.2,10.7)]:
        winS(4.3,-8.3,0.95,h0,h1); winE(6.6,-6.0,0.95,h0,h1)
    # East face (stained-glass library windows) and west/north faces.
    for v in (-2.4,0.6,3.6,6.6):  # stage 5: regular 3 m bay rhythm
        winE(MAIN[1],v,1.1,1.2,3.9); winE(MAIN[1],v,1.1,5.0,7.7)
    winE(5.5,2.0,1.1,9.7,10.8)
    for v in (-5.0,-1.0,3.0):
        winW(WEST[0],v,1.1,1.2,3.9); winW(WEST[0],v,1.1,5.0,7.7)
    for u in (-1.0,1.5,4.0):
        winN(u,MAIN[3],1.05,1.2,3.9,"rect"); winN(u,MAIN[3],1.05,5.0,7.7,"rect")
    for u in (-7.0,-4.5):
        winN(u,WEST[3],1.0,1.2,3.9,"rect"); winN(u,WEST[3],1.0,5.0,7.7,"rect")
    # Half-round colonnettes flanking south windows (turret detail photo).
    for u in (-8.35,-6.85,-4.85,0.15,1.65,3.15):
        v=WEST[2] if u<-3 else MAIN[2]
        s.column(u,v-0.18,1.0,4.1,r=0.16,mat="trim")
        s.column(u,v-0.18,4.8,7.9,r=0.16,mat="trim")
        for hh in (3.82,7.62):  # moulded capitals (turret detail photo)
            s.box(u-0.24,u+0.24,v-0.42,v+0.02,hh,hh+0.28,"trim")
    # Carriage house: wide south doors, windows all round.
    s.B.c=s.T(0,21.0)
    # Stage 5: remodelled clubhouse/Y Playhouse fenestration (inferred
    # from the remodelling history; photo shows only the stone wall) --
    # central double door, large flanking clubroom windows, small
    # upper lights, instead of three evenly spaced carriage doors.
    s.win(((1.0,CARR[2]),(-1.0,CARR[2])),0.5,1.85,0.15,3.15,"door")
    winS(0.0,CARR[2],1.1,3.55,4.35,"rect")
    for u in (-4.6,4.6):
        winS(u,CARR[2],1.7,1.05,3.25,"rect")
        winS(u,CARR[2],0.95,3.65,4.4,"rect")
    for u in (-5.2,-1.8,1.8,5.2):
        winN(u,CARR[3],1.05,1.25,3.35,"rect")
    for v in (18.6,23.4):
        winE(CARR[1],v,1.15,1.25,3.35,"rect"); winW(CARR[0],v,1.15,1.25,3.35,"rect")
    winE(CARR[1],21.0,1.5,0.9,3.1,"rect")
    winE(CARR[1],21.0,0.9,5.0,6.2,"disc"); winW(CARR[0],21.0,0.9,5.0,6.2,"disc")
    # Smoke house door/window.
    s.B.c=s.T(-11.0,21.0)
    s.win(((-10.4,SMOKE[2]),(-11.6,SMOKE[2])),0.5,0.95,0.1,2.2,"door")
    winE(SMOKE[1],21.0,0.65,1.2,2.2,"rect")
    if stage<3: return s
    # Stage 3 materials/refinement: stucco bands/cornice, simple porch,
    # chimneys, pediment finials, stone coursing on the outbuildings.
    s.B.c=s.T(-1.5,1.5)
    for (u0,u1,v0,v1),h in [(MAIN,EAVE),(WEST,9.0)]:
        s.band(u0,u1,v0,v1,0,0.85,mat="trim",off=0.12)
        s.band(u0,u1,v0,v1,4.35,4.65,mat="trim",off=0.1)
        s.band(u0,u1,v0,v1,h-0.55,h,mat="trim",off=0.24)
        s.brackets(((u1,v0-0.2),(u0,v0-0.2)),h-0.55,n=max(4,int((u1-u0)/1.5)))
    # Simple replacement porch: shed canopy on two posts over the entry.
    s.roof_shed_v(-5.6,-2.8,-9.6,-7.7,3.55,4.15,over=0.15)
    for u in (-5.35,-3.05):
        s.column(u,-9.35,0.3,3.55,r=0.13,mat="trim")
    s.chimney(1.2,4.5,12.2,14.6,w=1.0,mat="wall")
    s.chimney(-6.0,1.0,11.2,13.4,w=0.9,mat="wall")
    for u,v,h in [(1.6,-6.35,13.2),(5.5,2.0,13.0),(-5.95,-7.8,12.6)]:
        s.cone(u,v,0.2,h,h+0.75,mat="trim",seg=8)
    # Stage 5: flat balcony rail removed -- dome sits on the cornice.
    # Outbuildings: exposed-stone coursing lines + eave trim + chimney.
    s.B.c=s.T(0,21.0)
    for k in range(1,8):  # stage 5: exposed rough-stone coursing
        s.band(CARR[0],CARR[1],CARR[2],CARR[3],0.55*k,0.55*k+0.08,mat="trim",off=0.05)
    for u in (CARR[0],CARR[1]):  # corner quoins
        for v in (CARR[2],CARR[3]):
            for k in range(4):
                s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.55+1.1*k,1.05+1.1*k,"trim")
    s.band(CARR[0],CARR[1],CARR[2],CARR[3],4.25,4.6,mat="trim",off=0.18)
    s.chimney(-5.5,21.0,6.4,8.2,w=0.8,mat="wall")
    s.B.c=s.T(-11.0,21.0)
    s.band(SMOKE[0],SMOKE[1],SMOKE[2],SMOKE[3],0,0.5,mat="trim",off=0.1)
    for k in range(1,5):
        s.band(SMOKE[0],SMOKE[1],SMOKE[2],SMOKE[3],0.55*k,0.55*k+0.08,mat="trim",off=0.05)
    s.chimney(-11.0,21.0,4.4,5.9,w=0.55,mat="wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "2-1/2 story mansion c.1888, documented 45x63 ft; eave 9.6 m, ridge 13.8 m, SE spire 17.2 m estimated from photos; carriage house + smoke house modelled (smoke house placement inferred/provisional, no footprint/GERS -- see README); stage-5 fix, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
