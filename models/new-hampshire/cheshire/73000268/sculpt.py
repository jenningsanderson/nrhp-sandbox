#!/usr/bin/env python3
"""Cooke, Noah, House (73000268), W of Keene on Daniels Hill Rd., Keene.
Evidence read/viewed: 1791 2.5-story central-chimney frame saltbox, main about 30x40ft, 5-bay facade center door, 12/12 sash, earlier 1.5-story rear wing at right angles + carriage sheds, slate roof, moved 1973 to Daniels Hill Rd. Photos viewed: white clapboard, steep gable/saltbox, big central brick chimney, side door+2 windows gable end.
MATCH: ASSUMPTIVE identity_held/merged: only candidate 55b415dd 418.1m2 polygon-overlap 1.00 score30 dist108.4m from locator point; outline far larger than 30x40ft main+wing (merged sheds/other mass), main+wing modelled inside it, placement within outline unverified.
Frame: u at 2deg from east; explicit dims in massing/openings/refine.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import math, sys
from pathlib import Path
REF="73000268"; NAME="Cooke, Noah, House"; GERS="55b415dd-c1ff-470a-963e-bd0ad89970f7"
ANG=2; EAVE=5.6; TOTAL=8.6
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.339420625, 42.9246715)
FOOTPRINTS=[{'gersId': '55b415dd-c1ff-470a-963e-bd0ad89970f7', 'version': 4, 'outline': [[-72.339596, 42.924598], [-72.339364, 42.924637], [-72.339352, 42.924597], [-72.339214, 42.92462], [-72.339264, 42.924778], [-72.33948, 42.924741], [-72.339471, 42.924713], [-72.339624, 42.924688], [-72.339596, 42.924598]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008e76dcf0bb1552c038f92d3a59764540255cc823b81552c0f5d555815a764540437573f1b71552c0677dca31597645401a16a3aeb51552c01f9dbaf259764540732d5a80b61552c0b80721205f7645405969520aba1552c09a22c0e95d76454030bc92e4b91552c0d097defe5c764540f33b4d66bc1552c07880272d5c7645408e76dcf0bb1552c038f92d3a59764540",-72.339420625,42.9246715)
T,_th=uv_transform(ANG)

def massing(s):
 s.walls(-6.1,6.1,-4.0,5.1,0,EAVE)  # 40x30ft nomination-size main inside merged outline; placement unverified
 s.roof_shed_v(-6.1,6.1,-4.0,-0.5,EAVE,TOTAL,over=0.3)  # steep front saltbox slope
 s.roof_shed_v(-6.1,6.1,-0.5,5.1,TOTAL,EAVE,over=0.3)  # long rear saltbox slope
 s.walls(-2.2,2.8,5.1,10.6,0,3.6); s.roof_gable(-2.2,2.8,5.1,10.6,3.6,5.6,axis="v",over=0.25)
 s.walls(2.8,7.5,6.0,10.6,0,2.7); s.roof_shed_v(2.8,7.5,6.0,10.6,3.2,2.7,over=0.2)
def openings(s):
 F=((-6.1,-4.0),(6.1,-4.0)); W=((-6.1,5.1),(-6.1,-4.0)); E=((6.1,-4.0),(6.1,5.1))
 for t in (0.13,0.32,0.68,0.87): s.win(F,t,0.95,1.0,2.9); s.win(F,t,0.95,3.7,5.4)
 s.win(F,0.5,1.05,0.15,2.7,'door'); s.win(F,0.5,0.9,3.7,5.4)
 for seg in (W,E):
  s.win(seg,0.3,0.9,1.0,2.8); s.win(seg,0.3,0.9,3.7,5.3); s.win(seg,0.72,0.9,3.7,5.3); s.win(seg,0.5,0.7,6.3,7.7)
 s.win(W,0.78,1.0,0.15,2.6,'door')
 for t in (0.3,0.7): s.win(((-2.2,10.6),(2.8,10.6)),t,0.85,1.0,2.6)
def refine(s):
 s.chimney(0,0.4,7.4,9.8,1.35,mat='accent'); s.chimney(0.3,8.2,4.8,6.6,0.9,mat='accent')
 s.band(-6.1,6.1,-4.0,5.1,0,0.5,mat='accent',off=0.05)
 s.steps(((-6.1,-4.0),(6.1,-4.0)),0.5,w=1.6,top=0.4,n=2)
 s.box(-0.95,0.95,-4.75,-4.0,2.85,3.05,mat='trim')  # entry hood in photo
 for u in (-0.8,0.8): s.column(u,-4.6,0.35,2.85,0.07)
 for u in (-4.51,-2.20,2.20,4.51):  # shutters flanking regular front sash
  for du in (-0.68,0.68):
   s.box(u+du-0.14,u+du+0.14,-4.14,-4.0,1.0,2.9,mat='accent')
   s.box(u+du-0.14,u+du+0.14,-4.14,-4.0,3.7,5.4,mat='accent')

def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
