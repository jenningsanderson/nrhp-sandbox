#!/usr/bin/env python3
"""Harker House (90001855). Nomination: 1875 Second Empire, two-story rectangular main block flanked by 1.5-story wings, local brick on stone/boulder foundation, mansard roof + mansarded tower/attic, dormers, bracketed cornice, hooded windows/doors, projecting bays, decorative one-story east porches with balconies, widow's walk on flat mansard top, painted brick. Photos viewed: dark walls, pale mansard, white hooded tall sash, east porches, lower south wing.
u/v frame ANG=0 deg (u along principal facade/long axis, v north/inward).
Anchor = footprint ring vertex-mean, unverified. No arguments; writes
candidate.gltf beside itself. Bespoke sculpt, no generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '259260db-affd-4b4a-91b8-df60f394f9ca', 'version': 4, 'outline': [[-95.201254, 42.640597], [-95.201254, 42.640735], [-95.201431, 42.640735], [-95.201431, 42.640656], [-95.201385, 42.640656], [-95.201385, 42.640597], [-95.201254, 42.640597]]},
]
import math, sys
from pathlib import Path
REF="90001855"; NAME='Harker House'; GERS="259260db-affd-4b4a-91b8-df60f394f9ca"
ANG=0; EAVE=6.9; TOTAL=10.4
WALL=[0.24, 0.17, 0.15, 1]; ROOF=[0.62, 0.6, 0.55, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-95.201342, 42.640653285714286)
WKB="010300000001000000070000001c0c7558e1cc57c036751e15ff5145401c0c7558e1cc57c08733bf9a03524540a359d93ee4cc57c08733bf9a03524540a359d93ee4cc57c03bfe0b0401524540eb39e97de3cc57c03bfe0b0401524540eb39e97de3cc57c036751e15ff5145401c0c7558e1cc57c036751e15ff514540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.walls(-7.3,7.2,0.3,9.0,0,EAVE)  # main block (north part of L footprint)
    s.walls(-3.5,7.2,-6.2,0.3,0,5.2)  # 1.5-story south wing
    s.roof_hip(-7.3,7.2,0.3,9.0,EAVE,9.7,2.3,over=0.45)  # steep mansard approx.
    s.box(-4.9,4.8,2.6,6.7,9.55,9.85,"roof")  # flat mansard top / widow's walk deck
    s.roof_hip(-3.5,7.2,-6.2,0.3,5.2,7.6,1.9,over=0.4)
    s.walls(1.2,5.4,2.8,6.4,EAVE,8.6)  # mansarded attic/tower block
    s.roof_hip(1.2,5.4,2.8,6.4,8.6,10.4,1.3,over=0.3)
    s.prism([(7.2,3.2),(8.3,4.0),(8.3,5.6),(7.2,6.4)],0,6.2)  # east projecting bay
def openings(s):
    E=((7.2,-6.2),(7.2,9.0)); N=((-7.3,9.0),(7.2,9.0)); W=((-7.3,9.0),(-7.3,0.3)); S=((7.2,-6.2),(-3.5,-6.2))
    for v in (-4.6,-1.6,1.6,7.8):
        s.win(E,(v+6.2)/15.2,1.05,1.1,3.6,"arch"); s.win(E,(v+6.2)/15.2,1.05,4.1,6.3,"arch")
    for u in (-5.5,-2.5,0.5,4.5):
        s.win(N,(u+7.3)/14.5,1.05,1.1,3.6,"arch"); s.win(N,(u+7.3)/14.5,1.05,4.1,6.3,"arch")
    for v in (2.5,5.0,7.5): s.win(W,(9.0-v)/8.7,1.0,1.2,3.5,"arch"); s.win(W,(9.0-v)/8.7,1.0,4.2,6.2,"arch")
    for u in (-1.5,1.5,4.5): s.win(S,(7.2-u)/10.7,1.0,1.1,3.4,"arch")
    # two east porches with balconies
    for cy in (4.8,-3.1):
        s.box(7.2,9.5,cy-1.9,cy+1.9,0,0.55,"trim"); s.box(7.1,9.6,cy-2.0,cy+2.0,3.55,3.85,"trim")
        for yy in (cy-1.75,cy,cy+1.75): s.column(9.25,yy,0.55,3.55,r=0.11)
        s.win(E,(cy+6.2)/15.2,1.25,0.55,3.4,"door"); s.steps(((9.5,cy-1.9),(9.5,cy+1.9)),0.5,w=1.8,top=0.55,n=3)
    for u in (-4.5,0,4.5): s.dormer(u,1.15,"S",7.15,w=1.15,h=1.7,depth=1.2)
    for v in (-3.5,0.5): s.dormer(6.35,v,"E",5.45,w=1.1,h=1.5,depth=1.1)
def refinement(s):
    s.band(-7.3,7.2,0.3,9.0,0,0.75,off=0.1); s.band(-3.5,7.2,-6.2,0.3,0,0.75,off=0.1)
    s.band(-7.3,7.2,0.3,9.0,EAVE-0.45,EAVE,off=0.24)  # bracketed cornice
    s.brackets(((7.2,0.3),(7.2,9.0)),EAVE-0.1,n=10); s.brackets(((-7.3,9.0),(7.2,9.0)),EAVE-0.1,n=12)
    s.chimney(-4.5,5.0,8.2,10.2,w=0.85)
def fix(s):
    for cy in (4.8,-3.1): s.rail(((9.5,cy-1.9),(9.5,cy+1.9)),3.85,4.55,n=11)
    s.rail(((-4.9,2.6),(4.8,2.6)),9.85,10.45,n=13); s.rail(((4.8,2.6),(4.8,6.7)),9.85,10.45,n=7)
    s.dormer(7.0,4.8,"E",7.2,w=1.35,h=1.9,depth=1.2)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.9 m total 10.4 m; Mansard and porches read well; dormers small and south wing roof form simplified.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":False,"stage":5,"status":"finished"}))
