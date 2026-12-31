#!/usr/bin/env python3
"""Hunt Memorial Library (71000049), 6 Main St., Nashua.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1903 Cram Goodhue Ferguson Gothic, red brick Flemish bond + limestone trim, central tower/lantern with clock, north/south/east wings from center, west main entrance, diamond leaded windows, heavy oak doors, 7 roofs. Photos NW view north wing+tower+west entrance and opposite wing/tower view viewed: crenellated square clock tower, tall pointed-arch traceried windows below clock, low hipped-roof wings with narrow slit windows, round stair turret at tower corner.
MATCH: confident: point-in-footprint score90 dist0, footprint wings+tower plan matches; Overture name is current funeral-home use, rejected as identity label not footprint. Chosen GERS cdbb46a1-73da-40a1-b54a-a7156ea2c596 v2 score 90.0 dist 0.0m area 629.9m2. Anchor = footprint ring vertex-mean, never NRHP point [-71.46617995899999, 42.75564086500003].
Frame: u at 27deg, explicit individual dimensions, no procedural generator."""
import math, sys
from pathlib import Path
REF="71000049"; NAME="Hunt Memorial Library"; GERS="cdbb46a1-73da-40a1-b54a-a7156ea2c596"
ANG=27; EAVE=7.0; TOTAL=19.5
WALL=[0.55, 0.25, 0.2, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.1, 0.13, 0.18, 1]; TEXTURE="brick"  # slate-grey roof (stage5: roof-green not evidenced)
ANCHOR=(-71.466063580,42.755718320)
FOOTPRINTS=[{'gersId': 'cdbb46a1-73da-40a1-b54a-a7156ea2c596', 'version': 2, 'outline': [[-71.4662747, 42.7555954], [-71.4662415, 42.7555478], [-71.465997, 42.7556396], [-71.4659836, 42.7556205], [-71.4658975, 42.7556528], [-71.4659111, 42.7556723], [-71.4658783, 42.7556847], [-71.4659235, 42.7557495], [-71.4658809, 42.7557655], [-71.4659979, 42.7559334], [-71.466097, 42.7558962], [-71.4660677, 42.7558543], [-71.4661129, 42.7558373], [-71.4660567, 42.7557568], [-71.4660794, 42.7557482], [-71.4660621, 42.7557235], [-71.4661237, 42.7557003], [-71.4661386, 42.7557217], [-71.4662945, 42.7556631], [-71.466253, 42.7556035], [-71.4662747, 42.7555954]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000f1dcd671d7dd51c007019e59b76045406ea296e6d6dd51c04ac851cab56045402fc214e5d2dd51c001c864ccb86045403b9ee0acd2dd51c0f5d72b2cb86045407172bf43d1dd51c0bf901f3bb9604540fa55ca7cd1dd51c01e7fb3deb9604540a19a37f3d0dd51c0364bb846ba60454006bcccb0d1dd51c0f33b4d66bc60454030551ffed0dd51c0f9f884ecbc6045404d20dbe8d2dd51c0207af76cc2604540e1f08288d4dd51c0d915e934c1604540344e9e0dd4dd51c03f856dd5bf604540996f33cbd4dd51c0694cd246bf6045403a257bdfd3dd51c064dd89a3bc604540b715b13ed4dd51c06481655bbc604540ed5921f6d3dd51c0caa8328cbb604540fed87ff8d4dd51c0e80995c9ba604540ce99fe36d5dd51c05330197dbb60454080f3e2c4d7dd51c0a1a58691b96045405caad216d7dd51c01f9f909db7604540f1dcd671d7dd51c007019e59b7604540",-71.466063580,42.755718320)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-21,2,-10,3,0,6.5); s.roof_hip(-21,2,-10,3,6.5,8.6,4.5,over=0.3)
    s.walls(2,12,-12,-2,0,6.5); s.roof_hip(2,12,-12,-2,6.5,8.4,3.6,over=0.3)
    s.walls(6,15.5,-2,18.5,0,7.0); s.roof_hip(6,15.5,-2,18.5,7.0,9.4,3.8,over=0.3)
    s.walls(3.75,11.25,-1.25,6.25,0,17.2)  # stage5: tower shrunk 11x11 -> 7.5x7.5 to photo proportion
    s.roof_gable(-16,-10,-10,3,6.5,8.8,axis='v',over=0.25); s.roof_gable(6,15.5,4,12,7.0,9.6,axis='u',over=0.25)  # cross roofs toward documented seven
    s.cyl(11.25,6.25,1.3,0,18.6,mat='wall',seg=10); s.cone(11.25,6.25,1.5,18.6,19.5,mat='roof',seg=10)
    W=((-21,-10),(-21,3)); S=((2,-10),(-21,-10)); N=((-21,3),(2,3))
    s.win(W,0.5,2.0,0.2,4.6,'gothic')
    for t in (0.16,0.3,0.7,0.84): s.win(W,t,0.75,1.6,5.2,'gothic')
    for t in (0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.93): s.win(S,t,0.62,1.5,5.0)
    for t in (0.12,0.28,0.44,0.6,0.76,0.9): s.win(N,t,0.62,1.5,5.0)
    NW=((6,-2),(6,18.5)); NE=((15.5,18.5),(15.5,-2)); NN=((6,18.5),(15.5,18.5))
    for t in (0.18,0.34,0.5,0.66,0.82): s.win(NW,t,0.62,1.5,5.4); s.win(NE,t,0.62,1.5,5.4)
    for t in (0.3,0.7): s.win(NN,t,0.9,1.5,5.4,'gothic')
    TW=((3.75,-1.25),(3.75,6.25)); TS=((11.25,-1.25),(3.75,-1.25)); TN=((3.75,6.25),(11.25,6.25)); TE=((11.25,6.25),(11.25,-1.25))
    s.win(TW,0.5,2.4,8.6,14.2,'gothic'); s.win(TS,0.5,2.4,8.6,14.2,'gothic')
    s.win(TN,0.5,2.4,8.6,14.2,'gothic'); s.win(TE,0.5,2.4,8.6,14.2,'gothic')
    for F in (TW,TS,TN,TE): s.win(F,0.5,2.0,14.7,16.9,'disc')
    s.band(3.75,11.25,-1.25,6.25,14.35,14.65,mat='trim',off=0.1); s.band(3.75,11.25,-1.25,6.25,8.25,8.55,mat='trim',off=0.1)
    for u in (4.2,6.0,7.5,9.0,10.8): s.box(u-0.4,u+0.4,-1.5,-1.0,17.2,18.25,mat='wall'); s.box(u-0.4,u+0.4,6.0,6.5,17.2,18.25,mat='wall')
    for v in (-0.8,1.0,2.5,4.0,5.8): s.box(3.5,4.0,v-0.4,v+0.4,17.2,18.25,mat='wall'); s.box(11.0,11.5,v-0.4,v+0.4,17.2,18.25,mat='wall')
    s.box(-21.7,-20.9,-5.6,-1.4,4.6,5.15,mat='trim'); s.steps(W,0.5,w=3.0,top=0.35,n=2)
    s.chimney(-14,-3.5,7.6,9.6,1.0); s.chimney(10.7,13,8.4,10.2,1.0)
    s.band(-21,2,-10,3,6.15,6.5,mat='trim',off=0.08); s.band(6,15.5,-2,18.5,6.65,7.0,mat='trim',off=0.08); s.band(2,12,-12,-2,6.15,6.5,mat='trim',off=0.08)  # limestone eaves bands all wings
    for (u,v) in ((-21,-10),(-21,3),(15.5,18.5),(6,18.5),(12,-12),(2,-12)): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,6.5,mat='trim')  # limestone quoins
    def _diamond(seg,t,h): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,0.42,[(0,h+0.42),(0.5,h),(0,h-0.42),(-0.5,h)],'trim',0.10)
    for t in (0.16,0.3,0.7,0.84):
     for h in (2.6,4.2): _diamond(W,t,h)  # diamond leading, west Gothic windows
    for seg,ts in ((S,(0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.93)),(NW,(0.18,0.34,0.5,0.66,0.82)),(NE,(0.18,0.34,0.5,0.66,0.82))):
     for t in ts:
      for h in (2.6,4.2): _diamond(seg,t,h)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 19.5m from nomination form/story count + photo proportion (documented tower heights where stated); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
