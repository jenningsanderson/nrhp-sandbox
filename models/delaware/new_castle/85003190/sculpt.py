#!/usr/bin/env python3
"""Braunstein's Building (704-706 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos pp.1,3,5 viewed. Two c.1900 four-story brick commercial buildings merged 1924 by common pressed-metal storefront: two symmetrical recessed entrances, three large display windows (ends + freestanding centre capped with ornate pressed metal + five finials), stained-glass transoms over side windows, large elliptical arch with bull's-eye over centre linking ends, polished-metal sign band above. 704 southern half: two-bay, 1/1 windows, lug sills, decorative panel shutters, flat roof, pressed-metal cornice with brick dentils. 706 northern half: three-bay, ornate Beaux-Arts central bay floors 2-3 with chain-link relief sides + box cornice on brackets, 4th floor two windows joined by continuous sill, flat roof, heavy cornice on six modillions. Upper facades painted white.
MATCH: top candidate 405e012d named 'Braunstein's Building', point-in-footprint, score 115.0, dist 0.0 m, 652.5 m2 - the merged pair itself (18.3 m frontage x 35 m depth, east side). This footprint was also the (wrong) top candidate for west-side 703 Reynold's and 709 Townsend across Market St.; those reassign to their own west-side footprints - see their READMEs. Subdivision here: 704 south half u 0..9.2, 706 north half u -9.2..0, common 1924 storefront across both. Frame u N->S (242 deg), v east into building; facade v=-17.5, rear v=+17.5. Anchor = footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="85003190"; NAME="Braunstein's Building"; GERS="405e012d-56ca-46de-afbb-8b7c7e534752"
ANG=242; EAVE=14.4; TOTAL=15.0
WALL=[0.85, 0.82, 0.76, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.22, 0.18, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-75.549345825, 39.742767175)
FOOTPRINTS=[
 {'gersId': '405e012d-56ca-46de-afbb-8b7c7e534752', 'version': 1, 'outline': [[-75.5494773, 39.742913], [-75.549577, 39.7427674], [-75.5492147, 39.7426193], [-75.5491143, 39.742769], [-75.5494773, 39.742913]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003e59d6a22ae352c0fa62efc517df4340906802452ce352c079c48d0013df4340e0be695526e352c0707033260edf434005114eb024e352c0c7bdf90d13df43403e59d6a22ae352c0fa62efc517df4340",-75.549345825,39.742767175)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-9.2,9.2,-17.5,17.5,0,0.3,mat='trim')
    s.walls(-9.2,0,-17.5,17.5,0,14.4)   # 706 northern half
    s.walls(0,9.2,-17.5,17.5,0,14.4)    # 704 southern half
    s.box(-9.1,9.1,-17.4,17.4,14.4,14.65,mat='roof')  # flat roofs
def openings(s):
    F=((-9.2,-17.5),(9.2,-17.5))
    s.win(F,0.10,2.6,0.3,3.3); s.win(F,0.90,2.6,0.3,3.3)  # end display windows
    s.win(F,0.5,3.6,0.3,3.3)  # freestanding centre display
    s.win(F,0.29,1.7,0.1,3.5,"door"); s.win(F,0.71,1.7,0.1,3.5,"door")  # recessed entrances
    BAY=((-9.2,-17.85),(9.2,-17.85))  # 706 bay front face (box in refine, v=-17.85)
    for h0,h1 in ((5.2,7.9),(8.6,11.3)):  # floors 2-3
        # 706 Beaux-Arts bay windows ON the projecting bay front, grouped
        # inside its u -6.9..-2.3 span: narrow-wide-narrow per Photo p.1
        for t,w in ((0.1658,0.9),(0.25,1.6),(0.3342,0.9)): s.win(BAY,t,w,h0,h1)
        for t in (0.64,0.86): s.win(F,t,1.15,h0,h1)       # 704 two-bay shuttered
    for t in (0.17,0.33): s.win(F,t,1.1,12.0,14.0)  # 706 4th: two joined windows
    for t in (0.64,0.86): s.win(F,t,1.15,12.0,14.0)  # 704 4th
    R=((9.2,17.5),(-9.2,17.5))
    for h0,h1 in ((1.0,3.4),(5.2,7.9),(8.6,11.3),(12.0,14.0)):
        for t in (0.15,0.35,0.55,0.75,0.9): s.win(R,t,1.05,h0,h1)  # rear inferred
def refine(s):
    s.box(-9.2,9.2,-17.75,-17.45,3.55,4.45,mat='accent')  # pressed-metal storefront fascia/sign band
    s.box(-2.1,2.1,-18.05,-17.7,3.3,3.62,mat='accent')  # centre display cap
    for u in (-1.8,-0.9,0,0.9,1.8): s.cone(u,-17.9,0.13,3.62,4.15,mat='accent')  # five finials
    for u in (-7.35,7.35): s.box(u-1.5,u+1.5,-17.68,-17.48,3.35,3.95,mat='accent')  # stained-glass transoms
    s.box(-6.6,6.6,-17.7,-17.5,4.45,4.75,mat='trim')  # elliptical arch band approx + bull's-eye below
    s.win(((-1.0,-17.72),(1.0,-17.72)),0.5,0.7,4.42,4.78,"disc")
    s.box(-6.9,-2.3,-17.85,-17.45,4.9,11.55,mat='wall')  # 706 projecting Beaux-Arts central bay
    for u in (-6.75,-2.45):  # chain-link relief strips (stacked discs approx)
        for i in range(6): s.box(u-0.16,u+0.16,-17.92,-17.78,5.1+i*1.05,5.7+i*1.05,mat='trim')
    s.box(-7.0,-2.2,-17.95,-17.4,11.55,11.9,mat='trim')  # bay box cornice
    for t in (0.64,0.86):  # 704 panel shutters, floors 2-4
        u=-9.2+18.4*t
        for h0,h1 in ((5.2,7.9),(8.6,11.3),(12.0,14.0)):
            s.box(u-1.05,u-0.62,-17.62,-17.46,h0,h1,mat='accent'); s.box(u+0.62,u+1.05,-17.62,-17.46,h0,h1,mat='accent')
    s.box(-6.6,-2.6,-17.62,-17.46,11.85,12.05,mat='trim')  # 706 continuous 4th sill
    s.band(-9.2,0,-17.5,-16.7,14.0,14.5,mat='trim',off=0.22)  # 706 heavy cornice
    for i in range(6): s.box(-8.6+i*1.65,-8.15+i*1.65,-17.85,-17.45,13.35,14.05,mat='trim')  # six modillions
    s.band(0,9.2,-17.5,-16.7,14.05,14.45,mat='accent',off=0.16)  # 704 pressed-metal cornice
    s.brackets(((0,-17.5),(9.2,-17.5)),14.05,n=18)  # brick dentils

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two 4-story c.1900 brick buildings, upper facades painted white; eave 14.4/cornice 15.0 m from Photo p.1; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
