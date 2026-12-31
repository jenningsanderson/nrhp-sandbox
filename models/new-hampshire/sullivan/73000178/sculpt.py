#!/usr/bin/env python3
"""Sullivan County Courthouse (73000178), Court Sq., Newport.
Evidence: 1825-26 brick Federal rectangular 2.5-storey, rectangular two-storey wing with bell tower centered on long facade, high gable roof plain boxed cornice with returns, low-gabled bell-tower wing, recessed fan architrave door with sidelights, flat Palladian window. Photo: gabled front wing + open belfry cupola left, long brick block right with regular sash, end chimney.
MATCH: confident score46.9 dist6.7m name 'The Old Courthouse' 229.5m2; Newport Opera House 697.8m2 at 20.8m rejected by name/size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 27.9deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="73000178"; NAME="Sullivan County Courthouse"; GERS="ab7f5d08-8a2b-46ff-aa86-aa89de38a6a1"
ANG=27.9; EAVE=7.0; TOTAL=15.2
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-72.172078813,43.364536125)
FOOTPRINTS=[{'gersId': 'ab7f5d08-8a2b-46ff-aa86-aa89de38a6a1', 'version': 3, 'outline': [[-72.1721102, 43.3645378], [-72.1721629, 43.3645198], [-72.1721482, 43.3644972], [-72.1721001, 43.3645137], [-72.1720681, 43.3644642], [-72.1719072, 43.3645193], [-72.1719887, 43.3646453], [-72.1721451, 43.3645917], [-72.1721102, 43.3645378]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b71380da030b52c0f193b42ca9ae454069458ab7040b52c04adfb595a8ae45402d44e279040b52c0e6bd20d8a7ae4540da4823b0030b52c0d4388a62a8ae4540d58beb29030b52c00ac84dc3a6ae45409b7c0e87000b52c062218491a8ae45400572e4dc010b52c0ef117bb2acae4540aaaae16c040b52c04ff2d9f0aaae4540b71380da030b52c0f193b42ca9ae4540",-72.172078813,43.364536125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9,9,-6,6,0,EAVE)
    s.roof_gable(-9,9,-6,6,EAVE,10.2,axis='u',over=0.35)
    # stage5: bell-tower wing centred on long facade (was at end); north 2-storey wing added behind
    s.walls(-2.5,2.5,6,8.2,0,6.4)
    s.roof_gable(-2.5,2.5,5.4,8.2,6.4,8.6,axis='v',over=0.3)
    s.walls(-3,3,-8.4,-6,0,6.4)
    s.roof_gable(-3,3,-8.4,-5.4,6.4,8.4,axis='v',over=0.3)
    s.walls(-1.4,1.4,5.6,8.0,8.2,11.4,mat='trim')
    # stage5: open belfry (corner columns + arches) with domed cap, not solid pyramid
    for u,v in ((-1.1,6.0),(1.1,6.0),(-1.1,7.6),(1.1,7.6)): s.column(u,v,11.4,13.4,0.14)
    s.box(-1.45,1.45,5.55,8.05,13.4,13.65,mat='trim')
    s.cone(0,6.8,1.55,13.65,TOTAL,mat='roof',seg=12)
    F=((-9,6),(9,6)); W=((-2.5,8.2),(2.5,8.2)); Bk=((9,-6),(-9,-6))
    s.win(W,0.5,1.5,0.3,3.2,'door'); s.win(W,0.5,1.7,4.0,5.9,'arch')  # Palladian over door
    for t in (0.16,0.84): s.win(W,t,0.65,4.1,5.7)
    for seg in (((-1.1,7.6),(1.1,7.6)),((-1.1,6.0),(-1.1,7.6)),((1.1,7.6),(1.1,6.0))):
        s.win(seg,0.5,1.0,11.6,13.2,'arch')
    for t in (0.25,0.5,0.75):
        s.win(((3,-8.4),(-3,-8.4)),t,0.95,1.2,3.4); s.win(((3,-8.4),(-3,-8.4)),t,0.95,4.1,6.0)
    for t in (0.18,0.42,0.66,0.9):
        s.win(F,t,1.0,1.2,3.4); s.win(F,t,1.0,4.1,6.2); s.win(Bk,t,1.0,1.2,3.4); s.win(Bk,t,1.0,4.1,6.2)
    for seg in (((9,6),(9,-6)),((-9,-6),(-9,6))):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.2,3.4); s.win(seg,t,1.0,4.1,6.2)
    s.band(-9,9,-6,6,6.6,7.0,mat='trim',off=0.1)
    s.band(-1.4,1.4,5.6,8.0,11.1,11.45,mat='trim',off=0.12)
    s.chimney(8,0,9.2,11.2,0.9)
    s.steps(W,0.5,w=2.6,top=0.3,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 15.2m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
