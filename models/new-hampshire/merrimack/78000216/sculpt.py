#!/usr/bin/env python3
"""Eagle Hotel (78000216), 110 N. Main St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
Eagle Hotel: 4.5-story brick rebuilt, Moorish-arched central balconies 2nd/3rd stories, granite window cornices, flat-roofed 5th floor added (paired narrow sashes), decorative cornice, storefronts/awnings ground floor, 1-2 story SE appendages. Photo 1 viewed: 5-story ~13-bay painted-white facade, arched central entries, EAGLE HOTEL lettering (not modelled).
MATCH: Top d3f81250 score115 point-in-footprint name-sim 1.00 Eagle Hotel; confident. REJECTED Eagle Stable candidate.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -78deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000216"; NAME="Eagle Hotel"; GERS="d3f81250-43d9-4cbe-ac8e-a29c204757df"
ANG=-78; EAVE=16.5; TOTAL=17.2
WALL=[0.88, 0.85, 0.8, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.35, 0.35, 0.35, 1]; TEXTURE="brick"
ANCHOR=(-71.536016339,43.207125872)
FOOTPRINTS=[{'gersId': 'd3f81250-43d9-4cbe-ac8e-a29c204757df', 'version': 1, 'outline': [[-71.5358991, 43.2073461], [-71.5363955, 43.2072686], [-71.5363108, 43.2069676], [-71.5362817, 43.2069703], [-71.5361584, 43.2069918], [-71.5360967, 43.207002], [-71.5361162, 43.2070993], [-71.5360739, 43.2071065], [-71.5360739, 43.2070709], [-71.5360153, 43.2070495], [-71.5359632, 43.2070566], [-71.5359176, 43.2071017], [-71.5359241, 43.2071255], [-71.5358589, 43.2071373], [-71.535872, 43.2071753], [-71.535758, 43.2072062], [-71.5357666, 43.2072307], [-71.5358122, 43.2073598], [-71.5358991, 43.2073461]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000002c1dbd2b4ce251c0013a27518a9a45402e8eca4d54e251c06d3e09c7879a4540769f88ea52e251c072aa10ea7d9a45405fbc7a7052e251c025dfb6007e9a4540725e526b50e251c024c511b57e9a4540967f88684fe251c0721aa20a7f9a4540c57652ba4fe251c02343d83a829a45404f2fe7084fe251c0ff243e77829a45404f2fe7084fe251c005ba9b4c819a4540f6e91d134ee251c09a931799809a454002f797384de251c0e2b5a6d4809a4540745655794ce251c01739fa4e829a4540d9a898944ce251c07555a016839a454050b120834be251c010a49c79839a4540e5b512ba4be251c0fe0461b8849a45408124ecdb49e251c0a44396bb859a45408152feff49e251c0149d1b89869a45400ff340bf4ae251c0a7c013c48a9a45402c1dbd2b4ce251c0013a27518a9a4540",-71.536016339,43.207125872)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-21.8,12.3,-27.0,22.3
F=((-21.8,-27.0),(-21.8,22.3))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-21.8,1.4,-27,22.3,0,16.5); s.box(-21.8,1.4,-27,22.3,16.5,17.0,mat='roof')
    s.walls(1.4,12.3,-14.4,7.3,0,7.0); s.box(1.4,12.3,-14.4,7.3,7.0,7.4,mat='roof')
    for i in range(13):
     t=(i+0.5)/13
     s.win(F,t,1.15,4.6,7.0); s.win(F,t,1.15,8.0,10.4); s.win(F,t,1.15,11.4,13.6); s.win(F,t,0.95,14.4,16.0,'arch')
    for t in (0.42,0.5,0.58): s.win(F,t,1.9,0.2,3.6,'arch')
    for t in (0.08,0.2,0.32,0.68,0.8,0.92): s.win(F,t,2.2,0.4,3.4)
    for h in (4.2,7.6,11.0,14.0): s.band(-21.8,1.4,-27,22.3,h,h+0.35,mat='trim',off=0.08)
    s.band(-21.8,1.4,-27,22.3,16.2,16.9,mat='trim',off=0.14)
    for t in (0.46,0.54): s.box(-22.5,-21.8,-27+49.3*t-1.6,-27+49.3*t+1.6,7.0,7.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16.5m/total 17.2m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
