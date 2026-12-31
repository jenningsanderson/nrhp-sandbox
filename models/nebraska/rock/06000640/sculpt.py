#!/usr/bin/env python3
"""Bassett Lodge and Range Cafe (06000640), 205 Clark, Bassett.
Evidence: Section 7 + Photos 1-2 viewed (SE rounded corner; E main facade). 1949-51 two-story Streamlined Art Moderne hotel/cafe, U-plan approx. 90x120ft main block, blonde brick + multicolored stone over concrete masonry, flat standing-seam steel roof, no cornice/eaves, dark-brick bands outlining windows, small dark-brick diamonds on facade, main (east) facade flat aluminum canopy wrapping rounded southeast corner with wraparound clear glass first floor + glass block second floor, rounded corners + vertical glass-block bands flanking centered hotel entrance, cafe entrance at northeast corner, two neon signs (vertical Bassett Lodge blade above hotel entrance extending above roofline; half-circle Range Cafe sign), north facade plain/irregular second-floor windows, southeast wing + manager apartment + courtyard, stucco remnant of original hotel on south.
MATCH: Score 90.0 point-in-footprint, margin 80.7; 1347.6m2 U-shaped outline (36.4x54.5m bbox) includes main block + southeast wing/courtyard walls, larger than 90x120ft main rectangle as documented. Identity confident; outline modelled as prism, not forced rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 36.4m at 0.0deg, v depth 54.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000640"; NAME="Bassett Lodge and Range Cafe"; GERS="fb0a8007-6e97-4652-bdad-d186e3c2b21a"
ANG=0.0; EAVE=6.8; TOTAL=7.1; W=36.4; D=54.5
WALL=[0.76, 0.66, 0.5, 1]; ROOF=[0.45, 0.47, 0.49, 1]; ACCENT=[0.16, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-99.53818013,42.58516753)
FOOTPRINTS=[
 {'gersId': 'fb0a8007-6e97-4652-bdad-d186e3c2b21a', 'version': 2, 'outline': [[-99.5380097, 42.585434], [-99.53822, 42.5854326], [-99.5382169, 42.5851904], [-99.5382835, 42.58519], [-99.5382827, 42.5851269], [-99.5384123, 42.585126], [-99.5384099, 42.584941], [-99.5381883, 42.5849426], [-99.5381889, 42.584985], [-99.5379683, 42.5849866], [-99.5379727, 42.5853278], [-99.5380084, 42.5853275], [-99.5380097, 42.585434]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000929b3cc06ee258c0b5fb5580ef4a454066834c3272e258c091819774ef4a4540e3e94b2572e258c072f7de84e74a45407e1ea33c73e258c01ef98381e74a45402a20483973e258c043c13170e54a4540e810dd5875e258c00805a568e54a4540ee15cc4e75e258c0768bc058df4a4540c0e556ad71e258c0c3842c66df4a45407e24dbaf71e258c046d3d9c9e04a454039b297126ee258c093cc45d7e04a454003290c256ee258c046387705ec4a45404abec8ba6ee258c087f9f202ec4a4540929b3cc06ee258c0b5fb5580ef4a4540",-99.53818013,42.58516753)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,-D2),(W2,D2))
Nn=((-W2,D2),(W2,D2)); Ss=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1/5: U-plan split (judge fix) -- main two-story block with chamfered
    # SE corner behind rounded cylinder; ancillary west/courtyard wing stepped
    # down to one story (3.8m) instead of uniform full-height prism.
    main=[(14.0,29.5),(-3.3,29.3),(-3.0,2.5),(-8.5,2.5),(-8.4,-4.5),(-0.7,-4.5),
          (-0.7,-20.2),(14.8,-20.0),(17.3,-17.5),(17.0,17.7),(14.1,17.7)]
    wing=[(-8.4,-4.5),(-19.0,-4.6),(-18.8,-25.0),(-0.7,-24.9),(-0.7,-4.5)]
    s.prism(main,0,EAVE,mat='wall'); s.prism(wing,0,3.8,mat='wall')
    s.box(-3.3,17.4,-20.0,17.7,EAVE,TOTAL,mat='roof')
    s.box(-3.3,14.2,17.7,29.5,EAVE,TOTAL,mat='roof')
    s.box(-18.8,-0.7,-25.0,-4.5,3.8,4.05,mat='roof')
    s.box(-8.5,-0.7,-4.5,2.5,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features (east main facade x~17.2, cafe NE, hotel centre)
    Eseg=((17.2,-17.5),(17.2,17.7))
    for t in (0.08,0.20,0.32,0.44,0.60,0.72,0.84,0.94):
        s.win(Eseg,t,1.9,4.1,6.1)
    for t in (0.10,0.24,0.38,0.66,0.80):
        s.win(Eseg,t,2.6,0.7,3.0)
    s.win(Eseg,0.52,2.0,0.15,3.0,'door')
    s.win(Eseg,0.93,1.8,0.15,3.0,'door')
    Nseg=((-3.3,29.4),(14.1,29.4))
    for t in (0.18,0.42,0.66,0.88): s.win(Nseg,t,1.6,4.1,6.1)
    Sseg=((14.8,-20.0),(-0.7,-20.0))
    for t in (0.2,0.45,0.7): s.win(Sseg,t,1.8,4.1,6.1); s.win(Sseg,t,1.8,0.9,2.9)
    # Stage 5: west + courtyard + west-face-of-main fenestration (room rhythm)
    Wseg=((-18.9,-25.0),(-19.0,-4.6))
    for t in (0.18,0.42,0.66,0.88): s.win(Wseg,t,1.5,0.9,2.9)
    SWseg=((-18.8,-25.0),(-0.7,-24.9))
    for t in (0.22,0.5,0.78): s.win(SWseg,t,1.5,0.9,2.9)
    s.win(((-0.7,-24.9),(-0.7,-20.2)),0.5,1.2,0.15,2.7,'door')  # courtyard/apt entry
    WMseg=((-3.3,29.3),(-3.0,2.5))
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(WMseg,t,1.5,4.1,6.1); s.win(WMseg,t,1.5,0.9,2.9)
    for t in (0.3,0.55,0.8): s.win(Nseg,t,1.6,0.9,2.9)
    # Stage 3: materials/refinement (canopy, rounded corner, signs, bands)
    s.box(17.2,18.7,-19.5,17.5,3.15,3.38,mat='trim')       # flat aluminum canopy
    s.box(17.2,18.9,-2.6,1.4,3.38,3.85,mat='trim')         # raised entrance canopy
    s.cyl(15.4,-17.9,1.95,0,EAVE,mat='wall')               # rounded SE corner (chamfered prism behind)
    s.box(17.35,17.55,-19.8,-16.8,3.9,6.2,mat='accent')    # glass block, SE corner
    for v in (-2.3,1.1): s.box(17.3,17.5,v,v+0.7,0.4,6.4,mat='accent')  # glass-block bands
    s.box(17.5,18.1,-0.35,0.35,4.6,9.0,mat='accent')       # vertical Bassett Lodge neon blade (lettering not modelled)
    s.box(17.5,18.15,13.6,15.4,4.4,6.3,mat='accent')       # Range Cafe half-circle sign (simplified)
    s.box(17.32,17.48,-17.0,17.0,6.25,6.55,mat='accent')  # dark brick bands, east facade
    s.box(17.32,17.48,-17.0,17.0,3.85,4.08,mat='accent')
    for t in (0.14,0.26,0.38,0.67,0.78,0.89):  # dark-brick diamonds between upper windows
        a,b=s.T(*Eseg[0]),s.T(*Eseg[1])
        s.B.poly(a,b,t,0.7,[(0,4.65),(.5,5.1),(0,5.55),(-.5,5.1)],'accent',0.08)
    s.steps(Eseg,0.52,w=3.0,top=0.35,n=2); s.steps(Eseg,0.93,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.1m two-story Moderne form; Overture height 6.08m; vertical sign rises to ~9m (not building total).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
