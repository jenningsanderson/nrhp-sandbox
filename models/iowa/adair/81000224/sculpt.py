#!/usr/bin/env python3
"""Adair County Courthouse, Iowa Ave. and 1st St. Greenfield (81000224). Evidence: Inventory: 1891-92, S.E. Maxon architect, brick, Victorian Romanesque, tower removed (no date), almost identical to Monona County Courthouse. Photo viewed: raised basement + two tall floors, steep hipped/cross-gabled roof, projecting central pavilion with gable, arched paired windows, stone banding/trim, corner masses. Match: Index match retained (6.3 m): 35.6x25.8 m rectangle covers courthouse square block but straightens pavilions; modelled pavilions within/against outline. Anchor = footprint ring vertex-mean, unverified. Stage-5 fix per independent JUDGE.md (2026-12-31); held pending re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c1d1a6a7-7cf9-427f-9675-c9037f038302', 'version': 2, 'outline': [[-94.4603898, 41.3049858], [-94.460386, 41.3047564], [-94.4599632, 41.3047604], [-94.4599671, 41.3049898], [-94.4603898, 41.3049858]]},
]
import math, sys
from pathlib import Path
REF="81000224"; NAME='Adair County Courthouse'; GERS="c1d1a6a7-7cf9-427f-9675-c9037f038302"
ANG=0; EAVE=10.5; TOTAL=16.2
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-94.46017653, 41.3048731)
WKB="010300000001000000050000005e9ac706779d57c0485f52c609a744405262d7f6769d57c0949ff94102a7444044577d09709d57c0d58e876302a744401aefd819709d57c08a4ee0e709a744405e9ac706779d57c0485f52c609a74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    # stage-5 (judge): steep cross-gables over pavilioned masses; invented corner
    # pyramid turrets and the vast low hip deleted. Central raised mass kept low
    # and unspired: photo shows it, inventory text says tower removed (no date)
    # -- discrepancy retained, not resolved by inventing a tower.
    s.walls(-17.8,17.8,-12.7,12.7,0,EAVE)
    s.roof_gable(-17.8,17.8,-12.7,12.7,EAVE,14.2,axis="u",over=0.4)  # main steep roof
    for v0,v1,rv0,rv1 in ((-14.0,-12.7,-14.0,-7.5),(12.7,14.0,7.5,14.0)):  # central pavilions S/N
        s.walls(-4.5,4.5,v0,v1,0,11.2)
        s.roof_gable(-4.5,4.5,rv0,rv1,11.2,14.8,axis="v",over=0.3)  # cross-gable into main roof
    for u0,u1,ru0,ru1 in ((-19.0,-17.8,-19.0,-12.5),(17.8,19.0,12.5,19.0)):  # central pavilions W/E
        s.walls(u0,u1,-4.5,4.5,0,11.2)
        s.roof_gable(ru0,ru1,-4.5,4.5,11.2,14.6,axis="u",over=0.3)
    for cu0,cu1 in ((-17.8,-12.8),(12.8,17.8)):  # corner pavilion masses (no turrets)
        for cv0,cv1,rv0,rv1 in ((-12.7,-8.2,-12.7,-6.0),(8.2,12.7,6.0,12.7)):
            s.walls(cu0,cu1,cv0,cv1,0,11.0)
            s.roof_gable(cu0,cu1,rv0,rv1,11.0,13.9,axis="v",over=0.3)
    s.walls(-3.5,3.5,-3.5,3.5,12.0,14.6)  # central raised mass (see note above)
    s.roof_hip(-3.5,3.5,-3.5,3.5,14.6,TOTAL,1.8,over=0.3)
def openings(s):
    S=((-17.8,-12.7),(17.8,-12.7)); N=((17.8,12.7),(-17.8,12.7))
    W=((-17.8,12.7),(-17.8,-12.7)); E=((17.8,-12.7),(17.8,12.7))
    for seg,us,L in ((S,(-14,-10.5,-7,7,10.5,14),35.6),(N,(-14,-10.5,-7,7,10.5,14),35.6)):
        for u in us:
            t=(u+17.8)/L if seg is S else (17.8-u)/L
            s.win(seg,t,0.9,0.5,1.5,kind="arch"); s.win(seg,t,1.3,3.0,5.8,kind="arch"); s.win(seg,t,1.3,7.2,9.8,kind="arch")
    for seg in (W,E):
        for v in (-8,-4,0,4,8):
            t=(12.7-v)/25.4 if seg is W else (v+12.7)/25.4
            s.win(seg,t,1.3,3.0,5.8,kind="arch"); s.win(seg,t,1.3,7.2,9.8,kind="arch")
    for seg in (((-4.5,-14.0),(4.5,-14.0)),((4.5,14.0),(-4.5,14.0))):
        # stage-5: prominent arched entrance + stairs, light stone gablet (judge)
        s.win(seg,0.5,2.4,0.5,4.6,kind="arch"); s.steps(seg,0.5,w=4.0,top=0.5,n=5)
        for t in (0.2,0.8):
            s.win(seg,t,1.2,3.0,5.8,kind="arch"); s.win(seg,t,1.2,7.2,9.8,kind="arch")
        s.win(seg,0.5,1.3,7.2,10.2,kind="arch")
        _v=seg[0][1]+(-0.06 if seg[0][1]<0 else 0.06)
        s.B.g.triangle("trim",P(s.T(-2.3,_v),11.2),P(s.T(2.3,_v),11.2),P(s.T(0,_v),13.5))  # stone gablet
    for _u in (-15.3,15.3):  # corner-pavilion stone gablets, S and N faces
        for _v in (-12.76,12.76):
            s.B.g.triangle("trim",P(s.T(_u-1.9,_v),11.0),P(s.T(_u+1.9,_v),11.0),P(s.T(_u,_v),13.1))
def refinement(s):
    s.band(-17.8,17.8,-12.7,12.7,0,1.6,mat="trim",off=0.1)  # stage-5: basement band lowered (judge: too tall/bright)
    for h in (1.6,6.4,10.2): s.band(-17.8,17.8,-12.7,12.7,h,h+0.3,off=0.1)
    # stage-5: undocumented dormers removed
    s.chimney(9,5,12.5,14.8,w=0.9)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 held pending re-judge; steep cross-gabled pavilions replace low hip, corner turrets/dormers deleted, stone gablets + arched entrance/stairs added; central raised mass kept low/unspired (photo) vs tower-removed text (no date) -- discrepancy retained; footprint rectangle still straightens pavilions.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
