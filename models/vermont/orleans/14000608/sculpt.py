#!/usr/bin/env python3
"""U.S. Inspection Station--Beebe Plain, Vermont (14000608), Derby, Orleans County, VT.
Evidence: Rectangular 1.5-story Colonial Revival inspection station, running-course brick on wood frame/concrete foundation, side-gabled asphalt roof, molded cornice/fascia.
Evidence: Symmetrical 3-bay front, centred entrance flanked by 6/6 sash, paired 6/6 in outer bays; original gabled porte-cochere over one lane with lunette vent and UNITED STATES CUSTOMS AND IMMIGRATION lettering, paneled columns.
Evidence: Brick outside end chimneys (south faux), small 6/6 upper side windows, rear 4-bay elevation with 3-bay shed dormer. Photos show brick station, white porte gable, rear dormer, white garage separate.
Match: Chosen b21743c9 score31.3 dist8.7m area186.7 (station block + east porte-cochere tongue); rejected 900f5e0f (32.3, 7.7m, 103m2 rectangle SE) as the detached garage and e7e363be as eastern neighbour.
Footprint problem: complex: footprint merges station and gabled porte-cochere; detached 2-bay garage east is a separate footprint (900f5e0f) and not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix
(after independent stage-3 judge, HELD): true 3-bay shed dormer, one-lane
porte-cochere on paneled square columns, small upper side windows beside the
end chimneys, documented rear 4-bay elevation."""
import sys
from pathlib import Path
REF="14000608"; NAME='U.S. Inspection Station--Beebe Plain, Vermont'; GERS="b21743c9-5772-460c-99f9-43cb1e5cb784"
ANG=0; EAVE=4.6; TOTAL=7.8
WALL=[0.55, 0.28, 0.2]; ROOF=[0.28, 0.28, 0.3]; ACCENT=[0.9, 0.89, 0.84]; TEXTURE="brick"
ANCHOR=(-72.14095292500001, 45.00565461666667)
FOOTPRINTS=[
 {'gersId': 'b21743c9-5772-460c-99f9-43cb1e5cb784', 'version': 1, 'outline': [[-72.1410109, 45.0056973], [-72.1410817, 45.0056935], [-72.1410817, 45.0056287], [-72.1410163, 45.0056287], [-72.1410163, 45.0055933], [-72.1409431, 45.0055928], [-72.1409439, 45.0056271], [-72.1408345, 45.0056276], [-72.1408175, 45.005663], [-72.1408268, 45.0056946], [-72.1408692, 45.0057028], [-72.1409932, 45.005706], [-72.1410109, 45.0056973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004af89452060952c077966ab0ba8046401ae4897b070952c05f268a90ba8046401ae4897b070952c0a235f570b8804640fd2c3b69060952c0a235f570b8804640fd2c3b69060952c0d2490048b780464033463536050952c0ea8bce43b780464086449039050952c0543c8963b880464081e9b46e030952c03cfaba67b8804640164d6727030952c00ce6af90b98046409f19694e030952c0c461c499ba804640e0c03f00040952c071bf8ddeba80464056bd5708060952c00cb265f9ba8046404af89452060952c077966ab0ba804640",-72.14095292500001,45.00565461666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-10,0.5,-5.5,5.5,0,4.6); s.roof_gable(-10,0.5,-5.5,5.5,4.6,7.8,axis="v")
    # one-lane gabled porte-cochere, 5.5 m projection (was 9.7 m)
    s.roof_gable(0.5,6.0,-2.4,2.4,4.1,6.0,axis="u")
    s.box(0.5,6.0,-2.4,2.4,3.85,4.1,mat="trim")
    for v in (-2.0,2.0):  # paneled square columns, not thin round posts
        s.box(5.35,5.85,v-0.25,v+0.25,0,3.85,mat="trim")
        s.box(5.85,5.93,v-0.16,v+0.16,0.5,3.3,mat="accent")  # raised panel
        s.box(5.28,5.92,v-0.32,v+0.32,3.55,3.85,mat="trim")  # capital
    s.win(((0.5,-5.5),(0.5,5.5)),0.5,1.3,0.2,2.9,"door")
    for t in (0.14,0.22,0.36,0.64,0.78,0.86): W(((0.5,-5.5),(0.5,5.5)),(t,),0.95,1.2,3.0)
    for u in (-8,-4.8,-1.5):
        W(((-10,-5.5),(0.5,-5.5)),((u+10)/10.5,),0.95,1.2,3.0)
        W(((-10,5.5),(0.5,5.5)),((u+10)/10.5,),0.95,1.2,3.0)
    # small upper 6/6 windows in each gable end, flanking the end chimney
    for v in (-5.5,5.5):
        for u in (-6.4,-3.2): W(((-10,v),(0.5,v)),((u+10)/10.5,),0.7,4.95,6.05)
    # rear 4-bay elevation: outer standard 6/6, inner smaller 6/6, centre blank
    for v,w in ((-4.2,0.95),(-1.4,0.7),(1.4,0.7),(4.2,0.95)):
        W(((-10,-5.5),(-10,5.5)),((v+5.5)/11,),w,1.2,3.0)
    # true eaveless 3-bay shed dormer on rear slope (clapboard, shed roof
    # dying into the main slope below the ridge; centre 6/6, smaller ends)
    s.walls(-9.7,-6.4,-2.6,2.6,4.65,6.1,mat="trim",sides="NSW")
    s.roof_shed_u(-9.85,-6.2,-2.75,2.75,6.05,6.9,over=0.08)
    for v,w in ((-1.75,0.7),(0,0.85),(1.75,0.7)):
        W(((-9.7,-2.6),(-9.7,2.6)),((v+2.6)/5.2,),w,4.95,5.95)
    s.chimney(-4.8,5.7,3.4,8.3,w=0.95,mat="wall"); s.chimney(-4.8,-5.7,3.4,8.3,w=0.95,mat="wall")
    s.box(5.72,6.05,-2.2,2.2,4.3,4.85,mat="trim")  # lettering band, no modelled text
    s.win(((6.0,-2.4),(6.0,2.4)),0.5,0.85,5.0,5.7,"disc")  # lunette vent
    s.band(-10,0.5,-5.5,5.5,4.25,4.6,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/ridge 7.8m from 1.5-story station photos; Overture height 6.6m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
