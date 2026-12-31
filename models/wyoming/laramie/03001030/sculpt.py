#!/usr/bin/env python3
"""Continental Oil Company (Steel Creek Trailer Sales), 801 W. 19th
St., Cheyenne (03001030). TWO contributing buildings.
Evidence read/seen 2026-12-31: NPS Section 7 + Photos (NW+NE sides
looking S, SW side looking NE; Building 2 not photographed) fetched
paced to shared Wyoming NPS cache. Building 1 (ca.1905): one-story
shed-roofed brick warehouse, main 40 ft E-W x 60 ft N-S, 3 ft
rock-faced ashlar foundation/7 ft basement, face brick, corbeled
cornice with dentils + brick parapet east/north, three-stepped
parapet south, segmented-arch basement windows + boarded loading bay
east, high segmented-arch windows, 1/1 double-hung office windows
with stone lintels; north side 4 rectangular 1/1 windows + covered
main entrance (signboard abstracted); west side high arched 2-light
windows, large arched loading bay with twin-leaf doors, wood loading
dock, 1923 wood-frame metal-sided rear addition 14x30 ft, 2000
vestibule NW corner; shorter brick south addition (22x10 ft, ex oil
pump house, ~half height). Building 2: one-story brick garage
1912-23, 35x26x10 ft, shed tar/gravel roof, faces north, three
twin-leaf wood garage bays with diagonal paneling, narrow pilasters
with contrasting brick patterns, indented-brick cornice + soldier
course, stepped parapets east/west, six-light hopper windows sides.
Building 3 (ca.1956 metal, noncontributing) not modelled.
Match: Building 1 = candidate e7f7fdbf v2 named Continental Oil
Company, 269.8 m2, height 5.17 m, uv 15.1x18.7 m (main+dock/rear
addition). Garage = within candidate 6005801e v4 (167.4 m2,
15.0x11.1 m) immediately south, a merged footprint (garage + south
addition/metal building); garage modelled at its documented
10.7x7.9 m in the western part, south addition as low east strip.
footprintProblem: merged-second-building. Anchor = Building 1
footprint ring vertex-mean, never NRHP point. No arguments;
candidate == stage-5 (stage-3 judged HELD 2.7, wrong-shape). No generator/photo textures/Mapillary.
Stage-5 fix 2026-12-31; pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'e7f7fdbf-56ba-48de-bb81-425f026b8b84', 'version': 2, 'outline': [[-104.8238289, 41.1327528], [-104.8239845, 41.1327002], [-104.823896, 41.1325467], [-104.8237351, 41.1326033], [-104.8238289, 41.1327528]]}, {'gersId': '6005801e-4d61-42d5-8185-52f54c777759', 'version': 4, 'outline': [[-104.8236907, 41.1324974], [-104.8237492, 41.1325879], [-104.8239096, 41.132529], [-104.8238511, 41.1324385], [-104.8236907, 41.1324974]]}]
REF="03001030"; NAME='Continental Oil Company'; GERS="e7f7fdbf-56ba-48de-bb81-425f026b8b84"
ANG=26; EAVE=5.2; TOTAL=5.9
WALL=[0.83, 0.74, 0.63, 1]  # whitewashed/mottled face brick in photos
ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.14, 0.13, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-104.8238611, 41.1326507)
WKB="01030000000100000005000000fabfd99cb9345ac0e939330bfe9044404cfa7b29bc345ac01a96f551fc90444089d349b6ba345ac0abd84e4af79044404ec46c13b8345ac0bc6b1a25f9904440fabfd99cb9345ac0e939330bfe904440"
NOTE='Building 1 eave 5.2 m (Overture 5.17 m)/parapet 5.9 m; garage 10 ft=3.05 m modelled 3.4 m with parapet.'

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

U0,U1,V0,V1=-4.6,7.3,-9.2,9.3   # Bldg1 main (east u=U1, north v=V1)
G0,G1,GV0,GV1=-9.6,1.1,-18.2,-10.3  # garage in merged 2nd footprint
def build(stage=5):
 s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,-4)
 # Stage 1: Bldg1 main + parapet/stepped south parapet, west rear
 # addition + dock, NW vestibule, south addition, garage.
 block(s,U0,U1,V0,V1,EAVE); parapet(s,U0,U1,V0,V1,EAVE,5.9)
 for a,b,h in [(U0,-1,5.75),(-1,3,6.15),(3,U1,5.75)]:  # 3-stepped south
  s.box(a,b,V0-0.12,V0+0.2,EAVE,h,"wall")
 block(s,-7.6,U0,-4,5,3.6,mat="trim")  # 1923 rear addition, metal siding
 s.roof_shed_u(-7.6,U0,-4,5,3.9,4.5,over=0.12)
 s.box(-7.6,U0,V0,9.3,0,1.0,"trim")    # west wood loading dock deck
 block(s,U0-1.8,U0,V1-2.6,V1,3.2,mat="trim")  # 2000 vestibule
 block(s,2.2,5.2,-16.0,V0,3.1)         # south brick addition (half height)
 parapet(s,2.2,5.2,-16.0,V0,3.1,3.45)
 block(s,G0,G1,GV0,GV1,3.05)           # Building 2 garage
 parapet(s,G0,G1,GV0,GV1,3.05,3.4)
 for u in (G0,G1):  # stepped side parapets
  for a,b,h in [(GV0,-15.5,3.3),(-15.5,-12.8,3.65),(-12.8,GV1,3.3)]:
   s.box(u-0.14,u+0.14,a,b,3.05,h,"wall")
 s.chimney(3,4,EAVE,6.7,w=0.6,mat="wall")
 if stage<2: return s
 # Stage 2 Bldg1: east segmented-arch openings, north windows/sign,
 # west arched bay + high windows, south addition openings.
 wE(s,U1,5.5,2.8,1.0,3.9,"arch","trim")   # boarded loading bay
 for v in (-5.5,0.5): wE(s,U1,v,1.1,3.4,4.6,"arch")
 wE(s,U1,-7.8,1.1,2.2,4.0)
 for v in (-2.5,2.5): wE(s,U1,v,1.2,0.35,1.15,"arch")  # basement
 for u in (-3.2,-0.6,2.0,6.0): wN(s,u,V1,1.15,2.3,4.3)
 wN(s,4.0,V1,1.7,1.2,3.9,"rect","trim")   # covered entrance/signboard
 for u in (-2.0,3.5): wN(s,u,V1,1.2,0.35,1.15)
 wW(s,U0,-6.8,2.9,1.0,4.1,"arch","accent")  # arched loading bay, twin doors
 for v in (-2.5,1.5,6.5): wW(s,U0,v,2.35,3.55,4.68)  # wide segmental panels
 for v in (-2,0.5,3): wW(s,-7.6,v,1.4,1.6,2.9)  # rear addition sliding windows
 wW(s,U0-1.8,V1-1.3,1.1,0.9,2.9,"door")
 s.steps(((U0-2.7,V1-2.2),(U0-2.7,V1-0.4)),0.5,w=1.8,top=0.9,n=3)
 wS(s,3.7,-16.0,1.1,1.4,2.7); wW(s,2.2,-12.5,1.1,0.2,2.4,"door")
 # Garage: three north bays, side hopper windows.
 for u in (G0+2.0,(G0+G1)/2,G1-2.0): wN(s,u,GV1,2.7,0.15,2.65,"door","accent")
 for v in (-16.5,-12.0):
  wE(s,G1,v,1.2,1.7,2.6); wW(s,G0,v,1.2,1.7,2.6)
 if stage<3: return s
 # Stage 3: corbeled/dentil cornice bands, stone lintels/sills,
 # ashlar foundation, garage pilasters + soldier course, dock rails.
 s.band(U0,U1,V0,V1,4.95,5.25,mat="wall",off=0.2)
 s.brackets(((U1,V1+0.15),(U0,V1+0.15)),4.95,n=12)
 s.brackets(((U1+0.15,V0),(U1+0.15,V1)),4.95,n=16)
 s.band(U0,U1,V0,V1,0,0.95,mat="trim",off=0.1)  # rock-faced ashlar
 for u in (-3.2,-0.6,2.0,6.0):
  s.box(u-0.7,u+0.7,V1-0.02,V1+0.14,4.3,4.48,"trim")
  s.box(u-0.7,u+0.7,V1-0.02,V1+0.14,2.12,2.3,"trim")
 for u in (G0+0.25,G0+3.85,G1-3.85,G1-0.25):  # garage pilasters
  s.box(u-0.3,u+0.3,GV1-0.05,GV1+0.22,0,3.55,"wall")
  s.box(u-0.34,u+0.34,GV1-0.05,GV1+0.26,3.3,3.55,"trim")
 s.box(G0,G1,GV1-0.02,GV1+0.16,2.72,3.05,"trim")  # soldier-course cornice
 s.rail(((-7.5,V0+0.15),(-7.5,9.2)),1.0,1.95,n=14)
 if stage<5: return s
 # Stage 5 (judge fix): west arched loading bay as dark twin-leaf
 # doors (proud accent leaves over the arch infill, centre seam,
 # diagonal-panel hint), segmental lintels over the wide high
 # windows, ashlar band kept distinct from the lightened brick.
 s.box(U0-0.22,U0-0.03,-8.15,-5.45,1.0,3.55,"accent")
 s.box(U0-0.26,U0-0.18,-6.87,-6.73,1.0,3.9,"trim")  # twin-leaf seam
 for h in (1.9,2.8): s.box(U0-0.25,U0-0.19,-8.15,-5.45,h,h+0.08,"trim")
 wW(s,U0,-6.8,2.9,3.45,4.15,"arch","accent")  # dark arched head
 for v in (-2.5,1.5,6.5):
  s.box(U0-0.20,U0-0.02,v-1.32,v+1.32,4.68,4.92,"trim")
  s.box(U0-0.18,U0-0.02,v-1.28,v+1.28,3.34,3.55,"trim")
 # Garage bays darkened to read as twin-leaf doors from the south.
 for u in (G0+2.0,(G0+G1)/2,G1-2.0):
  s.box(u-0.05,u+0.05,GV1-0.02,GV1+0.20,0.15,2.65,"trim")
 return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
 import shutil
 (HERE/"rounds").mkdir(exist_ok=True)
 print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"wrong-shape footprint; stage-5 fix pending re-judge"}))
 shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
