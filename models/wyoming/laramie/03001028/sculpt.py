#!/usr/bin/env python3
"""McCord-Brady Company / Cheyenne Winlectric (Asher-Wyoming Wholesale
Grocers), 1506 Thomes Ave., Cheyenne (03001028).
Evidence read/seen 2026-12-31: NPS nomination Section 7 + Photos
(SE corner looking NW, south facade, SW/west side) fetched paced to
shared Wyoming NPS cache. Two-story flat-roofed dark-red common-bond
brick warehouse 1914-15, documented 88 ft N-S x 120 ft E-W, concrete
block foundation/full basement, tar-and-gravel flat roof, regularly
spaced brick pilasters, cement-capped brick parapets east+south,
corbeled brick cornices defining painted signboard areas (yellow/
black Asher-Wyoming signs, abstracted as dark sign bands, no
lettering), stepped parapet west, none north; paired 1/1 double-hung
east first floor, single 1/1 second; south 1/1 first, boarded 3/1
second (modelled boarded/pale); narrow high 3-light north windows;
garage bays + pedestrian entrances east/south, concrete loading
docks with railings/steps east+south, south ramp; one-story wood
shed/gable additions west (1966 49x13 ft, 1989 41x15 ft, modelled as
the west footprint protrusion, pale panelled per SW photo); freight
elevator cupola on roof.
Match: candidate c21ed16d v2 named Asher Building, point-in-footprint,
1068.4 m2, height 6.37 m; uv bbox 48.3x26.7 m = main block
39.4x26.7 m (dock-inclusive vs documented 36.6x26.8) + west
addition protrusion. footprintProblem: none. Anchor = footprint
ring vertex-mean, never NRHP point. No arguments; candidate.gltf ==
rounds/stage-3.gltf. No generator, no photo textures, no Mapillary.
Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': 'c21ed16d-6165-4908-8b03-0a95880f79db', 'version': 2, 'outline': [[-104.8188175, 41.1307216], [-104.818784, 41.1306707], [-104.8189177, 41.1306207], [-104.8188909, 41.13058], [-104.8187571, 41.1306301], [-104.8187531, 41.1306239], [-104.8187939, 41.1306086], [-104.8187167, 41.1304917], [-104.818295, 41.1306495], [-104.8184366, 41.1308641], [-104.8188175, 41.1307216]]}]
REF="03001028"; NAME='McCord-Brady Company'; GERS="c21ed16d-6165-4908-8b03-0a95880f79db"
ANG=26; EAVE=7.4; TOTAL=8.6
WALL=[0.42, 0.22, 0.18, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.15, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-104.8187162, 41.1306461)
WKB="0103000000010000000b0000001ef9838167345ac0be70427cbb9044403c9f01f566345ac0d18547d1b990444065e7c82569345ac01f57d92db89044407d9f60b568345ac07fc16ed8b69044408af72d8466345ac0c5afb37cb8904440e9ff667366345ac0ba49b148b890444084aa871e67345ac0c6c958c8b790444019ccbada65345ac021f3b7f3b3904440bedefdf15e345ac08fde701fb99044405db6e74361345ac038dca227c09044401ef9838167345ac0be70427cbb904440"
NOTE='Two-story warehouse; eave/parapet 7.4-8.0 m estimated from photos (Overture height 6.37 m), elevator cupola 8.6 m; documented 88x120 ft.'

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local frame: u NE along Cheyenne grid (nominal east), v NW (nominal
# north). South face v=v0, north v=v1, east u=u1, west u=u0.
def wS(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind,mat)
def wN(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind,mat)
def wE(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind,mat)
def wW(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind,mat)
def block(s,u0,u1,v0,v1,h,mat="wall"):
 s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,h,mat=mat,cap="roof")
def parapet(s,u0,u1,v0,v1,h0,h1,mat="wall"):
 s.box(u0,u1,v0-0.12,v0+0.18,h0,h1,mat); s.box(u0,u1,v1-0.18,v1+0.12,h0,h1,mat)
 s.box(u0-0.12,u0+0.18,v0,v1,h0,h1,mat); s.box(u1-0.18,u1+0.12,v0,v1,h0,h1,mat)

U0,U1,V0,V1=-7.6,31.8,-15.2,11.3  # main block (east u=U1, south v=V0)
def build(stage=3):
 s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(12,-2)
 # Stage 1 massing: main 2-story block, parapets, west 1-story
 # additions in the footprint protrusion, roof cupola, docks.
 block(s,U0,U1,V0,V1,EAVE)
 parapet(s,U0,U1,V0,V1,EAVE,8.0)
 # stepped west parapet (Section 7)
 for i,(a,b,h) in enumerate([(-15.2,-6,7.9),(-6,2,8.25),(2,11.3,7.9)]):
  s.box(U0-0.12,U0+0.2,a,b,EAVE,h,"wall")
 block(s,-16.4,U0,-0.9,4.9,3.4,mat="trim")  # pale panelled west addition
 s.roof_gable(-16.4,U0,-0.9,4.9,3.4,4.3,axis="u",over=0.15)
 s.box(8,11,-1,2,EAVE,8.6,"wall")  # freight-elevator cupola
 s.roof_hip(8,11,-1,2,8.6,9.0,0.8,over=0.15)
 s.chimney(20,4,EAVE,9.0,w=0.7,mat="wall")
 # concrete loading docks east + south with steps
 s.box(U1,U1+1.6,V0+1,V1-1,0,1.15,"trim"); s.box(U0+2,U1,V0-1.6,V0,0,1.15,"trim")
 if stage<2: return s
 # Stage 2 openings: south 9 bays (photo), east 6 bays.
 south=[U0+3.2+i*4.35 for i in range(9)]
 for i,u in enumerate(south):
  wS(s,u,V0,1.15,4.5,6.7,"rect","trim")  # boarded 3/1 second floor, pale
  if i in (1,4,7): wS(s,u,V0,3.0,1.15,4.1,"door")  # garage/entrance bays
  elif i in (2,5): wS(s,u,V0,1.2,1.3,3.6,"door")
  else: wS(s,u,V0,1.5,1.7,4.0)  # paired 1/1 first floor
 east=[V0+3.0+i*4.25 for i in range(6)]
 for i,v in enumerate(east):
  wE(s,U1,v,1.1,4.5,6.7)
  if i in (1,4): wE(s,U1,v,3.0,1.15,4.1,"door")
  elif i==2: wE(s,U1,v,1.2,1.3,3.6,"door")
  else: wE(s,U1,v,1.6,1.7,4.0)
 for u in [U0+4+i*5.2 for i in range(7)]:  # north narrow high windows
  wN(s,u,V1,1.3,2.9,3.7); wN(s,u,V1,1.3,5.6,6.4)
 wN(s,U0+3,V1,1.2,0.4,2.9,"door"); wN(s,U1-3,V1,1.2,3.4,5.8,"door")  # rear + fire-escape door
 wW(s,-16.4,2.0,2.6,0.3,2.9,"door")  # west addition overhead door
 for u in south[::2]: s.steps(((u+0.9,V0-1.7),(u-0.9,V0-1.7)),0.5,w=1.8,top=1.15,n=3)
 s.rail(((U0+2.2,V0-1.55),(U1-0.2,V0-1.55)),1.15,2.15,n=18)
 s.rail(((U1+1.55,V0+1.2),(U1+1.55,V1-1.2)),1.15,2.15,n=12)
 if stage<3: return s
 # Stage 3 materials: pilasters, corbeled cornice + painted signboard
 # bands (dark, lettering abstracted), stone sills, dock brick facing.
 for u in [U0+1.0+i*4.35 for i in range(10)]:
  s.box(u-0.32,u+0.32,V0-0.22,V0+0.05,0,7.9,"wall")
 for v in [V0+0.9+i*4.25 for i in range(7)]:
  s.box(U1-0.05,U1+0.22,v-0.32,v+0.32,0,7.9,"wall")
 s.box(U0,U1,V0-0.18,V0+0.02,6.85,7.95,"trim")  # south painted signboard (pale/yellow field, lettering abstracted)
 s.box(U1-0.02,U1+0.18,V0,V1,6.85,7.95,"trim")  # east painted signboard
 s.box(U0,U1,V0-0.2,V0+0.02,4.15,4.45,"trim")   # lower painted sign
 s.band(U0,U1,V0,V1,7.95,8.12,mat="trim",off=0.16)  # cement parapet cap
 s.band(U0,U1,V0,V1,0,1.15,mat="trim",off=0.08)     # foundation/dock line
 for u in south: s.box(u-0.75,u+0.75,V0-0.14,V0+0.02,4.38,4.52,"trim")
 for v in east: s.box(U1-0.02,U1+0.14,v-0.7,v+0.7,4.38,4.52,"trim")
 for i in range(9):  # west addition panel seams
  u=-16.2+i*1.05; s.box(u,u+0.09,-0.95,-0.82,0,3.4,"accent")
 return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
 import shutil
 (HERE/"rounds").mkdir(exist_ok=True)
 for st in (1,2):
  print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
 print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
 shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
