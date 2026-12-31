#!/usr/bin/env python3
"""Sutton House (Broad and Delaware Sts., St. Georges).
Evidence: Text Sec.7 + Photo p.1 viewed (view from east; remaining photo pages are tiled scans that timed out rendering, text used for other elevations). 'three-bay, two-and-a-half-story brick structure with a lower rear wing'; front facade 'semicircular fanlight over the portal, which occupies the left bay', flat lintels with dentils; gable facade 'two lines of fenestration occur between the chimney lines', roof extended over gable walls, 'hammer-beam detailing below the eaves'; 'two-story porch presently covers the entire northeast facade of the rear wing'; door on SW facade of rear wing; smokehouse/stable dependencies west NOT modelled. Photo: tall brick gable end, 2 windows per floor x3, fanlight in gable peak, shutters, rear wing with 2-story porch.
MATCH: Top candidate accepted: exact name 'Sutton House', point-in-footprint, score 115.0, 256.5 m2 = main + rear wing (NE porch notch in footprint). Dependencies excluded.
Form: Main u[3,15.4] v[-6.6,4.4] gable axis u, front v- side 3 bays door at NW/left bay, gable u+ end 2 bays x3 floors + fanlight; rear wing u[-11,3] v[-6.7,2.4] lower, 2-story porch v[2.4,4.4] along NE side filling footprint notch.
Uncertainties: Nomination compass labels rotated vs footprint axes (front/gable mapped by photo + footprint notch); only Photo p.1 rendered (others timed out), rear/SW openings from text; hammer-beam detail as eave band only; anchor unverified.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000542"; NAME="Sutton House"; GERS="31855857-62a1-463c-a206-3450fde47d4d"
ANG=-45; EAVE=8.6; TOTAL=12.0
WALL=[0.36, 0.19, 0.15, 1]  # dark red brick (Photo p.1), not pale beige
ROOF=[0.23, 0.23, 0.25, 1]; ACCENT=[0.13, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.64993008888888, 39.55582261111111)
FOOTPRINTS=[
 {'gersId': '31855857-62a1-463c-a206-3450fde47d4d', 'version': 2, 'outline': [[-75.6500102, 39.5558888], [-75.6500665, 39.5558413], [-75.6498492, 39.5556737], [-75.6497554, 39.5557441], [-75.6498696, 39.5558224], [-75.6498802, 39.5558099], [-75.6499569, 39.5558746], [-75.6499726, 39.5558599], [-75.6500102, 39.5558888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000040c461c499e952c0391b3c5d27c74340696e85b09ae952c010a2c6ce25c743403c55192197e952c0a85fd85020c743409059ac9795e952c0f438679f22c7434089aaa97697e952c02e313b3025c7434059541fa397e952c082a55fc724c74340d053d3e498e952c0abd61de626c74340f312ad2699e952c034d4cd6a26c7434040c461c499e952c0391b3c5d27c74340",-75.64993008888888,39.55582261111111)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-11.2,15.6,-6.9,2.6,0,0.35,mat='trim'); s.box(2.8,15.6,2.4,4.6,0,0.35,mat='trim')
    s.walls(3,15.4,-6.6,4.4,0,8.6)  # main block, 3 bays, 2.5-3 story
    s.roof_gable(3,15.4,-6.6,4.4,8.6,12.0,axis="u",over=0.35)  # roof extended over gable walls
    s.walls(-11,3,-6.7,2.4,0,6.0)  # lower rear (kitchen) wing
    s.roof_gable(-11,3,-6.7,2.4,6.0,8.4,axis="u",over=0.3)
    # two-story porch over entire NE facade of rear wing (footprint notch v 2.4..4.4)
    s.box(-11,2.8,2.4,4.4,0.3,0.55,mat='trim'); s.box(-11,2.8,2.4,4.4,3.1,3.35,mat='trim')
    s.roof_shed_v(-11,2.8,2.2,4.6,6.5,5.9,over=0.15)
    for u in (-10.6,-7.5,-4.4,-1.3,1.8,2.6):
        s.column(u,4.2,0.55,3.1,0.09); s.column(u,4.2,3.35,5.95,0.09)
def openings(s):
    for i,u in enumerate((5.2,9.2,13.2)):  # front 3 bays, portal left bay
        if i==0: s.win(((u-0.6,-6.6),(u+0.6,-6.6)),0.5,1.2,0.35,3.0,"door")
        else: s.win(((u-0.55,-6.6),(u+0.55,-6.6)),0.5,1.1,1.1,3.3)
        s.win(((u-0.55,-6.6),(u+0.55,-6.6)),0.5,1.1,4.2,6.4); s.win(((u-0.5,-6.6),(u+0.5,-6.6)),0.5,1.0,7.0,8.4)
    s.win(((4.7,-6.6),(5.7,-6.6)),0.5,0.95,3.05,3.65,"arch")  # semicircular fanlight over portal
    for v in (-3.4,0.6):  # gable end: two lines of fenestration, 3 floors (Photo p.1)
        for h0,h1 in ((1.1,3.3),(4.2,6.4),(7.0,8.4)):
            s.win(((15.4,v-0.55),(15.4,v+0.55)),0.5,1.1,h0,h1)
    s.win(((15.4,-2.0),(15.4,-0.8)),0.5,1.1,9.6,10.7,"arch")  # gable fanlight
    for u in (6,10,14):  # NE side main
        s.win(((u-0.55,4.4),(u+0.55,4.4)),0.5,1.1,1.1,3.3); s.win(((u-0.55,4.4),(u+0.55,4.4)),0.5,1.1,4.2,6.4)
    for u in (-8.5,-4.5,-0.5):  # rear wing SW side; door at right bay
        if u==-0.5: s.win(((u-0.55,-6.7),(u+0.55,-6.7)),0.5,1.1,0.35,2.8,"door")
        else: s.win(((u-0.5,-6.7),(u+0.5,-6.7)),0.5,1.0,1.1,3.0)
        s.win(((u-0.5,-6.7),(u+0.5,-6.7)),0.5,1.0,3.9,5.7)
    for u in (-8,-4,0):  # wing NE side behind porch
        s.win(((u-0.5,2.4),(u+0.5,2.4)),0.5,1.0,1.1,3.0); s.win(((u-0.5,2.4),(u+0.5,2.4)),0.5,1.0,3.9,5.7)
    for v in (-4.5,-1.5,1.0): s.win(((-11,v-0.5),(-11,v+0.5)),0.5,1.0,1.1,3.0)  # wing west gable
def refine(s):
    s.band(3,15.4,-6.6,4.4,8.25,8.6,mat='trim',off=0.1)  # hammer-beam eave detailing line
    s.band(-11,3,-6.7,2.4,5.7,6.0,mat='trim',off=0.08)
    # full gable-end chimney stacks at both gable ends, rising ~0.9 m
    # above ridge (Photo p.1), not small ridge caps; brick (wall) + pale cap
    for u0,u1 in ((13.85,14.8),(3.6,4.55)):  # inset from gable face so peak fanlight stays visible
        s.box(u0,u1,-1.9,-0.3,7.6,12.9,mat='wall')
        s.box(u0-0.09,u1+0.09,-1.99,-0.21,12.76,12.9,mat='trim')
    s.box(-11,-10.1,-2.85,-1.35,5.6,9.2,mat='wall')  # rear-wing gable stack
    s.box(-11.09,-10.01,-2.94,-1.26,9.06,9.2,mat='trim')
    s.rail(((-10.8,4.2),(2.6,4.2)),3.35,4.2,n=18); s.rail(((-10.8,4.2),(2.6,4.2)),0.55,1.4,n=18)
    s.steps(((5.8,-6.6),(4.6,-6.6)),0.5,w=1.7,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 8.6/ridge 12.0 m (2.5-3 story tall gable, Photo p.1), rear wing eave 6.0/ridge 8.4; Overture height 4.89 m below ridge, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: light brick pattern + baseColorFactor=WALL so flat renderers
    # that ignore the wall texture still read dark brick; trim -> near-white
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=5,wall_color_from_stage=5)
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim":
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.92,0.90,0.85,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
