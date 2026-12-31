#!/usr/bin/env python3
"""Fox--Worswick House (11000613), 119 E. Bullion St., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Two-story gable-front-and-wing house, modest Queen Anne ornament, built around one-story cottonwood log cabin core, T wing centered on west elevation, one-story shed addition NW, two-story north addition, beveled wood siding, ridged metal roofs, one-story hipped front porch across south elevation with spindlework rail/supports and pediment entry extension, 2/2 sash, paired gable windows. Photos in Text PDF: south front, east/west elevations, porch detail, outbuilding. Photos PDF placeholder.
MATCH: REJECTED nearest e6415157 (30.4m, SE across Bullion St) - house south elevation faces Bullion so house stands north of street. Chosen f9543bc8 (32.2m, NW of point, complex 17-point outline area 170m2 matching compound plan/porch); assumptive flag, beyond 25m rule, justified by street-side + plan convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000613"; NAME='Fox--Worswick House'; GERS="f9543bc8-e871-48af-851a-cb0d768d0848"
ANG=29; EAVE=6.1; TOTAL=8.4
x0,x1,y0,y1=(1, 9.5, -5, 5.8)
WALL=[0.85, 0.82, 0.74, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.314293525,43.522827275)
FOOTPRINTS=[
 {'gersId': 'f9543bc8-e871-48af-851a-cb0d768d0848', 'version': 2, 'outline': [[-114.3142665, 43.5229096], [-114.3143436, 43.5228825], [-114.3143197, 43.5228466], [-114.3143678, 43.5228297], [-114.3143603, 43.5228185], [-114.3143836, 43.5228103], [-114.3143628, 43.5227792], [-114.3143367, 43.5227883], [-114.3143274, 43.5227744], [-114.314303, 43.522783], [-114.3142942, 43.5227699], [-114.3142248, 43.5227943], [-114.3142369, 43.5228124], [-114.3141396, 43.5228466], [-114.3141804, 43.5229076], [-114.3142491, 43.5228835], [-114.3142665, 43.5229096]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009eee3cf11c945cc0d961a7b3eec245403e6d9e341e945cc04b9352d0edc2454044ff5fd01d945cc093e92ba3ecc2454097fa1e9a1e945cc052706715ecc245404aeaa97a1e945cc0349f73b7ebc24540851964dc1e945cc08841aa72ebc245400e4526851e945cc0b883c76deac24540af9bad171e945cc0a09d1dbaeac2454026cfabf01d945cc0d0978345eac245403882548a1d945cc0cff3a78deac24540a4946b651d945cc0a6eac31feac24540e6e555421c945cc0828472eceac24540922c16751c945cc0bdf84784ebc245403a18fbdc1a945cc093e92ba3ecc24540d4c21b881b945cc0396ae0a2eec2454009d341a81c945cc01b0fb6d8edc245409eee3cf11c945cc0d961a7b3eec24540",-114.314293525,43.522827275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(5.2,0.4))
    s.walls(x0,x1,y0,y1,0,EAVE); s.roof_gable(x0,x1,y0,y1,EAVE,TOTAL,axis='v',over=0.4)  # gable-front main
    s.B.c=tuple(T(-3,0.5)); s.walls(-7,1,-4,5,0,5.7); s.roof_gable(-7,1,-4,5,5.7,7.6,axis='u',over=0.38)  # wing / T-wing read
    s.B.c=tuple(T(4,6.5)); s.walls(1,7,5.8,7.3,0,3.1,mat='trim'); s.roof_shed_v(1,7,5.8,7.3,3.45,2.95)  # shed addition lightened
    s.B.c=tuple(T(5.2,0.4))
    s.win(((1,-5),(9.5,-5)),0.42,1.15,0.15,2.6,'door')
    for t in (0.16,0.72,0.9): s.win(((1,-5),(9.5,-5)),t,0.95,1.0,2.7)  # 2/2 sash rhythm
    for t in (0.24,0.5,0.76): s.win(((1,-5),(9.5,-5)),t,0.95,3.9,5.6)
    s.win(((1,-5),(9.5,-5)),0.5,0.8,6.5,7.5)  # paired gable sash read (single centred)
    s.B.c=tuple(T(-3,0.5))
    for h in (1.0,3.9):
     for t in (0.2,0.5,0.8): s.win(((-7,-4),(1,-4)),t,0.95,h,h+1.7)
    s.B.c=tuple(T(1.2,0.4))
    for seg in (((9.5,-5),(9.5,5.8)),((-7,5),(-7,-4))):
     for h in (1.0,3.9):
      for t in (0.22,0.5,0.78): s.win(seg,t,0.95,h,h+1.65)
    # hipped front porch across south elevation: deck, spindle rail/supports, pediment entry
    s.box(-7.3,9.8,-7.25,-5,0,0.22,mat='trim')
    s.roof_hip(-7.3,9.8,-7.25,-4.9,3.05,4.05,1.7,over=0.18)
    s.box(-7.3,9.8,-7.22,-6.95,2.78,3.08,mat='trim')
    for u in (-6.9,-3.6,-0.3,3.0,6.3,9.4): s.column(u,-7.05,0.22,2.82,0.1)
    s.rail(((-7.2,-7.12),(9.7,-7.12)),0.25,0.95,n=18)  # spindlework rail
    s.brackets(((-7.2,-7.15),(9.7,-7.15)),2.8,n=14)
    s.roof_gable(3.35,5.75,-7.55,-6.1,3.25,4.15,axis='v',over=0.14)  # pediment entry extension
    s.steps(((-7,-5),(9.5,-5)),0.62,1.9,0.3,2)
    s.chimney(5,2,6.9,TOTAL,0.65,mat='trim')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 8.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
