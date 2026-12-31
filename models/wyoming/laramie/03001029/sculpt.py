#!/usr/bin/env python3
"""Wyoming Fuel Company / Wyoming Transfer & Storage warehouse,
720 W. 18th St., Cheyenne (03001029).
Evidence read/seen 2026-12-31: NPS Section 7 + Photos (SW+SE sides
looking N, SW side looking NE, east side/entrance looking N) fetched
paced to shared Wyoming NPS cache. Two-story flat-roofed brick
warehouse 1929 + 1937 north extension, documented 53 ft E-W x 105 ft
N-S, poured concrete foundation/full basement, low cement-capped
brick parapet, cement-capped brick pilasters segmenting aligned
window bays, large cement lintels (second-story lintels span paired
windows between pilasters) + brick sills, original six-light
horizontally pivoted metal-sash windows; west (railroad) side
reinforced concrete loading platform + three freight bays (two
brick-sealed, northernmost metal overhead door); east side first
story blind with lintels in place, boarded freight bay above basement
freight entrance/ramp, shallow brick entrance addition with wood
portico near south end; north hollow-tile wall obscured by 1964
steel motor-pool building (noncontributing, not modelled); modern
steel building east (noncontributing, not modelled).
Match: candidate 24552bfc v1 point-in-footprint named Wyoming State
Administration, 1566.1 m2 -- MERGED L: west slice u -24.5..-9.3 x
v -15.7..15.2 m = 15.2x30.9 m (50x101 ft, the warehouse) plus east
steel-building block u -9.3..34.9. Only the warehouse slice is
modelled. footprintProblem: merged-with-noncontributing.
Anchor = full footprint ring vertex-mean, never NRHP point.
No arguments; candidate == stage-5 (stage-3 judged HELD 2.9, too-big). No generator/photo textures/
Mapillary. Stage-5 fix 2026-12-31; pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '24552bfc-93df-482f-90a9-a21e9cb4e52c', 'version': 1, 'outline': [[-104.8224737, 41.1323868], [-104.8226041, 41.1325915], [-104.8230758, 41.1324134], [-104.823107, 41.1324649], [-104.8232726, 41.132407], [-104.8231094, 41.1321557], [-104.8228729, 41.1322425], [-104.8224737, 41.1323868]]}]
REF="03001029"; NAME='Wyoming Fuel Company'; GERS="24552bfc-93df-482f-90a9-a21e9cb4e52c"
ANG=26; EAVE=8.2; TOTAL=8.7
WALL=[0.4, 0.23, 0.19, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.18, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-104.8229308, 41.1323803)
WKB="010300000001000000080000007dd4ba68a3345ac00736f80cf29044408ec3aa8ba5345ac0211d1ec2f890444042c81e46ad345ac0ad461becf2904440f486fbc8ad345ac018af1e9cf4904440582c8f7fb0345ac078616bb6f2904440ef810cd3ad345ac070bd5c7aea904440f09018f3a9345ac015527e52ed9044407dd4ba68a3345ac00736f80cf2904440"
NOTE='Two-story warehouse 53x105 ft; eave 8.2 m/parapet 8.7 m estimated from photos; modelled west slice of merged footprint only.'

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

U0,U1,V0,V1=-24.4,-9.3,-15.6,15.1  # warehouse slice; west u=U0, east u=U1
def build(stage=5):
 s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-17,0)
 # Stage 1: warehouse block + low parapet, west loading platform,
 # east entrance addition with portico, roof vent/chimney.
 block(s,U0,U1,V0,V1,EAVE); parapet(s,U0,U1,V0,V1,EAVE,8.7)
 s.box(U0-1.7,U0,V0+1,V1-1,0,1.1,"trim")  # west concrete platform
 block(s,U1,U1+2.2,V0+2.5,V0+7.5,3.6)    # east entrance addition
 s.box(U1+2.2,U1+3.6,V0+2.8,V0+7.2,3.35,3.6,"trim")  # portico roof
 for v in (V0+3.1,V0+6.9): s.column(U1+3.35,v,0,3.35,r=0.13)
 s.chimney(-17,6,EAVE,9.4,w=0.6,mat="trim")
 if stage<2: return s
 # Stage 2: bays along v (7 bays, paired windows), ends, freight bays.
 bays=[V0+2.6+i*4.35 for i in range(7)]
 for v in bays:
  for dv in (-0.85,0.85):
   wW(s,U0,v+dv,1.25,5.0,6.9); wE(s,U1,v+dv,1.25,5.0,6.9)
 for i,v in enumerate(bays):  # west first story: 3 freight bays
  if i in (1,3,5): pass  # freight bays built in stage 5 (sealed vs overhead door)
  else:
   for dv in (-0.85,0.85): wW(s,U0,v+dv,1.25,1.9,3.8)
 for u in (-21.5,-17,-12.5):  # south end small paired six-light windows
  for du in (-0.55,0.55):
   wS(s,u+du,V0,0.85,2.1,3.7); wS(s,u+du,V0,0.85,5.2,6.8)
 wE(s,U1,V0+10.5,3.0,3.6,6.4,"door","trim")  # boarded east freight bay
 wE(s,U1+2.2,V0+5.0,1.4,0.2,2.7,"door")      # main entrance
 wE(s,U1+2.2,V0+3.6,0.9,1.2,2.6)
 s.steps(((U1+3.7,V0+4.1),(U1+3.7,V0+5.9)),0.5,w=1.8,top=0.35,n=2)
 if stage<3: return s
 # Stage 3: pilasters, cement lintels spanning pairs, parapet cap,
 # blind east first-story lintels, sealed-bay brick panels.
 for v in [V0+0.45+i*4.35 for i in range(8)]:
  s.box(U0-0.24,U0+0.05,v-0.34,v+0.34,0,8.55,"wall")
  s.box(U1-0.05,U1+0.24,v-0.34,v+0.34,0,8.55,"wall")
 for v in bays:
  s.box(U0-0.30,U0+0.02,v-1.85,v+1.85,6.82,7.42,"trim")
  s.box(U1-0.02,U1+0.30,v-1.85,v+1.85,6.82,7.42,"trim")
  s.box(U1-0.02,U1+0.26,v-1.7,v+1.7,3.78,4.28,"trim")  # blind lintels
  s.box(U0-0.26,U0+0.02,v-1.7,v+1.7,3.78,4.28,"trim")
 s.band(U0,U1,V0,V1,8.62,8.78,mat="trim",off=0.18)
 s.band(U0,U1,V0,V1,0,0.9,mat="trim",off=0.08)
 if stage<5: return s
 # Stage 5 (judge fix): two sealed west bays as flush brick panels
 # with only a recessed outline seam -- no dark opening, no transom;
 # northernmost bay a light metal overhead door with panel seams.
 for v in (bays[1],bays[3]):
  s.box(U0-0.06,U0+0.04,v-1.62,v+1.62,1.08,4.28,"wall")
  for dv in (-1.62,1.62): s.box(U0-0.10,U0-0.02,v+dv-0.07,v+dv+0.07,1.08,4.28,"accent")
  s.box(U0-0.10,U0-0.02,v-1.62,v+1.62,4.18,4.32,"accent")
 v=bays[5]
 s.box(U0-0.20,U0-0.02,v-1.55,v+1.55,1.1,4.2,"trim")  # light overhead door
 for h in (1.85,2.6,3.35): s.box(U0-0.24,U0-0.16,v-1.55,v+1.55,h,h+0.07,"accent")
 for dv in (-1.62,1.62): s.box(U0-0.22,U0-0.04,v+dv-0.08,v+dv+0.08,1.05,4.28,"accent")
 # South-end cement lintel bands at photo weight over the pairs.
 for u in (-21.5,-17,-12.5):
  s.box(u-1.25,u+1.25,V0-0.28,V0+0.02,6.78,7.28,"trim")
  s.box(u-1.25,u+1.25,V0-0.28,V0+0.02,3.68,4.08,"trim")
 return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
 import shutil
 (HERE/"rounds").mkdir(exist_ok=True)
 print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"too-big footprint; stage-5 fix pending re-judge"}))
 shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
