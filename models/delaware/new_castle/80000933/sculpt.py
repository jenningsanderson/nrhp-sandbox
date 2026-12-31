#!/usr/bin/env python3
"""Monterey (N of Odessa on Bayview Rd., Odessa).
Evidence: NPS Text Sec.7 + Photos facade viewed. Quoted: 'two-story, five bay house of full Georgian plan - center hall, double pile with an original ell to the rear and a frame, two-story addition to the extreme rear'; 'brick laid in common bond'; 'low hipped roof of metal with standing seams' over 'modillion block cornice'; 'Four chimneys rise, two each, from both sides of the interior walls of the main block... A fifth chimney rises from the south end wall of the ell'; 'windows are six-over-six... six feet in overall height'; centre door portico 'flat-roofed with a balustraded parapet' on piers/pilasters; identical east porch.
MATCH: Accept top candidate (score 73.9, exact name 'Monterey', dist 21.1 m, polygon-overlap 1.00). Footprint merged main+ell+addition: main block read as north block u-9.8..5.0, v0..11.6; ell as south-east block u-2..8.4, v-11.9..-2; frame addition SW u-5.5..-2, v-12.2..-7.9; connector/porch strip between, flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000933"; NAME="Monterey"; GERS="b35f0699-f13e-4a9a-8b65-3fd02a1fafcd"
ANG=0; EAVE=7.2; TOTAL=10.4
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.6436087, 39.49092505)
FOOTPRINTS=[
 {'gersId': 'b35f0699-f13e-4a9a-8b65-3fd02a1fafcd', 'version': 2, 'outline': [[-75.6435495, 39.4910316], [-75.6437223, 39.4910268], [-75.6437238, 39.4909239], [-75.643697, 39.490926], [-75.6436943, 39.4909032], [-75.6436407, 39.4909032], [-75.6436326, 39.4908535], [-75.6436728, 39.4908535], [-75.6436728, 39.4908142], [-75.6435092, 39.4908184], [-75.6435119, 39.4909074], [-75.6435575, 39.4909053], [-75.6435575, 39.490955], [-75.6435226, 39.490957], [-75.6435226, 39.4910109], [-75.6435521, 39.4910109], [-75.6435495, 39.4910316]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000dcf63dea2fe952c0baa69b1fdabe43402d8d04bf32e952c0d2ba57f7d9be43400a2a4fc532e952c092a92798d6be434022e2e65432e952c0c860c5a9d6be4340c9c7934932e952c039c082ead5be4340f937c36831e952c039c082ead5be4340ede8c94631e952c046d09849d4be4340c95466ef31e952c046d09849d4be4340c95466ef31e952c0cab4ecffd2be4340352b36412fe952c035232823d3be43408e45894c2fe952c0a42ebe0dd6be43401de6cb0b30e952c06f7720fcd5be43401de6cb0b30e952c062670a9dd7be4340294f6a792fe952c0035fd1add7be4340294f6a792fe952c061bdf671d9be43406ab125f52fe952c061bdf671d9be4340dcf63dea2fe952c0baa69b1fdabe4340",-75.6436087,39.49092505)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-9.8,5.0,0,11.6,0,7.2); s.roof_hip(-9.8,5.0,0,11.6,7.2,9.2,inset=4.5,over=0.45)  # main block, low hip
 s.walls(-2.0,8.4,-11.9,-2.0,0,6.0); s.roof_hip(-2.0,8.4,-11.9,-2.0,6.0,7.8,inset=3.5,over=0.35)  # original ell
 s.walls(-5.5,-2.0,-12.2,-7.9,0,5.2); s.roof_gable(-5.5,-2.0,-12.2,-7.9,5.2,6.8,axis='v',over=0.3)  # frame rear addition
 s.walls(-7.4,4.4,-2.4,0,0,3.2); s.roof_shed_v(-7.4,4.4,-2.4,0,3.5,3.2)  # porch/connector strip in merged footprint

def openings(s):
 for t in (0.12,0.31,0.69,0.88):
  s.win(((-9.8,11.6),(5.0,11.6)),t,1.05,1.0,3.4); s.win(((-9.8,11.6),(5.0,11.6)),t,1.0,4.4,6.7)
 s.win(((-9.8,11.6),(5.0,11.6)),0.5,1.5,0.2,3.4,'door'); s.win(((-9.8,11.6),(5.0,11.6)),0.5,1.0,4.4,6.7)
 for t in (0.25,0.5,0.75):
  s.win(((5.0,0),(5.0,11.6)),t,1.0,1.1,3.3); s.win(((5.0,0),(5.0,11.6)),t,0.95,4.4,6.6)
  s.win(((-9.8,11.6),(-9.8,0)),t,1.0,1.1,3.3); s.win(((-9.8,11.6),(-9.8,0)),t,0.95,4.4,6.6)
 for t in (0.2,0.45,0.7,0.9):
  s.win(((8.4,-11.9),(-2.0,-11.9)),t,0.95,1.1,3.2); s.win(((8.4,-11.9),(-2.0,-11.9)),t,0.9,3.9,5.6)
  s.win(((8.4,-2.0),(8.4,-11.9)),t,0.9,1.1,3.1)
 s.win(((-5.5,-12.2),(-2.0,-12.2)),0.5,0.9,1.2,3.0)

def refine(s):
 s.band(-9.8,5.0,0,11.6,6.85,7.2,mat='trim',off=0.14)  # modillion cornice line
 for u in (-5.2,0.4):
  s.chimney(u,3.2,8.0,10.4,w=0.95); s.chimney(u,8.4,8.0,10.4,w=0.95)  # four main chimneys
 s.chimney(3.2,-11.4,6.8,8.6,w=0.85)  # fifth, ell south end
 # Balustraded flat portico, facade centre (Sec.7 + Photo p.1)
 s.box(-4.6,-0.2,11.6,13.6,3.9,4.25,mat='trim')
 for u in (-4.35,-3.5,-1.3,-0.45): s.column(u,13.3,0.2,3.9,0.16)
 s.rail(((-4.6,13.55),(-0.2,13.55)),4.25,5.05,n=11)
 s.steps(((-9.8,11.6),(5.0,11.6)),0.5,w=2.6,top=0.35,n=2)
 # East porch, identical detail simplified
 s.box(5.0,6.9,3.6,8.0,3.9,4.25,mat='trim')
 for v in (3.9,5.8,7.7): s.column(6.6,v,0.2,3.9,0.15)
 s.rail(((6.85,3.6),(6.85,8.0)),4.25,5.05,n=9)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2 m from two storeys with 'eleven foot ceilings', low hip ridge 9.2 m, chimneys 10.4 m, Photo p.1; Overture height 5.02 m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
