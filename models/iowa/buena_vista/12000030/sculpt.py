#!/usr/bin/env python3
"""Sioux Theatre, 218 Main St. Sioux Rapids (12000030). Evidence: 1946 Art Moderne, Wetherell & Harrison; two-storey T-plan 61x115 ft, broad forward section + long rear auditorium, flat roof, blonde brick forward portion wrapping corners, hollow clay tile rear, curvilinear walls, off-centre east recessed entrance with curved side walls, shallow canopy (c.1990 hip roof atop), glass block, poster cases, curved ticket/concession windows, 2-over-2 windows, cast-stone parapet coping, stretcher course between storeys, no neon sign (removed). Nomination Text read; photos embedded in Text, exterior captions checked. Match: Index match retained but outline merges theatre parcel/museum buildings: too-big. Model offset NE in uv frame (u along Main St diagonal) to NRHP point area at documented size. Anchor = footprint ring vertex-mean, unverified. Stage-5 fix per independent JUDGE.md (2026-12-31); held pending re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e2867860-91b6-47dd-9786-5f6234d7dda8', 'version': 4, 'outline': [[-95.151019, 42.894883], [-95.150854, 42.894635], [-95.149454, 42.895136], [-95.149642, 42.895419], [-95.150349, 42.895166], [-95.150436, 42.895296], [-95.150749, 42.895184], [-95.150639, 42.895019], [-95.151019, 42.894883]]},
]
import math, sys
from pathlib import Path
REF="12000030"; NAME='Sioux Theatre'; GERS="e2867860-91b6-47dd-9786-5f6234d7dda8"
ANG=24; EAVE=7.6; TOTAL=8.3
WALL=[0.78, 0.68, 0.5, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.22, 0.3, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-95.15039275, 42.89509225)
WKB="01030000000100000009000000c784984baac957c0895fb1868b724540211e8997a7c957c0b16d516683724540699082a790c957c073bc02d193724540ea060abc93c957c0c79bfc169d724540207f69519fc957c0de3eabcc94724540070951bea0c957c0ac1e300f99724540e73922dfa5c957c084f3a9639572454023a0c211a4c957c039268bfb8f724540c784984baac957c0895fb1868b724540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# u along Main St frontage (24 deg), v to rear (NW); theatre offset to NRHP point in merged outline
def front_pts(e=0.0):
    # stage-5 (judge): curvilinear rounded forward corners (r=2.2 m arcs) and a
    # true off-centre RECESSED entrance notch (curved/angled side walls to a
    # back wall at v=-25.8), replacing square corners + protruding bay.
    pts=[(68.9-e,-27.0-e),(76.5,-27.0-e),(77.3,-25.8),(79.7,-25.8),(80.5,-27.0-e),(83.1+e,-27.0-e)]
    for i in range(1,5):  # SE rounded corner
        a=math.radians(-90+18*i); pts.append((83.1+e+(2.2+e)*math.cos(a),-24.8+(2.2+e)*math.sin(a)))
    pts += [(85.3+e,-15.0),(66.7-e,-15.0),(66.7-e,-24.8)]
    for i in range(1,5):  # SW rounded corner
        a=math.radians(180+18*i); pts.append((68.9-e+(2.2+e)*math.cos(a),-24.8+(2.2+e)*math.sin(a)))
    return pts
def massing(s):
    s.prism(front_pts(),0,EAVE,mat="wall")  # broad forward section, 61 ft frontage
    s.box(67.2,84.8,-26.6,-15.2,EAVE-0.2,EAVE,"roof")  # flat roof inside parapet
    s.walls(69.5,82.5,-15.0,8.0,0,7.0,mat="trim")  # auditorium leg: hollow clay tile, not blonde brick (judge)
    s.box(69.5,82.5,-15.0,8.0,6.8,7.0,"roof")
    s.box(76.2,80.8,-28.3,-26.9,3.1,3.45,mat="trim")  # shallow entrance canopy over recess
    s.roof_hip(76.2,80.8,-28.3,-26.9,3.45,4.15,0.7,over=0.15)  # c.1990 hip atop canopy
def openings(s):
    S=((66.7,-27.0),(85.3,-27.0))
    # stage-5: asymmetrical 12-bay primary elevation -- ground and upper bays
    # deliberately offset, denser west of the off-centre entrance (judge)
    for u in (69.9,71.7,73.5,82.0):  # ground storefront/poster bays
        s.win(S,(u-66.7)/18.6,1.5,0.7,2.9)
    for u in (75.2,81.7):  # poster cases flanking the recess
        s.win(S,(u-66.7)/18.6,1.0,1.0,2.6)
    for u in (69.3,71.1,72.9,74.7,82.3,84.0):  # 2-over-2 upper, offset rhythm
        s.win(S,(u-66.7)/18.6,1.1,4.6,6.7)
    # glass-block corner bays on the rounded corners (judge)
    s.win(((66.85,-25.6),(68.2,-26.85)),0.5,1.3,0.7,6.7)
    s.win(((83.8,-26.85),(85.15,-25.6)),0.5,1.3,0.7,6.7)
    # recessed entrance: doors on the recess back wall, curved ticket/
    # concession windows on its angled side walls
    s.win(((77.3,-25.8),(79.7,-25.8)),0.5,2.0,0.1,2.9,kind="door")
    s.win(((76.5,-27.0),(77.3,-25.8)),0.5,0.8,1.0,2.6)  # concession window
    s.win(((79.7,-25.8),(80.5,-27.0)),0.5,0.8,1.0,2.6)  # ticket window
    for seg in (((66.7,-15.0),(66.7,-27.0)),((85.3,-27.0),(85.3,-15.0))):
        for t in (0.3,0.65):
            s.win(seg,t,1.1,4.6,6.7); s.win(seg,t,1.2,0.7,2.9)
    N=((82.5,8.0),(69.5,8.0))
    for t in (0.18,0.82): s.win(N,t,1.0,0.1,2.4,kind="door")  # stage exits
def refinement(s):
    s.prism(front_pts(0.09),3.85,4.1,mat="trim")  # stretcher course, follows rounded corners/recess
    s.prism(front_pts(0.12),EAVE,8.3,mat="wall")  # parapet
    s.prism(front_pts(0.2),8.3,8.5,mat="trim")  # cast-stone coping
    s.band(69.5,82.5,-15.0,8.0,7.0,7.45,mat="roof",off=0.1)  # clay-tile rear parapet band

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 held pending re-judge; rounded curvilinear forward corners with glass-block corner bays, true recessed off-centre entrance with curved ticket/concession walls + poster cases, asymmetrical 12-bay front, clay-tile rear differentiated; merged-footprint placement still unverified.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
