#!/usr/bin/env python3
"""U.S. Inspection Station--Canaan (14000601), Canaan, Essex County, VT.
Evidence (Section 7 + Text PDF photos pp.17-19, 2006): rectangular 1.5-story
side-gabled Colonial Revival centre, painted American-bond brick, gray asphalt
shingle roof; flanked by 1-story four-bay garage wings, aluminum clapboard,
eaveless hipped roofs; flat metal porte-cochere on square posts centred in
front (east, -v); front now 3 bays (centre entry, large 12-unit windows);
rear paired 12/12 sash, shed dormer with 4 bays 8/8 + brick chimney; garage
wings metal roll-up doors, end/rear 12/12 windows; marble plaque/keystones.
Match: nearest footprint 870f4127, 18.8m, score 21.2, named 'U.S. Customs
and Border Protection' on VT 141 -- assumptive nearest<=25m rule, flagged;
adjacent eb40775b is the porte-cochere canopy, modelled as second footprint.
Frame u at 120.6 deg (to north end), v to rear (SW). Anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions. Rounds: stage-1 massing, stage-2 identity, stage-3 materials."""
import sys
from pathlib import Path
REF="14000601"; NAME="U.S. Inspection Station--Canaan, Vermont"; GERS="870f4127-d904-4058-9f9c-ee6c78a1f3a1"
ANG=120.6; EAVE=4.6; TOTAL=8.6
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.32, 0.32, 0.33, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-71.55995111666667, 45.01191876666667)
FOOTPRINTS=[{'gersId': '870f4127-d904-4058-9f9c-ee6c78a1f3a1', 'version': 3, 'outline': [[-71.5597953, 45.0117743], [-71.5598822, 45.0118781], [-71.5599595, 45.0119706], [-71.5600595, 45.0120901], [-71.5601372, 45.0120576], [-71.559873, 45.0117419], [-71.5597953, 45.0117743]]}, {'gersId': 'eb40775b-211b-4233-b403-26d57b099226', 'version': 1, 'outline': [[-71.5598538, 45.0120153], [-71.5599595, 45.0119706], [-71.5598822, 45.0118781], [-71.5597785, 45.0119193], [-71.5598538, 45.0120153]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000177daaafd3e351c076b7fcd18181464034a7261cd5e351c0f184b9388581464069e55e60d6e351c0bac1ab40888146401a14cd03d8e351c07d0d1c2b8c81464079d1b249d9e351c089d57a1a8b814640753a90f5d4e351c0173f32c280814640177daaafd3e351c076b7fcd181814640",-71.55995111666667,45.01191876666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: centre + garage wings + porte-cochere, footprint plan
    s.walls(-20.09,-6.66,-2.38,4.75,0,3.7,mat="trim")   # south garage wing, white clapboard
    s.walls(5.30,20.77,-2.38,4.75,0,3.7,mat="trim")     # north garage wing
    s.roof_hip(-20.09,-6.66,-2.38,4.75,3.7,5.6,3.2)
    s.roof_hip(5.30,20.77,-2.38,4.75,3.7,5.6,3.2)
    s.walls(-6.66,5.30,-2.38,4.75,0,4.6)                # brick centre
    s.roof_gable(-6.66,5.30,-2.38,4.75,4.6,7.9,axis="u",gable="trim")
    s.box(-6.87,5.35,-12.07,-2.38,4.7,5.05,mat="trim")  # porte-cochere canopy (eb40775b)
    for u in (-6.3,-2.2,1.9,4.8):
        s.column(u,-11.5,0,4.7,r=0.15,mat="trim")
    s.box(-4.5,3.0,2.8,4.6,5.1,6.9,mat="trim")          # rear shed dormer
    s.roof_shed_v(-4.5,3.0,2.8,4.6,7.15,6.9)
    s.chimney(-0.7,1.2,7.0,8.6,w=0.9)
    # stage-2 identity: openings from Section 7 / photos
    front=((-6.66,-2.38),(5.30,-2.38))
    s.win(front,0.5,1.5,0.1,3.0,"door")                 # centre entry
    for u in (-4.3,3.0):
        s.win(front,(u+6.66)/11.96,2.7,1.0,3.15)        # large 12-unit front windows
    sfront=((-20.09,-2.38),(-6.66,-2.38)); nfront=((5.30,-2.38),(20.77,-2.38))
    for u in (-15.1,-11.7):                             # south wing roll-up doors
        s.win(sfront,(u+20.09)/13.43,2.5,0.12,3.0,mat="trim")
    s.win(sfront,(-18.5+20.09)/13.43,1.2,1.1,2.9)       # converted bays: window + door
    s.win(sfront,(-8.3+20.09)/13.43,1.1,0.1,2.7,"door")
    for u in (7.3,11.1,14.9,18.7):                      # north wing four garage bays
        s.win(nfront,(u-5.30)/15.47,2.6,0.12,3.0,mat="trim")
    rear=((-20.09,4.75),(20.77,4.75))
    for u in (-18.4,-15.0,-11.6,-8.2,-4.6,-3.2,1.6,3.0,7.3,11.1,14.9,18.7):
        s.win(rear,(u+20.09)/40.86,1.1,1.1,2.95)        # rear 12/12 sash, wings + centre pairs
    for u in (-20.09,20.77):                            # wing end pairs
        seg=((u,-2.38),(u,4.75))
        for t in (0.35,0.65): s.win(seg,t,1.1,1.1,2.95)
    for u in (-6.66,5.30):                              # centre gable-end paired windows
        seg=((u,-2.38),(u,4.75))
        for t in (0.38,0.62): s.win(seg,t,0.8,5.0,6.15)
    dorm=((-4.5,4.6),(3.0,4.6))
    for u in (-3.6,-1.2,1.2,2.6):
        s.win(dorm,(u+4.5)/7.5,0.95,5.45,6.65)          # dormer 8/8 bays
    # stage-3 materials/refinement: cornice, fascia, keystones, plaque, steps
    s.band(-6.66,5.30,-2.38,4.75,4.32,4.6,mat="trim",off=0.1)
    s.band(-20.09,-6.66,-2.38,4.75,3.42,3.7,mat="trim",off=0.1)
    s.band(5.30,20.77,-2.38,4.75,3.42,3.7,mat="trim",off=0.1)
    s.band(-20.09,20.77,-2.38,4.75,0,0.45,mat="accent",off=0.05)
    for u in (-4.3,-0.68,3.0):
        s.box(u-0.22,u+0.22,-2.62,-2.38,3.2,3.62,mat="trim")   # marble keystones
    s.box(3.9,4.7,-2.56,-2.38,0.9,1.7,mat="trim")       # marble plaque, front north corner
    s.box(-6.87,5.35,-12.15,-11.95,4.55,5.05,mat="accent")  # canopy fascia
    s.steps(front,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Central eave 4.6m, ridge 7.9m (Overture height 7.9m), chimney 8.6m; 1.5-story centre + 1-story garage wings per Section 7.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
