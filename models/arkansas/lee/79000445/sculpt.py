#!/usr/bin/env python3
"""Elks Club (79000445), 67 W. Main St., Marianna, Arkansas.
Evidence: 1911 red-brick Elks Club, horizontal massing, wide bracketed overhangs, central covered porch on two outer brick posts + two inner Doric columns with simple pediment set back from roofline, iron balconies under outer second-story front (north) windows, one-story east wing with balcony entered by French doors from ballroom, stained-glass elk window filling south stair wall. Section 7 read; photo pages in Text PDF not separately rendered - text-led.
MATCH: 8b6cd86d score 90.0 point-in-footprint, 443.8m2, margin 64.5 over library candidate; name in Overture is current Chamber use (east wing). Identity confident.
Frame: u width 21.4m at 0deg, v depth 22.7m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000445"; NAME="Elks Club"; GERS="8b6cd86d-cc91-434c-b18c-b81b74d5d084"
ANG=0; EAVE=7.4; TOTAL=9.0; W=21.4; D=22.7
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.75, 0.55, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-90.75989041,34.77323796)
FOOTPRINTS=[
 {'gersId': '8b6cd86d-cc91-434c-b18c-b81b74d5d084', 'version': 3, 'outline': [[-90.7599204, 34.7733321], [-90.7600068, 34.7733312], [-90.7600042, 34.773159], [-90.7599601, 34.7731594], [-90.7599596, 34.7731261], [-90.7598326, 34.7731274], [-90.759833, 34.7731577], [-90.7597696, 34.7731584], [-90.7597724, 34.7733337], [-90.7598531, 34.7733328], [-90.7598529, 34.7733192], [-90.7599202, 34.7733185], [-90.7599204, 34.7733321]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000c642c89a2b056c03739d78bfc62414035af8ff3a3b056c0fc7c4a84fc624140a6f4a7e8a3b056c0d5cdc5dff6624140f4f0af2fa3b056c028cc20e3f66241400012972da3b056c08e97c9cbf5624140d1dbe918a1b056c01d52b1d6f5624140fb5a971aa1b056c04613ded4f6624140ae1fac10a0b056c05850bddaf6624140d2996a1ca0b056c085324399fc624140e990e56ea1b056c04976b691fc62414054d10e6ea1b056c038afa01ffc62414077a45588a2b056c02672c119fc6241400c642c89a2b056c03739d78bfc624140",-90.75989041,34.77323796)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2-4.5,-D2,D2,0,7.4); s.roof_hip(-W2,W2-4.5,-D2,D2,7.4,9.0,3.2,over=0.7)
    s.walls(W2-4.5,W2,-D2+2,D2-1,0,3.8); s.box(W2-4.5,W2,-D2+2,D2-1,3.8,4.05,mat='roof')
    F=((-W2,D2),(W2-4.5,D2)); E=((W2,-D2+2),(W2,D2-1)); Bk=((W2-4.5,-D2),(-W2,-D2))
    for t in (0.12,0.3,0.7,0.88): s.win(F,t,1.1,1.1,3.1); s.win(F,t,1.1,4.4,6.6)
    s.win(F,0.5,1.7,0.2,3.2,'door'); s.win(F,0.5,1.3,4.4,6.6)
    s.win(Bk,0.5,3.4,3.4,6.8)
    for t in (0.25,0.5,0.75): s.win(E,t,1.1,1.0,3.0)
    s.win(((W2-4.5,-D2+2),(W2-4.5,D2-1)),0.5,1.8,4.1,6.6,'door')
    s.roof_gable(-3.2,1.2,D2,D2+2.6,4.1,5.3,axis='v',over=0.25)
    for u in (-3.0,1.0): s.box(u-0.35,u+0.35,D2+2.25,D2+2.6,0,4.1,mat='wall')
    for u in (-1.9,-0.1): s.column(u,D2+2.4,0,4.1,0.17)
    for cu in (-8.6,4.6):
     s.box(cu-1.0,cu+1.0,D2,D2+0.85,4.15,4.32,mat='accent'); s.rail(((cu-1.0,D2+0.82),(cu+1.0,D2+0.82)),4.32,5.05,n=7)
    s.rail(((W2-4.5,D2-1),(W2,D2-1)),4.05,4.95,n=7); s.brackets(F,7.25,n=12)
    s.steps(F,0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.0m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
