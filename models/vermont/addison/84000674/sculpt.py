#!/usr/bin/env python3
"""Stagecoach Inn (84000674), Leicester, Addison County, VT.
Evidence: Stagecoach Inn Leicester: 2.5-story wood 5x2-bay main block 38ft10, simultaneous ell north, carriage barn c.1900 separate; moved Jan 1977 (Sec.7).
Evidence: South facade original two-story recessed porch, four unfluted Doric columns each story, centre entry with pilasters/entablature, pedimented gables.
Evidence: Clapboard, composition gable roofs, 12/8 sash surviving, ell 1.5-story five-by-two bays with dormers and massive central chimney.
Match: reassigned: nearest 9932d63c 59m2 too small (barn/shed); chosen f5559488 L-plan 212.8m2 95m = main+ell. Chosen f5559488-c816-444c-adea-27791afc96a2 score 0.0 dist 95.3m.
Footprint problem: weak match reassessed; L footprint merges main and ell
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="84000674"; NAME='Stagecoach Inn'; GERS="f5559488-c816-444c-adea-27791afc96a2"
ANG=80.6; EAVE=6.8; TOTAL=9.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.10686595, 43.86502228333333)
FOOTPRINTS=[
 {'gersId': 'f5559488-c816-444c-adea-27791afc96a2', 'version': 1, 'outline': [[-73.106744, 43.8650818], [-73.1069265, 43.8651034], [-73.1069419, 43.865036], [-73.1068935, 43.8650303], [-73.106912, 43.864949], [-73.1067778, 43.8649332], [-73.106744, 43.8650818]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d542c9e4d44652c0b2ae1b00bbee4540d9243fe2d74652c047544db5bbee45409dc4d622d84652c06ceee87fb9ee4540eba9d557d74652c048461850b9ee454032e36da5d74652c09dda19a6b6ee454016bc8d72d54652c0c19c8f21b6ee4540d542c9e4d44652c0b2ae1b00bbee4540",-73.10686595,43.86502228333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.6,0.5,-8.6,2.3,0,6.8)
    s.roof_gable(-8.6,0.5,-8.6,2.3,6.8,9.8,axis='v')
    s.walls(0.5,8.1,-8.6,6.3,0,4.6)
    s.roof_gable(0.5,8.1,-8.6,6.3,4.6,7.4,axis='v')
    # stage-2 identity/openings
    W(((-8.6,-8.6),(0.5,-8.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((0.5,2.3),(-8.6,2.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.2,'rect')
    W(((-8.6,2.3),(-8.6,-8.6)),[0.25, 0.75],1.05,1.1,3.2,'rect')
    W(((0.5,-8.6),(0.5,2.3)),[0.25, 0.75],1.05,1.1,3.2,'rect')
    W(((-8.6,-8.6),(0.5,-8.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((0.5,2.3),(-8.6,2.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.4,'rect')
    W(((-8.6,2.3),(-8.6,-8.6)),[0.25, 0.75],1.05,4.4,6.4,'rect')
    W(((0.5,-8.6),(0.5,2.3)),[0.25, 0.75],1.05,4.4,6.4,'rect')
    W(((0.5,-8.6),(8.1,-8.6)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((8.1,6.3),(0.5,6.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((0.5,6.3),(0.5,-8.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((8.1,-8.6),(8.1,6.3)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0,'rect')
    W(((0.5,-8.6),(8.1,-8.6)),[0.167, 0.5, 0.833],1.05,3.7,5.2,'rect')
    W(((8.1,6.3),(0.5,6.3)),[0.167, 0.5, 0.833],1.05,3.7,5.2,'rect')
    W(((0.5,6.3),(0.5,-8.6)),[0.125, 0.375, 0.625, 0.875],1.05,3.7,5.2,'rect')
    W(((8.1,-8.6),(8.1,6.3)),[0.125, 0.375, 0.625, 0.875],1.05,3.7,5.2,'rect')
    s.win(((-8.6,-8.6),(0.5,-8.6)),0.5,1.35,0.2,2.9,'door')
    # stage-5: recessed porch opened (solid slab block removed)
    for u in (-6.0,-4.7,-3.3,-2.0):
        s.column(u,-9.3,0,3.1,r=0.24); s.column(u,-9.3,3.35,6.4,r=0.22)
        s.box(u-0.3,u+0.3,-9.6,-9.0,2.95,3.2,mat='trim'); s.box(u-0.28,u+0.28,-9.58,-9.02,6.2,6.45,mat='trim')
    s.box(-6.7,-1.3,-9.6,-8.5,3.1,3.35,mat='trim'); s.box(-6.7,-1.3,-9.6,-8.5,6.4,6.75,mat='trim')
    # stage-3 materials/refinement
    s.chimney(-4.0,-3.0,8.8,11.2,w=1.5,mat='accent')  # massive central chimney
    for u in (-6.5,-2.0): s.dormer(u,5.8,'N',5.2,w=1.1,h=1.2,depth=1.3)
    s.band(-8.6,0.5,-8.6,2.3,6.35,6.8,mat='trim',off=0.11)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: porch back wall entry, pedimented gables, 12/8 sash bars
    seg=((-8.6,-8.6),(0.5,-8.6))
    s.win(seg,0.5,1.5,0.2,3.0,'door')
    for t in (0.42,0.58): POLY(seg,t,0.4,[(-.5,0.2),(.5,0.2),(.5,3.0),(-.5,3.0)],'trim')
    POLY(seg,0.5,2.6,[(-.5,3.05),(.5,3.05),(.5,3.35),(-.5,3.35)],'trim')
    for gseg in [((-8.6,2.3),(-8.6,-8.6)),((0.5,-8.6),(0.5,2.3))]:
        POLY(gseg,0.5,5.0,[(-.5,6.85),(.5,6.85),(0,9.3)],'trim')
    for t in (0.15,0.85):
        POLY(seg,t,0.09,[(-.5,1.1),(.5,1.1),(.5,3.2),(-.5,3.2)],'trim')
        POLY(seg,t,1.05,[(-.5,2.35),(.5,2.35),(.5,2.48),(-.5,2.48)],'trim')
    s.rail(((-6.5,-9.35),(-1.5,-9.35)),3.35,4.15,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 5.2m ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
