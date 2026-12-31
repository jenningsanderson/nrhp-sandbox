#!/usr/bin/env python3
"""Learned, Amos, Farm (83004041), NH 137/Lower Jaffrey Rd., Dublin. Evidence: NPS Text Sec.18 + Photos viewed (house back+side). c.1808 classic Cape 1.5 storeys low roofline, gable end facing road (east), wood clapboard, irregular 6/6 fenestration, small central chimney, small west addition same style, glassed porch south, double 6/6 east; photo light clapboard, steep gable, double windows gable end. MATCH assumptive identity_held: nearest GERS 32a43bd5 score32.9 dist7.1m area112.5m2 16.7x8.9m E-W plan fits Cape+west leg, gable east to Rt137; next 8024d5ee 35.9m 57.5m2 rejected (outbuilding/garage scale). Anchor=footprint ring vertex-mean. u=east v=north. No generator."""
import sys
from pathlib import Path
REF="83004041"; NAME="Learned, Amos, Farm"; GERS="32a43bd5-e161-49a4-8783-757d285cfa3c"
ANG=0.0; EAVE=2.9; TOTAL=5.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.35, 0.38, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-72.024026317,42.893053300)
FOOTPRINTS=[{'gersId':'32a43bd5-e161-49a4-8783-757d285cfa3c','version':4,'outline':[[-72.0241124, 42.8930484], [-72.0241138, 42.8930209], [-72.0239129, 42.8930155], [-72.023909, 42.8930921], [-72.0240537, 42.893096], [-72.0240561, 42.8930469], [-72.0241124, 42.8930484]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000665bbc0e8b0152c060dff3684f72454077989b148b0152c07f1244824e724540f6dcf8c9870152c019a9f7544e72454020459db9870152c071e888d75072454042b687188a0152c01e1840f8507245403cb198228a0152c0a8a55e5c4f724540665bbc0e8b0152c060dff3684f724540",-72.024026317,42.893053300)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Main 1-1/2-storey Cape: ridge east-west, gable end east to NH 137
    s.walls(-2.4,9.5,-4.2,4.5,0,2.9); s.roof_gable(-2.4,9.5,-4.2,4.5,2.9,5.6,axis="u",over=0.35)
    # Small west addition (south-west footprint leg), same style, lower
    s.walls(-7.1,-2.4,-3.6,-0.5,0,2.55); s.roof_gable(-7.1,-2.4,-3.6,-0.5,2.55,4.15,axis="u",over=0.3)

    # Openings: irregular 6/6 fenestration; double 6/6 on gable ends (photo/text)
    E=((9.5,-4.2),(9.5,4.5)); W=((-2.4,4.5),(-2.4,-4.2))
    S=((-2.4,-4.2),(9.5,-4.2)); N=((9.5,4.5),(-2.4,4.5))
    for t in (0.32,0.45,0.62,0.75):
        s.win(E,t,0.85,0.95,2.35); s.win(W,t,0.85,0.95,2.35)
    for t in (0.42,0.62):
        s.win(E,t,0.8,3.35,4.55); s.win(W,t,0.8,3.35,4.55)
    for t in (0.18,0.48,0.82):
        s.win(S,t,0.9,0.95,2.35); s.win(N,t,0.9,0.95,2.35)
    s.win(S,0.66,1.05,0.12,2.35,'door')
    s.win(((-7.1,-3.6),(-2.4,-3.6)),0.5,0.9,0.95,2.2)
    s.win(((-7.1,-0.5),(-7.1,-3.6)),0.5,0.85,0.95,2.2)

    # Refinement: glassed-in south porch glazing band, small central chimney, trim
    s.box(0.8,5.6,-4.62,-4.2,0.35,2.45,mat='wall')
    for t in (0.15,0.38,0.62,0.85): s.win(((0.8,-4.62),(5.6,-4.62)),t,0.95,0.65,2.3)
    s.roof_shed_v(0.8,5.6,-4.62,-4.2,2.45,2.75,over=0.12)
    s.chimney(3.5,0.15,4.7,6.25,w=0.72,mat='accent')
    s.band(-2.4,9.5,-4.2,4.5,2.68,2.9,mat='accent',off=0.07)
    s.band(-2.4,9.5,-4.2,4.5,0,0.4,mat='accent',off=0.06)
    s.steps(((-2.4,-4.2),(9.5,-4.2)),0.66,w=1.6,top=0.3,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 5.6m 1.5-storey Cape photo proportion; Overture ML height 3.44m not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
