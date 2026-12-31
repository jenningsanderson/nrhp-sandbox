#!/usr/bin/env python3
"""Foster, Reuben, House and Cleaves, Perley, House (82001690), 64 and 62 N. State St. Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Pair of c.1848/c.1850 two-story Greek Revival temple-plan houses, mirror images: gable roofs, west pedimented tristyle Doric porticos with second-floor porches/balustrades halfway up columns, flushboard 3-bay facades, clapboard sides, 6/6 (Foster) / 2/2 (Cleaves) sash, entrances Foster south bay / Cleaves north bay, side gable wings toward each other (Foster wing south with c.1870 two-story bay, Cleaves wing north, paired sash), Cleaves bracketed ogee cornice + arched attic windows + heavy south window caps, rear sheds/stables east. Photo viewed: both houses from Court/N State.
MATCH: Chosen BOTH top candidates as the two listed houses: Foster 64N 1ed6f751 v2 score37.5 dist2.5m 213m2 (north) + Cleaves 62N eddb9f73 v2 score33.0 dist7.0m 235.5m2 (south); confident pair, mirror L footprints converge with text. Rejected 3934d9ff 1280m2 279m away. Anchor=Foster ring vertex-mean; Cleaves built with own sculptor in same frame and merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 23.5deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82001690'; NAME='Foster, Reuben, House and Cleaves, Perley, House'; GERS='1ed6f751-2f78-47b0-8a36-182952e3e873'
ANG=23.5; EAVE=7.4; TOTAL=10.4
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-71.54022235, 43.2100297625)
FOOTPRINTS=[
 {'gersId': '1ed6f751-2f78-47b0-8a36-182952e3e873', 'version': 2, 'outline': [[-71.5402308, 43.2100948], [-71.5403617, 43.2100543], [-71.5403244, 43.2099904], [-71.5402966, 43.20997], [-71.5402687, 43.2099616], [-71.5400322, 43.2100348], [-71.5400629, 43.2100876], [-71.5402015, 43.2100446], [-71.5402308, 43.2100948]]},
 {'gersId': 'eddb9f73-9e6d-46d8-aa08-7749a43dfd38', 'version': 2, 'outline': [[-71.5402132, 43.2098799], [-71.5402595, 43.2098648], [-71.5402206, 43.2098018], [-71.5400314, 43.2098638], [-71.5400634, 43.2099155], [-71.539968, 43.2099468], [-71.5399983, 43.2099959], [-71.5402365, 43.2099179], [-71.5402132, 43.2098799]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000af92342493e251c0a387eb62e49a4540b4603d4995e251c02d712e0fe39a4540c6cecaac94e251c0ab3c26f7e09a4540f6c8303894e251c01092054ce09a45405b632bc393e251c03ab58e05e09a45405d7237e38fe251c0ce829a6be29a45401b52fb6390e251c0c7a58526e49a454002f04fa992e251c0c8d9cfbde29a4540af92342493e251c0a387eb62e49a4540',-71.54022235,43.2100297625)
PTS2=footprint_from_wkb('0103000000010000000900000085b762da92e251c03b4b3558dd9a45409df6949c93e251c0714a8ad9dc9a454008686cf992e251c02bd20ec9da9a45400a74dcdf8fe251c0a1ce26d1dc9a45400f31146690e251c035b6d782de9a4540bd38f1d58ee251c02ef36789df9a4540519907558fe251c0a5654925e19a4540c1e61c3c93e251c029acf996de9a454085b762da92e251c03b4b3558dd9a4540',-71.54022235,43.2100297625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); t=UVSculptor(PTS2,T,_th)
    s.walls(-7.4,2.2,-0.7,7.0,0,7.4); s.roof_gable(-9.3,2.2,-0.7,7.0,7.4,10.4,axis='u',over=0.3)
    s.walls(-5.0,10.5,-5.6,0.8,0,6.6); s.roof_gable(-5.0,10.5,-5.6,0.8,6.6,9.2,axis='u',over=0.3)
    s.walls(10.5,14.4,-5.6,0.7,0,3.4); s.roof_shed_u(10.5,14.4,-5.6,0.7,4.4,3.4,over=0.2)
    t.walls(-8.1,6.9,-23.2,-15.5,0,7.4); t.roof_gable(-10.0,6.9,-23.2,-15.5,7.4,10.4,axis='u',over=0.3)
    t.walls(-4.0,11.5,-16.7,-10.7,0,6.6); t.roof_gable(-4.0,11.5,-16.7,-10.7,6.6,9.2,axis='u',over=0.3)
    t.walls(11.5,15.3,-16.6,-10.7,0,3.4); t.roof_shed_u(11.5,15.3,-16.6,-10.7,4.4,3.4,over=0.2)
    FF=((-7.4,-0.7),(-7.4,7.0)); CF=((-8.1,-23.2),(-8.1,-15.5))
    s.win(FF,0.16,1.25,0.25,3.3,'door')
    for tt in (0.5,0.84): s.win(FF,tt,1.15,0.9,3.2); s.win(FF,tt,1.15,4.3,6.6)
    s.win(FF,0.16,1.15,4.3,6.6,'door')
    t.win(CF,0.84,1.25,0.25,3.3,'door')
    for tt in (0.16,0.5): t.win(CF,tt,1.15,0.9,3.2); t.win(CF,tt,1.15,4.3,6.6)
    t.win(CF,0.84,1.15,4.3,6.6,'door')
    for tt in (0.2,0.45,0.7,0.9):
     s.win(((-7.4,7.0),(2.2,7.0)),tt,1.05,0.9,3.1); s.win(((-7.4,7.0),(2.2,7.0)),tt,1.05,4.3,6.5)
     t.win(((6.9,-23.2),(-8.1,-23.2)),tt,1.05,0.9,3.1); t.win(((6.9,-23.2),(-8.1,-23.2)),tt,1.05,4.3,6.5)
    for tt in (0.25,0.5,0.75):
     s.win(((-5.0,-5.6),(-5.0,0.8)),tt,1.0,0.9,3.0); s.win(((-5.0,-5.6),(-5.0,0.8)),tt,1.0,4.0,6.1)
     t.win(((-4.0,-16.7),(-4.0,-10.7)),tt,1.0,0.9,3.0); t.win(((-4.0,-16.7),(-4.0,-10.7)),tt,1.0,4.0,6.1)
    s.win(((-9.3,-0.7),(-9.3,7.0)),0.5,0.8,8.2,9.7); t.win(((-10.0,-23.2),(-10.0,-15.5)),0.5,0.85,8.1,9.8,'arch')
    for vv in (0.1,3.15,6.2): s.column(-9.0,vv,0.25,7.4,0.24)
    for vv in (-22.4,-19.35,-16.3): t.column(-9.7,vv,0.25,7.4,0.24)
    s.box(-9.35,-7.35,-0.75,7.05,3.55,3.8,mat='trim'); t.box(-10.05,-8.05,-23.25,-15.45,3.55,3.8,mat='trim')
    s.rail(((-9.25,-0.6),(-9.25,6.9)),3.8,4.65,n=15); t.rail(((-9.95,-23.1),(-9.95,-15.6)),3.8,4.65,n=15)
    s.band(-7.4,2.2,-0.7,7.0,6.95,7.4,mat='trim',off=0.1); t.band(-8.1,6.9,-23.2,-15.5,6.9,7.4,mat='trim',off=0.14)
    t.brackets(((6.9,-23.45),(-8.1,-23.45)),6.9,n=14)
    s.walls(-5.7,-5.0,-4.6,-1.2,0.7,6.2); s.box(-5.85,-4.9,-4.8,-1.0,6.2,6.45,mat='trim')
    s.chimney(0.5,3.15,9.6,11.4,0.85,mat='accent'); t.chimney(4.5,-19.35,9.6,11.4,0.85,mat='accent')
    s.steps(((-9.3,-0.7),(-9.3,7.0)),0.16,w=2.2,top=0.3,n=2); t.steps(((-10.0,-23.2),(-10.0,-15.5)),0.84,w=2.2,top=0.3,n=2)
    for mat,b in t.B.g.materials.items():
        bb=s.B.g._bucket(mat); base=len(bb['positions'])//3
        bb['positions']+=b['positions']; bb['normals']+=b['normals']; bb['uvs']+=b['uvs']
        bb['indices']+=[i+base for i in b['indices']]
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.4m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
