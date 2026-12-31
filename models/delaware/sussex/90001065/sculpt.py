#!/usr/bin/env python3
"""Bridgeville Public Library (210 Market St., Bridgeville).
Evidence: NPS Text Sec.7 pp.1-2 + Photos pp.1,3,5 viewed (interior p.7). 'three-bay, one and one-half story, frame, gable-roofed (gable front), center entrance, Gothic-influenced building. To the west there is a one-story, gable-roofed wing; to the rear (North) there is a one-story gable-roofed addition and a one-story shed-roofed addition; to the front there is a two-story, gable-roofed bell tower and a gable-roofed Colonial Revival open portico with square supports.' 'roof is steeply pitched...asphalt shingles...exposed, clipped rafter ends...Windows in the original block and the west wing are Gothic-arched, two-over-two...arch heads contain louvered vents...main door...multi-panelled, wood double door...aluminum siding...brick foundation.' Photos: pale siding, dark shutters, flush centre bell tower with triple lancet/louvered upper window, portico on square posts, Gothic windows flanking door, four windows east side.
MATCH: Top candidate chosen: score 39.8, dist 0.2 m, area 116.8 m2, T-shaped footprint (front block 10.9 m wide, rear stem 6.5 m) at NE corner of Market/Laws. Neighbours 5e2a1ac8 (152.3 m2, 15.1 m NE) and 8fa3b470 (281.9 m2, 17.7 m NW) rejected as adjacent houses. Identity confident by point-on-footprint + corner siting. Footprint problem: west wing/rear additions are only partly captured (T stem is narrower than main block; east rear notch) - modelled within outline, splits inferred.
Frame u at 18 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001065"; NAME="Bridgeville Public Library"; GERS="a76f6a21-e308-43b4-93aa-07bc99430443"
ANG=18; EAVE=4.6; TOTAL=9.4
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.14, 0.15, 0.17, 1]; TEXTURE="clapboard"
ANCHOR=(-75.602326725, 38.7434243)
FOOTPRINTS=[
 {'gersId': 'a76f6a21-e308-43b4-93aa-07bc99430443', 'version': 2, 'outline': [[-75.6023149, 38.7434916], [-75.6023857, 38.7434736], [-75.6023649, 38.7434238], [-75.6023901, 38.7434174], [-75.6023624, 38.7433509], [-75.6022439, 38.743381], [-75.6022647, 38.7434309], [-75.6022872, 38.7434252], [-75.6023149, 38.7434916]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000002f59cb538ce652c0e46c95bb2a5f4340ff44c07c8de652c03eb896242a5f4340887082258de652c0b608d682285f4340c9bb348f8de652c08023264d285f4340c415061b8de652c0e1794e1f265f4340cbadff298be652c0e0bbcd1b275f434042823d818be652c0fd2a65be285f43402ab39cdf8be652c0d982948e285f43402f59cb538ce652c0e46c95bb2a5f4340",-75.602326725,38.7434243)
T,_th=uv_transform(ANG)

def massing(s):
    s.prism([(-5.6,-6.9),(5.5,-6.9),(5.5,-0.9),(-5.6,-0.9)],0,0.3,mat='trim',cap='trim'); s.prism([(-3.3,-0.9),(3.4,-0.9),(3.4,6.9),(-3.3,6.9)],0,0.3,mat='trim',cap='trim')
    s.walls(-3.2,5.4,-6.8,-1.0,0,4.6)  # main gable-front block, front portion (front v=-6.8, south)
    s.walls(-3.2,3.3,-1.0,6.8,0,4.6)  # rear stem/addition, narrower (T footprint, east notch open)
    s.roof_gable(-3.2,5.4,-6.8,-1.0,4.6,9.4,axis="v",over=0.4)  # steep main gable spanning full front width, centred on tower (u=1.1)
    s.roof_gable(-3.2,3.3,-1.0,6.8,4.6,8.6,axis="v",over=0.35)  # rear stem roof, narrower/lower
    s.walls(-5.5,-3.2,-6.8,1.0,0,3.4)  # one-story west wing (front portion of T crossbar)
    s.roof_gable(-5.5,-3.2,-6.8,1.0,3.4,5.6,axis="v",over=0.3)
    # narrow flush bell tower inset in the front gable, peak below main ridge (Photos 1-3)
    s.walls(-0.1,2.3,-6.9,-5.4,0,7.4)
    s.roof_gable(-0.1,2.3,-6.9,-5.4,7.4,8.8,axis="v",over=0.25)
def openings(s):
    F=((-3.2,-6.8),(5.4,-6.8))
    s.win(F,0.5,1.7,0.3,3.1,"door")  # double door through tower base (u=1.1)
    s.win(((-0.1,-6.9),(2.3,-6.9)),0.5,1.0,4.9,7.6,"gothic")  # tower triple-lancet/louvered window
    s.win(F,0.16,1.1,1.1,3.6,"gothic"); s.win(F,0.86,1.1,1.1,3.6,"gothic")  # flanking Gothic windows
    s.win(((-5.5,-6.8),(-3.2,-6.8)),0.5,1.0,1.1,3.0,"gothic")  # west wing front
    for v in (-4.6,-1.6,1.4,4.4): s.win(((5.4,v-0.8),(5.4,v+0.8)),0.5,1.0,1.2,3.7,"gothic") if v<-1 else s.win(((3.3,v-0.8),(3.3,v+0.8)),0.5,1.0,1.2,3.7,"gothic")  # east side four
    for v in (-4.5,-1.0,2.5): s.win(((-5.5,v-0.8),(-5.5,v+0.8)),0.5,1.0,1.1,3.0,"gothic")  # west wing side
    s.win(((-3.2,3.5),(-3.2,5.1)),0.5,1.0,1.2,3.4,"gothic")
    s.win(((-3.2,6.8),(3.3,6.8)),0.5,1.0,1.2,3.4)  # rear addition window, inferred
    s.win(((2.3,-6.7),(2.3,-5.6)),0.5,0.55,5.2,7.2,"gothic"); s.win(((-0.1,-5.6),(-0.1,-6.7)),0.5,0.55,5.2,7.2,"gothic")  # tower side lancets, Photo p.1
def refine(s):
    # Colonial Revival open portico: gable roof on square posts + steps
    s.roof_gable(-1.1,3.3,-8.6,-6.7,3.6,4.9,axis="v",over=0.2)
    s.column(-0.7,-8.25,0.35,3.6,0.13); s.column(2.9,-8.25,0.35,3.6,0.13)
    s.box(-1.1,3.3,-8.6,-6.7,0,0.35,mat='trim')
    s.steps(((-3.2,-8.6),(5.4,-8.6)),0.5,w=2.4,top=0.35,n=3)
    s.band(-3.2,5.4,-6.8,-1.0,4.35,4.6,mat='trim',off=0.08); s.band(-3.2,3.3,-1.0,6.8,4.35,4.6,mat='trim',off=0.08)  # exposed rafter eave line
    s.band(-0.1,2.3,-6.9,-5.4,4.7,4.95,mat='trim',off=0.08)  # tower stage band, Photo p.3
    for c in (-1.82,4.2):  # paired dark shutters flanking front Gothic windows
        for u in (c-0.85,c+0.85): s.box(u-0.18,u+0.18,-6.95,-6.8,1.1,3.6,mat='accent')
    s.chimney(0.0,5.6,7.5,9.2,0.7,mat='wall')  # brick chimney on rear gable addition (only surviving chimney)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m / main ridge 9.4 m / bell-tower gable 8.8 m, main ridge 9.4 m total from steep-pitch proportions Photos pp.1,3; Overture height 4.51 m approx eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
