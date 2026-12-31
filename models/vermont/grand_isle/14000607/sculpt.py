#!/usr/bin/env python3
"""U.S. Inspection Station--Alburg Springs, Vermont (14000607), Alburg, Grand Isle County, VT.
Evidence: 1937 Colonial Revival U.S. Inspection Station, rectangular 1.5-story, running-course brick over wood frame, poured concrete foundation, side-gabled asphalt roof with metal flashing at lower runs.
Evidence: Front (east) 3 bays symmetrical: centred elevated entry with concrete stair, 6/6 double-hung windows in end bays with molded trim/concrete sills, brick shiner-course detail above, boxed fascia.
Evidence: Original hipped-roof porte-cochere centred on front covering one lane: square wood-clad columns, wraparound frieze lettered 'United States Customs and Immigration', fascia, asphalt hip roof.
Evidence: Side elevations 2 bays, upper 6/6 windows, six-part semicircular lunette in each gable end with brick voussoir arch; rear symmetrical with centre brick chimney, small 2/2 upper windows, clapboard storage shed and north bump-out with shed roof.
Evidence: Detached 2-bay clapboard garage southwest is a separate footprint, not modelled here.
Match: Chosen 88c7da7b score54 name-sim 0.66 'U.S. Inspection Station', 2.4m; outline = station + porte-cochere + bump-outs. Rejected 1275f627 (47.8m2, 4.4m) as the detached garage footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged, held), stage-5 fix round (candidate,
pending independent re-judge)."""
import sys
from pathlib import Path
REF="14000607"; NAME="U.S. Inspection Station--Alburg Springs, Vermont"; GERS="88c7da7b-4bcf-4a58-8e3e-c32f1abc05f2"
ANG=-9; EAVE=4.6; TOTAL=7.6
WALL=[0.58, 0.32, 0.26]; ROOF=[0.22, 0.22, 0.24]; ACCENT=[0.2, 0.26, 0.34]; TEXTURE="brick"
ANCHOR=(-73.2124733875, 45.0128327125)
FOOTPRINTS=[
 {'gersId': '88c7da7b-4bcf-4a58-8e3e-c32f1abc05f2', 'version': 1, 'outline': [[-73.2124798, 45.0128076], [-73.2124057, 45.0127915], [-73.2123844, 45.0128408], [-73.2124546, 45.012856], [-73.2124442, 45.01288], [-73.2125424, 45.0129012], [-73.2125852, 45.0128025], [-73.2124908, 45.0127821], [-73.2124798, 45.0128076]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000e103e044994d52c0f491efada3814640fabe130e984d52c05915e126a38146408f0bbdb4974d52c0f90670c4a4814640a0b82ddb984d52c058c7f143a581464064ce8eaf984d52c0e162450da6814640db40704b9a4d52c0220a1cbfa68146404667f4fe9a4d52c04d672783a3814640db2c0373994d52c0b3bc06d8a2814640e103e044994d52c0f491efada3814640",-73.2124733875,45.0128327125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (judge: porte-cochere offset from the front axis on two thin
    # round columns): porte-cochere centred on the door axis v=0.4, square
    # wood-clad outer columns + engaged columns, lettered-frieze band.
    s.walls(-8.2,1.2,-5.5,6.3,0,4.6); s.roof_gable(-8.2,1.2,-5.5,6.3,4.6,7.6,axis="v")
    s.roof_hip(1.2,6.8,-2.5,3.3,3.9,5.4,inset=1.6)
    s.box(1.2,6.8,-2.5,3.3,3.35,3.9,mat="trim")  # wraparound frieze
    s.box(6.8,6.87,-1.9,2.7,3.52,3.74,mat="accent")  # inscription band, front
    s.box(2.6,5.6,3.3,3.37,3.52,3.74,mat="accent")  # north sign band
    for v in (-2.15,2.95):
        s.box(6.12,6.68,v-0.28,v+0.28,0,3.35,mat="trim")  # square outer column
        s.box(6.02,6.78,v-0.38,v+0.38,3.02,3.35,mat="trim")  # ogee capital block
        s.box(6.05,6.75,v-0.35,v+0.35,0,0.3,mat="trim")
        s.box(1.2,1.58,v-0.3,v+0.3,0,3.35,mat="trim")  # engaged column
    # north bump-out (clapboard, shed roof)
    s.walls(-8.2,-5.6,6.3,7.6,0,3.0,mat="trim"); s.roof_shed_v(-8.2,-5.6,6.3,7.6,3.4,2.9)
    # front: symmetrical 3 bays about v=0.4, shiner course over end windows
    seg=((1.2,-5.5),(1.2,6.3))
    for v in (-3.6,4.4):
        s.win(seg,(v+5.5)/11.8,1.1,1.2,3.2)
        s.box(1.2,1.3,v-0.55,v+0.55,3.38,3.58,mat="accent")
    s.win(seg,(0.4+5.5)/11.8,1.25,0.35,2.75,"door")
    # south side (v=-5.5): front 6/6, rear door under flat porch, 2 upper
    seg=((-8.2,-5.5),(1.2,-5.5))
    s.win(seg,(-1.8+8.2)/9.4,1.05,1.1,3.0)
    s.win(seg,(-6.2+8.2)/9.4,1.05,0.35,2.6,"door")
    s.box(-7.15,-5.25,-6.65,-5.5,2.78,2.92,mat="roof")
    for u in (-6.95,-5.45): s.cyl(u,-6.45,0.06,0,2.78,mat="accent",seg=8)
    for u in (-6.2,-1.8): s.win(seg,(u+8.2)/9.4,0.95,3.4,4.75)
    # north side (v=6.3): front pair, upper pair, bump-out window + east door
    seg=((-8.2,6.3),(1.2,6.3))
    for u in (-2.8,-1.0): s.win(seg,(u+8.2)/9.4,1.0,1.1,3.0)
    for u in (-6.2,-1.8): s.win(seg,(u+8.2)/9.4,0.95,3.4,4.75)
    s.win(((-8.2,7.6),(-5.6,7.6)),0.5,0.85,1.2,2.6)
    s.win(((-5.44,6.3),(-5.44,7.6)),0.5,0.9,0.15,2.4,"door")  # seg shifted out: outward() flips here
    # rear: end 6/6s, smaller inner window, small 2/2s flanking the chimney,
    # clapboard storage shed against the chimney with side-gabled roof
    seg=((-8.2,-5.5),(-8.2,6.3))
    for v in (-3.6,4.4): s.win(seg,(v+5.5)/11.8,1.05,1.2,3.2)
    s.win(seg,(-1.4+5.5)/11.8,0.8,1.4,2.8)
    for v in (-1.6,2.4): s.win(seg,(v+5.5)/11.8,0.75,3.7,4.7)
    s.walls(-9.6,-8.2,-0.7,1.5,0,2.5,mat="trim")
    s.roof_gable(-9.6,-8.2,-0.7,1.5,2.5,3.15,axis="u",gable="trim")
    s.win(((-9.6,-0.7),(-9.6,1.5)),0.5,0.95,0.15,2.2,"door")
    # six-part lunettes: disc + vertical/horizontal spokes in each gable
    for v in (-5.5,6.3):
        seg=((-8.2,v),(1.2,v)); s.win(seg,0.5,1.4,5.4,6.8,"disc")
        a,b=T(*seg[0]),T(*seg[1])
        s.B.poly(a,b,0.5,0.07,[(-.5,5.45),(.5,5.45),(.5,6.75),(-.5,6.75)],"trim",0.12)
        s.B.poly(a,b,0.5,1.3,[(-.5,6.06),(.5,6.06),(.5,6.14),(-.5,6.14)],"trim",0.12)
    s.band(-8.2,1.2,-5.5,6.3,0,0.55,mat="trim",off=0.07)
    s.band(-8.2,1.2,-5.5,6.3,4.25,4.6,mat="trim",off=0.09)
    s.chimney(-8.35,0.4,5.2,8.2,w=0.85,mat="wall")
    s.steps(((1.2,-5.5),(1.2,6.3)),(0.4+5.5)/11.8,w=2.0,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/ridge 7.6m (1.5-story side-gable, photos); porte-cochere top 5.4m. Overture height 7.0m consistent. Photos PDF not digitized; photos embedded in Text PDF used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
