#!/usr/bin/env python3
"""US Post Office--Dover Main (86002273), 133--137 Washington St., Dover.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1911 one-story Beaux-Arts post office, beige/tan brick, limestone architrave cornice/quoins/banding, hipped standing-seam tin roof behind parapet; NE facade five bays, centre former entrance now arched 28/20 window flanked by arched 12/12 with sidelights, outer 12/12 with 8-pane transoms; NW Chestnut facade rectangular 12/12; 1963/1979 flat-roof tan-brick additions SW/SE with rectangular windows, loading/workroom/lobby. Photos 1 (NW+NE corner) and 3 (NE five-bay front, festoon/keystone, lettered frieze) viewed.
MATCH: confident: score 52.3, dist 2.0m, name 'Dover Post Office', class post_office, area 1392.3m2 incl additions; next candidate Dover Baptist Church 37.2m rejected by name/identity. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 12.4deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002273"; NAME="US Post Office--Dover Main"; GERS="21808096-495e-4c95-b321-a9d3a4ffc36f"
ANG=12.4; EAVE=5.6; TOTAL=7.0
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.35, 0.38, 0.36, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-70.876914125,43.195092499999994)
FOOTPRINTS=[
 {'gersId': '21808096-495e-4c95-b321-a9d3a4ffc36f', 'version': 2, 'outline': [[-70.8769338, 43.1948562], [-70.8766168, 43.1949074], [-70.8766691, 43.1950793], [-70.8766437, 43.1950834], [-70.8767065, 43.1952897], [-70.8770191, 43.1952392], [-70.8770239, 43.1952549], [-70.8771499, 43.1952345], [-70.8771211, 43.1951398], [-70.877094, 43.1951442], [-70.8770304, 43.1949351], [-70.8769612, 43.1949463], [-70.8769338, 43.1948562]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000073f0f1ae1fb851c01f36470cf1984540f2c7597d1ab851c0cb5fc6b9f29845407b7ab6581bb851c034d0c65bf8984540a56f2dee1ab851c00a7f2b7ef8984540336c94f51bb851c0715fbd40ff984540e91db81421b851c0d8721d99fd984540dd13da2821b851c01ff1d01cfe984540248c553923b851c08446b071fd9845406bc889c022b851c0f1924957fa9845402461df4e22b851c08680327cfa98454042661d4421b851c0d7ab23a2f39845401977de2120b851c0f47c1700f498454073f0f1ae1fb851c01f36470cf1984540",-70.876914125,43.195092499999994)
T,_th=uv_transform(ANG)
F=((21.1,17.7),(21.1,-5.7)); NW=((-4.8,17.7),(21.1,17.7)); SE=((19.2,-25.2),(-7.2,-25.2)); SW=((-13.0,-15.0),(-13.0,8.7))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.8,21.1,-5.7,17.7,0,5.6)  # 1911 block, NE front at +u
    s.roof_hip(-4.8,21.1,-5.7,17.7,5.6,7.0,7.0,over=0.25)
    s.walls(-15.3,-4.8,8.7,19.4,0,5.0)  # NW addition wing
    s.box(-15.5,-4.6,8.5,19.6,5.0,5.25,mat='roof')
    s.walls(-13.0,-4.8,-15.0,8.7,0,5.0)  # SW addition
    s.box(-13.2,-4.6,-15.2,8.9,5.0,5.25,mat='roof')
    s.walls(-7.2,19.2,-25.2,-5.7,0,4.9)  # SE loading/workroom addition
    s.box(-7.4,19.4,-25.4,-5.5,4.9,5.15,mat='roof')
    for v in (14.2,9.5,4.8,0.1,-3.6):  # five NE bays, arched centre three
        t=(17.7-v)/23.4
        s.win(F,t,2.0 if abs(v-4.8)<0.1 else 1.5,1.1,4.3,'arch' if -1<v<11 else 'rect')
    for u in (-1,3,7,11,15,19): s.win(NW,(u+4.8)/25.9,1.3,1.4,4.2)
    for u in (-12,-8,-4): s.win(((-15.3,19.4),(-4.8,19.4)),(u+15.3)/10.5,1.2,1.4,4.0)
    for u in (-4,1,6,11,16): s.win(SE,(19.2-u)/26.4,1.5,1.3,4.0)
    for v in (-11,-5,1,6): s.win(SW,(v+15.0)/23.7,1.3,1.3,4.0)
    for v in (-21,-16,-11): s.win(((19.2,-5.7),(19.2,-25.2)),(-5.7-v)/19.5,1.5,1.2,3.9)
    s.win(F,(17.7-4.8)/23.4,2.2,0.4,1.1,'door')  # former entry sill zone, now window above
    s.band(-4.8,21.1,-5.7,17.7,4.85,5.6,mat='trim',off=0.12)  # limestone architrave/parapet
    s.band(-4.8,21.1,-5.7,17.7,0,0.9,mat='trim',off=0.08)  # stone base
    s.band(-15.3,19.2,-25.2,19.4,4.55,4.9,mat='trim',off=0.05)
    for v in (17.2,-5.2):
        s.box(20.7,21.35,v-0.35,v+0.35,0.9,4.85,mat='trim')  # quoin piers
    s.box(20.9,21.45,3.9,5.7,4.45,4.95,mat='trim')  # festoon/keystone block over centre bay
    s.chimney(8,6,6.2,7.6,w=0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 7.0m: one tall story + low hip behind parapet from photos; Overture height 5.67m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
