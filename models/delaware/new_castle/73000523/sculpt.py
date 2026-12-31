#!/usr/bin/env python3
"""Lesley-Travers Mansion (112 W. 6th St., New Castle). Evidence: Section 7: 'five-bay, center-entry structure, to which are joined several appendages and wings'; 'executed in a Gothic Revival vocabulary'; 'walls, laid in common bond brick with flush joints, were intended to receive paint'; 'door and window jambs are splayed, the entrance doors have arched heads'; 'windows are framed by cast-iron sills and hood mouldings'; 'Sheathed in slate shingle the roof is trimmed with tin gutters, ridges, and valleys'; 'stone foundation walls faced with brick'. Photos viewed: front three-quarter with tall square tower with steep pyramidal slate cap and dormerlets, steep cross-gables with decorative bargeboards/finials, one-story bay window at one end, two-story wing at the other with regular sash, arched entrance porch. MATCH: Top candidate chosen: exact name, point-in-footprint, score 115. Identity confident. Footprint is a large merged mansion plan (483 m2) with appendages; decomposed into east Gothic block, west wing, rear (SW) wing and bay; tower placed at the junction on the NE front face per photos (tower does not protrude in outline, so its exact plan position is inferred). Front taken as the +v (NE) face so bay/tower/wing read left-to-right as in photos. Frame u at 157 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000523"; NAME='Lesley-Travers Mansion'; GERS="bae26296-99b3-43af-a9e1-b68432b38255"
ANG=157; EAVE=7.2; TOTAL=17.6
WALL=[0.62, 0.48, 0.38, 1]; ROOF=[0.25, 0.27, 0.3, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-75.56962385882353, 39.660742505882354)
FOOTPRINTS=[
 {'gersId': 'bae26296-99b3-43af-a9e1-b68432b38255', 'version': 2, 'outline': [[-75.5698805, 39.6607346], [-75.5695613, 39.6606303], [-75.5695506, 39.6606489], [-75.5695318, 39.6606417], [-75.5695171, 39.6606726], [-75.5695358, 39.6606778], [-75.5695265, 39.6606964], [-75.5695936, 39.6607242], [-75.5695856, 39.6607376], [-75.5695695, 39.6607334], [-75.5695065, 39.6608315], [-75.5695855, 39.6608585], [-75.5696245, 39.6607892], [-75.5696834, 39.66081], [-75.5696741, 39.6608295], [-75.5697988, 39.6608718], [-75.5698805, 39.6607346]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001100000033880fec78e452c0f62a8df392d443404e243db173e452c0939f9e888fd44340b31a5c8473e452c0b6d1a52490d443400cc2813573e452c0daef3fe88fd44340d1c0d9f772e452c0802e75eb90d44340adb9484673e452c0bc18141791d4434024ed461f73e452c0df4a1bb391d44340b300b73874e452c07f564f9c92d443407111291774e452c0679eb70c93d4434024d3a1d373e452c0fc2f7ce992d44340011764cb72e452c05455682096d44340a7b1bd1674e452c04e64e60297d4434006a051ba74e452c067c691bd94d44340be045db175e452c0546f0d6c95d4434035385b8a75e452c0b35da10f96d4434034d3629577e452c0a1ec777297d4434033880fec78e452c0f62a8df392d44340",-75.56962385882353,39.660742505882354)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-9.9,2.2,-1.0,9.4,0,0.35,mat='trim'); s.box(2.0,19.8,-7.4,9.4,0,0.35,mat='trim'); s.box(-5.5,2.2,-13.1,-0.8,0,0.35,mat='trim')
    # Roofs de-merged so the tower and steep cross-gable read: east block gets
    # a steep front-facing cross-gable (ridge along v), the west front wing a
    # lower plain gable, and the footprint's rear zone drops to low appendages
    # instead of one near-square hip swallowing the tower.
    s.walls(-9.8,2.1,-0.9,9.3,0,7.2)                      # east Gothic block
    s.roof_gable(-9.8,2.1,-0.9,9.3,7.2,11.2,axis="v",over=0.45)
    s.walls(2.1,19.7,1.2,9.3,0,6.4)                       # west two-story front wing
    s.roof_gable(2.1,19.7,1.2,9.3,6.4,8.9,axis="u",over=0.45)
    s.walls(2.1,7.6,-4.9,1.2,0,4.4)                       # low rear appendages (footprint step)
    s.roof_gable(2.1,7.6,-4.9,1.2,4.4,6.0,axis="u",over=0.35)
    s.walls(7.6,19.4,-7.3,1.2,0,4.4)
    s.roof_gable(7.6,19.4,-7.3,1.2,4.4,6.2,axis="u",over=0.35)
    s.walls(-5.4,2.1,-13.0,-0.9,0,6.0)                    # rear appendage wing
    s.roof_gable(-5.4,2.1,-13.0,-0.9,6.0,8.6,axis="v",over=0.4)
    s.walls(-11.6,-9.7,2.9,7.7,0,3.6)                     # wide one-story bay window block
    s.roof_hip(-11.6,-9.7,2.9,7.7,3.6,4.35,0.75,over=0.25)
    s.walls(-1.0,3.5,5.0,9.3,0,13.6)                      # square tower, NE front junction
    s.pyramid(1.25,7.15,2.6,2.5,13.6,17.4)                # steep pyramidal tower cap
def openings(s):
    # NE front (+v): bay, east block, tower, west wing sash
    W(s,((-11.6,7.7),(-9.7,7.7)),[0.5],1.1,0.7,3.1,"arch"); W(s,((-11.6,2.9),(-11.6,7.7)),[0.22,0.5,0.78],0.85,0.7,3.1,"arch")
    W(s,((-9.8,9.3),(-1.0,9.3)),[0.25,0.62],0.95,1.0,3.4,"arch"); W(s,((-9.8,9.3),(-1.0,9.3)),[0.25,0.62],0.9,4.2,6.6,"arch")
    W(s,((-9.8,9.3),(-1.0,9.3)),[0.676],0.8,7.7,9.7,"gothic")  # cross-gable window
    W(s,((-1.0,9.3),(3.5,9.3)),[0.5],1.3,0.15,3.2,"arch")   # arched entrance at tower base
    W(s,((-1.0,9.3),(3.5,9.3)),[0.5],0.8,5.0,7.2,"gothic"); W(s,((-1.0,9.3),(3.5,9.3)),[0.5],0.7,8.8,11.0,"gothic"); W(s,((-1.0,9.3),(3.5,9.3)),[0.5],0.55,11.7,12.6,"gothic")
    W(s,((3.5,9.3),(19.7,9.3)),[0.22,0.5,0.78],0.95,1.0,3.3); W(s,((3.5,9.3),(19.7,9.3)),[0.22,0.5,0.78],0.95,3.9,6.0)
    W(s,((-9.8,-0.9),(-9.8,9.3)),[0.15,0.92],0.9,1.0,3.4,"arch"); W(s,((-9.8,-0.9),(-9.8,9.3)),[0.5],0.9,4.2,6.6,"arch")
    W(s,((19.7,9.3),(19.7,1.2)),[0.3,0.7],0.95,1.0,3.3); W(s,((19.7,9.3),(19.7,1.2)),[0.3,0.7],0.95,3.9,6.0)
    W(s,((-5.4,-13.0),(2.1,-13.0)),[0.3,0.7],0.9,1.0,3.2); W(s,((-5.4,-13.0),(2.1,-13.0)),[0.3,0.7],0.9,3.9,5.7)
    W(s,((7.6,-7.3),(19.4,-7.3)),[0.25,0.55,0.85],0.9,1.0,3.2); W(s,((2.1,-4.9),(7.6,-4.9)),[0.3,0.7],0.9,1.0,3.2)
def refine(s):
    s.band(-9.8,2.1,-0.9,9.3,6.9,7.2,mat='trim',off=0.1); s.band(2.1,19.7,1.2,9.3,6.15,6.4,mat='trim',off=0.1)
    s.band(-1.0,3.5,5.0,9.3,13.3,13.6,mat='trim',off=0.14); s.band(-1.0,3.5,5.0,9.3,12.0,12.25,mat='trim',off=0.1)
    s.band(-11.6,-9.7,2.9,7.7,3.35,3.62,mat='trim',off=0.1)
    s.seg((-9.8,9.3),(-1.0,9.3),3.55,3.8,mat='trim',off=0.08)  # hood-moulding string course
    # chimneys seated on ridges (embedded bases, not floating at roof edges)
    s.chimney(-3.85,0.5,10.0,12.4,w=0.85); s.chimney(17.8,5.25,8.1,10.8,w=0.85); s.chimney(-1.65,-10.5,7.5,10.0,w=0.8)
    # bargeboards on the front cross-gable + finials at apexes and tower cap
    for a,b in (((-9.95,7.05),(-3.85,11.05)),((2.25,7.05),(-3.85,11.05))):
        s.B.g.quad("trim",P(s.T(a[0],9.48),a[1]),P(s.T(b[0],9.48),b[1]),P(s.T(b[0],9.48),b[1]-0.3),P(s.T(a[0],9.48),a[1]-0.3))
    s.box(-3.94,-3.76,9.2,9.38,11.2,12.15,mat='trim'); s.box(1.16,1.34,7.06,7.24,17.35,17.6,mat='trim')
    s.box(19.6,19.78,5.16,5.34,8.9,9.65,mat='trim')
    s.roof_gable(-0.2,2.7,9.3,10.5,3.35,4.25,axis="v",over=0.15)           # entrance hood/porch roof
    s.column(-0.05,10.3,0.3,3.35,0.09); s.column(2.55,10.3,0.3,3.35,0.09)
    s.steps(((-1.0,9.3),(3.5,9.3)),0.5,w=2.2,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 m (two tall stories), tower pyramid top 16.0 m from photo proportions; Overture height 4.58 m is far below the tower/ridges and not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
