#!/usr/bin/env python3
"""J. R. Carmichael House (77000411), 149 McDonough Rd., Jackson.
Evidence: Section 7 + Photos 1-2 viewed. 1897-98 Bruce & Morgan Queen Anne, asymmetrical east front, central pedimented gable over columned 2nd-story porch/Palladian dormer, NE round turret with conical cap+finial, wraparound 1-story porch (east+south, curved NE/SE corners in photo), dormers, tall dark brick chimneys (3 on north elevation), stained-glass transoms, weatherboard.
MATCH: score 51.3, dist 8.7m, area 449.4m2, name-sim 0.80 'J. R. Carmichael House', margin 51.3 over next; 24.2x19.4m footprint incl. porch/turret. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u east / v north at 0deg from footprint axes. No generator; explicit dimensions."""
import math,sys
from pathlib import Path
REF="77000411";NAME="J. R. Carmichael House";GERS="71d37d5d-5119-46ba-90e1-51542663e17d"
ANG=0;EAVE=7.4;TOTAL=11.9
WALL=[0.88, 0.84, 0.74, 1];ROOF=[0.36, 0.33, 0.32, 1];ACCENT=[0.16, 0.2, 0.24, 1];TEXTURE="wood"
ANCHOR=(-83.97050645,33.29510865)
FOOTPRINTS=[{'gersId':'71d37d5d-5119-46ba-90e1-51542663e17d','version':1,'outline':[[-83.9703811, 33.2951966], [-83.9706366, 33.2951916], [-83.9706318, 33.2950207], [-83.9703763, 33.2950257], [-83.9703811, 33.2951966]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("01030000000100000005000000044a54b91afe54c0f8718f00c9a540403e53f9e81efe54c0e7069ed6c8a540404a5dd7d41efe54c04f12013dc3a54040105432a51afe54c0607df266c3a54040044a54b91afe54c0f8718f00c9a54040",-83.97050645,33.29510865)
T,_th=uv_transform(ANG)

E=((9,-8),(9,8));S=((9,-8),(-11,-8));N=((-11,8),(9,8));W=((-11,8),(-11,-8))
def build():
 s=UVSculptor(PTS,T,_th)
 # Massing: steep main hip broken by cross-gables (front + north bays), turret
 s.walls(-11,9,-8,8,0,EAVE);s.roof_hip(-11,9,-8,8,EAVE,11.0,6.5)
 for u0,u1 in ((-7.5,-3.5),(1.5,5.5)):  # projecting gabled bays, north elevation (Photo 2)
  s.walls(u0,u1,8,8.7,0,EAVE);s.roof_gable(u0,u1,5.5,8.7,EAVE,9.9,axis='v')
 s.cyl(9.3,6.8,2.3,0,8.7);s.cone(9.3,6.8,2.65,8.7,11.2,seg=16)  # NE turret
 # Wraparound porch: hipped roofs (not flat slabs), pulled inside footprint edge
 s.box(9,11.8,-8.6,4.6,0,0.45,mat='trim');s.roof_hip(9,11.8,-8.6,4.6,3.3,4.0,1.3)
 s.box(-10,9,-9.7,-8,0,0.45,mat='trim');s.roof_hip(-10,9,-9.7,-8,3.3,3.95,0.8)
 # Central entrance mass (Section 7): 1st-story pediment on grouped small
 # columns, OPEN columned 2nd-story porch above, tall pedimented gable over it
 s.roof_gable(9.6,11.9,-2.7,2.7,3.55,4.75,axis='u',gable='trim')
 for v in (-2.35,-1.95,1.95,2.35): s.column(11.55,v,0.45,3.55,0.11)
 s.box(8.8,11.3,-3.3,3.3,3.9,4.1,mat='trim')  # 2nd-story porch deck
 for v in (-2.95,-2.5,2.5,2.95): s.column(11.05,v,4.1,7.0,0.11)  # grouped porch columns
 for v in (-3.05,3.05): s.column(9.7,v,4.1,7.0,0.11)
 s.rail(((11.05,-2.5),(11.05,-0.7)),4.15,4.95,n=5);s.rail(((11.05,0.7),(11.05,2.5)),4.15,4.95,n=5)
 s.rail(((9.7,-3.05),(11.05,-3.05)),4.15,4.95,n=4);s.rail(((9.7,3.05),(11.05,3.05)),4.15,4.95,n=4)
 s.box(8.8,11.4,-3.5,3.5,7.0,7.25,mat='trim')  # entablature
 s.brackets(((11.35,-3.3),(11.35,3.3)),7.0,n=9)  # dentils
 s.roof_gable(7.6,11.3,-3.3,3.3,7.25,10.9,axis='u',gable='trim')  # tall pedimented gable
 for v in (-1.7,0,1.7): s.box(11.28,11.38,v-0.07,v+0.07,7.25,8.7,mat='trim')  # strapwork strips
 # Openings: regular rhythm; entry recessed behind porch, porch back-wall door
 s.win(E,0.5,1.4,0.45,2.9,'door');s.win(E,0.5,1.3,4.1,6.7,'door')
 for t in (0.18,0.82):
  s.win(E,t,1.0,1.0,2.9);s.win(E,t,1.0,4.4,6.6)
 s.win(E,0.7625,0.85,4.4,6.6)  # paired window beside turret bay
 for t in (0.3875,0.6125): s.win(E,t,0.8,4.4,6.6,'arch')  # stained-glass flanking porch door
 # Palladian motif in gable: tripartite, centre arch + smaller side lights
 G=((11.3,-3.3),(11.3,3.3))
 s.win(G,0.5,1.2,7.5,9.7,'arch')
 for t in (0.325,0.675): s.win(G,t,0.6,7.5,8.8)
 for t in (0.15,0.35,0.55,0.75,0.92):
  s.win(S,t,0.95,1.0,2.9);s.win(S,t,0.95,4.4,6.6)
  s.win(N,t,0.95,1.0,2.9);s.win(N,t,0.95,4.4,6.6)
 for u0,u1 in ((-7.5,-3.5),(1.5,5.5)):  # north bay windows, both floors + gable light
  seg=((u0,8.7),(u1,8.7));s.win(seg,0.5,1.0,1.0,2.9);s.win(seg,0.5,1.0,4.4,6.6);s.win(seg,0.5,0.55,7.8,8.9)
 for t in (0.3,0.7):
  s.win(W,t,0.95,1.0,2.9);s.win(W,t,0.95,4.4,6.6)
 # Turret windows seated on cylinder surface (east + north), two floors
 for seg in (((11.55,5.95),(11.55,7.65)),((8.45,9.05),(10.15,9.05))):
  s.win(seg,0.5,0.65,1.1,2.9);s.win(seg,0.5,0.65,4.5,6.5)
 # Refinement
 for v in range(-8,5,2): s.column(11.5,v,0.45,3.3,0.13)
 for u in range(-9,10,3): s.column(u,-9.4,0.45,3.3,0.13)
 s.rail(((11.8,-8.6),(11.8,4.6)),0.5,1.25,n=14);s.rail(((-10,-9.7),(9,-9.7)),0.5,1.25,n=16)
 s.steps(((11.0,-2),(11.0,2)),0.5,w=2.2,top=0.45,n=3)
 s.dormer(-2,-6.4,'S',7.9,w=1.4,h=1.6);s.dormer(7.6,-4.6,'E',7.9,w=1.3,h=1.5)
 s.dormer(-9,3,'W',7.9,w=1.2,h=1.4)
 for u,v in ((-6,4),(1,5),(6,-4)): s.chimney(u,v,7.6,11.6,0.95,mat='accent')
 s.column(9.3,6.8,11.0,11.9,0.05,mat='accent')  # turret finial
 s.band(-11,9,-8,8,7.15,7.4,mat='trim',off=0.08);s.band(-11,9,-8,8,0,0.5,mat='accent',off=0.06)
 return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.9m (finial/chimneys) from 2.5-story Queen Anne photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
