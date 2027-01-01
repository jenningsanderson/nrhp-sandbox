#!/usr/bin/env python3
"""Ada Public Library (89001950), 400 S. Rennie, Ada.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). Ada Public Library, now Ada Arts & Heritage Center: two-story red-brick Colonial Revival Y-plan, 74x108ft, side-gabled ceramic flat-tile roofs, paired exterior gable-wall chimneys, rounded entrance portico with Corinthian columns/balustrade, imposing tower with mansard copper roof + octagonal louvred cupola/domical roof, elliptical fanlight, Palladian windows, stone quoins/trim. Photos 1-2 viewed (front/tower).
MATCH: Chosen 12b8f739 score38.7 dist1.3m area488.4m2 named 'Ada Arts & Heritage Center' - nomination summary says library now known by that name; rejected named 'Ada Public Library' 266.8m away (current library). Y-plan approximated as wing bar + rear stem + tower in 47deg frame. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -16.0..16.0m at 47deg, v -4.0..6.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89001950"; NAME="Ada Public Library"; GERS="12b8f739-b5d5-4499-acdb-04a406400ab1"
ANG=47; EAVE=7.6; TOTAL=10.8; U0=-16.0; U1=16.0; V0=-4.0; V1=6.0
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-96.67673603,34.77109032)
FOOTPRINTS=[
 {'gersId': '12b8f739-b5d5-4499-acdb-04a406400ab1', 'version': 2, 'outline': [[-96.6768792, 34.7711151], [-96.6768792, 34.7709906], [-96.6767733, 34.7709906], [-96.6767116, 34.7709388], [-96.6765694, 34.7710644], [-96.6766204, 34.7711129], [-96.6766217, 34.7711999], [-96.6767478, 34.7711988], [-96.6767458, 34.7711393], [-96.6767646, 34.7711275], [-96.6767833, 34.7711156], [-96.6768792, 34.7711151]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000eed522fd512b58c0d4f94be6b3624140eed522fd512b58c0ff42ead1af6241409593f540502b58c0ff42ead1af624140bab42b3e4f2b58c0d79b621fae6241405c9ebde94c2b58c0108efe3cb26241409d73a6bf4d2b58c00983d7d3b3624140e4501ac54d2b58c0d896a6adb6624140f52801d64f2b58c0735b6ca4b662414025ad9dcd4f2b58c086144db1b4624140cb05781c502b58c0ebc5504eb4624140a7fee66a502b58c0bcb77deab3624140eed522fd512b58c0d4f94be6b3624140",-96.67673603,34.77109032)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,9.6,axis='u',over=0.45)
    s.walls(-5,5,-13.1,V0,0,EAVE); s.roof_gable(-5,5,-13.1,V0,EAVE,9.4,axis='v',over=0.4)
    s.walls(-3.4,3.4,V1-1,11.4,0,11.35)  # taller tower
    # Stage 2: openings/features
    F=((U0,V1),(U1,V1))
    for t in (0.10,0.26,0.74,0.90): s.win(F,t,1.55,1.2,4.2,'arch',mat='roof'); s.win(F,t,1.2,5.2,7.0,mat='roof')  # Palladian centre
    s.win((( -3.4,11.4),(3.4,11.4)),0.5,2.0,0.2,3.6,'door'); s.win(((-3.4,11.4),(3.4,11.4)),0.5,1.3,5.6,7.8); s.win(((-3.4,11.4),(3.4,11.4)),0.5,0.9,8.6,9.6,'disc')
    # Stage 3: materials/refinement
    s.cyl(0,10.2,2.6,3.7,4.0,mat='trim',seg=12)
    for u in (-2.2,2.2): s.column(u,11.2,0.2,3.7,0.16,mat='trim')
    s.pyramid(0,8.2,3.75,3.55,11.35,13.35,mat='roof'); s.cyl(0,8.2,1.2,13.15,14.75,mat='trim',seg=8); s.cone(0,8.2,1.52,14.75,16.05,mat='roof',seg=8)  # mansard+cupola, less squat
    for u in (-15.2,15.2): s.chimney(u,1,7.4,10.95,1.02)  # paired gable chimneys
    s.band(U0,U1,V0,V1,7.15,7.6,mat='trim',off=0.1)

    # Stage 5 fix (judge: Y-plan bar+stem; rounded Corinthian portico,
    # Palladian windows, paired chimneys did not read; tower squat):
    # semicircular portico deck/roof with arc columns+balustrade, Palladian
    # flanks, elliptical fanlight (disc), taller tower/mansard/cupola,
    # enlarged paired chimneys, quoins, stem/tower windows, dark glass.
    for t in (0.10,0.26,0.74,0.90):
        for dt in (-0.037,0.037): s.win(F,t+dt,0.66,1.45,3.85,mat='roof')
    s.win(((-3.4,11.4),(3.4,11.4)),0.5,1.55,4.05,5.25,'disc',mat='roof')
    s.cyl(0,8.8,3.18,0,0.36,mat='trim',seg=14); s.cyl(0,8.8,3.18,3.72,4.05,mat='trim',seg=14)
    arc=[(2.92*math.sin(math.radians(a)),8.8+2.92*math.cos(math.radians(a))) for a in (-62,-31,0,31,62)]
    for u,v in arc: s.column(u,v,0.36,3.72,0.18,mat='trim')
    for a,b in ((arc[0],arc[1]),(arc[3],arc[4])): s.rail((a,b),0.36,1.18,n=6)
    for su in (-1,1):
        for k in range(5): s.box(su*16-.36,su*16+.36,V1-.14,V1+.24,.6+k*1.45,1.38+k*1.45,mat='trim')
        for k in range(6): s.box(su*3.4-.32,su*3.4+.32,11.12,11.52,.7+k*1.7,1.55+k*1.7,mat='trim')
    for seg in (((-5,-13.1),(-5,V0)),((5,V0),(5,-13.1))):
        for t in (0.3,0.6,0.85): s.win(seg,t,1.15,1.4,4.4,mat='roof'); s.win(seg,t,1.0,5.2,7.0,mat='roof')
    s.box(-3.58,3.58,11.22,11.58,7.35,7.72,mat='trim')
    s.steps(((-3.4,11.4),(3.4,11.4)),0.5,w=3.4,top=0.38,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.8m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
