#!/usr/bin/env python3
"""Sully County Courthouse (01000414), sully County, South Dakota. Nomination Section 7 read + photos viewed 2026-12-31 (NPS cache). 1912 Neo-Classical Revival 3-story stone courthouse, facade north: rusticated stone 1st story, Bedford stone facing, flat roof, central cupola/clock tower with belfry and dome, portico with pediment (Sully County 1911) on 2 Ionic + 2 Tuscan columns, Palladian window above entry, projecting central bays all elevations, belt course, dentil entablature. MATCH: top candidate 44942f2f (81m2, 12.4x6.6m) rejected - far too small for 3-story courthouse in photos; candidate #2 ef812c78 (331m2, 22x15.5m, 25.9m) chosen as size/orientation-convergent, identity unverified, held. No Mapillary used. Stage-5 fix round; candidate = stage 5, quality pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'ef812c78-c010-4bed-becf-ceafde045851', 'version': 4, 'outline': [[-100.0666489, 44.7059907], [-100.0666492, 44.7059194], [-100.0666277, 44.7059193], [-100.0666281, 44.7058507], [-100.0663706, 44.7058501], [-100.0663699, 44.7059901], [-100.0666489, 44.7059907]]},
]
import math, sys
from pathlib import Path
REF='01000414'; NAME='Sully County Courthouse'
GERS='ef812c78-c010-4bed-becf-ceafde045851'
ANG=0; EAVE=11.0; TOTAL=17.2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE='ashlar'
ANCHOR=(-100.06654906666667, 44.70592005)
WKB='010300000001000000070000001f74bff9430459c0dce33be75d5a46407e9301fb430459c0544e20915b5a46407e20d4a0430459c0bf8e49905b5a4640a89f81a2430459c0ea2dd450595a46409e1a796a3f0459c06db0cb4b595a4640157c89673f0459c05f6633e25d5a46401f74bff9430459c0dce33be75d5a4640'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(3.0,0)
    # Stage 1 massing: main block in footprint x -7.9..14.2, y -7.7..7.8
    s.prism([(-7.4,-7.3),(13.7,-7.3),(13.7,7.4),(-7.4,7.4)],0,EAVE,mat="wall")
    s.prism([(0.2,7.4),(6.1,7.4),(6.1,8.0),(0.2,8.0)],0,EAVE,mat="wall")              # N central projection
    s.prism([(0.2,-8.0),(6.1,-8.0),(6.1,-7.3),(0.2,-7.3)],0,EAVE,mat="wall")          # S projection
    s.prism([(-8.0,-2.6),(-7.4,-2.6),(-7.4,2.6),(-8.0,2.6)],0,EAVE,mat="wall")        # W projection
    s.prism([(13.7,-2.6),(14.3,-2.6),(14.3,2.6),(13.7,2.6)],0,EAVE,mat="wall")        # E projection
    s.box(-7.7,14.0,-7.6,7.7,EAVE,EAVE+0.35,"roof")                                   # flat roof slab
    s.prism([(1.55,-1.55),(4.75,-1.55),(4.75,1.65),(1.55,1.65)],EAVE,13.6,mat="wall")  # belfry below cupola
    s.prism([(1.7,-1.4),(4.6,-1.4),(4.6,1.5),(1.7,1.5)],13.75,15.15,mat="wall")       # clock stage, square
    s.box(1.4,4.9,-1.7,1.8,15.1,15.35,"trim")                                          # cupola cornice under dome
    s.B.g.sphere("roof",[3.15,15.55,-0.05],1.65,y_scale=0.9,segments=24,rings=12)      # dome (not cone spire), clocks clear below
    s.cyl(3.15,0.05,0.09,16.95,17.45,mat="accent",seg=8)                              # finial stem
    s.B.g.sphere("accent",[3.15,17.5,-0.05],0.2,y_scale=1.0,segments=12,rings=8)       # finial ball
    # Stage 2 portico + openings (facade north, +y)
    for u in (0.7,2.2,4.1,5.6): s.column(u,9.15,0.7,9.3,r=0.34,mat="trim")            # Ionic/Tuscan columns
    s.box(0.0,6.3,8.55,9.75,9.3,10.05,"trim")                                         # portico entablature
    s.roof_gable(0.0,6.3,8.55,9.75,10.05,11.35,axis="v",over=0.15,gable="trim")        # pediment
    s.box(0.0,6.3,8.0,9.75,0,0.7,"trim")                                              # portico podium
    s.win(((6.1,8.0),(0.2,8.0)),0.5,1.7,0.7,3.6,"door")                               # main entry
    s.box(0.75,5.55,7.98,8.22,5.25,9.25,"trim")                                        # Palladian surround
    s.win(((6.1,8.22),(0.2,8.22)),0.5,1.9,5.45,9.05,"arch")                           # Palladian centre, keystone arch
    s.win(((6.1,8.22),(0.2,8.22)),0.17,0.95,5.75,8.6,"rect"); s.win(((6.1,8.22),(0.2,8.22)),0.83,0.95,5.75,8.6,"rect")
    N=((13.7,7.4),(-7.4,7.4)); S=((-7.4,-7.3),(13.7,-7.3))
    for seg in (N,S):
        for t in (0.08,0.2,0.8,0.92):
            for z0,z1 in ((1.2,3.2),(4.6,7.0),(7.9,10.1)): s.win(seg,t,1.0,z0,z1,"rect")
    for seg in (((-8.0,2.6),(-8.0,-2.6)),((14.3,-2.6),(14.3,2.6))):
        for t in (0.2,0.5,0.8):
            for z0,z1 in ((1.2,3.2),(4.6,7.0),(7.9,10.1)): s.win(seg,t,1.0,z0,z1,"rect")  # side 5-opening rhythm approx
    for seg in (((4.75,-1.55),(4.75,1.65)),((1.55,1.65),(1.55,-1.55)),((4.75,1.65),(1.55,1.65)),((1.55,-1.55),(4.75,-1.55))):
        s.win(seg,0.5,1.15,11.7,13.3,"arch")                                           # belfry
    for seg in (((4.6,1.5),(1.7,1.5)),((1.7,-1.4),(4.6,-1.4)),((4.6,-1.4),(4.6,1.5)),((1.7,1.5),(1.7,-1.4))):
        s.win(seg,0.5,1.35,13.8,15.15,"disc")                                          # clock faces, all 4 sides
    # Stage 3 refinement: rusticated base, belt, dentil entablature, pilasters, steps
    s.band(-7.4,13.7,-7.3,7.4,0,3.7,mat="trim",off=0.07)
    for z in (0.9,1.8,2.7): s.band(-7.4,13.7,-7.3,7.4,z,z+0.12,mat="accent",off=0.09)
    s.band(-7.4,13.7,-7.3,7.4,3.7,4.05,mat="trim",off=0.1)                            # belt course
    s.band(-7.4,13.7,-7.3,7.4,10.35,11.0,mat="trim",off=0.12)                         # entablature/cornice
    for u in (-7.4,0.2,6.1,13.7):
        s.box(u-0.28,u+0.28,7.35,7.62,4.05,10.35,"trim"); s.box(u-0.28,u+0.28,-7.52,-7.25,4.05,10.35,"trim")
    s.steps(((6.3,9.75),(0.0,9.75)),0.5,w=3.4,top=0.7,n=4)
    s.box(1.35,4.95,-1.75,1.85,13.45,13.75,"trim")
    for z0,z1 in ((4.6,7.0),(7.9,10.1)):  # rear projection: pair centre + flanks
        for tt in (0.18,0.42,0.58,0.82): s.win(((0.2,-8.0),(6.1,-8.0)),tt,0.95,z0,z1,"rect")
    for seg in (((13.7,7.4),(13.7,2.6)),((13.7,-2.6),(13.7,-7.3)),((-7.4,-7.3),(-7.4,-2.6)),((-7.4,2.6),(-7.4,7.4))):
        for z0,z1 in ((1.2,3.2),(4.6,7.0),(7.9,10.1)): s.win(seg,0.5,1.0,z0,z1,"rect")  # side flank openings
    # Parapet balustrade around the flat roof (Section 7 / photos).
    for bx in ((-7.55,13.85,7.25,7.55),(-7.55,13.85,-7.45,-7.15),(-7.55,-7.25,-7.45,7.55),(13.55,13.85,-7.45,7.55)):
        s.box(bx[0],bx[1],bx[2],bx[3],EAVE+0.3,EAVE+0.5,"trim")  # parapet coping, perimeter only
    s.rail(((-7.35,7.3),(13.65,7.3)),EAVE+0.5,EAVE+1.15,n=26)
    s.rail(((13.65,-7.2),(-7.35,-7.2)),EAVE+0.5,EAVE+1.15,n=26)
    s.rail(((-7.35,-7.2),(-7.35,7.3)),EAVE+0.5,EAVE+1.15,n=18)
    s.rail(((13.65,7.3),(13.65,-7.2)),EAVE+0.5,EAVE+1.15,n=18)
    # Belt/entablature continued across projecting central bay faces.
    for seg in (((6.1,8.0),(0.2,8.0)),((0.2,-8.0),(6.1,-8.0)),((14.3,-2.6),(14.3,2.6)),((-8.0,2.6),(-8.0,-2.6))):
        s.seg(seg[0],seg[1],3.7,4.05,"trim",0.1); s.seg(seg[0],seg[1],10.35,11.0,"trim",0.12)
        s.seg(seg[0],seg[1],0,3.7,"trim",0.07)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"stage":5,"heldReason":'stage-5 fix: cone replaced by domed clock cupola over belfry with clocks on 4 sides, parapet balustrade added, Palladian window legible behind portico; candidate #2 identity/footprint still unverified, quality pending re-judge',"footprintProblem":'wrong-shape'}))
