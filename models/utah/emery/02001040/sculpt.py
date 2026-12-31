#!/usr/bin/env python3
"""Lemmon, Leander, House (45 West Center, Huntington).
Evidence: Lemmon House (c.1901): one-story wood-frame drop/novelty-siding hall-parlor house on stone foundation, primary facade north with classical tripartite symmetry, central door with transom flanked by coupled 2/2 windows with Greek Revival pediments, classical cornice, rear lean-to (saltbox-like break in pitch), smaller rear addition with pyramidal roof, later east extension with partial gable and brick chimney, decorative corbelled main chimney at ridge.
MATCH: Score 39.4 with margin, 0.6 m, 135 m2, 11.9x12.6 m; convergent.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="02001040"; NAME='Lemmon, Leander, House'; GERS="3c87ece3-e036-4cf7-9bed-46db262e0e72"
ANG=0; EAVE=3.5; TOTAL=6.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.55, 0.45, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-110.96560051666667, 39.32605776666667)
FOOTPRINTS=[
 {'gersId': '3c87ece3-e036-4cf7-9bed-46db262e0e72', 'version': 1, 'outline': [[-110.9656794, 39.3261219], [-110.9656813, 39.3260089], [-110.9655774, 39.326008], [-110.9655764, 39.3260439], [-110.9655453, 39.3260439], [-110.9655433, 39.32612], [-110.9656794, 39.3261219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f05af8b0cdbd5bc03381c75cbea94340f676f0b8cdbd5bc03bdadda8baa943406eb02605ccbd5bc0001e51a1baa9434086f2f400ccbd5bc0b8c777cebba943409e93837ecbbd5bc0b8c777cebba94340cd172076cbbd5bc02849d74cbea94340f05af8b0cdbd5bc03381c75cbea94340",-110.96560051666667,39.32605776666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.band(-6.6564,5.627,-5.3012,6.8893,0,0.55,mat='accent',off=0.1)  # stone foundation perimeter, no slab
    s.walls(-6.5564,4.527,0.5,6.7893,0.55,3.5)  # hall-parlor main block, facade north
    s.roof_gable(-6.5564,4.527,0.5,6.7893,3.5,6.0,axis='u',over=0.45)  # ridge E-W
    s.walls(-6.5564,3.327,-2.6,0.5,0.55,2.6); s.roof_shed_v(-6.5564,3.327,-2.6,0.5,2.6,3.9,over=0.25)  # rear lean-to
    s.walls(-6.5564,-0.5,-5.2012,-2.6,0.55,2.6); s.pyramid(-3.5,-3.9,2.9,1.55,2.6,4.0)  # rear pyramidal-roof addition
    s.walls(3.327,5.527,-1.5,2.5,0.55,2.9); s.roof_gable(3.327,5.527,-1.5,2.5,2.9,4.4,axis='v',over=0.3)  # east extension
    W((-6.5564,6.7893),(4.527,6.7893),[0.5],1.1,0.55,2.75,'door'); W((-6.5564,6.7893),(4.527,6.7893),[0.5],1.0,2.85,3.25)  # central door + separate transom
    W((-6.5564,6.7893),(4.527,6.7893),[0.135,0.265,0.735,0.865],0.78,1.0,3.05)  # coupled 2/2 pairs, regular
    W((-6.5564,0.5),(-6.5564,6.7893),[0.5],1.0,1.1,3.0); W((4.527,0.5),(4.527,6.7893),[0.5],1.0,1.1,3.0)
    W((-6.5564,-2.6),(3.327,-2.6),[0.6],0.95,1.1,2.7); W((-6.5564,-5.2012),(-0.5,-5.2012),[0.5],0.95,1.1,2.7)
    s.band(-6.5564,4.527,0.5,6.7893,3.25,3.52,mat='trim',off=0.09)  # classical cornice
    for u in (-4.34,2.31): s.box(u-1.15,u+1.15,6.66,6.94,3.08,3.32,mat='trim'); s.box(u-0.8,u+0.8,6.68,6.92,3.32,3.48,mat='trim')  # pediments centred on coupled pairs
    s.chimney(-1.8,3.7,5.2,6.7,0.8,mat='accent'); s.chimney(4.427,0.5,4.4,5.8,0.7,mat='accent')
    s.brackets(((-6.5564,6.95),(4.527,6.95)),3.25,n=14)  # classical cornice dentils, north
    s.box(-2.35,-1.25,3.25,4.15,6.45,6.75,mat='accent')  # corbelled ridge-chimney cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.5/ridge 6.0 m one-story steep-roof photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
