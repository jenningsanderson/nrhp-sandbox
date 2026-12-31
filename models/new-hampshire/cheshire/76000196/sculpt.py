#!/usr/bin/env python3
"""Fiske, Catherine, Seminary For Young Ladies (76000196), 251 Main St., Keene.
Evidence read/viewed: 1805 foursquare 2-story white-painted brick mansion, hip roof, Federal brick lintels/keystones, Italianate bracketed cornice/hooded 2nd-floor pediments, square open entrance porch triple posts, arched fan+sidelights, rear ell+garage shed, 6 fireplaces. Photo viewed: curved south bay, shuttered sash, porch.
MATCH: REASSIGNED confident identity: rejected top 46ae5e8a 'Allstate' east-side and 0f86ff5b Proctor House; chosen aadc93cb named 'Presidents House' 354.4m2 dist32.4m — nomination common name President's House, Keene State, 251 Main St. Outline includes rear ell + south bay arc.
Frame: u at 0deg from east; explicit dims in massing/openings/refine.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import math, sys
from pathlib import Path
REF="76000196"; NAME="Fiske, Catherine, Seminary For Young Ladies"; GERS="aadc93cb-495b-48f3-8963-ad84827fa7bc"
ANG=0; EAVE=7.2; TOTAL=9.8
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-72.27786174285714, 42.92735771428571)
FOOTPRINTS=[{'gersId': 'aadc93cb-495b-48f3-8963-ad84827fa7bc', 'version': 2, 'outline': [[-72.2779358, 42.9274282], [-72.2780377, 42.9274189], [-72.2780138, 42.9272786], [-72.2779535, 42.9272841], [-72.2779612, 42.9273293], [-72.2779206, 42.927333], [-72.2779183, 42.9273192], [-72.2778649, 42.9273241], [-72.277858, 42.9273157], [-72.277845, 42.9273081], [-72.2778215, 42.9273071], [-72.2778088, 42.9273107], [-72.2778011, 42.9273172], [-72.2777953, 42.9273297], [-72.2777692, 42.9273321], [-72.2777548, 42.9273334], [-72.2777675, 42.9274077], [-72.2777704, 42.9274247], [-72.277773, 42.9274398], [-72.277782, 42.9274926], [-72.2779442, 42.9274778], [-72.2779358, 42.9274282]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000ced83cb3c91152c0af319ef7b57645408623a35ecb1152c09d989aa9b57645408cb564faca1152c0eda3ae10b1764540c2137afdc91152c0e7ccd13eb1764540a4e3c51dca1152c0b00ffcb9b27645409ff87b73c91152c033c005d9b27645406f5dd669c91152c0f8794265b2764540348ddc89c81152c075255d8eb2764540a5bbeb6cc81152c09f48e647b2764540db166536c81152c06f682508b27645400b28d4d3c71152c09fecc1ffb1764540a0a28f9ec71152c08dddf41db2764540bed2437ec71152c057827b54b2764540e11ef065c71152c0040e57bdb2764540827577f8c61152c0f80379d1b2764540a69311bcc61152c087be60dcb2764540111956f1c61152c080c7a64bb5764540fff27ffdc61152c0560042dab57645408ead6708c71152c02001ed58b6764540b85a272ec71152c01924d813b8764540394778d6c91152c00d62b197b7764540ced83cb3c91152c0af319ef7b5764540",-72.27786174285714,42.92735771428571)
T,_th=uv_transform(ANG)

def massing(s):
 s.walls(-6.0,7.7,-2.8,13.0,0,EAVE); s.roof_hip(-6.0,7.7,-2.8,13.0,EAVE,TOTAL,4.2,over=0.4)
 s.cyl(2.5,-2.8,2.7,0,6.9,mat='wall',seg=14); s.cone(2.5,-2.8,3.0,6.9,8.1,mat='roof',seg=14)
 s.walls(-11.8,-6.0,-1.5,6.5,0,3.9); s.roof_gable(-11.8,-6.0,-1.5,6.5,3.9,5.4,axis="u",over=0.25)  # subordinate rear ell
 s.walls(-13.5,-11.8,0.5,5.5,0,2.7); s.roof_shed_u(-13.5,-11.8,0.5,5.5,2.7,3.3,over=0.2)  # low garage shed, distinct from ell
def openings(s):
 F=((7.7,-2.8),(7.7,13.0)); S=((7.7,-2.8),(-6.0,-2.8)); N=((-6.0,13.0),(7.7,13.0))
 for t in (0.14,0.33,0.67,0.86): s.win(F,t,1.0,1.1,3.3); s.win(F,t,1.0,4.5,6.7)
 s.win(F,0.5,1.25,0.2,3.2,'arch'); s.win(F,0.5,1.0,4.5,6.7)
 for t in (0.22,0.5,0.78): s.win(N,t,0.95,1.1,3.2); s.win(N,t,0.95,4.5,6.6)
 for t in (0.18,0.82): s.win(S,t,0.95,1.1,3.2); s.win(S,t,0.95,4.5,6.6)
 for t in (0.3,0.7): s.win(((-6.0,-1.5),(-11.8,-1.5)),t,0.9,1.2,3.1)
 for seg in (((1.4,-5.32),(3.6,-5.32)),((-0.15,-4.55),(1.25,-5.38)),((3.75,-5.38),(5.15,-4.55))):  # curved-bay windows, both floors
  s.win(seg,0.5,0.95,1.1,3.2); s.win(seg,0.5,0.95,4.5,6.6)
def refine(s):
 s.chimney(-2.0,3.0,8.6,10.8,0.95,mat='accent'); s.chimney(-2.0,9.5,8.6,10.8,0.95,mat='accent')
 s.band(-6.0,7.7,-2.8,13.0,6.75,7.2,mat='trim',off=0.1); s.brackets(((7.95,-2.8),(7.95,13.0)),6.8,n=14)
 s.box(7.7,9.3,3.6,7.4,3.55,3.8,mat='trim')
 for v in (3.85,5.5,7.15): s.column(9.15,v,0.2,3.55,0.1)
 s.steps(((7.7,-2.8),(7.7,13.0)),0.5,w=2.0,top=0.45,n=3)
 for v in (-0.59,2.41,5.1,7.79,10.79):  # Italianate hoods over 2nd-floor front sash; keystoned lintels below
  s.box(7.7,7.98,v-0.68,v+0.68,6.7,6.98,mat='trim'); s.box(7.7,7.9,v-0.62,v+0.62,3.3,3.58,mat='trim')

def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
