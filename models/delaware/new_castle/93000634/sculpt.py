#!/usr/bin/env python3
"""Newport National Bank (100 E. Market St., Newport).
Evidence: NPS Text Sec.7 + Photos p.1 viewed. 1864 five-bay three-irregular-bay-deep 2.5-story brick (running bond) main block, gable metal/tin roof, north principal facade to E. Market, set back behind small lawn at SE corner Market/Marshall. 1927 ground floor: symmetrical three-bay pressed-brick, central double-leaf glazed doors + transom in Classical surround (pilasters, plain frieze, shallow pediment) up short stone steps, flanking near-square tripartite 1/1 sash over panelled spandrels, narrow belt course, 2nd floor five 2/2 sash, bold bracketed cornice returning at corners, pair of arch-headed dormers (2/2) on north roof slope. Gable ends three irregular bays 2/2, pair of chimneys linked by parapet at each peak over double attic window, moulded rakeboard. Lower two-story rear (south) wing full width, four bays deep (1927, incorporating original service ell), boxed cornice, two-story covered porch with brick columns + balustrade at its north gable end. Noncontributing garage SE not modelled.
MATCH: top candidate ed32dc58 named 'Newport National Bank', score 60.7, dist 4.3 m, 311.0 m2, 13.0 m wide x 23.7 m deep = main block + rear wing. Frame u E->W along north facade (189 deg), v south into building; facade v=-11.86, main/wing junction v=-0.4, rear v=+11.86. Anchor = footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="93000634"; NAME="Newport National Bank"; GERS="ed32dc58-3a19-46fd-8e11-caba8d385692"
ANG=189; EAVE=7.2; TOTAL=10.4
WALL=[0.52, 0.33, 0.26, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.608134075, 39.7136663)
FOOTPRINTS=[
 {'gersId': 'ed32dc58-3a19-46fd-8e11-caba8d385692', 'version': 2, 'outline': [[-75.6080805, 39.7137812], [-75.6082302, 39.7137634], [-75.6081876, 39.7135514], [-75.608038, 39.7135692], [-75.6080805, 39.7137812]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000763579caeae652c0f43faf2e5ddb4340215c5c3eede652c0770a5e995cdb43404bf5ae8bece652c0ec81fba655db43406a2e3718eae652c069b74c3c56db4340763579caeae652c0f43faf2e5ddb4340",-75.608134075,39.7136663)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.5,6.5,-11.86,11.86,0,0.35,mat='trim')
    s.walls(-6.5,6.5,-11.86,-0.4,0,7.2)  # 1864 main block
    s.roof_gable(-6.5,6.5,-11.86,-0.4,7.2,10.0,axis="u",over=0.45)  # metal gable, ridge E-W
    s.walls(-6.5,6.5,-0.4,11.86,0,6.2)  # lower 2-story rear wing, full width
    s.roof_gable(-6.5,6.5,-0.4,11.86,6.2,8.4,axis="v",over=0.35)  # wing gable N-S
def openings(s):
    F=((-6.5,-11.86),(6.5,-11.86))
    s.win(F,0.5,1.8,0.45,3.3,"door")  # central double-leaf + transom zone
    s.win(F,0.18,2.7,0.7,3.5); s.win(F,0.82,2.7,0.7,3.5)  # tripartite ground windows
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(F,t,1.05,4.35,6.55)  # five 2/2, 2nd floor
    for u in (-6.5,6.5):  # gable ends: 3 irregular bays + attic double
        E=((u,-0.4),(u,-11.86)) if u<0 else ((u,-11.86),(u,-0.4))
        for t in (0.2,0.5,0.8):
            s.win(E,t,1.0,0.9,3.1); s.win(E,t,1.0,4.35,6.55)
        s.win(E,0.5,1.5,7.7,9.1)
        W=((u,11.86),(u,-0.4)) if u<0 else ((u,-0.4),(u,11.86))
        for t in (0.15,0.38,0.62,0.85):
            s.win(W,t,1.0,0.9,3.0); s.win(W,t,1.0,3.9,5.8)  # wing side bays
    R=((6.5,11.86),(-6.5,11.86))
    for t in (0.2,0.4,0.6,0.8):
        s.win(R,t,1.05,0.9,3.0); s.win(R,t,1.05,3.9,5.8)  # rear wing south
def refine(s):
    s.steps(((-6.5,-11.86),(6.5,-11.86)),0.5,w=2.4,top=0.45,n=3)
    for u in (-1.25,1.25): s.column(u,-12.35,0.45,3.55,0.14,mat='trim')  # Classical pilasters
    s.box(-1.65,1.65,-12.55,-11.8,3.55,3.85,mat='trim')  # frieze
    s.roof_gable(-1.65,1.65,-12.55,-11.8,3.85,4.45,axis="v",over=0.08,mat='trim',gable='trim')  # shallow pediment
    for u in (-4.16,4.16): s.box(u-1.45,u+1.45,-11.98,-11.8,0.35,0.72,mat='accent')  # panelled spandrels
    s.band(-6.5,6.5,-11.86,-0.4,3.85,4.05,mat='trim',off=0.07)  # belt course
    s.band(-6.5,6.5,-11.86,-0.4,6.85,7.25,mat='trim',off=0.18)  # bracketed cornice
    s.brackets(((-6.5,-11.86),(6.5,-11.86)),6.85,n=18)
    s.dormer(-3.1,-10.55,"S",7.55,w=1.25,h=1.55,depth=1.7)  # arch dormers, north slope (face -v)
    s.dormer(3.1,-10.55,"S",7.55,w=1.25,h=1.55,depth=1.7)
    for u in (-6.35,6.35):  # paired chimneys linked by parapet at each gable peak
        s.chimney(u,-7.35,8.6,10.4,w=0.85); s.chimney(u,-4.9,8.6,10.4,w=0.85)
        s.box(u-0.3,u+0.3,-7.35,-4.9,9.55,10.05,mat='wall')
    s.band(-6.5,6.5,-0.4,11.86,5.9,6.25,mat='trim',off=0.12)  # wing boxed cornice
    for u in (-5.6,-1.9,1.9,5.6): s.column(u,0.35,0,5.9,0.2,mat='wall')  # porch brick columns (junction)
    s.box(-6.3,6.3,-0.15,0.75,3.05,3.22,mat='trim'); s.rail(((-6.3,0.7),(6.3,0.7)),3.22,4.05,n=16)  # porch deck+balustrade

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5-story main block eave 7.2/ridge 10.0, gable-peak chimneys to 10.4 m from Photo p.1; Overture ML height 4.90 m is below eave, not used. Rear wing 2-story eave 6.2.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
