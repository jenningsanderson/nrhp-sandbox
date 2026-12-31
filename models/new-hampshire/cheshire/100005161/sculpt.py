#!/usr/bin/env python3
"""Faulkner & Colony Woolen Mill (100005161), 222 West St., Keene.
Evidence read/seen: NPS Text+Photos NOT digitized (placeholder PNG in cache). Web evidence read: Faulkner & Colony Woolen Mill, main brick mill 1838 enlarged 1859 (120x42ft, four stories+attic in 1885 gazetteer, dye/picker/store houses), later 3-story then +2-story additions, massive brick structure with giant smokestack lettered F&C, Colony Mill Marketplace/apartments conversion. Footprint named Colony Mill.
MATCH: Top candidate 6196e852 score104.5 dist0 point-in-footprint name Colony Mill area4545m2; Silk Mill 238m rejected. Complex footprint modelled as main mill + lower east/south additions inside outline; stack position approximate. Identity: confident (point-in-footprint + name).
Frame: u at 0deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="100005161"; NAME='Faulkner & Colony Woolen Mill'; GERS="6196e852-1bc6-431d-8a94-6e2214fde293"
ANG=0; EAVE=13.0; TOTAL=15.5
WALL=[0.55, 0.33, 0.26, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-72.28681872222222,42.93196614074074)
FOOTPRINTS=[{'gersId': '6196e852-1bc6-431d-8a94-6e2214fde293', 'version': 2, 'outline': [[-72.2866218, 42.9322933], [-72.2876281, 42.9322716], [-72.2876207, 42.9320867], [-72.2872989, 42.9320936], [-72.2872964, 42.9320311], [-72.2872143, 42.9320328], [-72.2872097, 42.9319187], [-72.2869415, 42.9319246], [-72.2869387, 42.9318539], [-72.2870145, 42.9318029], [-72.286989, 42.9317826], [-72.2869162, 42.9317246], [-72.2868899, 42.9317037], [-72.2867177, 42.9318195], [-72.2867193, 42.9318592], [-72.2866656, 42.9318604], [-72.2866118, 42.9318616], [-72.2866025, 42.931628], [-72.2862756, 42.9316351], [-72.2862903, 42.9319987], [-72.2866606, 42.9319907], [-72.2866619, 42.932023], [-72.2866381, 42.9320287], [-72.2866432, 42.9321491], [-72.286211, 42.9321589], [-72.2862161, 42.9322809], [-72.2866121, 42.9322719], [-72.2866218, 42.9322933]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001c0000008654f602581252c0d4e308635577454048bab07f681252c0ab7e00ad54774540c509a760681252c0aec4f29d4e77454050ebec1a631252c0cc67d4d74e7745408c907010631252c06ead8acb4c774540635c16b8611252c05066cdd94c7745400426cba4611252c0f283a91c497745405f97e13f5d1252c040ab274e497745403b1d23345d1252c0359314fd4677454094be10725e1252c0b3e8425145774540f4531c075e1252c0adfdf8a64477454053ecc3d55c1252c079f06ec042774540608374675c1252c0f6871c1142774540cc2b3295591252c0362383dc457745407328e89b591252c0053d8a2947774540d938acba581252c0ff379b334777454074e904d9571252c0f932ac3d47774540eb1c03b2571252c0da0418963f77454023e9e456521252c02127a7d13f7745405fea8c94521252c00f35c0bb4b7745405083b3a5581252c08c56a4784b774540976027ab581252c0560f98874c77454068525447581252c079b768b74c774540bb67b85c581252c077bf65a9507745405930f147511252c071169bfb50774540ad45555d511252c0bd1704fb54774540d30847da571252c06abd84af547745408654f602581252c0d4e3086355774540",-72.28681872222222,42.93196614074074)
T,_th=uv_transform(ANG)
def massing(s):
 # Stage 5: refit/differentiate inside 115x73m complex footprint. Main mill
 # at gazetteer size 120x42ft (37x13m) NW; additions lower/set back by zone.
 s.walls(-64.0,-27.0,20.0,33.0,0,EAVE); s.roof_gable(-64.0,-27.0,20.0,33.0,EAVE,TOTAL,axis="u",over=0.3)
 s.walls(-27.0,-22.0,14.0,24.0,0,15.0); s.roof_hip(-27.0,-22.0,14.0,24.0,15.0,17.2,2.0,over=0.25)  # stair tower
 s.walls(-27.0,15.0,6.0,20.0,0,8.5); s.roof_gable(-27.0,15.0,6.0,20.0,8.5,11.0,axis="u",over=0.3)  # central connector
 s.walls(15.0,48.0,8.0,33.0,0,10.5); s.roof_gable(15.0,48.0,8.0,33.0,10.5,12.8,axis="u",over=0.3)  # east 3-story addition
 s.walls(20.0,44.0,14.0,30.0,10.5,13.0); s.roof_gable(20.0,44.0,14.0,30.0,13.0,14.6,axis="u",over=0.25)  # +2-story setback
 s.walls(18.0,43.0,-35.0,2.0,0,7.0); s.roof_shed_v(18.0,43.0,-35.0,2.0,6.4,7.8,over=0.25)  # dye/picker SE, low
 s.walls(-37.0,-10.0,-11.0,6.0,0,6.0); s.roof_gable(-37.0,-10.0,-11.0,6.0,6.0,7.8,axis="u",over=0.25)  # store house SW
 s.walls(-14.0,8.0,-25.0,-12.0,0,5.2); s.roof_shed_v(-14.0,8.0,-25.0,-12.0,4.7,5.9,over=0.25)  # south-central low
def openings(s):
 # Main mill: 12 regular arched bays x 4 floors (120ft frontage).
 N=((-64.0,33.0),(-27.0,33.0)); S=((-27.0,20.0),(-64.0,20.0))
 for i in range(12):
  t=(i+0.5)/12
  for h0 in (1.2,4.4,7.6,10.6): s.win(N,t,1.5,h0,h0+2.1,'arch'); s.win(S,t,1.5,h0,h0+2.1,'arch')
 s.win(S,0.5,2.4,0.1,3.4,'door')
 # East addition: rectangular sash, 8 bays x 3 floors + setback row.
 for seg in (((15.0,33.0),(48.0,33.0)),((48.0,8.0),(15.0,8.0))):
  for i in range(8):
   t=(i+0.5)/8
   for h0 in (1.2,4.4,7.4): s.win(seg,t,1.4,h0,h0+2.0)
 for i in range(6):
  t=(i+0.5)/6; s.win(((20.0,30.0),(44.0,30.0)),t,1.3,11.0,12.7)
 # Low SE/SW blocks: sparse rectangular industrial sash, differentiated.
 for i in range(6):
  t=(i+0.5)/6
  for h0 in (1.1,3.9): s.win(((43.0,-35.0),(18.0,-35.0)),t,1.6,h0,h0+1.9)
 for i in range(5):
  t=(i+0.5)/5; s.win(((-37.0,-11.0),(-10.0,-11.0)),t,1.5,1.2,3.6); s.win(((-27.0,6.0),(15.0,6.0)),t,1.5,1.4,4.2); s.win(((-27.0,6.0),(15.0,6.0)),t,1.5,5.0,7.6)
def refine(s):
 s.cyl(12.0,-20.0,2.4,0,27.0,mat='wall',seg=14)
 s.cyl(12.0,-20.0,2.65,23.5,25.0,mat='trim',seg=14)  # F&C lettering band (letters not modelled)
 s.cyl(12.0,-20.0,2.6,26.0,27.0,mat='roof',seg=14)
 s.band(-64.0,-27.0,20.0,33.0,12.5,13.0,mat='trim',off=0.12)
 s.band(15.0,48.0,8.0,33.0,10.0,10.5,mat='trim',off=0.1)
 s.band(18.0,43.0,-35.0,2.0,6.6,7.0,mat='trim',off=0.08)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.0m/total 15.5m roof from four-story mill form; smokestack modelled to 27m, excluded from total_height roof note.',photo_credit='not digitized; web descriptions (Keene Sentinel/Wikipedia/gazetteer)')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
