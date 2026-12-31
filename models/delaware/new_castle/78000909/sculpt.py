#!/usr/bin/env python3
"""Augustine Paper Mill (N. Brandywine Park Dr., Wilmington).
Evidence: Nomination Sec.7: 'seven of the nineteenth-century mill buildings... all built of stone'; oldest No.7 farthest north, 'gable end to the river', race arch, 'three-story mill... randomly-laid stone... brick surrounds and segmentally-arched heads... twelve-over-twelve lights... slate roof. At the peak are several clerestory windows'; Nos.4-6 south, two levels, clerestory peaks, slate replaced by corrugated iron; support buildings with 'corbelled brick cornices'. Photos 1-4 viewed: bent stone complex along river, tall brick stack.
MATCH: Top candidate accepted: score 120.0, point-in-footprint, dist 0.0 m, area 2817.1 m2, polygon-overlap 1.00. Footprint merges the bent mill range (No.7 north + Nos.4-6 south + support buildings); second candidate north is the adjacent later complex, not modelled. Internal split inferred from text/photos.
Form: North original stone mill (3-4 levels, slate gable to river, clerestory, race arch), middle and south-west two-level stone mill ranges with clerestory gable roofs following the bent footprint, corbelled brick cornices, tall brick stack.
Uncertainties: Building-by-building split inside merged footprint inferred; modern additions abutted to early buildings not separated; stack position approximate from Photos 1-2.
Frame u at 90 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000909"; NAME="Augustine Paper Mill"; GERS="8e279c8a-3593-4f7d-9990-7d9e5367671d"
ANG=90; EAVE=11.0; TOTAL=15.0
WALL=[0.55, 0.5, 0.43, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.15, 0.19, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-75.55679725454546, 39.761914363636365)
FOOTPRINTS=[
 {'gersId': '8e279c8a-3593-4f7d-9990-7d9e5367671d', 'version': 2, 'outline': [[-75.5567975, 39.7618654], [-75.5571113, 39.7616551], [-75.5569155, 39.7614696], [-75.556717, 39.7615747], [-75.5567412, 39.7616057], [-75.5564998, 39.761785], [-75.5564756, 39.7621294], [-75.5567734, 39.7623603], [-75.5569745, 39.7623747], [-75.5569772, 39.7622263], [-75.5567868, 39.7620118], [-75.5567975, 39.7618654]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000c000000a73ffb91a2e352c01b7a30ce84e14340da6e27b6a7e352c072aa10ea7de14340acc8e880a4e352c0f872fad577e1434025085740a1e352c002fb9e477be143407e95d7a5a1e352c03df9aa4b7ce14340c14e56b19de352c0accabe2b82e1434068c1d54b9de352c0f928c8748de143401812e62ca2e352c06622b60595e143402e8d5f78a5e352c01fe6817e95e1434088a7b283a5e352c05753a3a190e143400c361a65a2e352c04315489a89e14340a73ffb91a2e352c01b7a30ce84e14340",-75.55679725454546,39.761914363636365)
T,_th=uv_transform(ANG)

# Diagonal south-west arm (Nos.4-6 bend): centreline A->B in uv, half-width
# 8.5 m, following the bent footprint (u north, v west). A sits inside the
# middle range so the junction abuts with no gap/overlap sliver.
ARM_A=(-8.0,-13.0); ARM_B=(-42.0,11.0); ARM_HW=8.5
def _arm_corners(hw=ARM_HW,a=ARM_A,b=ARM_B):
    du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv)
    pu,pv=-dv/L*hw,du/L*hw
    return [(a[0]+pu,a[1]+pv),(b[0]+pu,b[1]+pv),(b[0]-pu,b[1]-pv),(a[0]-pu,a[1]-pv)]

def massing(s):
    # Mill No.7 (oldest, farthest north): ~16 m wide per footprint north
    # block (u34-51, v-2..15), three stories, gable end west to river.
    s.walls(34,50.5,-1,15,0,11)
    s.roof_gable(34,50.5,-1,15,11,15,axis="v",over=0.4)
    # Nos.4-6 as two legible parallel ranges filling the east footprint
    # (v-26..0), abutting No.7 at u=34 with a 1 m shared junction, each
    # with its own eave/ridge/clerestory so the buildings read separately.
    s.walls(-12,34,-26,-13,0,8)   # east range
    s.roof_gable(-12,34,-26,-13,8,11.5,axis="u",over=0.4)
    s.walls(-12,34,-13,0,0,7.6)   # west range, slightly lower
    s.roof_gable(-12,34,-13,0,7.6,11.0,axis="u",over=0.4)
    # South-west arm of Nos.4-6 following the footprint bend diagonally;
    # no invented flat-roofed block in the bend.
    c=_arm_corners()
    s.prism(c,0,8,mat='wall')
    # gable roof over the arm: ridge on centreline, slopes to eave corners
    s.B.roof_quad('roof',(s.T(*c[0]),8),(s.T(*c[1]),8),(s.T(*ARM_B),11.5),(s.T(*ARM_A),11.5))
    s.B.roof_quad('roof',(s.T(*c[2]),8),(s.T(*c[3]),8),(s.T(*ARM_A),11.5),(s.T(*ARM_B),11.5))
    s.B.g.triangle('wall',P(s.T(*c[1]),8),P(s.T(*c[2]),8),P(s.T(*ARM_B),11.5))
    s.B.g.triangle('wall',P(s.T(*c[3]),8),P(s.T(*c[0]),8),P(s.T(*ARM_A),11.5))

def openings(s):
    # No.7: arched sash rows on north/south long walls, west gable end
    # (to river) with race arch centred in the gable end (Photo 3)
    for z in (1.2,4.6,8.0):
        for v in (2,6,10): s.win(((50.5,-1),(50.5,15)),(v+1)/16,1.5,z,z+2.0,"arch")
        for v in (2,6,10): s.win(((34,15),(34,-1)),(15-v)/16,1.5,z,z+2.0,"arch")
    for z in (4.6,8.0):
        for u in (38,42,46): s.win(((34,15),(50.5,15)),(u-34)/16.5,1.5,z,z+2.0,"arch")
    s.win(((34,15),(50.5,15)),0.5,3.0,0,3.8,"arch")  # race arch, west gable end
    s.win(((34,15),(50.5,15)),0.5,1.2,11.8,13.6,"arch")  # gable peak window
    # Nos.4-6 east range: regular arched rows on east wall + south gable
    for z in (1.2,4.8):
        for u in range(-8,32,5): s.win(((-12,-26),(34,-26)),(u+12)/46,1.6,z,z+2.0,"arch")
        for v in (-22,-19.5,-17): s.win(((-12,-13),(-12,-26)),(-13-v)/13,1.4,z,z+2.0,"arch")
    # Nos.4-6 west range: rows on west wall (clear of arm junction) + south gable
    for z in (1.2,4.6):
        for u in range(2,32,5): s.win(((34,0),(-12,0)),(34-u)/46,1.6,z,z+2.0,"arch")
        for v in (-9,-6.5,-4): s.win(((-12,0),(-12,-13)),(0-v)/13,1.4,z,z+2.0,"arch")
    # Diagonal arm: regular arched rows on both long sides + SW gable end
    c=_arm_corners()
    for z in (1.2,4.8):
        for tt in (0.18,0.36,0.54,0.72,0.9):
            s.win((c[0],c[1]),tt,1.6,z,z+2.0,"arch")
            s.win((c[2],c[3]),1-tt,1.6,z,z+2.0,"arch")
    for tt in (0.3,0.7): s.win((c[1],c[2]),tt,1.4,4.8,6.8,"arch")

def refine(s):
    s.band(34,50.5,-1,15,10.5,11.0,mat='trim',off=0.16)  # corbelled brick cornice, No.7
    s.band(-12,34,-26,-13,7.55,8.0,mat='trim',off=0.14)
    s.band(-12,34,-13,0,7.15,7.6,mat='trim',off=0.14)
    s.box(38,47,5.5,8.5,14.2,15.3,mat='trim')  # clerestory at No.7 peak
    s.box(-6,28,-21,-18,10.7,11.7,mat='trim')  # clerestory, east range
    s.box(-6,28,-8,-5,10.2,11.2,mat='trim')  # clerestory, west range
    s.prism(_arm_corners(hw=1.5,a=(-14,-8.8),b=(-36,6.8)),10.7,11.8,mat='trim',cap='roof')
    s.cyl(36,-21,1.6,0,26,mat='wall',seg=14)  # tall brick stack, Photos 1-2
    s.cyl(36,-21,1.85,24.6,26,mat='trim',seg=14)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Original mill No.7 eave 11 m, slate ridge 15 m with clerestory (Photos 1-3; Overture height 10.5 m); brick stack modelled to 26 m, excluded from total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
