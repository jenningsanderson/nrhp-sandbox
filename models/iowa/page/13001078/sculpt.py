#!/usr/bin/env python3
"""Clarinda Carnegie Library, 300 N. 16th St. Clarinda (13001078). Evidence: 1908-09, William W. Welch, Classical Revival Carnegie library, approx. 62x50 ft, one storey + raised basement, buff pressed brick, dark vitrified-brick basement, stone watertable, red clay-tile hipped roof; east facade three bays, full-height portico with Doric columns and classical pediment, stained-glass sidelights and leaded transom, bands of three windows each floor; south two bays with basement egress door, west nine first-floor / eight basement windows with flush pediment, north two bays with chimney. Photos PDF not digitized (NPS placeholder); nomination Text PDF photo log/figures and detailed Section 7 used. Match: **Reassigned**: index match `ba6b5d58` (50.2 m2 fragment at NRHP point) rejected. Chosen `f811b27d` named Clarinda Carnegie Art Museum (332.7 m2, OSM+ML, centroid ~211 m south of NRHP point): NW corner of N. 16th/Chestnut, Westminster Presbyterian named footprint ~49 m north and First Christian ~69 m east across 16th St., exactly as nomination site description; NRHP locator point is displaced north. Outline 17.8x18.8 m vs documented 18.9x15.2 m. **footprintProblem: wrong-shape**; sculptor footprint-fit estimate 2.5/5. Anchor unverified. Anchor = footprint ring vertex-mean, unverified. Stage-5 judge fix applied; held pending independent re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f811b27d-f0a5-4200-8b39-8fd4267ce9d8', 'version': 2, 'outline': [[-95.0382337, 40.7404996], [-95.0382357, 40.7406695], [-95.0384458, 40.740668], [-95.0384438, 40.7404982], [-95.0382337, 40.7404996]]},
]
import math, sys
from pathlib import Path
REF="13001078"; NAME='Clarinda Carnegie Library'; GERS="f811b27d-f0a5-4200-8b39-8fd4267ce9d8"
ANG=0; EAVE=7.8; TOTAL=10.7
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.55, 0.25, 0.18, 1]; ACCENT=[0.24, 0.38, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-95.03833975, 40.74058383); CENTER=(0, 0)
WKB="01030000000100000005000000bac6c26b72c257c0bd59deb0c85e44408a42267472c257c085d21742ce5e4440ca6a5fe575c257c0cc988235ce5e4440f9eefbdc75c257c099df1fa5c85e4440bac6c26b72c257c0bd59deb0c85e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT / "pipeline")); sys.path.insert(0,str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-8.9,8.9,-9.4,9.4,0,EAVE)  # one storey + raised basement on named outline
    s.roof_hip(-8.9,8.9,-9.4,9.4,EAVE,10.7,inset=6.2,over=0.5)  # hipped clay-tile roof
    s.box(8.9,11.75,-4.65,4.65,7.15,8.3,mat="trim")  # full-height east portico entablature (stage-5: enlarged)
    s.box(8.9,11.9,-4.85,4.85,8.3,8.55,mat="trim")  # pediment cornice
    s.roof_gable(8.7,11.95,-4.85,4.85,8.5,10.25,axis="u",over=0.15)  # classical pediment over entry
    s.box(-9.35,-8.9,-3.5,3.5,7.35,8.15,mat="trim")  # flush west pediment base
    s.roof_gable(-9.55,-8.75,-3.7,3.7,8.15,9.7,axis="u",over=0.1)
    s.box(8.9,11.75,-4.65,4.65,0,1.55,mat="trim")  # entrance podium / knee walls (stage-5: widened)
    for v in (-4.55,4.55): s.box(9.6,11.9,v-0.36,v+0.36,0,2.35,mat="wall")
def openings(s):
    E=((8.9,-9.4),(8.9,9.4)); W=((-8.9,9.4),(-8.9,-9.4))
    N=((-8.9,9.4),(8.9,9.4)); S=((8.9,-9.4),(-8.9,-9.4))
    s.win(E,0.5,1.85,1.55,5.15,kind="door")  # recessed main entrance
    for v in (-2.05,2.05):  # tall stained-glass sidelights, arched heads
        s.win(E,(v+9.4)/18.8,1.15,1.8,6.35,kind="arch")
    s.win(E,0.5,1.85,5.35,6.25,kind="arch")  # leaded art-glass transom
    for v in (-7.6,-6.15,-4.7,4.7,6.15,7.6):  # bands of three windows, each floor
        t=(v+9.4)/18.8; s.win(E,t,1.05,3.15,6.95); s.win(E,t,1.0,0.55,1.95)
    for v in (-3.9,3.9):  # Doric portico columns, thickened + spaced (stage-5) + pilasters behind
        s.column(11.15,v,1.75,6.85,r=0.56)
        s.box(10.55,11.75,v-0.62,v+0.62,1.55,1.8,mat="trim")  # column base
        s.box(10.5,11.8,v-0.66,v+0.66,6.85,7.18,mat="trim")  # Doric capital / abacus
        s.box(8.7,9.3,v-0.5,v+0.5,2.2,7.15,mat="wall")
    s.steps(((11.75,4.65),(11.75,-4.65)),0.5,w=4.4,top=1.55,n=7)
    for v in (-7.8,-6.0,-4.2,-2.4,-0.6,1.2,3.0,4.8,7.4):  # west: nine first-floor windows
        s.win(W,(9.4-v)/18.8,1.0,3.15,6.95)
    for v in (-6.0,-4.2,-2.4,-0.6,1.2,3.0,4.8,7.4):  # west basement: eight
        s.win(W,(9.4-v)/18.8,0.95,0.55,1.95)
    for u in (2.2,4.1,6.0):  # north-east bay: three above, one below
        t=(u+8.9)/17.8; s.win(N,t,1.05,3.15,6.95)
    s.win(N,(4.1+8.9)/17.8,1.0,0.55,1.95)
    for u in (-6.2,-4.3):
        t=(u+8.9)/17.8; s.win(N,t,1.05,3.15,6.95)
    s.win(N,(-7.4+8.9)/17.8,1.05,0.1,2.0,kind="door")  # boiler-room basement door
    for u in (-6.4,-4.5):  # south-west bay, offset pair each level
        t=(8.9-u)/17.8; s.win(S,t,1.05,3.15,6.95); s.win(S,t,1.0,0.55,1.95)
    s.win(S,(8.9-4.6)/17.8,1.25,0.1,2.15,kind="door")  # south basement egress door
    for u in (2.8,6.2):
        s.win(S,(8.9-u)/17.8,1.05,3.15,6.95)
def refinement(s):
    s.band(-8.9,8.9,-9.4,9.4,0,2.2,mat="trim",off=0.1)  # dark vitrified-brick basement
    s.band(-8.9,8.9,-9.4,9.4,2.2,2.48,off=0.14)  # stone watertable
    s.band(-8.9,8.9,-9.4,9.4,EAVE-0.55,EAVE,off=0.16)  # wide undecorated cornice band
    for u,v in ((-8.9,-9.4),(-8.9,9.4),(8.9,-9.4),(8.9,9.4),(8.9,-3.5),(8.9,3.5)):
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,2.2,EAVE,mat="wall")  # brick pilasters, stone capitals
        s.box(u-0.44,u+0.44,v-0.44,v+0.44,EAVE-0.42,EAVE-0.1,mat="trim")
    s.brackets(((11.82,-4.7),(11.82,4.7)),8.32,n=13)  # dentils under pediment cornice (stage-5)
    for seg in (((8.9,-9.4),(8.9,9.4)),((-8.9,9.4),(-8.9,-9.4))):  # stone sills, verified window bands
        s.seg(seg[0],seg[1],3.0,3.16,mat="trim",off=0.1); s.seg(seg[0],seg[1],6.95,7.12,mat="trim",off=0.1)
    s.chimney(-5.6,7.6,8.6,11.2,w=0.85)  # brick chimney, seen from north

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(*CENTER)  # outward-normal reference = building centre
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 fix (full-height Doric portico/pediment, window bands verified) held pending re-judge; named outline is near-square vs documented 62x50 ft plan; Photos PDF not digitized, exterior from detailed narrative.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
