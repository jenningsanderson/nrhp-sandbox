#!/usr/bin/env python3
"""Bairoil Town Hall, 505 Antelope Dr., Bairoil (15000858). Stage 5 fix of stage-3 HELD mean 2.70.
Evidence: Craftsman 2-story, 1835sqft plate raised 4ft, gable ends, concrete foundation, shingled waist, white weatherboard, pebble-dash half-timber gables, deep eaves/rafter tails/knee braces, green metal roof, brick chimney near centre of south roof. West open porch battered columns/low wall/gabled roof, 3 upper 2/2 centre raised, tall lower flanks, paired doors; east enclosed narrower porch; sides 6 windows + central shed dormers 2 pairs; basement awnings; windows boarded. Cached nomination text + photos viewed.
Match: d29abbed v2 named exactly Bairoil Town Hall point-in 287m2 19.4x14.7; footprintProblem too-big (outline swallows porches/eaves vs 170m2 plate) - stage5 scales main block to plate inside outline, porches as projections, FOOTPRINTS unchanged. Anchor unverified, never NRHP point.
u at -35deg from east, metres rel primary ring vertex-mean anchor. No args, writes candidate.gltf stage 5. No generator/textures.
"""
FOOTPRINTS=[{'gersId': 'd29abbed-ed06-43df-a626-dce733eced99', 'version': 2, 'outline': [[-107.5596003, 42.2427566], [-107.5597927, 42.2428583], [-107.5598967, 42.2427505], [-107.5597044, 42.2426488], [-107.5596003, 42.2427566]]}]
import math, sys
from pathlib import Path
REF="15000858"; NAME='Bairoil Town Hall'; GERS="d29abbed-ed06-43df-a626-dce733eced99"
ANG=-35; EAVE=6.8; TOTAL=10.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.2, 0.42, 0.38, 1]; ACCENT=[0.45, 0.32, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-107.55971887999999, 42.24275416); WKB="010300000001000000050000003cd5c67dd0e35ac0aff1f4a5121f454088c2c2a4d3e35ac0f50714fb151f4540dae8f758d5e35ac0384bc972121f4540595b6732d2e35ac0f234aa1d0f1f45403cd5c67dd0e35ac0aff1f4a5121f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m total 10.2m; see README.')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Main block scaled to documented 1,835 sq ft plate (15.2 x 11.2 m =
    # 170 m2) inside the oversize 19.4 x 14.7 m outline; porches project.
    # Pale concrete foundation (trim) separated from brown shingled skirt.
    s.walls(-7.6,7.6,-5.6,5.6,0,1.2,mat="trim")
    s.walls(-7.6,7.6,-5.6,5.6,1.2,6.8)
    s.band(-7.6,7.6,-5.6,5.6,1.2,2.0,mat="accent",off=0.09)
    s.band(-7.6,7.6,-5.6,5.6,2.0,2.18,mat="trim",off=0.12)
    s.roof_gable(-7.6,7.6,-5.6,5.6,6.8,10.2,axis="u",over=0.75,mat="roof",gable="accent")
    # West open porch: low wall, battered columns, beams, EXECUTED gabled
    # green-metal roof with stucco gable + white V truss, attached steps.
    s.box(-9.5,-7.6,-2.9,2.9,0,0.6,"trim")
    s.walls(-9.5,-7.6,-2.9,2.9,0.6,1.9,sides="NSW")
    s.band(-9.5,-7.6,-2.9,2.9,0.6,1.15,mat="accent",off=0.07)
    for v in (-2.55,2.55): s.column(-9.25,v,1.9,3.85,r=0.30,mat="trim")
    s.box(-9.55,-9.0,-2.95,2.95,3.7,3.95,"trim")
    s.box(-9.5,-7.6,-3.0,-2.75,3.7,3.95,"trim"); s.box(-9.5,-7.6,2.75,3.0,3.7,3.95,"trim")
    s.roof_gable(-9.5,-7.6,-2.9,2.9,3.95,5.55,axis="u",over=0.4,mat="roof",gable="accent")
    # Porch gable truss: centre post + rail proud of stucco gable face.
    s.box(-9.64,-9.42,-0.11,0.11,3.95,5.42,"trim")
    s.box(-9.64,-9.42,-2.2,2.2,4.32,4.54,"trim")
    for v in (-1.45,1.45): s.box(-9.64,-9.42,v-0.1,v+0.1,3.95,4.85,"trim")
    s.steps(((-9.5,-1.3),(-9.5,1.3)),0.5,w=2.4,top=0.6,n=3)
    # East enclosed porch, narrower, weatherboard, own gable.
    s.walls(7.6,9.3,-2.2,2.2,0,1.2,mat="trim"); s.walls(7.6,9.3,-2.2,2.2,1.2,4.5)
    s.roof_gable(7.6,9.3,-2.2,2.2,4.5,5.9,axis="u",over=0.35,mat="roof",gable="wall")
    s.chimney(1.0,-0.8,8.6,10.9,w=0.8,mat="accent")
    # West facade: 3 upper 2/2 (centre raised over porch ridge), tall lower
    # flanks, paired doors. East gable: 3 upper, porch doors.
    for v in (-3.5,3.5): s.win(((-7.6,v-0.56),(-7.6,v+0.56)),0.5,1.12,4.75,6.2)
    s.win(((-7.6,-0.56),(-7.6,0.56)),0.5,1.12,5.05,6.5)
    for v in (-4.1,4.1): s.win(((-7.6,v-0.56),(-7.6,v+0.56)),0.5,1.12,2.25,4.0)
    s.win(((-7.6,-1.0),(-7.6,1.0)),0.5,1.8,1.2,3.55,"door")
    for v in (-3.5,0,3.5): s.win(((7.6,v-0.56),(7.6,v+0.56)),0.5,1.12,4.9,6.35)
    s.win(((9.3,-0.95),(9.3,0.95)),0.5,1.7,0.9,3.3,"door")
    # Sides: six regular first-floor windows (north 4 close west + 2 east,
    # south evenly spaced per text), four basement awnings in foundation.
    for side,us in ((-5.6,(-6.2,-3.8,-1.3,1.3,3.8,6.2)),
                    (5.6,(-6.4,-5.0,-3.6,-2.2,2.6,5.8))):
        for u in us: s.win(((u-0.56,side),(u+0.56,side)),0.5,1.12,2.25,4.0)
        for u in (-5.4,-1.9,1.9,5.4): s.win(((u-0.45,side),(u+0.45,side)),0.5,0.9,0.3,1.1)
    # Low central SHED dormers (not gabled), two pairs of windows each,
    # front seated on the roof slope, shed roof rising into the main slope.
    for sgn in (-1,1):
        front,back=sgn*5.05,sgn*2.7
        s.walls(-3.3,3.3,min(front,back),max(front,back),7.0,8.55,
                sides="EW"+("S" if sgn<0 else "N"))
        if sgn<0: s.roof_shed_v(-3.3,3.3,front,back,8.55,9.05,over=0.3,mat="roof")
        else: s.roof_shed_v(-3.3,3.3,back,front,9.05,8.55,over=0.3,mat="roof")
        for u in (-2.45,-1.25,1.25,2.45):
            s.win(((u-0.45,front),(u+0.45,front)),0.5,0.9,7.3,8.35)
    # Half-timbering on brown pebble-dash gables: white V + verticals + rail.
    for u in (-7.6,7.6):
        for v0,h0,v1,h1 in ((-4.7,6.95,-2.35,8.5),(-2.35,8.5,0,10.0),
                            (4.7,6.95,2.35,8.5),(2.35,8.5,0,10.0)):
            seg=(s.T(u,v0),s.T(u,v1))
            s.B.poly(seg[0],seg[1],0.5,abs(v1-v0),
                     [(-0.5,h0-0.11),(0.5,h1-0.11),(0.5,h1+0.11),(-0.5,h0+0.11)],"trim",0.08)
        for v in (-3.5,0,3.5):
            s.box(u-0.11,u+0.11,v-0.11,v+0.11,6.8,9.9-abs(v)*0.55,"trim")
        s.box(u-0.11,u+0.11,-3.9,3.9,7.65,7.88,"trim")
    s.brackets(((-7.6,-5.75),(7.6,-5.75)),6.8,n=13)
    s.brackets(((-7.6,5.75),(7.6,5.75)),6.8,n=13)
    return s
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage3 HELD mean 2.70; stage5 fix pending independent re-judge; see README"}))
