#!/usr/bin/env python3
"""Fire District No. 2 Firehouse (100005063), Chester, Windsor County, VT.
Evidence: Nomination PDFs placeholders; substitute: VT SHPO nomination summary + Wikipedia 2026-12-30.
Evidence: 1879 Second Empire firehouse, 2.5-story frame, gabled slate roof, clapboard, main block 24.5x40.5ft, vehicle entrance south facade sliding door.
Evidence: Unique dual towers with mansard roofs + molded crowns: taller north hose tower, shorter south belfry tower; meeting hall second story.
Match: confident (named, point-in-footprint, score 115). Chosen eabb6060-926e-4794-95b9-c91441192f57 score 115.0 dist 0.0m.
Footprint problem: tower positions inferred at footprint corners from description, flagged; substitute sources only
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 83.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100005063"; NAME='Fire District No. 2 Firehouse'; GERS="eabb6060-926e-4794-95b9-c91441192f57"
ANG=83.4; EAVE=6.4; TOTAL=9.4
WALL=[0.88, 0.84, 0.76]; ROOF=[0.4, 0.42, 0.46]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.58914419999999, 43.2700914)
FOOTPRINTS=[
 {'gersId': 'eabb6060-926e-4794-95b9-c91441192f57', 'version': 1, 'outline': [[-72.5891159, 43.2701456], [-72.5892201, 43.2701544], [-72.5892392, 43.2700342], [-72.5891324, 43.2700252], [-72.5891254, 43.2700688], [-72.5891042, 43.270067], [-72.5890962, 43.270117], [-72.5891202, 43.270119], [-72.5891159, 43.2701456]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000006e032d13b42552c043948a2194a2454056e938c8b52552c06d6f5c6b94a245405b615518b62552c098e60c7b90a24540e5c06158b42552c0458c8d2f90a245408c8f053bb42552c0c1d54b9d91a24540eb3b1ae2b32552c04a5d328e91a24540aa4c8cc0b32552c0fc8ba03193a245406e1a3625b42552c09d83674293a245406e032d13b42552c043948a2194a24540",-72.58914419999999,43.2700914)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.2,6.2,-1.8,6.9,0,6.4)
    s.roof_gable(-7.2,6.2,-1.8,6.9,6.4,9.4,axis='u')
    # stage-2 identity/openings
    W(((-7.2,-1.8),(6.2,-1.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((6.2,6.9),(-7.2,6.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-7.2,6.9),(-7.2,-1.8)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((6.2,-1.8),(6.2,6.9)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-7.2,-1.8),(6.2,-1.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.0)
    W(((6.2,6.9),(-7.2,6.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.0)
    W(((-7.2,6.9),(-7.2,-1.8)),[0.167, 0.5, 0.833],1.05,4.0,6.0)
    W(((6.2,-1.8),(6.2,6.9)),[0.167, 0.5, 0.833],1.05,4.0,6.0)
    s.win(((-7.2,-1.8),(6.2,-1.8)),0.5,1.25,0.25,2.85,'door')
    s.box(-7.2,-4.2,3.9,6.9,0,12.0,mat='wall'); s.roof_hip(-7.2,-4.2,3.9,6.9,12.0,14.8,1.25)
    s.box(3.2,6.2,-1.8,1.2,0,9.2,mat='wall'); s.roof_hip(3.2,6.2,-1.8,1.2,9.2,11.8,1.25)
    # stage-3 materials/refinement
    s.band(-7.2,6.2,-1.8,6.9,6.0,6.4,mat='trim',off=0.09)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: mansard tower crowns, height distinction, sliding vehicle door
    s.band(-7.2,-4.2,3.9,6.9,11.5,12.0,mat='trim',off=0.16)  # molded crowns
    s.band(3.2,6.2,-1.8,1.2,8.7,9.2,mat='trim',off=0.16)
    s.box(-6.15,-5.25,4.85,5.95,14.55,15.15,mat='trim')  # crown caps
    s.box(4.25,5.15,-0.75,0.15,11.55,12.05,mat='trim')
    for h0 in (2.0,5.4,8.8):
        s.win(((-7.2,3.9),(-4.2,3.9)),0.5,0.95,h0,h0+1.9,'arch')
    for h0 in (4.6,6.9):
        s.win(((3.2,-1.8),(6.2,-1.8)),0.5,0.95,h0,h0+1.7,'arch')
    s.box(-1.3,1.7,-1.98,-1.8,0.1,3.5,mat='trim')  # sliding door panel on south wall
    for h in (0.85,1.6,2.35,3.1): s.box(-1.3,1.7,-2.04,-1.98,h,h+0.09,mat='roof')
    s.box(-1.7,2.1,-2.05,-1.85,3.55,3.8,mat='roof')  # sliding track
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.4m, towers 13.2/11.4m; Overture height 11.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
