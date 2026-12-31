#!/usr/bin/env python3
"""Jones-Pestle Farmstead (15000582), Waitsfield, Washington County, VT.
Evidence: c.1840 1.5-story eaves-front 2x3-bay Classic Cottage farmhouse, main block 44x24ft, 16x16ft ell at rear northeast corner, fieldstone foundation, narrow clapboards, asphalt shingle roof (Section 7).
Evidence: Front southwest facade 3 bays, entry slightly off-centre with Greek Revival surround, paired windows in outer bays; narrow brick chimneys at ridge near each gable end; 1/1 sash replacing 12/8.
Evidence: Farmstead barns are separate footprints, not modelled. Photos PDF placeholder; text only.
Match: confident (point-in-footprint + polygon overlap, score 120). Chosen 2ae714a5-e3c3-4dd5-aa5a-c42c55510f4b score 120.0 dist 0.0m.
Footprint problem: footprint includes ell; main block/ell partition approximate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -32.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="15000582"; NAME='Jones-Pestle Farmstead'; GERS="2ae714a5-e3c3-4dd5-aa5a-c42c55510f4b"
ANG=-32.2; EAVE=4.4; TOTAL=7.4
WALL=[0.93, 0.91, 0.86]; ROOF=[0.38, 0.38, 0.4]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.81971974285715, 44.1860014)
FOOTPRINTS=[
 {'gersId': '2ae714a5-e3c3-4dd5-aa5a-c42c55510f4b', 'version': 1, 'outline': [[-72.8197961, 44.185925], [-72.8197143, 44.185999], [-72.8196124, 44.1859442], [-72.8195305, 44.1860173], [-72.819729, 44.1861077], [-72.8197834, 44.1860531], [-72.8198725, 44.1859635], [-72.8197961, 44.185925]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000dbb80f8a773452c02041f163cc17464011a4f732763452c05b0bb3d0ce17464059599187743452c0c1f00005cd174640c5e40d30733452c0c0fe356acf1746404ca59f70763452c053848a60d21746407033cb54773452c0e3e88596d0174640f29881ca783452c0f65fe7a6cd174640dbb80f8a773452c02041f163cc174640",-72.81971974285715,44.1860014)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.9,11.8,-0.8,9.5,0,5.15)
    s.roof_gable(-6.9,11.8,-0.8,9.5,5.15,8.15,axis='u')
    s.walls(-8.1,0.5,-10.4,2.1,0,3.15)
    s.roof_gable(-8.1,0.5,-10.4,2.1,3.15,4.95,axis='v')
    # stage-2 identity/openings
    W(((-6.9,-0.8),(11.8,-0.8)),[0.167, 0.5, 0.833],1.3,1.0,2.8)
    W(((11.8,9.5),(-6.9,9.5)),[0.167, 0.5, 0.833],1.3,1.0,2.8)
    W(((-6.9,9.5),(-6.9,-0.8)),[0.25, 0.75],1.3,1.0,2.8)
    W(((11.8,-0.8),(11.8,9.5)),[0.25, 0.75],1.3,1.0,2.8)
    W(((-6.9,-0.8),(11.8,-0.8)),[0.167, 0.5, 0.833],1.3,3.2,4.2)
    W(((11.8,9.5),(-6.9,9.5)),[0.167, 0.5, 0.833],1.3,3.2,4.2)
    W(((-6.9,9.5),(-6.9,-0.8)),[0.25, 0.75],1.3,3.2,4.2)
    W(((11.8,-0.8),(11.8,9.5)),[0.25, 0.75],1.3,3.2,4.2)
    W(((-8.1,-10.4),(0.5,-10.4)),[0.25, 0.75],1.3,1.0,2.7)
    W(((0.5,2.1),(-8.1,2.1)),[0.25, 0.75],1.3,1.0,2.7)
    W(((-8.1,2.1),(-8.1,-10.4)),[0.167, 0.5, 0.833],1.3,1.0,2.7)
    W(((0.5,-10.4),(0.5,2.1)),[0.167, 0.5, 0.833],1.3,1.0,2.7)
    s.win(((-6.9,-0.8),(11.8,-0.8)),0.45,1.25,0.25,2.85,'door')
    s.steps(((-6.9,-0.8),(11.8,-0.8)),0.45,w=1.8,top=0.45,n=2)
    for u in (-5.5,9.5): s.chimney(u,4.3,7.3,8.85,w=0.62,mat='roof')
    # stage-3 materials/refinement
    s.band(-6.9,11.8,-0.8,9.5,4.78,5.15,mat='trim',off=0.08); s.band(-6.9,11.8,-0.8,9.5,0,0.55,mat='roof',off=0.07)
    # stage-5 judge fix: main block raised over lowered ell, three-bay front
    # with Greek Revival entry surround and paired outer windows
    for du in (-1.05,1.05): BX(1.52+du-0.16,1.52+du+0.16,-1.12,-0.72,0,3.25,mat='trim')
    BX(0.15,2.9,-1.16,-0.7,3.25,3.62,mat='trim')
    s.win(((-6.9,-0.8),(11.8,-0.8)),0.45,1.45,0.2,3.15,'door')
    for t in (0.167,0.833):
        for dt in (-0.032,0.032):
            s.win(((-6.9,-0.86),(11.8,-0.86)),t+dt,0.78,1.0,2.85)
            s.win(((-6.9,-0.86),(11.8,-0.86)),t+dt,0.78,3.55,4.85)
    s.band(-8.1,0.5,-10.4,2.1,0,0.5,mat='roof',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.4m from 1.5 stories; Overture height 8.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
