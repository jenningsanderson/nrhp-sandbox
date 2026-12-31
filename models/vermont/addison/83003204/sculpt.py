#!/usr/bin/env python3
"""Waybury Inn (83003204), East Middlebury, Addison County, VT.
Evidence: Waybury Inn c.1810 tavern + c.1867 large north ell: 2.5-story wood-frame clapboard, slate gable roofs, chamfered-post porch spans main south facade and west gable (Sec.7).
Evidence: Main south eaves facade six bays, pedimented east/west gables, 6/6 sash, trapezoidal bay window east, secondary entrance with fluted pilasters/broken pediment.
Evidence: North ell six bays, former ballroom second story, shed vestibule east, 1961 pavilion west. Footprint merges all.
Match: confident (named Waybury Inn, score 41.8, 23.2m). Chosen ed756c34-18e7-48ef-9651-e4db6944610d score 41.8 dist 23.2m.
Footprint problem: merged inn complex footprint 763m2; main+ell partition inferred
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 77.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="83003204"; NAME='Waybury Inn'; GERS="ed756c34-18e7-48ef-9651-e4db6944610d"
ANG=77.3; EAVE=6.8; TOTAL=9.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.09219279166666, 43.97175814166667)
FOOTPRINTS=[
 {'gersId': 'ed756c34-18e7-48ef-9651-e4db6944610d', 'version': 1, 'outline': [[-73.0922393, 43.9719218], [-73.092428, 43.9719521], [-73.092478, 43.971791], [-73.0923203, 43.9717657], [-73.0923065, 43.9718102], [-73.092125, 43.9717811], [-73.0921924, 43.9715636], [-73.0920029, 43.9715332], [-73.0919692, 43.9716422], [-73.0920238, 43.971651], [-73.0919714, 43.97182], [-73.0922567, 43.9718658], [-73.0922393, 43.9719218]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000fb39aa3fe74552c07da2fcee67fc4540054f2157ea4552c0a76329ed68fc45405e66d828eb4552c009c6c1a563fc454071506793e84552c0f16f86d162fc454054ad8559e84552c0a975d14664fc454037894160e54552c07aafb55263fc454025bcf37ae64552c0f5fd2f325cfc4540c7a82160e34552c0377d2c335bfc4540508fc8d2e24552c0ed3488c55efc454009ddcab7e34552c017105a0f5ffc4540b6ca02dce24552c0a3cc069964fc45408f55a588e74552c0ea8c391966fc4540fb39aa3fe74552c07da2fcee67fc4540",-73.09219279166666,43.97175814166667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-16.0,8.0,-16.0,-5.0,0,6.8)  # stage-5: partitions shrunk inside 763m2 footprint
    s.roof_gable(-16.0,8.0,-16.0,-5.0,6.8,9.8,axis='u')
    s.walls(-6.0,8.0,-5.0,15.0,0,6.4)
    s.roof_gable(-6.0,8.0,-5.0,15.0,6.4,9.4,axis='v')
    # stage-2 identity/openings
    W(((-16.0,-16.0),(8.0,-16.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.1,3.2,'rect')
    W(((8.0,-5.0),(-16.0,-5.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.1,3.2,'rect')
    W(((-16.0,-5.0),(-16.0,-16.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((8.0,-16.0),(8.0,-5.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((-16.0,-16.0),(8.0,-16.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.4,6.4,'rect')
    W(((8.0,-5.0),(-16.0,-5.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.4,6.4,'rect')
    W(((-16.0,-5.0),(-16.0,-16.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.4,'rect')
    W(((8.0,-16.0),(8.0,-5.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.4,'rect')
    W(((-6.0,-5.0),(8.0,-5.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((8.0,15.0),(-6.0,15.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2,'rect')
    W(((-6.0,15.0),(-6.0,-5.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.1,3.2,'rect')
    W(((8.0,-5.0),(8.0,15.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.1,3.2,'rect')
    W(((-6.0,-5.0),(8.0,-5.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.0,'rect')
    W(((8.0,15.0),(-6.0,15.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.0,'rect')
    W(((-6.0,15.0),(-6.0,-5.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.4,6.0,'rect')
    W(((8.0,-5.0),(8.0,15.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.4,6.0,'rect')
    s.win(((-16.0,-16.0),(8.0,-16.0)),0.5,1.35,0.2,2.9,'door')
    # stage-5: open chamfered-post porch, enclosed west bays only
    s.box(-16.2,8.2,-17.9,-15.9,3.2,3.55,mat='roof'); s.walls(-16.0,-10.0,-17.7,-16.0,0,3.2,mat='trim')
    for u in (-9,-5,-1,3,7): s.column(u,-17.6,0,3.2,r=0.16)
    # stage-5: trapezoidal bay window (prism, not pyramid)
    s.prism([(8.0,-13.5),(9.6,-12.6),(9.6,-9.4),(8.0,-8.5)],0,3.4,mat='trim',cap='roof')
    # stage-3 materials/refinement
    for u in (-14,6): s.chimney(u,-10.5,9.0,11.0,w=0.9,mat='accent')
    s.chimney(1.0,12.0,8.6,10.6,w=0.9,mat='accent'); s.band(-16.0,8.0,-16.0,-5.0,6.35,6.8,mat='trim',off=0.11)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: bay windows, pedimented gables, porch bays read
    s.win(((9.6,-12.6),(9.6,-9.4)),0.5,1.6,0.9,2.9)
    for seg in [((-16.0,-5.0),(-16.0,-16.0)),((8.0,-16.0),(8.0,-5.0))]:
        POLY(seg,0.5,5.5,[(-.5,6.85),(.5,6.85),(0,9.15)],'trim')
        POLY(seg,0.5,4.6,[(-.5,7.0),(.5,7.0),(0,8.8)],'wall')
    for u in (-13,-11):
        s.win(((-16.0,-17.7),(-10.0,-17.7)),(u+16.0)/6.0,1.0,0.9,2.7)
    s.rail(((-9.5,-17.6),(7.5,-17.6)),0.15,0.95,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 10.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
