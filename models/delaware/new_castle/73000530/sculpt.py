#!/usr/bin/env python3
"""Mill Creek Friends Meetinghouse (6 mi. N of Newark on Landenburg Rd., Newark). Evidence: Section 7: 'low one-story structure of grey-black native field stone with a pitched roof. The rectangular building, 39' x 30', has a small wooden shed attached to the stuccoed east end and a roofed concrete porch deck, 25' x 7', along the front. The front south facade has two six-panel wooden doors, and four windows with six-over-nine, double-hung wooden sash. The doors and windows on the front are symmetrically disposed and visually reinforced by a brick chimney at each end of the building'; 'date stone is found beneath the west peak'. Photos viewed: south front with porch roof on posts, shutters, stone walls; northwest view with four north windows, west gable door and window, shed at far (east) end, end chimneys. MATCH: REASSIGNED from top candidate. Top candidate bafd2833 (score 90, point-in-footprint, 216.3 m2, unnamed, 11.6x24.2 m) rejected: far larger than the documented 39x30 ft (11.9x9.1 m, ~108 m2) meetinghouse and unnamed. Chosen candidate bb3fe636 (score 25.0, dist 205.6 m from the NRHP point) has the exact Overture name 'Mill Creek Friends Meetinghouse', religious/church class, 138.2 m2 and 13.3x10.3 m plan consistent with 39x30 ft plus porch/shed. NRHP locator point appears displaced ~206 m north; identity confidence high on name+size convergence despite the point offset. Anchor unverified. Frame u at 2 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000530"; NAME='Mill Creek Friends Meetinghouse'; GERS="bb3fe636-3d77-4c55-bde3-471bddb85950"
ANG=2; EAVE=3.6; TOTAL=6.8
WALL=[0.36, 0.34, 0.32, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="stone"
ANCHOR=(-75.74167518, 39.764538779999995)
FOOTPRINTS=[
 {'gersId': 'bb3fe636-3d77-4c55-bde3-471bddb85950', 'version': 2, 'outline': [[-75.7416147, 39.7645775], [-75.7417698, 39.7645737], [-75.7417659, 39.7644807], [-75.7416108, 39.7644845], [-75.7416147, 39.7645775]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e7ae809d76ef52c0f4e0eeacdde14340450a0a2879ef52c0dc700e8ddde143406f72ae1779ef52c02b76ea80dae143401117258d76ef52c043e6caa0dae14340e7ae809d76ef52c0f4e0eeacdde14340",-75.74167518,39.764538779999995)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-7.9,4.1,-5.0,4.2,0,0.3,mat='trim')
    s.walls(-7.8,4.0,-4.9,4.1,0,3.6)                      # 39x30 ft stone meetinghouse
    s.roof_gable(-7.8,4.0,-4.9,4.1,3.6,6.8,axis="u",over=0.45)
    s.walls(4.0,5.3,-2.0,2.0,0,2.5)                       # wooden shed, east end
    s.roof_gable(4.0,5.3,-2.0,2.0,2.5,3.15,axis="v",over=0.18)
def openings(s):
    # south front (v=-4.9): two doors + four windows, symmetrically disposed
    W(s,((-7.8,-4.9),(4.0,-4.9)),[0.14,0.38,0.62,0.86],0.95,1.05,3.15)
    W(s,((-7.8,-4.9),(4.0,-4.9)),[0.26,0.74],1.05,0.12,2.55,"door")
    W(s,((4.0,4.1),(-7.8,4.1)),[0.16,0.39,0.61,0.84],0.95,1.05,3.15)  # north windows (photo)
    W(s,((-7.8,4.1),(-7.8,-4.9)),[0.32],0.95,0.12,2.5,"door"); W(s,((-7.8,4.1),(-7.8,-4.9)),[0.68],0.9,1.05,3.0)  # west gable
    W(s,((4.0,-4.9),(4.0,4.1)),[0.18,0.85],0.9,1.05,3.0)               # east gable flanking shed
    W(s,((5.3,-2.0),(5.3,2.0)),[0.5],0.9,0.12,2.2,"door")
def refine(s):
    s.band(-7.8,4.0,-4.9,4.1,3.35,3.6,mat='trim',off=0.1)  # wooden box cornice
    # roofed concrete porch deck along south front (25x7 ft)
    s.box(-6.6,2.8,-6.2,-4.9,0,0.25,mat='trim')
    s.box(-6.75,2.95,-6.35,-4.8,2.85,3.05,mat='roof')
    for u in (-6.3,-3.9,-1.5,0.9,2.6): s.column(u,-6.0,0.25,2.8,0.08)
    s.chimney(-7.5,-0.4,5.6,7.5,w=0.8); s.chimney(3.7,-0.4,5.6,7.5,w=0.8)  # brick chimney at each end

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m, ridge 6.8 m (low one story, steep pitch) from photos; Overture height 5.37 m is between eave and ridge, consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
