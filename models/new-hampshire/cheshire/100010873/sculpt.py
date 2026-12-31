#!/usr/bin/env python3
"""Keene Unitarian Universalist Church (100010873), 69 Washington St., Keene.
Evidence read/seen: NPS Text+Photos NOT digitized (placeholder PNG). Web evidence read: Keene UU Church 1894 by Edwin J. Lewis Jr., Late Gothic/Tudor Revival, sanctuary + attached parish hall ell built simultaneously, granite walls/buttresses (Roxbury granite foundation+first story rough-cut), stucco/false timbering gable ends, diamond-pane leaded glass, numerous gabled dormers, crenelated granite corner bell tower on gablefront facade with Paul Revere bell, green slate roof, 1960 rear education wing. Longer than wide for plot.
MATCH: Top candidate 5d73470e score90.0 dist0 point-in-footprint area1224m2; Washington Park Apartments and Grace UMC candidates rejected by name/distance. Footprint spans sanctuary+parish hall+1960 wing. Identity: confident (point-in-footprint).
Frame: u at 0deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="100010873"; NAME='Keene Unitarian Universalist Church'; GERS="5d73470e-5cee-4569-8933-1c1e0f139f8d"
ANG=0; EAVE=7.4; TOTAL=12.2
WALL=[0.58, 0.57, 0.55, 1]; ROOF=[0.32, 0.42, 0.36, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-72.27668120909091,42.93603986363637)
FOOTPRINTS=[{'gersId': '5d73470e-5cee-4569-8933-1c1e0f139f8d', 'version': 2, 'outline': [[-72.2766385, 42.9360498], [-72.2766072, 42.9362295], [-72.2767634, 42.9362498], [-72.276799, 42.9360529], [-72.2771114, 42.936092], [-72.277147, 42.9359617], [-72.2766764, 42.9358966], [-72.2766617, 42.9359376], [-72.2763038, 42.9359072], [-72.2762895, 42.9360227], [-72.2764954, 42.9360387], [-72.2766385, 42.9360498]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000002194f771b41152c0b336d77ad0774540a475afeeb31152c07506465ed6774540b4eed57db61152c07af18f08d777454031242713b71152c0b969d894d077454052167431bc1152c00c06d7dcd1774540cf4bc5c6bc1152c07fe7cd97cd774540cd64ee10b51152c003b8b475cb774540926346d3b41152c0628ca3cdcc774540ac3022f6ae1152c0a40ba0cecb7745409bae27baae1152c025688297cf774540a51fc319b21152c02a25ba1dd07745402194f771b41152c0b336d77ad0774540",-72.27668120909091,42.93603986363637)
T,_th=uv_transform(ANG)
def massing(s):
 # Stage 5: refit wings to footprint zones (sanctuary west, parish/tower
 # north lobe, 1960 education wing east lower/rectangular) -- was ~54x28m
 # in a 70x39m outline. Stucco gable ends via trim gable material.
 s.walls(-37.0,-2.0,-14.0,4.0,0,EAVE); s.roof_gable(-37.0,-2.0,-14.0,4.0,EAVE,TOTAL,axis="u",over=0.4,gable='trim')
 s.walls(-9.0,5.0,2.0,14.0,0,6.2); s.roof_gable(-9.0,5.0,2.0,14.0,6.2,9.8,axis="v",over=0.35,gable='trim')
 s.box(-4.0,3.0,14.0,21.5,0,14.2,mat='wall')  # crenelated corner tower, north lobe
 s.walls(2.0,31.0,-14.0,-1.0,0,5.6); s.roof_gable(2.0,31.0,-14.0,-1.0,5.6,7.6,axis="u",over=0.3)  # 1960 wing
def openings(s):
 W=((-37.0,4.0),(-37.0,-14.0)); N=((-37.0,4.0),(-2.0,4.0)); S=((-2.0,-14.0),(-37.0,-14.0))
 s.win(W,0.5,3.0,2.6,8.6,'gothic'); s.win(W,0.5,1.9,0.15,2.9,'door')
 for t in (0.15,0.38,0.62,0.85): s.win(N,t,1.5,1.6,6.2,'gothic'); s.win(S,t,1.5,1.6,6.2,'gothic')
 for t in (0.3,0.7):
  s.win(((5.0,2.0),(5.0,14.0)),t,1.3,1.4,5.0,'gothic'); s.win(((-9.0,14.0),(-9.0,2.0)),t,1.3,1.4,5.0,'gothic')
 s.win(((-4.0,21.5),(3.0,21.5)),0.5,1.6,10.6,13.4,'gothic'); s.win(((3.0,14.0),(3.0,21.5)),0.5,1.6,10.6,13.4,'gothic')
 for i in range(6):
  t=(i+0.5)/6
  s.win(((2.0,-1.0),(31.0,-1.0)),t,1.6,1.2,3.4); s.win(((31.0,-14.0),(2.0,-14.0)),t,1.6,1.2,3.4)
  s.win(((2.0,-1.0),(31.0,-1.0)),t,1.6,3.9,5.2)
def refine(s):
 # Rough-cut granite first story: dark base band + pale string course.
 s.band(-37.0,-2.0,-14.0,4.0,0,2.8,mat='roof',off=0.1); s.band(-37.0,-2.0,-14.0,4.0,2.8,3.05,mat='trim',off=0.12)
 s.band(-9.0,5.0,2.0,14.0,0,2.8,mat='roof',off=0.1)
 for u in (-32.0,-24.0,-16.0,-8.0):
  s.box(u-0.55,u+0.55,4.0,5.0,0,5.6,mat='wall'); s.box(u-0.55,u+0.55,-15.0,-14.0,0,5.6,mat='wall')
 for u in (-28.0,-18.0,-8.0):
  s.dormer(u,3.2,'N',8.6,w=1.6,h=2.0,depth=1.8); s.dormer(u,-13.2,'S',8.6,w=1.6,h=2.0,depth=1.8)
 # False-timber strips on west stucco gable.
 for v,h1 in ((-9.0,9.6),(-5.0,11.6),(-1.0,9.6)): s.box(-37.25,-36.95,v-0.18,v+0.18,7.4,h1,mat='roof')
 for a in range(4):
  for i in range(4):
   t=-2.7+i*1.8
   if a==0: s.box(-0.5+t-0.4,-0.5+t+0.4,20.9,21.6,14.2,15.5,mat='wall')
   if a==1: s.box(-0.5+t-0.4,-0.5+t+0.4,13.9,14.6,14.2,15.5,mat='wall')
   if a==2: s.box(-4.1,-3.4,17.75+t-0.4,17.75+t+0.4,14.2,15.5,mat='wall')
   if a==3: s.box(2.9,3.6,17.75+t-0.4,17.75+t+0.4,14.2,15.5,mat='wall')
 s.steps(((-37.0,4.0),(-37.0,-14.0)),0.5,w=3.2,top=0.5,n=3)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/total 12.2m roof, crenelated tower to 15.5m, from Gothic church form; no Overture height used.',photo_credit='not digitized; web descriptions (NH DHR newsletter/Keene Sentinel)')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
