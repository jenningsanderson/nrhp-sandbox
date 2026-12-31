#!/usr/bin/env python3
"""Fox Stand (15000477), Royalton, Windsor County, VT.
Evidence: Brick tavern (Fox Stand), Flemish-bond east front/common-bond elsewhere, granite rubble foundation (Section 7).
Evidence: Segmental-arch door surround with keystone + semicircular fanlight; large brick fireplaces with bread ovens inside.
Evidence: Historic tavern/meeting place on VT14; neighbouring former property buildings separate. Photos in Text PDF.
Match: confident (point-in-footprint, score 90; current name Roma's Butchery). Chosen 6d6dfb2c-4fd4-4a66-bc9c-bd9ca11c977e score 90.0 dist 0.0m.
Footprint problem: footprint T-plan includes ell; stories/bays inferred from photos+footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -71.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="15000477"; NAME='Fox Stand'; GERS="6d6dfb2c-4fd4-4a66-bc9c-bd9ca11c977e"
ANG=-71.0; EAVE=6.2; TOTAL=9.0
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.5646256875, 43.8234099)
FOOTPRINTS=[
 {'gersId': '6d6dfb2c-4fd4-4a66-bc9c-bd9ca11c977e', 'version': 2, 'outline': [[-72.5645386, 43.823523], [-72.5646777, 43.8234886], [-72.5646526, 43.8234358], [-72.5647365, 43.8234151], [-72.5647057, 43.8233502], [-72.5646247, 43.8233702], [-72.5646058, 43.8233306], [-72.5644639, 43.8233657], [-72.5645386, 43.823523]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000019158266212452c07d40a03369e94540f491efad232452c07dd00e1368e945407da6a844232452c084ad235866e94540e1968fa4242452c02bc47eaa65e9454059576023242452c0d913138a63e94540e240a3cf222452c020c0d83164e9454071885d80222452c0e565a8e562e945407391312d202452c0f612190c64e9454019158266212452c07d40a03369e94540",-72.5646256875,43.8234099)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-9.6,8.9,-1.3,10.7,0,6.2)
    s.roof_gable(-9.6,8.9,-1.3,10.7,6.2,9.0,axis='u')
    s.walls(-2.6,3.2,-7.0,-1.3,0,4.4)
    s.roof_gable(-2.6,3.2,-7.0,-1.3,4.4,6.2,axis='v')
    # stage-2 identity/openings
    W(((-9.6,-1.3),(8.9,-1.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((8.9,10.7),(-9.6,10.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-9.6,10.7),(-9.6,-1.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((8.9,-1.3),(8.9,10.7)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-9.6,-1.3),(8.9,-1.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.9)
    W(((8.9,10.7),(-9.6,10.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.9)
    W(((-9.6,10.7),(-9.6,-1.3)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    W(((8.9,-1.3),(8.9,10.7)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    W(((-2.6,-7.0),(3.2,-7.0)),[0.25, 0.75],1.05,1.0,2.8)
    W(((3.2,-1.3),(-2.6,-1.3)),[0.25, 0.75],1.05,1.0,2.8)
    W(((-2.6,-1.3),(-2.6,-7.0)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((3.2,-7.0),(3.2,-1.3)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((-2.6,-7.0),(3.2,-7.0)),[0.25, 0.75],1.05,3.4,4.2)
    W(((3.2,-1.3),(-2.6,-1.3)),[0.25, 0.75],1.05,3.4,4.2)
    W(((-2.6,-1.3),(-2.6,-7.0)),[0.167, 0.5, 0.833],1.05,3.4,4.2)
    W(((3.2,-7.0),(3.2,-1.3)),[0.167, 0.5, 0.833],1.05,3.4,4.2)
    s.win(((8.9,-1.3),(8.9,10.7)),0.5,1.25,0.25,2.85,'door')
    s.win(((8.9,10.7),(8.9,-1.3)),0.5,1.3,0.25,3.4,'arch')
    for u in (-6,0,6): s.chimney(u,4.7,8.4,10.0,w=0.8,mat='wall')
    # stage-3 materials/refinement
    s.band(-9.6,8.9,-1.3,10.7,5.7,6.2,mat='trim',off=0.09)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: fanlight/keystone at segmental-arch door, quoins, ell eave
    s.win(((8.9,-1.3),(8.9,10.7)),0.5,1.25,2.95,3.65,'arch')  # semicircular fanlight
    s.box(8.9,9.18,4.45,4.95,3.55,4.05,mat='trim')  # keystone
    for v in (3.85,5.55): s.box(8.9,9.12,v-0.16,v+0.16,0,3.5,mat='trim')
    for u,v in ((-9.6,-1.3),(8.9,-1.3),(-9.6,10.7),(8.9,10.7)):
        for k in range(6): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0.3+k*1.0,0.78+k*1.0,mat='trim')
    s.band(-2.6,3.2,-7.0,-1.3,4.1,4.4,mat='trim',off=0.08)
    s.box(-2.6,3.2,-1.55,-1.05,4.4,4.75,mat='roof')  # ell/main roof junction flashing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.0m from 2 stories; Overture height 6.5m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
