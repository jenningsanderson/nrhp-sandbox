#!/usr/bin/env python3
"""Ferrell-Holt House (609 Jefferson Ave., Moundsville).
Evidence: Italianate masonry house 1877 'Kirkside', nearly square two-story, tall narrow 2/2 sash with heavy moulded segmental heads and sills, doorway right of centre with paneled reveals, segmental hood, sidelights and overlight, paired brackets on dentiled cornice under overhanging eaves, shallow hipped roof, corbel-capped brick chimneys, west kitchen addition removed, front porch removed 1930s. Photos: white-painted brick, 4-bay front, paired side windows, low hip roof.
MATCH: Point-in-footprint score 90, 144.6 m2; footprint trace includes former addition notch, main block modelled, flagged.
Frame u at 2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003678"; NAME='Ferrell-Holt House'; GERS="6fa89685-956a-4d40-9bce-9a6e479ec30e"
ANG=2; EAVE=7.0; TOTAL=9.0
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-80.74755676, 39.91899146)
FOOTPRINTS=[
 {'gersId': '6fa89685-956a-4d40-9bce-9a6e479ec30e', 'version': 1, 'outline': [[-80.747527, 39.9190253], [-80.7476584, 39.9190222], [-80.7476551, 39.9189395], [-80.74747, 39.9189438], [-80.7474733, 39.9190265], [-80.747527, 39.9190253]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000021787c7bd72f54c02ad9fb9ea2f543401a259ea2d92f54c024a6fa84a2f5434002ccc694d92f54c055c03dcf9ff543406f2f698cd62f54c055ee4ff39ff543408688409ad62f54c024d40ca9a2f5434021787c7bd72f54c02ad9fb9ea2f54340",-80.74755676,39.91899146)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-8.6,7.2,-5.5,3.7,0,0.6,mat='trim')
    s.walls(-8.6,7.2,-5.5,3.7,0.6,7.0)
    s.roof_hip(-8.6,7.2,-5.5,3.7,7.0,9.0,inset=3.2,over=0.55)
    W(((-8.6,3.7),(7.2,3.7)),[0.14,0.34,0.72,0.9],0.85,1.3,4.0,'arch'); W(((-8.6,3.7),(7.2,3.7)),[0.14,0.34,0.55,0.72,0.9],0.85,4.8,6.8,'arch')
    W(((-8.6,3.7),(7.2,3.7)),[0.55],1.35,0.6,3.9,'door')
    W(((7.2,-5.5),(7.2,3.7)),[0.28,0.5,0.72],0.85,1.3,4.0,'arch'); W(((7.2,-5.5),(7.2,3.7)),[0.28,0.5,0.72],0.85,4.8,6.8,'arch')
    W(((-8.6,3.7),(-8.6,-5.5)),[0.35,0.65],0.85,1.3,4.0,'arch'); W(((-8.6,3.7),(-8.6,-5.5)),[0.35,0.65],0.85,4.8,6.8,'arch')
    W(((7.2,-5.5),(-8.6,-5.5)),[0.2,0.45,0.7,0.9],0.85,1.3,4.0,'arch'); W(((7.2,-5.5),(-8.6,-5.5)),[0.2,0.45,0.7,0.9],0.85,4.8,6.8,'arch')
    s.band(-8.6,7.2,-5.5,3.7,6.6,7.0,mat='trim',off=0.1)
    s.brackets(((-8.6,3.8),(7.2,3.8)),6.6,n=14); s.brackets(((7.3,-5.5),(7.3,3.7)),6.6,n=8)
    s.chimney(-5.5,-0.9,7.4,9.8,w=0.9); s.chimney(4.2,-0.9,7.4,9.8,w=0.9)
    s.steps(((-8.6,3.7),(7.2,3.7)),0.55,w=1.9,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m / total 9.0 m from nomination description + photo proportion; Overture height None not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
