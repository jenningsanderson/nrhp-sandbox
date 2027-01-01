#!/usr/bin/env python3
"""Butts County Courthouse (80000982), Courthouse Sq., Jackson.
Evidence: Section 7 text only; Photos PDF not digitized (labelled). Bruce & Morgan High Victorian, brick with stone/terra-cotta trim, cross plan, pyramidally capped bell tower on south corner in 4 stages through open belfry to 4 pedimented clock faces, other 3 corners projecting pavilions with quoins+steep hipped roofs, main facade jutting forward with 1-story entry porch/huge round arch/4 colossal Ionic pilasters, Palladian window flanked by round-arch windows with keystones above, gable with 3 tiny round-arch windows, side entrances 1-story porch triple round-arch crowned by balcony, 5 round-arch 2nd-story courtroom windows with keystones. Confederate monument in square not modelled.
MATCH: score 130.0 point-in-footprint, dist 0, area 734.4m2, name-sim 1.00, margin 105 over next; 22.6x35.2m cross-plan footprint, south notch at entry side. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u east / v north at 0deg from footprint axes. No generator; explicit dimensions."""
import math,sys
from pathlib import Path
REF="80000982";NAME="Butts County Courthouse";GERS="50534706-2ade-4125-b31e-cc1d1049acf0"
ANG=0;EAVE=8.2;TOTAL=18.5
WALL=[0.55, 0.3, 0.24, 1];ROOF=[0.3, 0.32, 0.36, 1];ACCENT=[0.82, 0.78, 0.68, 1];TEXTURE="brick"
ANCHOR=(-83.96692891,33.29471436)
FOOTPRINTS=[{'gersId':'50534706-2ade-4125-b31e-cc1d1049acf0','version':1,'outline':[[-83.9668126, 33.2949377], [-83.9670479, 33.2949334], [-83.9670404, 33.2946469], [-83.9670051, 33.2946476], [-83.9670044, 33.2946196], [-83.9668575, 33.2946223], [-83.9668583, 33.2946532], [-83.9668051, 33.2946542], [-83.9668126, 33.2949377]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("010300000001000000090000001697f441e0fd54c0c1edbf84c0a54040970ae01ce4fd54c0c1bfad60c0a540404afa6afde3fd54c013af57fdb6a540402ce45b69e3fd54c025ec3603b7a54040a3456c66e3fd54c05b615518b6a540401c9947fee0fd54c00e96fb2eb6a540406f97a201e1fd54c0b4d43032b7a54040c9867f22e0fd54c08450943ab7a540401697f441e0fd54c0c1edbf84c0a54040",-83.96692891,33.29471436)
T,_th=uv_transform(ANG)

E=((11,-7),(11,24));W=((-11,24),(-11,-7));N=((-11,24),(11,24));S=((11,-7),(-11,-7))
def build():
 s=UVSculptor(PTS,T,_th)
 # Massing separated: main block, cross arm, 3 steep-hip pavilions, south tower.
 # Widths pulled in so facade/porch sit inside the 22.6m footprint (u +/-11.3).
 s.walls(-8,8,-5,22,0,EAVE);s.roof_hip(-8,8,-5,22,EAVE,10.9,6.8)
 s.walls(-10,10,4,13,0,EAVE);s.roof_gable(-10,10,4,13,EAVE,11.1,axis='u')  # cross arm
 PAV=((7.5,20.5),(-7.5,20.5),(-7.5,-3.5))
 for u,v in PAV:
  s.walls(u-2.7,u+2.7,v-2.7,v+2.7,0,9.0);s.roof_hip(u-2.7,u+2.7,v-2.7,v+2.7,9.0,12.5,1.0)
  s.band(u-2.7,u+2.7,v-2.7,v+2.7,8.65,9.0,mat='trim',off=0.09)
  for cu,cv in ((u-2.7,v-2.7),(u+2.7,v-2.7),(u+2.7,v+2.7),(u-2.7,v+2.7)):  # stacked quoins
   for i in range(9): s.box(cu-0.28,cu+0.28,cv-0.28,cv+0.28,0.3+i*0.95,0.75+i*0.95,mat='trim')
 # Bell tower, 4 stages: shaft / inset stage / OPEN belfry / clock stage / pyramid
 s.walls(4.5,10.5,-9.5,-3.5,0,8.2);s.band(4.5,10.5,-9.5,-3.5,4.0,4.3,mat='trim',off=0.09)
 s.band(4.5,10.5,-9.5,-3.5,7.9,8.2,mat='trim',off=0.09)
 s.walls(5,10,-9,-4,8.2,11.0)
 for cu,cv in ((5.35,-8.65),(9.65,-8.65),(9.65,-4.35),(5.35,-4.35)):
  s.column(cu,cv,11.0,13.0,0.24)  # open belfry corner piers
 s.box(4.9,10.1,-9.1,-3.9,13.0,13.35,mat='trim')
 s.walls(5.2,9.8,-8.8,-4.2,13.35,15.1)  # clock stage
 s.pyramid(7.5,-6.5,2.75,2.75,15.1,18.0);s.column(7.5,-6.5,17.8,18.5,0.06,mat='accent')
 for seg in (((5,-9),(10,-9)),((10,-9),(10,-4)),((10,-4),(5,-4)),((5,-4),(5,-9))):
  s.win(seg,0.5,1.5,11.25,12.9,'arch')  # belfry arches, 4 faces
 for seg in (((5.2,-8.8),(9.8,-8.8)),((9.8,-8.8),(9.8,-4.2)),((9.8,-4.2),(5.2,-4.2)),((5.2,-4.2),(5.2,-8.8))):
  s.win(seg,0.5,1.35,13.65,14.95,'disc')  # clock faces, 4 sides
 s.roof_gable(8.6,10.15,-7.6,-5.4,15.0,15.55,axis='u',gable='trim')  # pediment over E clock
 s.roof_gable(4.85,6.4,-7.6,-5.4,15.0,15.55,axis='u',gable='trim')
 s.roof_gable(6.4,8.6,-9.15,-7.6,15.0,15.55,axis='v',gable='trim')
 s.roof_gable(6.4,8.6,-5.4,-3.85,15.0,15.55,axis='v',gable='trim')
 for seg in (((4.5,-9.5),(10.5,-9.5)),((10.5,-9.5),(10.5,-3.5))):
  s.win(seg,0.5,1.0,1.2,3.6,'arch');s.win(seg,0.5,1.0,5.0,7.4,'arch')
 # Main facade jutting forward (east): gable with 3 tiny arches, Palladian
 # flanked by keystoned round-arch windows, entry porch with huge arch below
 s.walls(8,10.2,3.5,13.5,0,8.6);s.roof_gable(8,10.2,3.5,13.5,8.6,11.9,axis='u')
 F=((10.2,3.5),(10.2,13.5))
 for t in (0.38,0.5,0.62): s.win(F,t,0.65,9.0,10.3,'arch')  # gable trio
 s.win(F,0.5,1.9,5.9,8.1,'arch')  # Palladian centre
 for t in (0.27,0.73): s.win(F,t,1.1,5.9,7.8,'arch')  # keystoned flanks (arch adds keystone)
 s.win(F,0.5,1.5,0.3,3.4,'door')
 # Entry porch: huge round arch front, 4 colossal Ionic pilasters, hipped roof
 s.seg((10.2,4.8),(11.3,4.8),0,4.6);s.seg((11.3,12.2),(10.2,12.2),0,4.6)
 s.box(10.2,11.3,4.8,12.2,0,0.45,mat='trim')
 s.win(((11.3,4.8),(11.3,12.2)),0.5,3.1,0.45,4.55,'arch')  # huge entry arch
 for v in (5.35,7.0,10.0,11.65):
  s.column(11.38,v,0.45,4.55,0.27)  # colossal pilasters
  s.box(11.05,11.7,v-0.36,v+0.36,4.3,4.62,mat='trim')  # Ionic capitals
  s.box(11.05,11.7,v-0.36,v+0.36,0.45,0.75,mat='trim')
 s.box(11.0,11.55,4.55,12.45,4.62,5.05,mat='trim')  # entablature
 s.roof_hip(10.0,11.5,4.55,12.45,5.05,5.95,1.1)
 s.steps(((11.3,6.2),(11.3,10.8)),0.5,w=3.0,top=0.45,n=3)
 # Side entrances: triple round-arch porches crowned by balconies (N + S ends);
 # 5 courtroom windows above the north balcony (balcony leads from courtroom)
 for vwall,vout,u0,u1 in ((22,23.6,-5,5),(-5,-6.6,-5,3)):
  seg=((u0,vwall),(u1,vwall))
  for t in (0.25,0.5,0.75): s.win(seg,t,1.25,0.3,3.35,'arch')
  s.box(u0,u1,min(vwall,vout),max(vwall,vout),0,0.4,mat='trim')
  s.box(u0,u1,min(vwall,vout),max(vwall,vout),3.55,3.82,mat='trim')  # balcony floor
  for u in (u0+0.3,(u0+u1)/2,u1-0.3): s.column(u,vout-(0.25 if vout>vwall else -0.25),0.4,3.55,0.16)
  s.rail(((u0,vout),(u1,vout)),3.85,4.65,n=10)
 for t in (0.1,0.3,0.5,0.7,0.9):
  s.win(((-5,22),(5,22)),t,0.95,5.0,7.6,'arch')  # 5 courtroom windows, keystoned
 # Long-wall + pavilion openings, regular arch rhythm, clear of cross arm
 for seg in (((8,-3),(8,3)),((8,14),(8,17.5)),((-8,3),(-8,-3)),((-8,17.5),(-8,14))):
  for t in (0.3,0.7):
   s.win(seg,t,1.0,1.2,3.6,'arch');s.win(seg,t,1.0,5.0,7.4,'arch')
 for u,v in PAV:
  for seg in (((u+2.7,v-2.7),(u+2.7,v+2.7)),((u-2.7,v+2.7),(u+2.7,v+2.7)),((u-2.7,v-2.7),(u-2.7,v+2.7))):
   s.win(seg,0.5,1.0,1.2,3.6,'arch');s.win(seg,0.5,1.0,5.0,7.4,'arch')
 s.band(-8,8,-5,22,7.9,8.2,mat='trim',off=0.09);s.band(-8,8,-5,22,4.0,4.25,mat='trim',off=0.07)
 s.band(-8,8,-5,22,0,0.6,mat='trim',off=0.07)
 s.band(-10,10,4,13,7.9,8.2,mat='trim',off=0.09)
 return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 18.5m tower finial from 2-story+steep roof/belfry text proportion, text-only; no Overture height.",photo_credit="NRHP nomination Text PDF (photos not digitized)")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
