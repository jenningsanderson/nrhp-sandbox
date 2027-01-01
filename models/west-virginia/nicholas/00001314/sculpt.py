#!/usr/bin/env python3
"""Nicholas County Bank (800 Main St., Summerville).
Evidence: Neoclassical Revival bank 1923, two-story native sandstone, rectangular 40x60 ft, flat roof, three bays front five side, one-story flat entrance portico with Doric columns, cast-stone balustrades on portico and roof, metal frieze/cornice with bank lettering (not modelled), leaded-glass doors/transom in stone surround with pediment, paired 3/1 and 4/1 second-floor windows, cast-stone lintels/sills. Photos: stone front, tall portico columns, entablature, large first-floor windows.
MATCH: Point-in-footprint score 90, 176.2 m2 17.9x9.8 m vs nomination 18.3x12.2 m; accepted, width shortfall flagged.
Frame u at 88 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001314"; NAME='Nicholas County Bank'; GERS="4f512671-5486-4ebc-8e0f-e18083c3f9af"
ANG=88; EAVE=8.2; TOTAL=9.8
WALL=[0.66, 0.58, 0.48, 1]; ROOF=[0.34, 0.34, 0.35, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-80.850656275, 38.280966649999996)
FOOTPRINTS=[
 {'gersId': '4f512671-5486-4ebc-8e0f-e18083c3f9af', 'version': 4, 'outline': [[-80.8507158, 38.2808871], [-80.8506033, 38.2808843], [-80.8505967, 38.2810462], [-80.8507093, 38.281049], [-80.8507158, 38.2808871]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000031ccae20723654c0242fc61bf4234340a9d7d248703654c0dc3a4904f42343407925242d703654c021d56652f9234340cc796b05723654c069c9e369f923434031ccae20723654c0242fc61bf4234340",-80.850656275,38.280966649999996)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: plan widened to documented 40x60 ft (12.2 x 18.3 m);
    # dark hip cap replaced by flat roof behind parapet with cast-stone
    # roof balustrade; lettered frieze band; pedimented door surround.
    # Footprint trace 17.9x9.8 m is narrower than documented (partial).
    s.box(-9.15,9.15,-6.1,6.1,0,0.7,mat='trim')
    s.walls(-9.15,9.15,-6.1,6.1,0.7,8.2)
    s.box(-8.8,8.8,-5.75,5.75,8.35,8.6,mat='roof')  # flat roof deck
    s.band(-9.15,9.15,-6.1,6.1,8.2,9.05,mat='trim',off=0.16)  # parapet/cornice
    # roof balustrade around parapet top
    s.rail(((9.25,-6.15),(9.25,6.15)),9.05,9.8,n=24)
    s.rail(((-9.25,6.15),(-9.25,-6.15)),9.05,9.8,n=24)
    s.rail(((-9.25,6.15),(9.25,6.15)),9.05,9.8,n=36)
    s.rail(((9.25,-6.15),(-9.25,-6.15)),9.05,9.8,n=36)
    # portico
    s.box(9.15,10.75,-2.2,2.2,0.7,1.15,mat='trim')
    for v in (-1.8,1.8): s.column(10.5,v,1.15,5.4,r=0.28)
    s.box(9.05,10.9,-2.45,2.45,5.4,6.05,mat='trim')
    s.rail(((10.8,-2.35),(10.8,2.35)),6.05,6.85,n=10)
    W(((9.15,-6.1),(9.15,6.1)),[0.18,0.82],1.7,1.3,4.8); W(((9.15,-6.1),(9.15,6.1)),[0.16,0.28,0.44,0.56,0.72,0.84],0.75,5.9,7.8)
    W(((9.15,-6.1),(9.15,6.1)),[0.5],1.7,0.7,4.2,'door'); W(((9.15,-6.1),(9.15,6.1)),[0.5],1.6,4.25,4.85)  # leaded transom
    # pedimented stone door surround: pilasters + triangular pediment
    for dv in (-1.05,1.05): s.box(9.15,9.35,dv-0.16,dv+0.16,0.7,4.95,mat='trim')
    s.roof_gable(9.1,9.55,-1.35,1.35,4.95,5.5,axis='u',over=0.05)
    for seg in [((-9.15,6.1),(9.15,6.1)),((9.15,-6.1),(-9.15,-6.1))]:
        W(seg,[0.12,0.3,0.5,0.7,0.88],1.25,1.3,4.8); W(seg,[0.1,0.24,0.36,0.5,0.62,0.76,0.9],0.75,5.9,7.8)
    W(((-9.15,6.1),(-9.15,-6.1)),[0.3,0.7],1.1,1.3,4.8); W(((-9.15,6.1),(-9.15,-6.1)),[0.3,0.7],0.8,5.9,7.8)
    s.band(-9.15,9.15,-6.1,6.1,5.35,5.7,mat='trim',off=0.08)
    # lettered metal frieze: dark band + raised letter ticks (front/sides)
    s.band(-9.15,9.15,-6.1,6.1,7.82,8.2,mat='accent',off=0.09)
    for i in range(21):  # NICHOLAS COUNTY BANK letter blocks, front
        v=-4.6+i*0.46
        if i in (8,15): continue  # word spaces
        s.box(9.2,9.3,v-0.13,v+0.13,7.88,8.14,mat='trim')
    for i in range(25):
        u=-7.2+i*0.6
        s.box(u-0.13,u+0.13,6.15,6.25,7.88,8.14,mat='trim')
        s.box(u-0.13,u+0.13,-6.25,-6.15,7.88,8.14,mat='trim')
    s.steps(((10.75,-2.2),(10.75,2.2)),0.5,w=2.6,top=1.15,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2 m / total 9.2 m from nomination description + photo proportion; Overture height 6.277881145477295 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
