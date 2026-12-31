#!/usr/bin/env python3
"""Maples (W of Middletown on Bunker Hill Rd., Middletown).
Evidence: NPS Text Sec.7 + Photos 1-3 viewed (1912 postcard, facade west with screened porch, cross-gable detail). L-shaped 1850s Delaware vernacular, 2.5-story five-bay facade, gable roof with dormers + patterned shingles, centre cross-gable (Graham gable) breaking cornice with double-pitched mansard-like roofline, pierced bargeboard, balcony under window; 6/6 sash, panelled/louvered shutters, bracketed box cornice returning into gable ends, two interior end chimneys, north gable two small attic windows, south gable window beside chimney each floor; L porch returns around end to wing, square columns front/wrought-iron piers side, flat roof box cornice (screened by 1977); wing dining/kitchen, rear shed. MATCH: top candidate exact name 'Maples', score59.0 dist6.0m area306.5. Frame u(NE)/v(NW): stage-5 single-pile main u-8.6..-2.6 v-7.5..6.5, wing u-2.6..7.5 v-9..-3, L porch inside footprint u-11..-8.6 returning at south end; footprint absorbs porch/extra area, left empty.
Anchor = footprint ring vertex-mean, never the NRHP point. No procedural
generator; explicit dimensions from evidence above. Frame u at 53 deg
from east, v 90 deg CCW."""
import math, sys
from pathlib import Path
REF="78000895"; NAME="Maples"; GERS="dd661be5-8782-4ab1-85aa-3496e2dcd124"
ANG=53; EAVE=6.2; TOTAL=9.25
WALL=[0.78,0.74,0.66,1]; ROOF=[0.34,0.30,0.27,1]; ACCENT=[0.17,0.22,0.19,1]; TEXTURE="clapboard"
ANCHOR=(-75.73789582857144, 39.45496225714286)
FOOTPRINTS=[
 {'gersId': 'dd661be5-8782-4ab1-85aa-3496e2dcd124', 'version': 2, 'outline': [[-75.7379004, 39.4549716], [-75.7379669, 39.4550098], [-75.7380485, 39.4549251], [-75.7378849, 39.4548311], [-75.7377363, 39.4549854], [-75.7378334, 39.4550412], [-75.7379004, 39.4549716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000246d99c239ef52c0ed4d67823cba4340f44185d93aef52c0042ed9c23dba43402997c62f3cef52c0945055fc3aba4340956d968139ef52c013dacde737ba43409c64501237ef52c028942af63cba434060b994a938ef52c0922a40ca3eba4340246d99c239ef52c0ed4d67823cba4340",-75.73789582857144,39.45496225714286)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: single-pile 2.5-story main block (6.0 m deep x 14.0 m five-bay
    # facade), not the footprint-filling 11.5x17.5 m block; the footprint
    # absorbs porch/extra area, which is left empty rather than built on.
    s.box(-11.1,-2.5,-9.45,6.6,0,0.35,mat='trim')   # foundation: main + porch
    s.box(-2.6,7.6,-9.1,-2.9,0,0.35,mat='trim')     # foundation: wing
    s.walls(-8.6,-2.6,-7.5,6.5,0,6.2)               # main block, facade SW (u-)
    s.roof_gable(-8.6,-2.6,-7.5,6.5,6.2,8.7,axis="v",over=0.4)
    s.walls(-2.6,7.5,-9.0,-3.0,0,5.6)               # dining/kitchen wing, south end to NE
    s.roof_gable(-2.6,7.5,-9.0,-3.0,5.6,7.6,axis="u",over=0.35)
def openings(s):
    for v in (-6.0,-3.25,2.25,5.0):  # five-bay facade, door centre behind porch
        s.win(((-8.6,v-0.55),(-8.6,v+0.55)),0.5,1.0,1.0,3.05)
    for v in (-6.0,-3.25,-0.5,2.25,5.0):
        s.win(((-8.6,v-0.55),(-8.6,v+0.55)),0.5,1.0,3.9,5.85)
        for dv in (-0.78,0.78):  # documented panelled/louvered shutters
            s.box(-8.68,-8.55,v+dv-0.24,v+dv+0.24,3.9,5.85,mat='accent')
    s.win(((-8.6,-1.15),(-8.6,0.15)),0.5,1.25,0.25,3.1,"door")
    for u in (-6.3,-4.9): s.win(((u-0.35,6.5),(u+0.35,6.5)),0.5,0.6,6.7,7.55)  # north gable attic pair
    for h in ((1.0,3.05),(3.9,5.85)):  # south gable window beside chimney
        s.win(((-7.85,-7.5),(-6.75,-7.5)),0.5,1.0,h[0],h[1])
        for u in (0.0,3.0,6.0): s.win(((u-0.55,-9.0),(u+0.55,-9.0)),0.5,1.0,h[0],min(h[1],5.25))  # wing south
    for v in (-7.5,-4.5):  # wing NE end
        s.win(((7.5,v-0.55),(7.5,v+0.55)),0.5,1.0,1.0,3.05)
        s.win(((7.5,v-0.55),(7.5,v+0.55)),0.5,1.0,3.9,5.25)
    for u in (1.0,4.5):  # wing north side, inferred
        s.win(((u-0.55,-3.0),(u+0.55,-3.0)),0.5,1.0,1.0,3.05)
        s.win(((u-0.55,-3.0),(u+0.55,-3.0)),0.5,1.0,3.9,5.25)
    for v in (-4.0,0.5,4.5):  # main rear (NE) windows, inferred rhythm
        s.win(((-2.6,v-0.55),(-2.6,v+0.55)),0.5,1.0,3.9,5.85)
def refine(s):
    s.band(-8.6,-2.6,-7.5,6.5,5.9,6.25,mat='trim',off=0.14)  # bracketed box cornice
    s.brackets(((-8.6,-7.5),(-8.6,6.5)),5.9,n=12)
    s.band(-2.6,7.5,-9.0,-3.0,5.32,5.62,mat='trim',off=0.12)
    # L porch INSIDE the footprint: screened front (Photo 2) returning around
    # the south end to the wing; open screen framing, not solid panels.
    s.box(-11.0,-8.6,-8.8,6.2,3.2,3.42,mat='roof')
    s.box(-11.0,-2.6,-9.35,-7.5,3.2,3.42,mat='roof')
    for v in (-8.5,-5.5,-2.5,0.5,3.5,5.9): s.column(-10.8,v,0.35,3.2,0.11)
    for u in (-9.5,-6.5,-3.5): s.column(u,-9.15,0.35,3.2,0.09)
    for h in (0.5,1.75,3.05):  # screen rails, front + south return
        s.box(-10.88,-10.72,-8.8,6.2,h,h+0.09,mat='trim')
        s.box(-11.0,-2.6,-9.23,-9.07,h,h+0.09,mat='trim')
    for v in [x*1.4-8.4 for x in range(11)]:  # screen mullions
        s.box(-10.86,-10.74,v-0.04,v+0.04,0.45,3.15,mat='trim')
    # Centre Graham cross-gable breaking the cornice (text/Photos 1,3):
    # concave double-pitched (mansard-like) profile = steep lower hip tier
    # + shallower upper tier, pierced-bargeboard trim band, balcony below.
    s.walls(-9.2,-8.0,-2.2,1.2,5.85,7.85,sides="NSW")
    s.band(-9.2,-8.0,-2.2,1.2,7.68,7.9,mat='trim',off=0.1)
    s.roof_hip(-9.35,-7.9,-2.35,1.35,7.85,8.55,1.05,over=0.12)   # steep lower pitch
    s.roof_hip(-9.05,-8.15,-1.85,0.85,8.5,9.05,0.75,over=0.08)   # shallow upper pitch
    s.win(((-9.2,-2.2),(-9.2,1.2)),0.5,0.95,6.35,7.6)
    s.box(-9.65,-9.15,-1.75,0.75,5.95,6.15,mat='trim')  # balcony
    s.rail(((-9.65,-1.75),(-9.65,0.75)),6.15,6.85,n=6)
    for v in (-4.8,3.8): s.dormer(-7.95,v,'W',6.55,w=1.0,h=1.25,depth=1.4)  # facade-slope dormers
    s.chimney(-5.6,5.7,7.9,9.25,0.9); s.chimney(-5.6,-6.7,7.9,9.25,0.9)  # interior end chimneys
    s.chimney(2.5,-6.0,6.9,8.2,0.85)  # wing central chimney
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2 m, ridge 8.7 m, Graham gable 9.05 m, chimneys 9.25 m (2.5-story single-pile, Photos 1-2); wing eave 5.6/ridge 7.6 m. Overture height 4.55 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
