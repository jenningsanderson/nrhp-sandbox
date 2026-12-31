#!/usr/bin/env python3
"""Lakeview Inn (00000062), Greensboro, Orleans County, VT.
Evidence: Rambling wood inn: central 1.5-story west-facing gable-front 1872 core with polygonal bay window and southern ell; ell enlarged to 2 stories c.1887 connecting to a 2.5-story gable-front addition also facing west; rear shed-roofed annexes c.1950/c.1965.
Evidence: Clapboard siding, sheet-metal/asphalt roof, granite/fieldstone/brick foundation, corner pilasters, box cornice, gable returns, peaked window lintels, twin gable dormers.
Evidence: 1-story Colonial Revival veranda unifies front facade: Tuscan columns on flared shingled half-wall, lattice skirt, wide apron rail. Photos 1-3 show two gable fronts linked by ell behind full-width veranda.
Match: Chosen b343e168 score32 dist8.0m area561: L-shaped rambling footprint is the inn; rejected a6e452d3 (48.5m2, 12m) as outbuilding/garage fragment and 715c4de6 (37.5m) as neighbour.
Footprint problem: complex: footprint merges 1872 core, south ell, c.1887 2.5-story addition, rear annexes and veranda; 10-bay garage is a separate footprint and not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 63 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round applied 2026-12-30 (see README); this clean script
builds only the stage-5 candidate."""
import sys
from pathlib import Path
REF="00000062"; NAME='Lakeview Inn'; GERS="b343e168-1e20-4657-98da-da7cc51351a9"
ANG=63; EAVE=6.8; TOTAL=10.2
WALL=[0.9, 0.88, 0.82]; ROOF=[0.42, 0.44, 0.46]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.2980247625, 44.57187585)
FOOTPRINTS=[
 {'gersId': 'b343e168-1e20-4657-98da-da7cc51351a9', 'version': 1, 'outline': [[-72.29826, 44.571814], [-72.2979474, 44.571701], [-72.2979254, 44.5717319], [-72.2978928, 44.5717201], [-72.2978768, 44.5717425], [-72.2979124, 44.5717554], [-72.2978794, 44.5718017], [-72.2980365, 44.5718585], [-72.2979584, 44.5719683], [-72.2980205, 44.5719907], [-72.2980033, 44.5720148], [-72.298098, 44.572049], [-72.2981413, 44.5719881], [-72.2981268, 44.5719829], [-72.2981535, 44.5719455], [-72.2981637, 44.5719492], [-72.29826, 44.571814]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000001e6d1cb1161352c08eb27e333149464068bbf891111352c0950b957f2d4946407469b235111352c03c4aca822e494640b06df6ac101352c0a1fbcd1f2e4946402d8fda69101352c0dc9db5db2e494640aac42bff101352c0dc27ec472f494640bc49c274101352c00ba650cc30494640ea20af07131352c045b8c9a83249464062e41bc0111352c0a36cdb4136494640684293c4121352c0de0ec3fd3649464068e66e7c121352c0fb69edc7374946403140a209141352c0d15ad1e63849464090453fbf141352c0c099f3e736494640ea036e82141352c085af54bc3649464007ec6af2141352c014cc988235494640ae16331d151352c0977ca2a1354946401e6d1cb1161352c08eb27e3331494640",-72.2980247625,44.57187585)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-14,-6,-2,13,0,5.2); s.roof_gable(-14,-6,-2,13,5.2,8.2,axis="v")
    s.walls(4,14,0,13.5,0,6.8); s.roof_gable(4,14,0,13.5,6.8,10.2,axis="v")
    s.walls(-6,4,4,13,0,6.0); s.roof_gable(-6,4,4,13,6.0,8.4,axis="u")
    s.walls(-13,-3,-14,-2,0,4.4); s.roof_shed_v(-13,-3,-14,-2,5.6,4.4)
    s.box(-14.2,14.2,11.6,13.8,0,0.5,mat="trim")  # veranda deck
    s.box(-14.2,14.2,11.4,14.0,3.3,3.55,mat="roof")  # veranda roof
    s.box(-14.2,14.2,13.82,14.02,3.02,3.32,mat="trim")  # porch frieze
    # identity / openings
    # Tuscan columns on flared shingled half-wall, lattice skirt, apron rail
    s.box(-14.2,14.2,13.42,13.78,0.5,1.42,mat="accent")  # shingled half-wall
    s.box(-14.3,14.3,13.36,13.86,1.42,1.58,mat="trim")  # wide apron rail
    s.box(-14.2,14.2,13.55,13.72,0,0.5,mat="accent")  # lattice skirt panel
    s.rail(((-14.2,13.74),(14.2,13.74)),0.02,0.5,n=56)  # lattice uprights
    for u in range(-13,14,3):
        s.column(u,13.6,1.58,3.3,r=0.17)  # Tuscan column
        s.box(u-0.24,u+0.24,13.36,13.84,1.58,1.78,mat="trim")  # column base
        s.box(u-0.24,u+0.24,13.36,13.84,3.08,3.3,mat="trim")  # capital
    # dense regular front fenestration (photo viewpoint)
    W(((-14,13),(-6,13)),(0.14,0.86),1.0,1.0,2.7)
    W(((-14,13),(-6,13)),(0.28,0.72),0.95,3.5,4.9)
    s.win(((-14,13),(-6,13)),0.5,0.9,5.6,6.9)  # gable window
    # polygonal bay: angled faces, 2/2 centre sash flanked by narrow 1/1
    s.prism([(-11.5,13),(-11.05,13.95),(-8.95,13.95),(-8.5,13)],0.5,3.1,mat="wall",cap="roof")
    W(((-11.05,13.95),(-8.95,13.95)),(0.5,),1.15,1.0,2.75)
    W(((-11.5,13),(-11.05,13.95)),(0.55,),0.55,1.0,2.75)
    W(((-8.95,13.95),(-8.5,13)),(0.45,),0.55,1.0,2.75)
    s.box(-11.3,-8.7,13.15,13.85,0.5,0.95,mat="trim")  # paneled bay base
    for u in (5.6,8.2,10.8,13.0):  # c.1887 addition: 4 bays
        W(((4,13.5),(14,13.5)),((u-4)/10,),1.05,3.8,5.7)
    for u in (5.8,9.0,12.2):  # large ground-floor windows
        W(((4,13.5),(14,13.5)),((u-4)/10,),1.7,1.0,2.8)
    W(((4,13.5),(14,13.5)),(0.38,0.62),0.9,7.0,8.4)  # gable pair
    # ell: c.1950 picture windows below, four regular sash above
    for u in (-4.2,-1.4,2.6):
        W(((-6,13),(4,13)),((u+6)/10,),1.9,1.0,2.8)
    W(((-6,13),(4,13)),(0.14,0.38,0.62,0.86),1.0,3.8,5.5)
    s.win(((-6,13),(4,13)),0.5,1.2,0.4,2.7,"door")
    for v in (2,6,10):
        W(((14,0),(14,13.5)),(v/13.5,),1.0,1.1,2.7); W(((14,0),(14,13.5)),(v/13.5,),1.0,3.9,5.6)
    for v in (-10,-5,2,8): W(((-14,-14),(-14,13)),((v+14)/27,),0.95,1.1,2.7)
    # rear shed annexes: regular windows/door, not a blank block
    W(((-13,-14),(-3,-14)),(0.18,0.42,0.66,0.88),1.05,1.1,2.7)
    s.win(((-13,-14),(-3,-14)),0.3,1.05,0.3,2.5,"door")
    W(((-13,-14),(-13,-2)),(0.3,0.62),1.9,1.0,2.8)  # rear picture windows
    W(((-3,-14),(-3,-2)),(0.35,0.7),1.0,1.1,2.7)
    # materials / refinement
    s.dormer(-2,10.5,"S",6.6,w=1.1,h=1.4); s.dormer(1.5,10.5,"S",6.6,w=1.1,h=1.4)
    s.chimney(9,4,8.0,10.9,w=0.8,mat="accent"); s.chimney(-10,2,6.4,8.9,w=0.75,mat="accent")
    s.band(-14,-6,-2,13,4.85,5.2,mat="trim",off=0.09); s.band(4,14,0,13.5,6.4,6.8,mat="trim",off=0.09)
    s.band(-6,4,4,13,5.65,6.0,mat="trim",off=0.09)
    s.steps(((-6,13.8),(4,13.8)),0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.2m from 2.5-story gable-front addition in photos; Overture height 9.2m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
