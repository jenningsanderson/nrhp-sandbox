#!/usr/bin/env python3
"""England House and Mill (81 Red Mill Rd., Newark).
Evidence: NPS Text Sec.7 (1972 + amendment) + Photos viewed (house front faces west, gable end south; sign/interior). Brick England House: three-bay northern section and lower four-bay southern section, both Flemish bond (upper larger brick, black glazed headers; lower smaller, unglazed), rubble foundation, two stories with gable-roofed attic, pent eaves along front of both levels, recent portico, molded brick water table, slate roof, date 1747 on north chimney, upper level approx. 33x32 ft, lower approx. 29x19 ft, 1972 frame two-and-a-half-storey gable-roofed rear ell at southern end of 1747 section. Frame mill (three sections, vertical board) and shed south are separate footprints, flagged not modelled. MATCH: REASSIGNED: top candidate e9a07501 'John England shed' (score 53.0, 63.5 m2, bogus height 14.27 m) is the contributing shed, rejected as principal; mill candidate 9160b88a (score 41.7, 243.7 m2) is the separate frame mill, flagged not modelled. Chosen candidate 2 ae876511 'John England House', score 33.7 (just under 34), dist 22.5 m, area 242.3 m2, exact name/size/address convergence. Main house u-6.4..3.3, v-11.6..11.1 (front west u=-6.4); east block u2.5..8.2, v-6.5..2.8 is the 1972 rear ell, modelled frame-pale and flagged. Anchor unverified.
Frame u at 11.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="72001597"; NAME="England House and Mill"; GERS="ae876511-af7f-4c8c-9028-46566610d9c0"
ANG=11.5; EAVE=6.6; TOTAL=10.2
WALL=[0.6, 0.4, 0.32, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.70810351666667, 39.69238361666667)
FOOTPRINTS=[
 {'gersId': 'ae876511-af7f-4c8c-9028-46566610d9c0', 'version': 2, 'outline': [[-75.7081515, 39.6924495], [-75.7081953, 39.6924415], [-75.7081685, 39.6923394], [-75.7081564, 39.6923404], [-75.708135, 39.6922713], [-75.7080464, 39.6922878], [-75.7080599, 39.6923301], [-75.7079982, 39.6923415], [-75.7080156, 39.6924229], [-75.7080679, 39.6924147], [-75.7080911, 39.6924877], [-75.7081564, 39.6924766], [-75.7081515, 39.6924495]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000004147ab5a52ed52c0d7506a2fa2d84340942b611253ed52c054724eeca1d84340ace3f8a152ed52c0bb5dd4939ed84340ff9c386f52ed52c08bd9379c9ed84340ca89761552ed52c0ceba90589cd843403c03d9a150ed52c0bc35fae29cd84340fa8678da50ed52c0a9c4d0459ed843401fa8aed74fed52c0f01472a59ed84340b3c3a92050ed52c030404750a1d843403c7606fc50ed52c084e27d0ba1d84340ad45555d51ed52c0ee30dc6fa3d84340ff9c386f52ed52c0651fbf12a3d843404147ab5a52ed52c0d7506a2fa2d84340",-75.70810351666667,39.69238361666667)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.7,3.0,-11.9,3.0,0,0.4,mat='trim'); s.box(-6.7,3.6,2.6,11.4,0,0.4,mat='trim'); s.box(2.3,8.5,-6.8,3.0,0,0.4,mat='trim')
    s.walls(-6.4,2.7,-11.6,2.8,0,6.6)  # southern four-bay section (taller in Photo), front west
    s.roof_gable(-6.4,2.7,-11.6,2.8,6.6,10.0,axis="v",over=0.4)  # slate gable
    s.walls(-6.4,3.3,2.8,11.1,0,5.9)  # northern three-bay section, lower
    s.roof_gable(-6.4,3.3,2.8,11.1,5.9,9.2,axis="v",over=0.4)
    s.walls(2.5,8.2,-6.5,2.8,0,5.6,mat='trim')  # 1972 frame rear ell (pale, flagged)
    s.roof_gable(2.5,8.2,-6.5,2.8,5.6,8.6,axis="u",over=0.35)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    # Stage-5: southern door occupies the t=0.62 bay (second from north,
    # Photo) instead of being a fifth opening; four openings per floor.
    W(((-6.4,-11.6),(-6.4,2.8)),[0.14,0.38,0.86],0.95,1.0,2.9)  # south ground windows
    W(((-6.4,-11.6),(-6.4,2.8)),[0.14,0.38,0.62,0.86],0.95,4.1,5.9)  # south upper four-bay
    W(((-6.4,2.8),(-6.4,11.1)),[0.2,0.5,0.8],0.95,1.0,2.8)  # north front three-bay
    W(((-6.4,2.8),(-6.4,11.1)),[0.2,0.5,0.8],0.95,3.8,5.4)
    W(((-6.4,-11.6),(-6.4,2.8)),[0.62],1.1,0.1,2.85,"door")  # door in its bay
    W(((3.3,11.1),(3.3,2.8)),[0.3,0.7],0.9,1.1,2.8); W(((3.3,11.1),(3.3,2.8)),[0.3,0.7],0.9,3.8,5.3)
    W(((-6.4,11.1),(3.3,11.1)),[0.5],0.7,6.6,7.6)  # north gable attic
    W(((2.7,-11.6),(-6.4,-11.6)),[0.35,0.65],0.85,1.1,2.9)
    W(((2.7,-11.6),(-6.4,-11.6)),[0.5],0.7,7.3,8.4)  # south gable attic (Photo)
    W(((8.2,-6.5),(8.2,2.8)),[0.3,0.7],0.9,1.1,2.7); W(((8.2,-6.5),(8.2,2.8)),[0.3,0.7],0.9,3.7,5.1)
    W(((8.2,2.8),(2.5,2.8)),[0.5],0.9,1.1,2.7)
def refine(s):
    s.box(-6.72,-6.35,-11.6,2.8,3.3,3.55,mat='roof')  # pent eave, south FRONT only (text)
    s.box(-6.72,-6.35,2.8,11.1,3.1,3.35,mat='roof')  # pent eave, north FRONT only
    s.band(-6.4,2.7,-11.6,2.8,0.4,0.65,mat='trim',off=0.1); s.band(-6.4,3.3,2.8,11.1,0.4,0.65,mat='trim',off=0.1)  # molded water table
    s.chimney(-1.6,10.4,6.0,10.2,w=1.15)  # north chimney, dated 1747
    s.chimney(-1.9,-10.9,6.6,10.6,w=1.15)
    s.roof_shed_u(-7.9,-6.4,-4.17,-1.17,3.15,2.7,over=0.1)  # recent portico over door bay (v=-2.67)
    s.column(-7.65,-3.87,0,2.7,0.09); s.column(-7.65,-1.47,0,2.7,0.09)
    s.steps(((-6.4,-11.6),(-6.4,2.8)),0.62,w=1.8,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"South section eave 6.6 m/ridge 10.0 m, north eave 5.9/ridge 9.2 m (two stories + attic, stepped levels in Photo; Overture height 6.41 m approx. eave). Ell eave 5.6/ridge 8.6 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
