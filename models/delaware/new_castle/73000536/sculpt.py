#!/usr/bin/env python3
"""Williams House (1.2 mi. NW of Odessa on Marl Pit Rd., Odessa). Evidence: Section 7: 'Woodlawn, built in 1859 by Jonathan Knight Williams'; 'five bays wide, two stories tall with an attic under the gabled roof, and L-shaped in plan. It is constructed entirely of brick, in common bond'; 'windows throughout the house are double-hung, six-over-six sash with stone lintels and sills'; 'paneled shutters painted white on the windows of the first floor and louvered shutters painted green on the windows of the second'; 'plain cornice with large modillions runs entirely around the house'; 'Most of the original viewing platform remains on the ridge of the gable'; 'full-width single-story porch on the facade has been replaced with a small Greek Revival stoop'; 'Much of the original tin roof with raised seams remains'; wing 'originally contained a side stair, dining room, and kitchen'. Photos viewed: five-bay brick front, three pedimented dormers, central stoop with columns, end chimneys, ridge platform; rear view with lower wing, dormer, and porch in the inside corner of the L. MATCH: Top candidate chosen: exact-ish name 'J.K. Williams House', point-in-footprint, score 111.9. Identity confident. Footprint L plan decomposed into main block plus rear wing and connector; front taken as +v (NNE) face. Frame u at 159 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000536"; NAME='Williams House'; GERS="4c66eb6d-985b-434b-b42c-e9f97a9b497a"
ANG=159; EAVE=7.4; TOTAL=11.9
WALL=[0.4, 0.21, 0.17, 1]; ROOF=[0.4, 0.42, 0.44, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.68018236666666, 39.46676958888889)
FOOTPRINTS=[
 {'gersId': '4c66eb6d-985b-434b-b42c-e9f97a9b497a', 'version': 1, 'outline': [[-75.6802254, 39.4668508], [-75.6803132, 39.4666741], [-75.6801542, 39.466627], [-75.6800955, 39.4667451], [-75.6801512, 39.4667616], [-75.6801386, 39.4667869], [-75.6801772, 39.4667984], [-75.6801606, 39.4668316], [-75.6802254, 39.4668508]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000025ba1dd088eb52c0440e5bc4c1bb4340604260408aeb52c0f3b116fabbbb43402c4f7ba587eb52c01e37fc6ebabb434008aa46af86eb52c0bc08ae4dbebb43407315e69887eb52c0aa8317d8bebb4340d3ef0c6487eb52c0c2d952acbfbb4340085ff30588eb52c09ee9ca0cc0bb4340c64153c087eb52c0a35e4b23c1bb434025ba1dd088eb52c0440e5bc4c1bb4340",-75.68018236666666,39.46676958888889)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-8.0,6.8,-0.2,14.0,0,0.35,mat='trim'); s.box(-2.9,6.8,-7.2,0.0,0,0.35,mat='trim')
    # Main block 14.6 wide x 10.0 deep (not near-square); the rear 4.0 m of
    # its footprint strip is a lower rear ell/connector zone, and the L wing
    # runs the full depth back from the main rear wall.
    s.walls(-7.9,6.7,3.9,13.9,0,7.4)                      # five-bay main block
    s.roof_gable(-7.9,6.7,3.9,13.9,7.4,10.8,axis="u",over=0.45)
    s.walls(0.7,6.7,-7.1,3.9,0,6.2)                       # rear wing of the L
    s.roof_gable(0.7,6.7,-7.1,3.9,6.2,8.7,axis="v",over=0.4)
    s.walls(-2.8,0.7,-3.1,3.9,0,5.6)                      # connector
    s.roof_gable(-2.8,0.7,-3.1,3.9,5.6,7.2,axis="v",over=0.35)
    s.walls(-7.9,-2.8,-0.1,3.9,0,3.4)                     # lower rear ell
    s.roof_shed_v(-7.9,-2.8,-0.1,3.9,3.4,5.2,over=0.3)
def openings(s):
    W(s,((-7.9,13.9),(6.7,13.9)),[0.12,0.31,0.5,0.69,0.88],1.0,4.3,6.9)   # front upper five bays
    W(s,((-7.9,13.9),(6.7,13.9)),[0.12,0.31,0.69,0.88],1.0,1.0,3.6)       # front lower
    W(s,((-7.9,13.9),(6.7,13.9)),[0.5],1.45,0.15,3.4,"door")              # central door, stained sidelights
    W(s,((-7.9,13.9),(-7.9,3.9)),[0.3,0.7],0.95,1.0,3.6); W(s,((-7.9,13.9),(-7.9,3.9)),[0.3,0.7],0.95,4.3,6.9)
    W(s,((6.7,3.9),(6.7,13.9)),[0.3,0.7],0.95,1.0,3.6); W(s,((6.7,3.9),(6.7,13.9)),[0.3,0.7],0.95,4.3,6.9)
    W(s,((-7.9,-0.1),(-2.8,-0.1)),[0.3,0.7],0.95,0.9,2.9)               # rear ell
    W(s,((-7.9,3.9),(-2.8,3.9)),[0.3,0.7],0.95,4.3,6.9)                 # main rear upper
    W(s,((0.7,-7.1),(0.7,-3.1)),[0.5],1.05,0.15,2.9,"door"); W(s,((0.7,-7.1),(0.7,3.9)),[0.18,0.5,0.82],0.95,3.8,5.8)
    W(s,((6.7,3.9),(6.7,-7.1)),[0.25,0.55,0.85],0.95,1.0,3.4); W(s,((6.7,3.9),(6.7,-7.1)),[0.4,0.75],0.95,3.8,5.8)
    W(s,((-2.8,-3.1),(0.7,-3.1)),[0.5],0.95,1.0,3.3)
def refine(s):
    s.band(-7.9,6.7,3.9,13.9,7.05,7.4,mat='trim',off=0.12)  # modillion cornice
    s.band(0.7,6.7,-7.1,3.9,5.9,6.2,mat='trim',off=0.1)
    for u in (-4.9,-0.6,3.7): s.dormer(u,12.2,"N",8.15,w=1.25,h=1.5,depth=1.7)  # three pedimented front dormers
    s.dormer(3.7,-5.4,"S",6.7,w=1.1,h=1.35,depth=1.5)
    # ridge viewing platform: narrow deck on the ridge (v 8.9) with railing posts
    s.box(-2.6,1.4,8.55,9.25,10.82,10.98,mat='trim')
    for u in (-2.55,-1.55,-0.55,0.45,1.35):
        s.box(u-0.05,u+0.05,8.58,8.68,10.98,11.55,mat='trim'); s.box(u-0.05,u+0.05,9.12,9.22,10.98,11.55,mat='trim')
    s.box(-2.6,1.4,8.58,8.68,11.45,11.55,mat='trim'); s.box(-2.6,1.4,9.12,9.22,11.45,11.55,mat='trim')
    # front shutters (white paneled 1st floor / louvered 2nd, both trim in palette)
    for t in (0.12,0.31,0.69,0.88):
        u=-7.9+14.6*t
        for du in (-0.78,0.78): s.box(u+du-0.21,u+du+0.21,13.9,14.0,1.0,3.6,mat='trim')
    for t in (0.12,0.31,0.5,0.69,0.88):
        u=-7.9+14.6*t
        for du in (-0.78,0.78): s.box(u+du-0.21,u+du+0.21,13.9,14.0,4.3,6.9,mat='trim')
    s.chimney(-7.3,8.9,9.6,11.9,w=0.9); s.chimney(6.1,8.9,9.6,11.9,w=0.9); s.chimney(3.7,-6.6,7.8,9.5,w=0.8)
    # Greek Revival stoop replacing full-width porch
    s.roof_shed_v(-2.2,1.0,13.9,15.1,3.75,3.95,over=0.12)
    s.column(-2.0,14.95,0.3,3.8,0.11); s.column(0.8,14.95,0.3,3.8,0.11)
    s.box(-2.2,1.0,13.9,15.1,0,0.3,mat='trim')
    s.steps(((-7.9,15.1),(6.7,15.1)),0.5,w=2.0,top=0.32,n=2)
    # porch in inside corner of L (rear)
    s.roof_shed_u(-1.6,0.65,-6.8,-3.2,3.1,3.45,over=0.12)
    for v in (-6.5,-4.9,-3.4): s.column(-1.45,v,0.25,3.15,0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4 m, ridge 10.8 m (two stories + attic) from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
