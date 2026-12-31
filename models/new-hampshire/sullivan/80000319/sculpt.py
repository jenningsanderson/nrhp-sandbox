#!/usr/bin/env python3
"""Lempster Meetinghouse (80000319), Lempster St., Lempster.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. 1794 meetinghouse moved 1822, originally rectangular 40x50ft, twin stairwell porches at gabled ends (later altered), five-bay frame, post height 24ft, hand-hewn pine timbers; south entrance five-panel double door with moulded cornice/pilasters flanked by three 6/6 sash each side, seven 6/6 above; north six 6/6 each floor plus pulpit window between floors; 1822 bell tower on western gabled end 12ft square, nomination claims 100ft overall, belfry/cupola spire/weathervane, tower three 6/6 windows and two panelled doors. Photos viewed: white clapboard, dark roof, tall west tower with arched belfry, Silver Mt Grange sign (lettering not modelled).
MATCH: Chosen 6ae0769d exact name 'Lempster Meetinghouse' score72.3, 17.7m, 290.5m2; tower notch west + 15.7m body matches 50ft length. Confident. ML width overreaches 40ft body (modelled 12.2m wide inside outline).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 8deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000319"; NAME="Lempster Meetinghouse"; GERS="6ae0769d-6362-4b06-830c-b122d7406569"
ANG=8; EAVE=7.3; TOTAL=21.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.209940075,43.23889105)
FOOTPRINTS=[
 {'gersId': '6ae0769d-6362-4b06-830c-b122d7406569', 'version': 1, 'outline': [[-72.209958, 43.2388104], [-72.2097752, 43.2388285], [-72.2098039, 43.238983], [-72.2099951, 43.2389642], [-72.2099879, 43.2389257], [-72.2100248, 43.2389221], [-72.2100105, 43.238845], [-72.2099652, 43.2388495], [-72.209958, 43.2388104]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000026e2adf36f0d52c0ebf8d456919e4540c2e0f5f46c0d52c0266daaee919e4540b044566d6d0d52c065a6b4fe969e45407fb4498f700d52c018f5ff60969e454091c31671700d52c043d6091e959e454055d6db0b710d52c055e5d6ff949e45404354e1cf700d52c014e81379929e454014d3e011700d52c03e95d39e929e454026e2adf36f0d52c0ebf8d456919e4540",-72.209940075,43.23889105)
T,_th=uv_transform(ANG)
F=((-3.3,-6.1),(12.4,-6.1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.3,12.4,-6.1,6.1,0,EAVE)  # 50x40ft body
    s.roof_gable(-3.3,12.4,-6.1,6.1,EAVE,11.2,axis='u',over=0.35)
    s.walls(-6.4,-2.8,-1.8,1.8,0,15.4)  # 12ft-square west tower
    s.box(-6.75,-2.45,-2.15,2.15,15.4,15.85,mat='trim')
    for t in (0.1,0.24,0.38,0.62,0.76,0.9): s.win(F,t,1.0,1.05,3.25)
    for t in (0.08,0.22,0.36,0.5,0.64,0.78,0.92): s.win(F,t,1.0,4.35,6.55)
    s.win(F,0.5,1.7,0.2,3.25,'door')
    Bk=((12.4,6.1),(-3.3,6.1))
    for t in (0.12,0.27,0.42,0.58,0.73,0.88): s.win(Bk,t,1.0,1.05,3.25); s.win(Bk,t,1.0,4.35,6.55)
    s.win(Bk,0.5,1.1,3.35,4.25,'arch')  # pulpit window between floors
    s.win(((-6.4,-1.8),(-6.4,1.8)),0.5,1.15,0.2,2.8,'door')
    for h0 in (5.2,9.0,12.6): s.win(((-6.4,-1.8),(-6.4,1.8)),0.5,0.85,h0,h0+1.7)
    for seg in (((-6.4,-1.8),(-2.8,-1.8)),((-2.8,1.8),(-6.4,1.8))): s.win(seg,0.5,0.85,9.0,10.7)
    s.walls(-6.05,-3.15,-1.45,1.45,15.85,18.0)  # belfry stage
    for seg in (((-6.05,-1.45),(-3.15,-1.45)),((-3.15,1.45),(-6.05,1.45)),((-6.05,-1.45),(-6.05,1.45))): s.win(seg,0.5,1.25,16.15,17.85,'arch')
    s.box(-6.35,-2.85,-1.75,1.75,18.0,18.4,mat='trim')
    s.walls(-5.35,-3.85,-0.75,0.75,18.4,19.7)  # cupola
    s.pyramid(-4.6,0,1.05,1.05,19.7,20.7)
    s.column(-4.6,0,20.7,TOTAL,0.04)  # weathervane mast
    s.band(-3.3,12.4,-6.1,6.1,6.9,7.3,mat='trim',off=0.09)
    s.chimney(9.5,0,10.2,12.0,0.7)
    s.steps(F,0.5,w=2.1,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m = documented 24ft post height; ridge 11.2m; tower/belfry/cupola to 21m by photo proportion (nomination 100ft overall claim not followed literally).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
