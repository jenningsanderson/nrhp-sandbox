#!/usr/bin/env python3
"""Cheyenne High School (Central High School / LCSD1 Administration),
2810 House Ave., Cheyenne (05000698).
Evidence read/seen 2026-12-31: NPS Section 7 + Photos (SE side,
SW rear+SE, SW rear, NE front x3) fetched paced to shared Wyoming
NPS cache. Collegiate Gothic brick school 1921, documented 250 ft
N-S x 220 ft E-W, three stories + partial basement, reinforced
concrete with face brick, flat built-up roof, terra cotta string
courses/coping/window surrounds/entrance portals; symmetrical east
facade (u+): stepped-parapet extensions at each end with large
double rectangular brick/terra-cotta panels (2nd-3rd stories) and
three 3-light first-story windows, two shallower full-height
entrance extensions with beveled Tudor-arch terra cotta portals,
recessed double doors + multi-light Tudor transoms, paired 3-light
windows above, terra cotta labels/ornament + inscribed sign
(abstracted panel, no lettering); bays between/around entrances:
four triple 3-light windows per story flanking, five paired 3-light
in centre; paired/triple 3-light windows generally, terra cotta
sills, double string course above 3rd story as cornice, single
string course above 1st, shallow brick pilasters; north/south sides
simplified facade with centred stepped-parapet entrance extension
flanked by six triple-window sets per story, no pilasters; west
similar, 1937 NW/SW corner additions squared the T plan, 1950s
shallow rear addition.
Match: candidate 90995efa v2 point-in-footprint named Laramie County
School District 1, 4711.0 m2, height 8.91 m, 4 floors; uv bbox
66.6x73.9 m vs documented 67.1x76.2 m. footprintProblem: none.
Anchor = footprint ring vertex-mean, never NRHP point. No arguments;
candidate == stage-5 (stage-3 judged HELD 3.3, footprint none). No generator/photo textures/Mapillary.
Stage-5 fix 2026-12-31; pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '90995efa-528f-4c40-b7bd-1f1917b542d5', 'version': 2, 'outline': [[-104.8202493, 41.1448878], [-104.8202872, 41.1448724], [-104.8200627, 41.14453], [-104.8200161, 41.144541], [-104.8199286, 41.1444137], [-104.819267, 41.1446617], [-104.8194145, 41.1448768], [-104.8196721, 41.1452522], [-104.8203192, 41.1450063], [-104.8202493, 41.1448878]]}]
REF="05000698"; NAME='Cheyenne High School'; GERS="90995efa-528f-4c40-b7bd-1f1917b542d5"
ANG=26; EAVE=12.4; TOTAL=13.6
WALL=[0.5, 0.3, 0.23, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.22, 0.26, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-104.819913, 41.1447824)
WKB="0103000000010000000a0000004884ebf67e345ac0714bf5ae8b924440f454e2957f345ac0e80bc62d8b924440d84a43e87b345ac03ca583f57f92444062ecce247b345ac02ff7c951809244408683ceb579345ac0144ceb257c9244404aecdade6e345ac0ec3d4b468492444090d7834971345ac07df9ae528b92444065bcf78175345ac00656c49f97924440fa111a1c80345ac0631b02918f9244404884ebf67e345ac0714bf5ae8b924440"
NOTE='Three stories + partial basement; eave 12.4 m, stepped parapets 13.6 m estimated from photos (Overture height 8.91 m/4 floors); documented 250x220 ft.'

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

U0,U1,V0,V1=-20.5,40.6,-35.8,37.6  # main; east facade u=U1
VC=(V0+V1)/2
def build(stage=5):
 s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(10,VC)
 # Stage 1: main slab, east end + entrance extensions, N/S entrance
 # extensions, stepped parapets, flat roof.
 block(s,U0,U1,V0,V1,EAVE); parapet(s,U0,U1,V0,V1,EAVE,12.9)
 for vc in (V0+5.5,V1-5.5):  # facade end extensions, stepped parapet
  block(s,U1-1,U1+1.9,vc-5.5,vc+5.5,EAVE)
  for a,b,h in [(vc-5.5,vc-2,13.35),(vc-2,vc+2,13.6),(vc+2,vc+5.5,13.35)]:
   s.box(U1+1.55,U1+2.0,a,b,EAVE,h,"wall")
 for vc in (VC-13,VC+13):  # entrance extensions (shallower)
  block(s,U1-1,U1+1.2,vc-3.4,vc+3.4,EAVE)
  s.box(U1+0.85,U1+1.3,vc-2.2,vc+2.2,EAVE,13.6,"wall")
 for u_c,vv in [(10,V0),(10,V1)]:  # N/S centred entrance extensions
  block(s,u_c-4,u_c+4,vv-1.4 if vv==V1 else vv,vv if vv==V1 else vv+1.4,EAVE)
 block(s,U0-2.6,U0,VC-14,VC+14,10.5)  # 1950s shallow west addition
 if stage<2: return s
 # Stage 2 east facade per Section 7 counts.
 floors=[(1.5,4.1),(5.3,8.2),(9.1,11.9)]
 for vc in (V0+5.5,V1-5.5):
  for dv in (-3.2,0,3.2): wE(s,U1+1.9,vc+dv,2.1,1.5,4.1)
  wE(s,U1+1.9,vc,4.6,5.3,11.9,"rect","wall")  # double panel field
 for vc in (VC-13,VC+13):
  wE(s,U1+1.2,vc,2.2,0.35,3.3,"gothic","accent")  # Tudor portal + transom
  s.steps(((U1+2.0,vc-1.6),(U1+2.0,vc+1.6)),0.5,w=3.2,top=0.35,n=2)
  for h0,h1 in floors[1:]:
   for dv in (-1.45,1.45): wE(s,U1+1.2,vc+dv,2.2,h0,h1)
 for vc,n,w in [(VC-24.5,4,3.1),(VC,5,2.7),(VC+24.5,4,3.1)]:
  for i in range(n):
   v=vc+(i-(n-1)/2)*(4.6 if n==4 else 3.9)
   for h0,h1 in floors: wE(s,U1,v,w,h0,h1)
 # North/south: centred entrance + six triple sets per story.
 for vv,fn in [(V0,wS),(V1,wN)]:
  fn(s,10,vv,2.0,0.35,3.3,"gothic","accent")
  for i in range(6):
   u=-15+i*10.5
   if abs(u-10)<5: continue
   for h0,h1 in floors: fn(s,u,vv,3.0,h0,h1)
  for u in (-17.5,32.5):
   for h0,h1 in floors: fn(s,u,vv,3.0,h0,h1)
 # West rear: regular paired windows, centre entrance.
 for i in range(9):
  v=V0+6+i*8.2
  for h0,h1 in floors: wW(s,U0,v,2.7,h0,h1)
 wW(s,U0-2.6,VC,2.0,0.35,3.3,"gothic","accent")
 if stage<3: return s
 # Stage 3 terra cotta: double string course cornice, single course
 # above 1st story, coping, pilasters, portal surrounds, sign panel.
 s.band(U0,U1,V0,V1,11.98,12.45,mat="trim",off=0.34)
 s.band(U0,U1,V0,V1,11.58,11.86,mat="trim",off=0.26)
 s.band(U0,U1,V0,V1,4.28,4.72,mat="trim",off=0.28)
 s.band(U0,U1,V0,V1,12.78,12.98,mat="trim",off=0.30)  # parapet coping
 s.band(U0,U1,V0,V1,0,1.2,mat="trim",off=0.1)
 for i in range(15):
  v=V0+3+i*5.1; s.box(U1-0.04,U1+0.18,v-0.3,v+0.3,0,11.7,"wall")
 for vc in (VC-13,VC+13):  # portal pilasters + ornament panel
  for dv in (-2.1,2.1): s.box(U1+1.15,U1+1.42,vc+dv-0.32,vc+dv+0.32,0,5.0,"trim")
  s.box(U1+1.18,U1+1.4,vc-1.7,vc+1.7,4.15,4.95,"trim")
 s.box(U1-0.02,U1+0.22,VC-4.5,VC+4.5,12.45,13.15,"trim")  # inscribed sign
 for vc in (V0+5.5,V1-5.5):  # end-panel terra cotta outline
  s.box(U1+1.86,U1+2.10,vc-3.5,vc+3.5,11.5,11.92,"trim")
  s.box(U1+1.86,U1+2.10,vc-3.5,vc+3.5,5.0,5.42,"trim")
  s.box(U1+1.86,U1+2.10,vc-3.5,vc+3.5,8.25,8.6,"trim")
  for dv in (-3.5,3.5):
   s.box(U1+1.86,U1+2.10,vc+dv-0.22,vc+dv+0.22,5.0,11.92,"trim")
 if stage<5: return s
 # Stage 5 (judge fix): pale terra-cotta sills under every east
 # facade window unit, proud portal surrounds, N/S stepped parapets,
 # south glass-brick first-story windows distinguished pale.
 for vc,n,w in [(VC-24.5,4,3.1),(VC,5,2.7),(VC+24.5,4,3.1)]:
  for i in range(n):
   v=vc+(i-(n-1)/2)*(4.6 if n==4 else 3.9)
   for h0,h1 in floors:
    s.box(U1-0.02,U1+0.30,v-w/2-0.18,v+w/2+0.18,h0-0.30,h0-0.04,"trim")
    s.box(U1-0.02,U1+0.24,v-w/2-0.18,v+w/2+0.18,h1+0.02,h1+0.24,"trim")
 for vc in (VC-13,VC+13):  # portal surround frame + label course
  for dv in (-1.55,1.55):
   s.box(U1+1.14,U1+1.52,vc+dv-0.30,vc+dv+0.30,0.3,4.1,"trim")
  s.box(U1+1.14,U1+1.52,vc-1.85,vc+1.85,3.85,4.35,"trim")
  for h0,h1 in floors[1:]:
   for dv in (-1.45,1.45):
    s.box(U1+1.14,U1+1.46,vc+dv-1.28,vc+dv+1.28,h0-0.30,h0-0.04,"trim")
 for vc in (V0+5.5,V1-5.5):
  for dv in (-3.2,0,3.2):
   s.box(U1+1.84,U1+2.18,vc+dv-1.23,vc+dv+1.23,1.2,1.46,"trim")
  s.box(U1+1.84,U1+2.16,vc-5.5,vc+5.5,13.28,13.52,"trim")  # coping cap
 for vv,sgn in [(V0,-1),(V1,1)]:  # N/S entrance stepped parapets
  for a,b,h in [(6,8,13.3),(8,12,13.55),(12,14,13.3)]:
   lo,hi=(vv-1.55,vv-1.15) if sgn>0 else (vv+1.15,vv+1.55)
   s.box(a,b,min(lo,hi),max(lo,hi),EAVE,h,"wall")
 # South glass-brick: pale panels over first-story south windows.
 for u in (-17.5,-15,-4.5,16.5,27,32.5,37.5):
  s.box(u-1.45,u+1.45,V0-0.22,V0-0.04,1.55,4.05,"trim")
  for h in (2.35,3.2): s.box(u-1.45,u+1.45,V0-0.26,V0-0.20,h,h+0.09,"accent")
 return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
 import shutil
 (HERE/"rounds").mkdir(exist_ok=True)
 print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"stage-5 fix pending re-judge"}))
 shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
