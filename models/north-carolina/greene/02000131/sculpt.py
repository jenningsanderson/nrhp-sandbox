#!/usr/bin/env python3
"""Edward R. and Sallie Ann Coward House (02000131), Ormondsville.
Evidence: NPS PDFs not digitized. Substitute: NRHP summary -- c.1850 two-story
single-pile three-bay Greek Revival heavy-timber frame dwelling, one-story
rear ell, low hip roof. Weatherboard/white, end chimneys, entry treatment
inferred (no porch documented, none modelled beyond stoop).
MATCH: score 32.7 (<34), nearest 7.3 m, area 200.6 m2, margin 16.2 over
56.8 m2 neighbour; rural single house at NC 1405 address, identity held.
Frame u at 10 deg along facade, front (south) at -v; main block shifted
east within L-shaped footprint, ell at rear-west."""
import sys
from pathlib import Path
REF="02000131"; NAME="Coward, Edward R. and Sallie Ann, House"; GERS="e6cfc655-e01f-49b4-90d0-e1bbbf9be3d9"
ANG=10.0; EAVE=6.9; TOTAL=8.7; W=15.6; D=7.8
WALL=[0.93,0.91,0.85,1]; ROOF=[0.42,0.40,0.38,1]; ACCENT=[0.45,0.28,0.22,1]; TEXTURE="wood"
ANCHOR=(-77.54666235,35.44998233)
FOOTPRINTS=[{'gersId':GERS,'version':4,'outline':[[-77.5466975, 35.449973], [-77.546534, 35.4499486], [-77.5465174, 35.4500226], [-77.5467484, 35.4500571], [-77.5467721, 35.4499514], [-77.5467047, 35.4499413], [-77.5466975, 35.449973]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000084d38217fd6253c0a08a1bb798b94140bb09be69fa6253c0c4f06cea97b941407aec1d24fa6253c0feba2e579ab94140fb4800edfd6253c093ea96789bb9414060f76750fe6253c00ce5e90198b9414073c4b535fd6253c0534f30ad97b9414084d38217fd6253c0a08a1bb798b94140",*ANCHOR)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.3,9.3,-3.9,3.9
F=((U1,V0),(U0,V0)); Bk=((U0,V1),(U1,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.2,over=0.45)
    s.walls(U0,U0+6.2,V1,V1+5.6,0,3.4)                 # one-story rear ell
    s.roof_gable(U0,U0+6.2,V1,V1+5.6,3.4,5.0,axis='v',over=0.3)
def openings(s):
    for t in (0.18,0.82):
        s.win(F,t,1.05,1.05,3.25); s.win(F,t,1.05,4.35,6.35)
    s.win(F,0.5,1.55,0.25,3.15,'door'); s.win(F,0.5,1.05,4.35,6.35)
    for seg in (Lf,Rt):
        s.win(seg,0.5,1.0,1.05,3.25); s.win(seg,0.5,1.0,4.35,6.35)
    s.win(((U0,V1+5.6),(U0+6.2,V1+5.6)),0.5,1.0,1.0,2.9)
    s.win(((U0+6.2,V1),(U0+6.2,V1+5.6)),0.5,1.0,1.0,2.9)
def refine(s):
    s.band(U0,U1,V0,V1,6.55,6.9,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='accent',off=0.05)
    s.chimney(U0+0.55,0,6.2,9.2,0.8,mat='accent')
    s.chimney(U1-0.55,0,6.2,9.2,0.8,mat='accent')
    s.box(0.2,2.8,V0-1.3,V0,0.28,0.48,mat='trim')      # entry stoop (inferred)
    s.steps(((U1,V0-1.3),(U0,V0-1.3)),0.405,w=1.9,top=0.48,n=3)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.9m/total 8.7m inferred two-story low hip; Overture height 4.64m rejected.",
 photo_credit="NPS PDFs not digitized; web NRHP summary")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
