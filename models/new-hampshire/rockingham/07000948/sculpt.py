#!/usr/bin/env python3
"""Smyth Public Library (07000948), 194 High St., Candia.
Evidence: NPS nomination Section 7 + photos as noted. 1932 Smyth Public Library: main block parallel High St 1-story gable brick Flemish bond on high grooved-concrete basement (exposed south), center north small 1-story gable wooden entrance pavilion rusticated boards Doric pilasters triglyphs 8-panel door curved transom date/title gable granite steps, center rear south gable wing 2 levels brick over concrete, all slate roofs copper ridges/gutters box cornices modillions north, main windows 6/9 curved upper sash segmental brick arches limestone keystones (north 4 side bays, gable ends 2 each, south 4), rear wing 6/6 shorter, chimneys both main ridge ends (west false). Photo viewed.
MATCH: Top 8f17a5ca score47.2 dist7.9m area115.4 name 'Frederick Smyth Library' - confident; footprint = main+rear wing, pavilion protrudes beyond outline. Others >148m rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -11deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000948"; NAME='Smyth Public Library'; GERS="8f17a5ca-3078-4d03-8c46-1d6d0b0c6fe2"
ANG=-11; EAVE=5.6; TOTAL=8.6
WALL=[0.38, 0.18, 0.13, 1]; ROOF=[0.09, 0.10, 0.12, 1]; ACCENT=[0.035, 0.05, 0.07, 1]; TEXTURE="brick"
ANCHOR=(-71.302315, 43.0633009625)
FOOTPRINTS=[
 {'gersId': '8f17a5ca-3078-4d03-8c46-1d6d0b0c6fe2', 'version': 2, 'outline': [[-71.3022158, 43.0633445], [-71.3023808, 43.063368], [-71.3023963, 43.0633101], [-71.3023477, 43.0633032], [-71.3023612, 43.0632528], [-71.3023007, 43.0632442], [-71.3022867, 43.0632964], [-71.3022308, 43.0632885], [-71.3022158, 43.0633445]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006855f08057d351c0d4f02dac1b8845400dbcff345ad351c074ce4f711c8845409cbb02765ad351c0d5809c8b1a88454055e12aaa59d351c0b7ddba511a8845401465cae259d351c0b2b0f1aa18884540b50309e558d351c0b254cd621888454002a150aa58d351c02efaaf181a8845400376dabf57d351c040db6ad6198845406855f08057d351c0d4f02dac1b884540",-71.302315,43.0633009625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.7,7.0,-0.2,6.3,0,5.6); s.roof_gable(-6.7,7.0,-0.2,6.3,5.6,8.6,axis='u',over=0.35)
    s.walls(-2.7,2.4,-5.9,-0.2,0,4.9); s.roof_gable(-2.7,2.4,-5.9,-0.2,4.9,7.4,axis='v',over=0.3)
    s.walls(-1.6,1.6,6.3,8.1,0,4.3,mat='trim'); s.roof_gable(-1.6,1.6,6.3,8.1,4.3,6.3,axis='v',over=0.25,gable='trim')  # white rusticated pavilion
    for u in (-5.2,-3.2,3.4,5.6):
        s.win(((-6.7,6.3),(7.0,6.3)),(u+6.7)/13.7,1.05,2.5,4.9,'arch')
        s.win(((-6.7,-0.2),(7.0,-0.2)),(u+6.7)/13.7,1.05,2.5,4.9,'arch')
    for uend in (-6.7,7.0):
        for t in (0.32,0.68): s.win(((uend,-0.2),(uend,6.3)),t,1.0,2.5,4.9,'arch')
    s.win(((-1.6,8.1),(1.6,8.1)),0.5,1.25,0.9,3.4,'door')
    for v in (-5.9,):
        s.win(((-2.7,v),(2.4,v)),0.5,0.95,2.7,4.4,'arch'); s.win(((-2.7,v),(2.4,v)),0.5,0.95,0.7,2.1)
    for u in (-2.7,2.4):
        for t in (0.35,0.75): s.win(((u,-5.9),(u,-0.2)),t,0.9,2.7,4.4,'arch')
    s.chimney(-6.55,3.05,7.6,9.7,1.0,mat='wall'); s.chimney(6.85,3.05,7.6,9.7,1.0,mat='wall')
    s.band(-6.7,7.0,-0.2,6.3,0,1.7,mat='trim',off=0.07)  # grooved-concrete basement
    s.band(-2.7,2.4,-5.9,-0.2,0,1.9,mat='trim',off=0.07)
    for h in (0.42,0.84,1.26):  # basement grooves
        s.band(-6.7,7.0,-0.2,6.3,h,h+0.07,mat='roof',off=0.085)
        s.band(-2.7,2.4,-5.9,-0.2,h,h+0.07,mat='roof',off=0.085)
    for u in (-1.45,1.45):  # Doric pilasters on pavilion front
        s.box(u-0.17,u+0.17,8.08,8.24,0.9,3.85,mat='trim')
        s.box(u-0.23,u+0.23,8.08,8.26,3.65,3.88,mat='trim')
    s.box(-1.75,1.75,8.05,8.22,3.88,4.28,mat='trim')  # frieze
    for u in (-1.35,-0.68,0.0,0.68,1.35):  # triglyph slots
        s.box(u-0.10,u+0.10,8.20,8.27,3.94,4.22,mat='roof')
    s.box(-0.95,0.95,8.02,8.16,4.55,5.40,mat='trim')  # date/title panel in gable (lettering not modelled)
    s.box(-0.75,0.75,8.16,8.20,4.85,5.02,mat='roof')
    s.steps(((-1.6,8.1),(1.6,8.1)),0.5,w=3.0,top=0.9,n=4)
    s.brackets(((-6.7,6.65),(7.0,6.65)),5.55,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 8.6m main block from 1-story+basement form/photo; pavilion beyond footprint outline flagged.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
