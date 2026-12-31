#!/usr/bin/env python3
"""Reynolds House (100005433), Barre, Washington County, VT.
Evidence: Nomination Text/Photos PDFs are placeholders (not digitized); substitute: VT SHPO nomination summary via web search 2026-12-30.
Evidence: 1898 2.5-story 5x3-bay Late Victorian/Second Empire house, shingled mansard roof, weatherboard/shingle walls, granite foundation, attached gable-roofed carriage barn via ell.
Evidence: Round turret at northwest corner, single-story porch with turned balustrade across main facade and ell, rounded projecting bay.
Match: confident (point-in-footprint, named 'Reynolds House Bed & Breakfast', score 106.7). Chosen 3af99d33-8c97-4cdb-8f46-ad3c465eeeb7 score 106.7 dist 0.0m.
Footprint problem: footprint merges house, ell and carriage barn; modelled as main mansard block + ell/barn block; colours inferred, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -54.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="100005433"; NAME='Reynolds House'; GERS="3af99d33-8c97-4cdb-8f46-ad3c465eeeb7"
ANG=-54.3; EAVE=7.0; TOTAL=9.8
WALL=[0.82, 0.76, 0.66]; ROOF=[0.34, 0.3, 0.28]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="shingle"
ANCHOR=(-72.49907470000001, 44.191520233333335)
FOOTPRINTS=[
 {'gersId': '3af99d33-8c97-4cdb-8f46-ad3c465eeeb7', 'version': 2, 'outline': [[-72.4990302, 44.1914863], [-72.4992028, 44.1916599], [-72.4993095, 44.1916054], [-72.4990765, 44.1913709], [-72.4988844, 44.191469], [-72.4989448, 44.1915299], [-72.4990302, 44.1914863]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d92d5d1cf01f52c0e710829f8218464096044df0f21f52c0313ac54f881846404145d5aff41f52c0565e978686184640f06c8fdef01f52c0fb7376d77e184640039fd5b8ed1f52c05299620e8218464098a02bb6ee1f52c0635a400d84184640d92d5d1cf01f52c0e710829f82184640",-72.49907470000001,44.191520233333335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-18.5,5,-9.7,0.7,0,7.0)
    s.roof_hip(-18.5,5,-9.7,0.7,7.0,8.55,3.3)
    s.walls(5,13.5,-9.7,9,0,5.2)
    s.roof_gable(5,13.5,-9.7,9,5.2,7.6,axis='v')
    # stage-2 identity/openings
    W(((-18.5,-9.7),(5,-9.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,1.0,3.0)
    W(((5,0.7),(-18.5,0.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,1.0,3.0)
    W(((-18.5,0.7),(-18.5,-9.7)),[0.167, 0.5, 0.833],1.3,1.0,3.0)
    W(((5,-9.7),(5,0.7)),[0.167, 0.5, 0.833],1.3,1.0,3.0)
    W(((-18.5,-9.7),(5,-9.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,4.2,6.4)
    W(((5,0.7),(-18.5,0.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.3,4.2,6.4)
    W(((-18.5,0.7),(-18.5,-9.7)),[0.167, 0.5, 0.833],1.3,4.2,6.4)
    W(((5,-9.7),(5,0.7)),[0.167, 0.5, 0.833],1.3,4.2,6.4)
    W(((5,-9.7),(13.5,-9.7)),[0.167, 0.5, 0.833],1.3,1.0,2.9)
    W(((13.5,9),(5,9)),[0.167, 0.5, 0.833],1.3,1.0,2.9)
    W(((5,9),(5,-9.7)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,2.9)
    W(((13.5,-9.7),(13.5,9)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,2.9)
    W(((5,-9.7),(13.5,-9.7)),[0.167, 0.5, 0.833],1.3,3.8,5.0)
    W(((13.5,9),(5,9)),[0.167, 0.5, 0.833],1.3,3.8,5.0)
    W(((5,9),(5,-9.7)),[0.125, 0.375, 0.625, 0.875],1.3,3.8,5.0)
    W(((13.5,-9.7),(13.5,9)),[0.125, 0.375, 0.625, 0.875],1.3,3.8,5.0)
    s.win(((-18.5,-9.7),(5,-9.7)),0.45,1.25,0.25,2.85,'door')
    s.cyl(-17.5,-8.5,2.2,0,9.6,mat='wall',seg=14); s.cone(-17.5,-8.5,2.6,9.6,12.0,mat='roof',seg=14)
    BX(-18,4,-11.2,-9.7,3.1,3.4,mat='roof')
    for u in (-17,-12,-7,-2,3): s.column(u,-11.0,0,3.1,r=0.11)
    for u in (-14,-8,-2): s.dormer(u,-9.35,'S',7.35,w=1.35,h=1.55,depth=1.5)
    # stage-3 materials/refinement
    s.band(-18.5,5,-9.7,0.7,6.6,7.0,mat='trim',off=0.1); s.chimney(-6,-4.5,9.3,11.0,w=0.8,mat='wall')
    # stage-5 judge fix: true mansard frustum + cap, porch balustrade,
    # rounded projecting bay, carriage-barn doors/ell division
    _a=[(-18.75,-9.95),(5.25,-9.95),(5.25,0.95),(-18.75,0.95)]
    _b=[(-16.6,-7.8),(3.1,-7.8),(3.1,-1.2),(-16.6,-1.2)]
    for _k in range(4):
        s.B.roof_quad('roof',(s.T(*_a[_k]),6.9),(s.T(*_a[(_k+1)%4]),6.9),
                      (s.T(*_b[(_k+1)%4]),9.65),(s.T(*_b[_k]),9.65))
    BX(-16.6,3.1,-7.8,-1.2,9.55,9.85,mat='roof')
    BX(-18.2,4.2,-11.35,-9.55,0,0.34,mat='trim')
    s.rail(((-18,-11.18),(4,-11.18)),0.36,1.08,n=40)
    s.cyl(3.6,-9.9,1.95,0,6.55,mat='wall',seg=14)
    s.cone(3.6,-9.9,2.25,6.55,7.75,mat='roof',seg=14)
    for _da in (-0.7,0,0.7):
        import math as _m
        _cx,_cy=3.6+1.95*_m.sin(_da),-9.9-1.95*_m.cos(_da)
        s.win(((_cx-0.55,_cy),(_cx+0.55,_cy)),0.5,1.0,1.05,2.95)
        s.win(((_cx-0.55,_cy),(_cx+0.55,_cy)),0.5,1.0,4.25,6.05)
    for t in (0.3,0.72): s.win(((5,-9.7),(13.5,-9.7)),t,2.7,0.15,3.5,'door')
    s.win(((5,-9.7),(13.5,-9.7)),0.5,1.25,3.85,5.0)
    s.seg((5.05,-9.7),(5.05,9),0,5.2,'trim',off=0.1)
    s.band(5,13.5,-9.7,9,0,0.55,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/mansard top 9.8m from 2.5 stories; turret cone to 12m; Overture height 6.3m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
