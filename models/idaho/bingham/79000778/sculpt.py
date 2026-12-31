#!/usr/bin/env python3
"""St. Paul's Episcopal Church (79000778), 72 N. Shilling Ave., Blackfoot, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). St Paul's Episcopal Church: small frame Gothic Revival, nave approx 18x30ft, all openings pointed arch (main NW entrance in gabled enclosed porch, nave windows, side entrance in small western extension, belfry orifices, convex-triangle window above porch), carpenter-Gothic scrollwork and upright/pendant finials in porch/nave gables, stepped enclosed steeple on ridge near NW end with battered base, belfry and spire (spire, not statue). Photo from northwest: white church, porch double doors, tall steeple with cross, pointed nave windows. Modelled at documented nave scale; footprint 107.1m2 includes porch/extension.
MATCH: Nearest candidate 10.6m, area 107.1m2, at Shilling/Pacific corner per description; score 29.4, assumptive nearest <=25m with matching road. Rejected larger 256-276m2 neighbours south.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 134.5deg, model 5.5x9.1m centre offset (1.0,-0.6) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000778"; NAME="St. Paul's Episcopal Church"; GERS="093a64ff-23de-4add-9811-59f657773a3e"
ANG=134.5; EAVE=3.6; TOTAL=6.4; W=5.50; D=9.10; CU=1.03; CV=-0.59
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-112.342030000,43.187953667)
FOOTPRINTS=[
 {'gersId': '093a64ff-23de-4add-9811-59f657773a3e', 'version': 4, 'outline': [[-112.342103, 43.187993], [-112.342023, 43.187933], [-112.342058, 43.187907], [-112.342031, 43.187887], [-112.341929, 43.187961], [-112.342036, 43.188041], [-112.342103, 43.187993]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004337fb03e5155cc03f70952710984540b5de6fb4e3155cc06a6b44300e98454073d53c47e4155cc041d829560d984540f7cdfdd5e3155cc0fa2b64ae0c98454074232c2ae2155cc034f6251b0f9845407f83f6eae3155cc050a73cba119845404337fb03e5155cc03f70952710984540",-112.342030000,43.187953667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV-D2),(CU+W2,CV-D2)); Bk=((CU+W2,CV+D2),(CU-W2,CV+D2))
L=((CU-W2,CV+D2),(CU-W2,CV-D2)); R=((CU+W2,CV-D2),(CU+W2,CV+D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(CU-W2,CU+W2,CV-D2+1.8,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2+1.8,CV+D2,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(CU-1.7,CU+1.7,CV-D2,CV-D2+1.9,0,2.9)
    s.roof_gable(CU-1.7,CU+1.7,CV-D2,CV-D2+1.9,2.9,4.5,axis='v',over=0.35)
    s.walls(CU-W2-1.5,CU-W2,CV+0.5,CV+3.0,0,2.7)
    s.roof_shed_u(CU-W2-1.5,CU-W2,CV+0.5,CV+3.0,2.75,3.35,over=0.25)
    s.win(F,0.5,1.55,0.1,2.55,'gothic')
    for t in (0.28,0.52,0.76): s.win(L,t,0.85,1.15,3.05,'gothic'); s.win(R,t,0.85,1.15,3.05,'gothic')
    s.win(Bk,0.5,0.95,1.3,3.2,'gothic')
    s.box(CU-0.85,CU+0.85,CV-D2+2.35,CV-D2+4.05,TOTAL-0.7,TOTAL+0.55,mat='wall')
    s.box(CU-0.62,CU+0.62,CV-D2+2.58,CV-D2+3.82,TOTAL+0.55,TOTAL+1.75,mat='wall')
    s.cone(CU,CV-D2+3.2,0.95,TOTAL+1.75,TOTAL+4.1,mat='roof',seg=8)
    s.cyl(CU,CV-D2+3.2,0.05,TOTAL+4.0,TOTAL+4.75,mat='accent',seg=6)
    s.brackets(F,2.95,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
