#!/usr/bin/env python3
""" Centennial Hall (16000144), 105 Post Rd., North Hampton.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). 1876 Stick/Second Empire, 45x75ft, 2-story clapboard, granite front/brick foundation, slate straight mansard, front tower breaking front slope triangular window, square open cupola replica copper pyramidal roof weathervane 1876, west 3-bay facade center entrance porch slate hip decorative truss double doors 5-light transom, pair narrow 4/4 above, 6/6 sash, side elevations 7 upper windows, first-floor bands (south 1+5+3+door, north 11), 2 gabled dormers each roof slope 3/3, tall brick chimney north slope, rear 3-bay + 1-story hip bathroom addition 1918. Photos in Text PDF viewed (Photos PDF placeholder): tan clapboard, gray slate mansard, cupola.
MATCH: confident: top score115.0 dist0.0 area335.9 point-in-footprint, 14.2x23m in frame vs 45x75ft + rear addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -82deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="16000144"; NAME="Centennial Hall"; GERS="08609d8b-db71-4346-975f-8ee2bbdcc2db"
ANG=-82; EAVE=8.6; TOTAL=15.5
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.8458295500,42.9785284000)
FOOTPRINTS=[{'gersId': '08609d8b-db71-4346-975f-8ee2bbdcc2db', 'version': 2, 'outline': [[-70.8457235, 42.9786019], [-70.846039, 42.9785728], [-70.8460175, 42.9784482], [-70.8457371, 42.9784741], [-70.8457476, 42.9785351], [-70.8457126, 42.9785383], [-70.8457235, 42.9786019]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005b7d755520b651c0d826bad3427d4540ff08c38025b651c0a9609edf417d4540ff95952625b651c040ea65ca3d7d4540e360808e20b651c0d4bda9a33e7d4540e9aa8aba20b651c07a3e5ea3407d45402bb4bd2720b651c0143136be407d45405b7d755520b651c0d826bad3427d4540",-70.8458295500,42.9785284000)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-7.0,6.8,-16.2,6.6,0,EAVE)
    # straight slate mansard (stage5, was plain hip): steep lower slope + shallow upper cap
    s.roof_hip(-7.0,6.8,-16.2,6.6,EAVE,11.3,1.7,over=0.35)
    s.roof_hip(-5.3,5.1,-14.5,4.9,11.25,12.05,2.6,over=0.12)
    s.band(-5.35,5.15,-14.55,4.95,11.18,11.38,mat='trim',off=0.08)  # mansard break cornice
    s.walls(-2.1,2.1,-16.9,-13.8,0,12.0)  # front tower breaking the front mansard slope
    s.pyramid(0,-15.35,2.5,2.0,12.0,13.4)
    s.walls(-6.6,0.0,6.6,9.5,0,3.4)
    s.roof_hip(-6.6,0.0,6.6,9.5,3.4,4.8,1.8,over=0.25)

    F=((-7.0,-16.2),(6.8,-16.2)); S=((6.8,-16.2),(6.8,6.6)); N=((-7.0,6.6),(-7.0,-16.2)); Bk=((6.8,6.6),(-7.0,6.6))
    s.win(F,0.5,1.9,0.5,3.3,'door')
    for t in (0.16,0.84): s.win(F,t,1.05,1.1,3.6); s.win(F,t,1.05,4.7,7.6)
    for t in (0.44,0.56): s.win(F,t,0.65,4.9,7.4)
    for i in range(7):
        t=0.1+i*0.133; s.win(S,t,1.0,4.8,7.7); s.win(N,t,1.0,4.8,7.7)
    for i in range(9):
        t=0.12+i*0.095; s.win(S,t,1.05,1.2,3.9); s.win(N,t,1.05,1.2,3.9)
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.0,4.8,7.7)
    for v in (-9.0,0.5):  # gabled dormers set into the steep mansard slopes
        s.dormer(6.45,v,'E',8.85,w=1.1,h=1.6,depth=1.5); s.dormer(-6.65,v,'W',8.85,w=1.1,h=1.6,depth=1.5)
    for u in (-4.6,4.6): s.dormer(u,-15.9,'S',8.85,w=1.1,h=1.6,depth=1.5)
    s.win(((-2.1,-16.9),(2.1,-16.9)),0.5,0.85,9.7,11.3,'arch')  # tower triangular-window suggestion

    s.band(-7.0,6.8,-16.2,6.6,0,0.9,mat='accent',off=0.07)
    s.band(-7.0,6.8,-16.2,6.6,3.95,4.2,mat='trim',off=0.09)
    s.band(-7.0,6.8,-16.2,6.6,8.15,8.6,mat='trim',off=0.1)
    s.brackets(((-7.0,-16.55),(6.8,-16.55)),8.55,n=9)
    s.box(-1.7,1.7,-17.8,-16.2,3.5,3.75,mat='roof')
    s.column(-1.45,-17.55,0.5,3.5,0.09); s.column(1.45,-17.55,0.5,3.5,0.09)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    for du in (-1.0,1.0):
        for dv in (-16.2,-14.5): s.column(du,dv,13.35,14.65,0.11)  # open cupola on tower
    s.pyramid(0,-15.35,1.55,1.35,14.65,15.5,mat='accent')
    s.chimney(-5.6,-2.0,9.0,13.4,w=0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 15.5m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
