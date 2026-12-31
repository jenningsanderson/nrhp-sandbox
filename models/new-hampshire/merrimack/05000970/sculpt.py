#!/usr/bin/env python3
"""Stanley Tavern (05000970), 371 Main St., Hopkinton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Stanley Tavern 1791, late Georgian/early Federal two-story wood-frame hip-roof centre-chimney tavern, rear one-story kitchen raised to two stories c.1800 with rear chimney, wood shingle roofs, weatherboard, 9/6 windows, north facade five second-story windows above four first-story, Georgian centre doorway five lights above eight-panel door, granite entry step. 1875 wing/porches demolished 2000, restored c.1800 appearance. Photo viewed (north front, hip roof, massive centre chimney, shed left).
MATCH: Top 8d013502 score37.4 dist2.6m but 648.3m2 merged ML footprint (tavern+grocery/firehouse/south block); tavern modelled in NE portion u2.7..15.1 (12.4m five-bay front at v=12.6) with rear ell south to v=-3.3, rest of merged footprint not modelled. REJECTED 255a61f0 267.3m2 west trapezoid as grocery/shed ML blob. identity_held: assumptive merged-footprint subdivision.
Anchor = footprint ring vertex-mean (-71.6734454,43.1915841), never NRHP point [-71.67355587999998, 43.191422773000056].
Frame: u at -15.6deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="05000970"; NAME="Stanley Tavern"; GERS="8d013502-b0cc-493b-9d57-e9665419b723"
ANG=-15.6; EAVE=6.2; TOTAL=9.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.5, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.6734454,43.1915841)
FOOTPRINTS=[
 {'gersId': '8d013502-b0cc-493b-9d57-e9665419b723', 'version': 4, 'outline': [[-71.673644, 43.1915928], [-71.673471, 43.1915579], [-71.6735324, 43.1913962], [-71.6733381, 43.191357], [-71.6732243, 43.1916567], [-71.6733724, 43.1916866], [-71.673385, 43.1916532], [-71.6734263, 43.1916615], [-71.6734415, 43.1916216], [-71.6736194, 43.1916575], [-71.673644, 43.1915928]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006249b9fb1ceb51c01513e51c869845407cf31b261aeb51c02de521f884984540f8b2a3271beb51c012cab1ab7f984540a6a9aff817eb51c02b6edc627e984540d7d75f1b16eb51c09747ed3488984540dc018d8818eb51c06c0abf2f899845407c2766bd18eb51c03d169117889845400bb19f6a19eb51c07f33315d889845403a9160aa19eb51c0859a7c0e87984540e03c8b941ceb51c03d44a33b889845406249b9fb1ceb51c01513e51c86984540",-71.6734454,43.1915841)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u ESE along Main St front, v NNE; north front v=12.6
    s.walls(2.7,15.1,4.0,12.6,0,6.2)  # main tavern block
    s.roof_hip(2.7,15.1,4.0,12.6,6.2,9.0,4.2,over=0.4)
    s.walls(5.0,13.0,-3.3,4.0,0,5.6)  # rear kitchen ell, two-story c.1800
    s.roof_gable(5.0,13.0,-3.3,4.0,5.6,7.8,axis='v',over=0.3)

    F=((2.7,12.6),(15.1,12.6))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.9,1.1,2.9); s.win(F,t,0.9,4.0,5.7)
    s.win(F,0.5,1.25,0.15,3.0,'door'); s.win(F,0.5,0.9,4.0,5.7)
    for seg in (((15.1,12.6),(15.1,4.0)),((2.7,4.0),(2.7,12.6))):
        for t in (0.3,0.7):
            s.win(seg,t,0.85,1.1,2.9); s.win(seg,t,0.85,4.0,5.7)
    for t in (0.25,0.5,0.75):
        s.win(((5.0,-3.3),(13.0,-3.3)),t,0.85,1.1,2.8)
        s.win(((5.0,-3.3),(13.0,-3.3)),t,0.85,3.8,5.3)

    s.chimney(8.9,8.3,8.0,10.2,w=1.5,mat='accent')  # five-flue centre chimney
    s.chimney(9.0,0.5,6.8,8.8,w=1.0,mat='accent')  # rear chimney
    s.box(7.9,9.9,12.55,12.85,3.0,3.35,mat='trim')  # Georgian door entablature/five-light head
    for u in (8.05,9.75): s.box(u-0.16,u+0.16,12.55,12.82,0.15,3.0,mat='trim')
    s.band(2.7,15.1,4.0,12.6,5.85,6.2,mat='trim',off=0.09)
    s.steps(F,0.5,w=2.2,top=0.45,n=2)  # granite entry block
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/hip ridge 9.0m from two-story form and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
