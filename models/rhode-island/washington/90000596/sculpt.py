#!/usr/bin/env python3
"""Rodman, Gen. Isaac Peace, House (90000596), South Kingstown, Washington County, RI.
Evidence: 1855 2.5-story dressed-granite Italianate, roughly square main block 43x40ft, 3 bays each side, centre entry under bracketed wooden full-width south porch, wide overhanging cornice, low pyramidal hip roof, central square lantern with low hip roof and paired round-arch windows each side.
Evidence: Slightly lower 2.5-story granite service ell 23x20ft rear from east corner of north side; gabled dormers south3/east2/west2, segmental-arch 6/6 sash with arched shutters, full-height sidelight windows flanking front door, 2 brick chimneys main + 1 ell. Photos: corn-shed/stone-wall details ph-01/03, south facade through trees phx-09 viewed; outbuildings not modelled.
Match: Stored candidates at NRHP point are 677-702m2 diagonal strips (neighbours/merged), rejected. Nomination UTM 19/290410/4593040 (NAD27) = (-71.50909,41.46349), ~310m south; chosen 57c50771 from overture-ri-candidates.json there, area306.2m2 vs documented main+ell ~203m2 plus porch: merged/oversize outline. Identity assumptive, held. Mapillary panoramas: none within 300m.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 18 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="90000596"; NAME="Rodman, Gen. Isaac Peace, House"; GERS="57c50771-51d3-453d-be97-076fad4fd97f"
ANG=18; EAVE=7.6; TOTAL=10.6
WALL=[0.70, 0.65, 0.57]; ROOF=[0.32, 0.31, 0.30]; ACCENT=[0.38, 0.27, 0.21]  # dressed granite / asphalt / brick+dark sash
TEXTURE="ashlar"
ANCHOR=(-71.50921598, 41.46330558)
FOOTPRINTS=[
 {'gersId': '57c50771-51d3-453d-be97-076fad4fd97f', 'version': 2, 'outline': [[-71.5091629, 41.4633788], [-71.5091707, 41.4633769], [-71.5091984, 41.4634397], [-71.5092849, 41.4634183], [-71.5092572, 41.4633554], [-71.5093412, 41.4633346], [-71.5092865, 41.4632106], [-71.5092745, 41.4632136], [-71.5092675, 41.4631978], [-71.5091164, 41.4632353], [-71.5091234, 41.4632511], [-71.5091081, 41.4632549], [-71.5091629, 41.4633788]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization, P
# Stage-5 fix round (judge W7): panelize long walls/openings so regular bays
# read (painter-sorted single quads drew triangular shards over openings),
# openings offset proud, explicit documented base colour via stage-5 texture.
PANEL=[True,1.5]; install_panelization(Builder,PANEL)
PTS=footprint_from_wkb("0103000000010000000d0000008af5fc1f96e051c072d41bff4fbb44403625b44096e051c0669c2bef4fbb44403ccbe2b496e051c08395f9fd51bb44402f76b11f98e051c0186f754a51bb444029d082ab97e051c066b6d03a4fbb44405820d50b99e051c0790d558c4ebb4440d672672698e051c08c14257c4abb4440f48b12f497e051c0fe874f954abb44409b5ab6d697e051c0224ac5104abb4440ddf6f35c95e051c027ed574b4bbb44403628507a95e051c0032be2cf4bbb44403de8233a95e051c01b9bc2ef4bbb44408af5fc1f96e051c072d41bff4fbb4440",-71.50921598,41.46330558)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-6.5,6.5,-6.0,6.0,0,7.6); s.roof_hip(-6.5,6.5,-6.0,6.0,7.6,10.2,4.6)
    s.walls(0.5,7.5,5.0,11.5,0,7.0); s.roof_hip(0.5,7.5,5.0,11.5,7.0,9.3,3.2)
    s.box(-6.5,6.5,-8.1,-6.0,0,0.55,mat="trim"); s.box(-6.7,6.7,-8.3,-5.9,3.55,3.85,mat="roof")
    s.walls(-1.25,1.25,-1.25,1.25,9.55,11.15); s.pyramid(0,0,1.55,1.55,11.15,12.05)
    # stage-2 identity/openings
    for u in (-4.2,0,4.2):
        if u: s.win(((-6.5,-6.0),(6.5,-6.0)),(u+6.5)/13.0,1.15,1.0,3.9,"arch")
        s.win(((-6.5,-6.0),(6.5,-6.0)),(u+6.5)/13.0,1.15,4.55,7.05,"arch")
        s.dormer(u,-5.15,"S",7.75,w=1.05,h=1.35,depth=1.35)
    s.win(((-6.5,-6.0),(6.5,-6.0)),0.5,1.45,0.55,3.75,"arch")
    for v in (-3.6,3.6):
        s.win(((6.5,-6.0),(6.5,6.0)),(v+6.0)/12.0,1.1,1.0,3.9,"arch"); s.win(((6.5,-6.0),(6.5,6.0)),(v+6.0)/12.0,1.1,4.55,7.05,"arch")
        s.win(((-6.5,6.0),(-6.5,-6.0)),(6.0-v)/12.0,1.1,1.0,3.9,"arch"); s.win(((-6.5,6.0),(-6.5,-6.0)),(6.0-v)/12.0,1.1,4.55,7.05,"arch")
        s.dormer(5.65,v,"E",7.75,w=1.0,h=1.3,depth=1.3); s.dormer(-5.65,v,"W",7.75,w=1.0,h=1.3,depth=1.3)
    for v in (7.2,10.0):
        s.win(((7.5,5.0),(7.5,11.5)),(v-5.0)/6.5,1.0,1.0,3.6,"arch"); s.win(((7.5,5.0),(7.5,11.5)),(v-5.0)/6.5,1.0,4.3,6.6,"arch")
    s.win(((0.5,11.5),(7.5,11.5)),0.5,1.05,1.0,3.6,"arch"); s.win(((0.5,11.5),(7.5,11.5)),0.5,1.05,4.3,6.6,"arch")
    for seg in [((-1.25,-1.25),(1.25,-1.25)),((1.25,-1.25),(1.25,1.25)),((1.25,1.25),(-1.25,1.25)),((-1.25,1.25),(-1.25,-1.25))]:
        s.win(seg,0.32,0.62,9.85,10.95,"arch"); s.win(seg,0.68,0.62,9.85,10.95,"arch")
    s.chimney(-4.2,-0.5,8.4,10.9,w=0.6,mat="accent"); s.chimney(4.2,-0.5,8.4,10.9,w=0.6,mat="accent"); s.chimney(4.0,9.5,7.9,9.9,w=0.58,mat="accent")  # slim brick stacks near centreline
    for u in (-6.2,-3.1,0,3.1,6.2): s.column(u,-7.9,0.55,3.55,r=0.13)
    # stage-3 materials/refinement
    s.band(-6.5,6.5,-6.0,6.0,7.22,7.72,mat="trim",off=0.22); s.brackets(((-6.5,-6.25),(6.5,-6.25)),7.25,n=15)  # wide overhanging bracketed cornice; s.band(-6.5,6.5,-6.0,6.0,0,0.75,mat="accent",off=0.09)
    s.band(0.5,7.5,5.0,11.5,6.75,7.05,mat="trim",off=0.1)
    for dx in (-1.25,1.25): s.win(((-6.5,-6.0),(6.5,-6.0)),(dx+6.5)/13.0,0.62,0.7,3.7,"arch")  # full-height sidelights flanking centre door
    s.brackets(((-6.5,-8.15),(6.5,-8.15)),3.55,n=13)
    for u in (-4.2,4.2):
        for dx in (-0.82,0.82):
            s.box(u+dx-0.2,u+dx+0.2,-6.14,-6.0,4.55,7.05,mat="accent"); s.box(u+dx-0.2,u+dx+0.2,-6.14,-6.0,1.0,3.9,mat="accent")  # arched shutters both stories, south
    for v in (-3.6,3.6):
        for dv in (-0.82,0.82):
            s.box(6.5,6.64,v+dv-0.2,v+dv+0.2,1.0,3.9,mat="accent"); s.box(-6.64,-6.5,v+dv-0.2,v+dv+0.2,4.55,7.05,mat="accent")  # shutters east/west
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 10.6m from nomination stories/form and photos; Overture height None treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
