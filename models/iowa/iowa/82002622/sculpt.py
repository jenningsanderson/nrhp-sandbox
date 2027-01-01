#!/usr/bin/env python3
"""Baird, E. J., House (82002622). Nomination: 1888 2.5-story frame, brick foundation/raised basement, clapboard with fish-scale shingles on front pavilion/gable ends/bays, cross-gabled asbestos roof, Victorian Gothic vergeboard, Queen Anne two-story east bay with pyramidal roof, Eastlake sunburst front dormer, eave brackets, encircling porch with lattice base/spindle balustrade/turned posts, stained-glass attic windows, paneled chimneys. Photos viewed: wide front porch, cross-gable pavilion, low south garage wing.
u/v frame ANG=0 deg (u along principal facade/long axis, v north/inward).
Anchor = footprint ring vertex-mean, unverified. No arguments; writes
candidate.gltf beside itself. Bespoke sculpt, no generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '443cf43e-f1aa-4a08-8b20-5f458e07d906', 'version': 4, 'outline': [[-92.158845, 41.57258], [-92.158965, 41.57258], [-92.158967, 41.57233], [-92.158846, 41.57233], [-92.158845, 41.57258]]},
]
import math, sys
from pathlib import Path
REF="82002622"; NAME='Baird, E. J., House'; GERS="443cf43e-f1aa-4a08-8b20-5f458e07d906"
ANG=0; EAVE=7.0; TOTAL=10.8
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-92.1588936, 41.57248)
WKB="01030000000100000005000000850838842a0a57c0fe2b2b4d4ac944405a0d897b2c0a57c0fe2b2b4d4ac944402b89ec832c0a57c08542041c42c944406dc669882a0a57c08542041c42c94440850838842a0a57c0fe2b2b4d4ac94440"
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
    s.walls(-6.0,4.0,-1.0,11.0,0,EAVE)  # house, north end of merged footprint
    s.roof_gable(-6.0,4.0,-1.0,11.0,EAVE,10.5,axis="u",over=0.4)
    s.roof_gable(-0.5,4.0,4.0,11.0,EAVE,10.8,axis="v",over=0.35)  # front pavilion cross gable
    s.prism([(4.0,2.5),(5.7,3.4),(5.7,6.6),(4.0,7.5)],0,6.4)  # east two-story bay
    s.pyramid(4.85,5.0,1.05,2.3,6.4,8.2)
    s.walls(-6.0,4.0,-16.6,-1.0,0,3.1)  # low south garage/wing in footprint+photo
    s.roof_gable(-6.0,4.0,-16.6,-1.0,3.1,5.0,axis="v",over=0.3)
    s.box(-6.0,4.0,11.0,13.3,0,0.6,"trim"); s.roof_shed_v(-6.0,4.0,11.0,13.3,4.0,3.45,over=0.25)  # encircling porch N
    s.box(4.0,6.2,2.0,11.0,0,0.6,"trim"); s.roof_shed_u(4.0,6.2,2.0,11.0,3.45,4.0,over=0.25)  # porch E (bay interrupts)
def openings(s):
    N=((-6.0,11.0),(4.0,11.0)); W=((-6.0,11.0),(-6.0,-1.0)); E=((4.0,-1.0),(4.0,11.0)); S=((4.0,-1.0),(-6.0,-1.0))
    for u in (-4.6,-2.2,0.4,2.8):
        s.win(N,(u+6)/10,1.05,1.15,3.5); s.win(N,(u+6)/10,1.05,4.25,6.45)
    s.win(N,0.36,1.25,0.6,3.35,"door"); s.steps(((-6.0,13.3),(4.0,13.3)),0.36,w=1.9,top=0.6,n=3)
    for v in (1.5,5.0,8.5): s.win(W,(11-v)/12,1.0,1.2,3.5); s.win(W,(11-v)/12,1.0,4.3,6.4)
    for v in (0.5,9.5): s.win(E,(v+1)/12,1.0,1.2,3.5); s.win(E,(v+1)/12,1.0,4.3,6.4)
    for u in (-4,-1,2): s.win(S,(4-u)/10,1.0,1.2,3.5); s.win(S,(4-u)/10,1.0,4.3,6.4)
    s.win((( -0.5,11.0),(4.0,11.0)),0.5,1.5,7.7,9.5)  # stained-glass attic pair, front gable
    for u in (-5.7,-3.4,-1.1,1.2,3.7): s.column(u,13.05,0.6,3.5,r=0.11)
    for v in (-13,-8,-4): s.win(((4.0,-16.6),(4.0,-1.0)),(v+16.6)/15.6,1.4,1.1,2.4)
def refinement(s):
    s.band(-6.0,4.0,-1.0,11.0,0,0.8,off=0.1); s.band(-6.0,4.0,-1.0,11.0,EAVE-0.35,EAVE,off=0.16)
    s.brackets(((-6.0,11.0),(4.0,11.0)),EAVE-0.15,n=10)
    s.chimney(-3.5,5.0,9.0,11.2,w=0.85); s.chimney(1.8,8.0,9.2,11.3,w=0.8)
    s.dormer(-3.2,10.2,"N",7.3,w=1.25,h=1.6,depth=1.3)  # sunburst front dormer approx.
def fix(s):
    for u in (-5.7,-3.4,-1.1,1.2,3.7): s.column(u,13.05,0.6,3.5,r=0.15)
    s.rail(((-6.0,13.25),(4.0,13.25)),0.65,1.5,n=15)
    s.pyramid(4.85,5.0,1.2,2.45,6.35,8.35)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m total 10.8 m; House+porch+bay read well but merged garage dominates footprint; porch posts thin.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held"}))
