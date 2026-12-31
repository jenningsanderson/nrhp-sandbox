#!/usr/bin/env python3
"""Wyman Tavern (72000106), 339 Main St., Keene.
Evidence read/viewed: 1762 2.5-story frame colonial/gambrel-pitch roof, central chimney, 9 rooms, 1-story ells N+S (1822), rear carriage sheds, shuttered pediment-capped windows, columned Greek Revival entry. Photo 1 viewed: 5-bay east front, center door+porch, 4 windows/level flanking.
MATCH: CONFIDENT: a31b155d named 'Wyman Tavern Museum' 148.6m2 score46.4 dist12.9m. Rejected c414a6d8 Keddy House 571m2 (wrong name/size, nearer point) and af9b5a2a unnamed strip.
Frame: u at 14deg from east; explicit dims in massing/openings/refine.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import math, sys
from pathlib import Path
REF="72000106"; NAME="Wyman Tavern"; GERS="a31b155d-f220-4a54-a574-305fee1c34b4"
ANG=14; EAVE=5.8; TOTAL=8.8
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.16, 0.16, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-72.27757077, 42.92500043)
FOOTPRINTS=[{'gersId': 'a31b155d-f220-4a54-a574-305fee1c34b4', 'version': 1, 'outline': [[-72.2775989, 42.9250113], [-72.2776377, 42.9250076], [-72.2776349, 42.924992], [-72.2776322, 42.9249768], [-72.277594, 42.9249805], [-72.2775864, 42.9249377], [-72.2774608, 42.9249496], [-72.277473, 42.9250181], [-72.2774824, 42.9250713], [-72.2776074, 42.9250594], [-72.2775989, 42.9250113]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000f5392d2ec41152c019f730c566764540bf68ead0c41152c0964627a6667645409bee2bc5c41152c0e4874a236676454042d4d8b9c41152c085c7c8a36576454036e49f19c41152c00778d2c2657645401f74bff9c31152c0322bca5b64764540027bf1eac11152c061399dbf6476454079211d1ec21152c0a2da3bfe66764540cc4d8a45c21152c0eefb81bc687645402a08d451c41152c0bfedae5868764540f5392d2ec41152c019f730c566764540",-72.27757077,42.92500043)
T,_th=uv_transform(ANG)

def massing(s):
 # Stage 5: true gambrel profile (steep lower + shallow upper slopes, ridge
 # along v) replacing plain gable; 1822 1-story N+S ells added beyond the
 # main-block-only footprint fragment (documented exclusion, see README).
 s.walls(-3.0,8.3,-6.8,6.2,0,EAVE)
 s.roof_shed_u(5.6,8.65,-7.05,6.45,7.9,5.65,over=0.0)  # gambrel lower east
 s.roof_shed_u(-3.35,-0.2,-7.05,6.45,5.65,7.9,over=0.0)  # gambrel lower west
 s.roof_gable(-0.2,5.6,-6.8,6.2,7.9,TOTAL,axis="v",over=0.25)  # gambrel upper
 for v in (6.2,-6.8):  # gambrel gable-end infill, profile fan
  prof=[(-3.0,5.8),(-0.2,7.9),(2.7,8.8),(5.6,7.9),(8.3,5.8)]
  for i in range(1,4):
   s.B.g.triangle('wall',P(s.T(prof[0][0],v),prof[0][1]),P(s.T(prof[i][0],v),prof[i][1]),P(s.T(prof[i+1][0],v),prof[i+1][1]))
 s.walls(0.0,4.5,6.2,9.0,0,3.0); s.roof_gable(0.0,4.5,6.2,9.0,3.0,4.4,axis="v",over=0.25)  # north ell 1822
 s.walls(0.0,4.5,-9.6,-6.8,0,3.0); s.roof_gable(0.0,4.5,-9.6,-6.8,3.0,4.4,axis="v",over=0.25)  # south ell 1822
 s.walls(-5.5,-3.0,-1.5,2.0,0,3.0); s.roof_shed_u(-5.5,-3.0,-1.5,2.0,3.4,2.9,over=0.2)  # rear carriage shed
def openings(s):
 F=((8.3,-6.8),(8.3,6.2)); S=((8.3,-6.8),(-3.0,-6.8)); N=((-3.0,6.2),(8.3,6.2))
 for t in (0.12,0.31,0.69,0.88): s.win(F,t,0.95,1.0,2.9); s.win(F,t,0.95,3.7,5.5)
 s.win(F,0.5,1.1,0.2,2.8,'door'); s.win(F,0.5,0.9,3.7,5.5)
 for t in (0.25,0.55,0.85): s.win(S,t,0.9,1.0,2.8); s.win(N,t,0.9,1.0,2.8)
 for t in (0.15,0.85): s.win(S,t,0.9,3.7,5.4); s.win(N,t,0.9,3.7,5.4)
 s.win(((-3.0,-6.8),(-3.0,6.2)),0.5,0.8,6.4,7.8)
 for t in (0.3,0.7):
  s.win(((0.0,9.0),(4.5,9.0)),t,0.9,1.0,2.6); s.win(((4.5,-9.6),(0.0,-9.6)),t,0.9,1.0,2.6)
 s.win(((4.5,6.2),(4.5,9.0)),0.5,0.9,1.0,2.6); s.win(((4.5,-9.6),(4.5,-6.8)),0.5,0.9,1.0,2.6)
def refine(s):
 s.chimney(2.7,-0.3,7.6,10.0,1.15,mat='accent')
 s.box(8.3,9.15,-1.25,0.65,3.05,3.3,mat='trim'); s.column(9.0,-1.1,0.2,3.05,0.1); s.column(9.0,0.5,0.2,3.05,0.1)
 # Shuttered pediment-capped front windows, regular.
 for v in (-5.24,-2.77,2.17,4.64):
  for h0,h1 in ((1.0,2.9),(3.7,5.5)):
   s.box(8.3,8.42,v-0.78,v-0.52,h0,h1,mat='accent'); s.box(8.3,8.42,v+0.52,v+0.78,h0,h1,mat='accent')
   s.box(8.3,8.5,v-0.68,v+0.68,h1+0.05,h1+0.23,mat='trim')
 s.band(-3.0,8.3,-6.8,6.2,0,0.55,mat='accent',off=0.05)
 s.steps(((8.3,-6.8),(8.3,6.2)),0.5,w=1.7,top=0.45,n=3)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
