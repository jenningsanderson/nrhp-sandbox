#!/usr/bin/env python3
"""Northern Pacific Passenger Depot (88002833), Off US 10, Detroit Lakes.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1908 one-story Mission/Spanish Colonial Revival brick depot, 110x36 ft, raised rough-faced concrete-block foundation ~4ft to sills, stone belt course, egg-and-dart pilaster caps, diamond-pattern slate roof, 4-bay central section slightly wider/taller with gable roof + curvilinear gable projections/dormers with semicircular windows N+S, paired 2/2 windows with transoms, bow window, hip-roofed east canopy on 4 square brick columns, west hip bay with baggage doors. Photo viewed looking SW.
MATCH: Chosen GERS score 90.0 point-in-footprint, dist 0.0m, area 534.9m2, name 'Detroit Lakes', roof hipped. Footprint long axis NW-SE (~38m incl. canopy) vs documented 33.5m; frame rooted in footprint, sections subdivided along axis.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -34deg, bounds u[-21.9,22.0] v[-7.0,7.1] (43.9x14.1m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88002833"; NAME='Northern Pacific Passenger Depot'; GERS="30d090b8-8ae8-41a7-8957-c846f0a4d65e"
ANG=-34; EAVE=5.6; TOTAL=8.4; W=43.9; D=14.1
U0,U1,V0,V1=-21.92,21.98,-6.96,7.10
POLY=[]
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.42, 0.48, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.84600617,46.81981237)
FOOTPRINTS=[{'gersId': '30d090b8-8ae8-41a7-8957-c846f0a4d65e', 'version': 1, 'outline': [[-95.8460725, 46.8198998], [-95.8462073, 46.8199615], [-95.846286, 46.8198809], [-95.8461516, 46.8198194], [-95.846162, 46.8198088], [-95.8459529, 46.8197132], [-95.845941, 46.8197254], [-95.8458044, 46.8196629], [-95.8457266, 46.8197426], [-95.8458612, 46.8198041], [-95.8458489, 46.8198167], [-95.8460596, 46.8199131], [-95.8460725, 46.8198998]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e162450d26f657c09c7f057af2684740bcc8a94228f657c0533d997ff46847400344c18c29f657c0ba0e7adbf1684740515d0a5927f657c02cd093d7ef6847408d47a98427f657c08b7ca87eef68474035dda11724f657c0bd0cb55cec6847401d56b8e523f657c0ab590cc3ec6847400734c7a821f657c04c9fc2b6ea684740de16766220f657c0aa115553ed68474024bd039722f657c038503b57ef684740e2b66c6322f657c0799bedc0ef684740e11d2ad725f657c0ef0797e9f2684740e162450d26f657c09c7f057af2684740",-95.84600617,46.81981237)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: central gabled section, west hip bay, east hip canopy
    s.walls(-8.5,8.5,-6.2,6.2,0,EAVE)
    s.roof_gable(-8.5,8.5,-6.2,6.2,EAVE,TOTAL,axis='u',over=0.55)
    s.walls(-19.0,-8.5,-5.4,5.4,0,4.9); s.roof_hip(-19.0,-8.5,-5.4,5.4,4.9,7.4,3.2,over=0.5)
    s.roof_hip(8.5,19.5,-5.6,5.6,4.6,7.0,3.4,over=0.5)
    s.walls(8.5,14.5,-5.0,5.0,0,4.6)
    # STAGE2 openings: south (-v) and north (+v) paired windows, entries, baggage doors
    SF=((8.5,-6.2),(-8.5,-6.2)); NF=((-8.5,6.2),(8.5,6.2))
    s.win(SF,0.5,2.0,0.4,3.9,'door'); s.win(NF,0.5,2.0,0.4,3.9,'door')
    for seg in (SF,NF):
        for t in (0.16,0.26,0.74,0.84): s.win(seg,t,1.1,1.7,4.2)
    s.win(SF,0.06,2.4,1.7,4.2)
    SW=((-8.5,-5.4),(-19.0,-5.4)); NW=((-19.0,5.4),(-8.5,5.4))
    for seg in (SW,NW):
        s.win(seg,0.25,1.1,1.6,3.9); s.win(seg,0.72,2.2,0.3,3.8,'door')
    EF=((14.5,-5.0),(14.5,5.0)); s.win(EF,0.35,1.1,1.6,3.9); s.win(EF,0.65,1.1,1.6,3.9)
    # STAGE3 refinement: curvilinear dormers (disc windows), belt course, canopy columns, foundation
    s.band(-8.5,8.5,-6.2,6.2,5.25,5.6,mat='trim',off=0.09)
    s.band(-19.0,14.5,-6.2,6.2,0,1.15,mat='trim',off=0.07)
    for sgn,face in ((-1,'S'),(1,'N')):
        s.dormer(0,sgn*5.2,face,6.1,w=2.6,h=1.9,depth=1.8)
    for cv in (-4.6,-1.6,1.6,4.6): s.column(18.6,cv,0,4.6,0.34,mat='wall')
    s.chimney(-4.0,0,7.6,9.4,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.4m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
