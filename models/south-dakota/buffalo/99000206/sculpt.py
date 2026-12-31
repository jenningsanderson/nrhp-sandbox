#!/usr/bin/env python3
"""Bank of Buffalo County, Gann Valley (99000206). One-part commercial block 1921, 23x35 ft, brick veneer, concrete foundation, shed roof behind brick parapet with corbel bands and concrete arches, east front picture windows + NE brick entry porch, south door + five 1/1 windows with transoms, west 4-light window, SW brick chimney. No generic generator, no photo textures, no Mapillary needed. Held pending re-judge after stage-5 fix."""
FOOTPRINTS=[
 {'gersId': 'b9e3f106-80c8-4fc7-b6db-0527747e0d9d', 'version': 1, 'outline': [[-98.986687, 44.0330258], [-98.9868546, 44.0330254], [-98.9868539, 44.0328955], [-98.9866864, 44.032896], [-98.986687, 44.0330258]]},
]
import math, sys
from pathlib import Path
REF="99000206"; NAME="Bank of Buffalo County"
GERS="b9e3f106-80c8-4fc7-b6db-0527747e0d9d"
ANG=0; EAVE=4.2; TOTAL=5.1
WALL=[0.42, 0.24, 0.18, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-98.986770475, 44.032960675)
WKB="01030000000100000005000000db183be125bf58c04d767d303a0446400f3a32a028bf58c0fa77222d3a044640869b429d28bf58c0c15774eb350446401cdab6de25bf58c0a915a6ef35044640db183be125bf58c04d767d303a044640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(1.35,3.7)  # modelled-block centre (merged footprint origin is outside it)
    # Merged footprint 13.4x14.4 m (incl. taller neighbour). Documented bank
    # 35 ft E-W (10.7 m) x 23 ft N-S (7.0 m): x -4.85..5.85, y 0.2..7.2, so
    # the NE entry porch (x 5.85..6.7) stays inside the footprint east edge.
    s.prism([(-4.85,0.2),(5.85,0.2),(5.85,7.2),(-4.85,7.2)],0,EAVE,mat="wall")
    s.roof_shed_u(-4.85,5.85,0.2,7.2,4.55,4.25,over=0.15)  # shed roof behind parapet
    s.box(5.60,5.95,0.2,7.2,EAVE,4.85,"wall")   # east parapet
    s.box(-4.85,5.85,-0.05,0.35,EAVE,4.85,"wall") # south parapet
    E=((5.85,0.2),(5.85,7.2))
    # Pair of fixed-sash picture windows with transoms + concrete lug sills
    for t in (0.20,0.42):
        s.win(E,t,1.30,0.85,2.70,"rect")
        s.win(E,t,1.30,2.82,3.32,"rect")  # transom
        y=0.2+t*7.0; s.box(5.80,6.02,y-0.78,y+0.78,0.68,0.85,"trim")  # lug sill
    # Recessed NE entry porch inside footprint: brick cheeks, concrete cap,
    # door on the recessed back wall
    s.box(5.85,6.70,5.45,5.78,0,3.5,"wall"); s.box(5.85,6.70,6.92,7.2,0,3.5,"wall")
    s.box(5.80,6.78,5.38,7.28,3.5,3.75,"trim")
    s.win(((5.88,5.78),(5.88,6.92)),0.5,1.0,0.1,2.7,"door")
    s.win(((5.88,5.78),(5.88,6.92)),0.5,1.0,2.82,3.25,"rect")  # entry transom
    # South: secondary door at west end, five 1/1 windows east of it
    S=((5.85,0.2),(-4.85,0.2))
    s.win(S,0.88,1.05,0.1,2.9,"door")
    for t in (0.09,0.20,0.31,0.44,0.57):
        s.win(S,t,1.0,1.1,3.05,"rect"); s.win(S,t,1.0,3.12,3.45,"rect")
    s.win(((-4.85,7.2),(-4.85,0.2)),0.5,1.1,1.5,2.9,"rect")  # west 4-light window
    s.chimney(-4.15,1.0,4.2,5.1,w=0.65,mat="wall")           # SW brick chimney
    s.band(-4.85,5.85,0.2,7.2,0,0.4,mat="trim",off=0.04)      # concrete foundation
    # Two corbel bands (bottom + top of parapet), east and south
    for z0,z1 in ((3.95,4.18),(4.62,4.85)):
        s.box(5.55,6.0,0.2,7.2,z0,z1,"trim"); s.box(-4.85,5.85,-0.10,0.40,z0,z1,"trim")
    # Concrete arches as arches: 5 east + 8 south, on the parapet faces
    for i in range(5):
        s.win(((5.96,0.2),(5.96,7.2)),(0.95+i*1.32)/7.0,0.58,4.22,4.72,"arch",mat="trim")
    for i in range(8):
        s.win(((5.85,-0.06),(-4.85,-0.06)),(0.75+i*1.28)/10.7,0.58,4.22,4.72,"arch",mat="trim")
    # Quarter-arch corner elements, perpendicular to the walls
    s.box(5.85,6.45,0.05,0.32,4.25,4.85,"trim"); s.box(5.85,6.45,7.05,7.32,4.25,4.85,"trim")
    s.box(-5.05,-4.78,-0.45,0.15,4.25,4.85,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending re-judge after stage-5 fix.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'merged',
                "heldReason":'held pending re-judge after stage-5 porch/arch/window fix; stage-3 mean 3.10; merged footprint, block placement inferred'}))
