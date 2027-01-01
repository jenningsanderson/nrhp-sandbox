#!/usr/bin/env python3
"""Franklin County G. A. R. Soldiers' Memorial Hall, 3 Federal St. N., Hampton (91001828).
Evidence: 1889 single-story brick Gothic Revival/Octagon Mode hall on limestone foundation, octagonal shape with four projecting crossed gables on alternating sides, steeply pitched shingled roof, white zinc painted Union soldier statue on octagonal pedestal where eight sides meet, decorative white wooden roof cresting, broad simple white gable trim/cornices, east+south gable ends tall Gothic-arch windows with foil windows above, west vestibule entry Gothic arch over door with stone cross + '1889 Memorial Hall' inset, north gable chimney no windows, entrance faces west toward courthouse. Photos: exterior views + Gothic stained-glass details viewed.
Match/footprint: Index GERS kept, footprintProblem wrong-building: matched 32.3x32.1 m / 882.3 m2 polygon south of NRHP point is a large neighbouring/commercial mass, not the small octagonal hall; hall modelled centred on NRHP point offset north of vertex-mean anchor. Anchor unverified, rematch needed. footprint_problem wrong-building (INDEX_SCHEMA vocab).
Sculpt origin = footprint ring vertex-mean anchor, unverified. Stage-5 fix per JUDGE.md; held awaiting independent re-judge. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '6170cb81-00ea-4da4-ab69-53b2ed4e8695', 'version': 2, 'outline': [[-93.2068606, 42.7409849], [-93.2068601, 42.7412755], [-93.2069753, 42.7412756], [-93.2069754, 42.7412603], [-93.2071209, 42.7412604], [-93.2071209, 42.7412154], [-93.2070863, 42.7412154], [-93.2070864, 42.7411722], [-93.2072548, 42.7411724], [-93.2072552, 42.7409853], [-93.2068606, 42.7409849]]},
]
import math, sys
from pathlib import Path
REF="91001828"; NAME="Franklin County G. A. R. Soldiers' Memorial Hall"; GERS="6170cb81-00ea-4da4-ab69-53b2ed4e8695"
ANG=0; EAVE=4.6; TOTAL=11.2
WALL=[0.48,0.22,0.17,1]; ROOF=[0.28,0.27,0.26,1]; ACCENT=[0.2,0.24,0.3,1]; TEXTURE="brick"
ANCHOR=(-93.20705959, 42.74118174)
WKB="0103000000010000000b0000002ef53d343d4d57c0382adc97d85e45403a1625323d4d57c0bce9961de25e45401b2554153f4d57c051a96d1ee25e4540e684bf153f4d57c05d29159ee15e45405cf40478414d57c0f2e8eb9ee15e45405cf40478414d57c052256f25e05e4540c77ce5e6404d57c052256f25e05e454091dc50e7404d57c029da0bbbde5e454019fca2a9434d57c05359b9bcde5e4540437b50ab434d57c08b28379bd85e45402ef53d343d4d57c0382adc97d85e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
PTS=[[-6, 9], [9, 9], [9, 25], [-6, 25]]  # modelled-plan pts (outward-normal reference; FOOTPRINTS/WKB = matched polygon)
T,_th=uv_transform(ANG)

CX,CY=1.7,16.7  # NRHP point offset north of matched-polygon anchor
def massing(s):
    oct=[(CX+4.3*math.cos(math.radians(22.5+45*k)),CY+4.3*math.sin(math.radians(22.5+45*k))) for k in range(8)]
    s.prism(oct,0,4.6,mat="wall")                          # octagonal core
    s.walls(CX-6.3,CX-2.0,CY-2.3,CY+2.3,0,4.6)             # west vestibule arm
    s.walls(CX+2.0,CX+6.3,CY-2.3,CY+2.3,0,4.6)             # east arm
    s.walls(CX-2.3,CX+2.3,CY-6.3,CY-2.0,0,4.6)             # south arm
    s.walls(CX-2.3,CX+2.3,CY+2.0,CY+6.3,0,4.6)             # north arm (chimney)
    s.roof_gable(CX-6.3,CX+6.3,CY-2.3,CY+2.3,4.6,7.9,axis="u",over=0.35)  # cross gable E-W
    s.roof_gable(CX-2.3,CX+2.3,CY-6.3,CY+6.3,4.6,7.9,axis="v",over=0.35)  # cross gable N-S
    s.cone(CX,CY,2.5,6.9,8.5,mat="roof",seg=8)             # octagonal roof apex
    s.cyl(CX,CY,1.05,8.5,9.3,mat="trim",seg=8)             # octagonal pedestal (stage-5 enlarged)
def openings(s):
    s.win(((CX-6.3,CY+2.3),(CX-6.3,CY-2.3)),0.5,1.85,0.45,3.55,kind="gothic")  # west entry
    s.win(((CX+6.3,CY-2.3),(CX+6.3,CY+2.3)),0.5,1.25,1.15,4.1,kind="gothic") # east window
    s.win(((CX-2.3,CY-6.3),(CX+2.3,CY-6.3)),0.5,1.25,1.15,4.1,kind="gothic") # south window
    s.win(((CX+6.3,CY-2.3),(CX+6.3,CY+2.3)),0.5,1.1,5.25,6.45,kind="disc")  # foil windows
    s.win(((CX-2.3,CY-6.3),(CX+2.3,CY-6.3)),0.5,1.1,5.25,6.45,kind="disc")
    for seg in (((CX-6.3,CY-2.3),(CX-2.0,CY-2.3)),((CX+2.0,CY+2.3),(CX+6.3,CY+2.3)),
                ((CX-2.3,CY-6.3),(CX-2.3,CY-2.0)),((CX+2.3,CY+2.0),(CX+2.3,CY+6.3))):
        s.win(seg,0.5,0.95,1.3,3.9,kind="gothic")
    s.steps(((CX-6.3,CY+1.4),(CX-6.3,CY-1.4)),0.5,w=2.4,top=0.45,n=3)
def refinement(s):
    for a,b,c,d in ((CX-6.3,CX-2.0,CY-2.3,CY+2.3),(CX+2.0,CX+6.3,CY-2.3,CY+2.3),
                    (CX-2.3,CX+2.3,CY-6.3,CY-2.0),(CX-2.3,CX+2.3,CY+2.0,CY+6.3)):
        s.band(a,b,c,d,0,0.75,mat="trim",off=0.1)          # limestone foundation
        s.band(a,b,c,d,4.25,4.6,off=0.1)                   # white cornice
    s.box(CX-6.55,CX-6.35,CY-0.95,CY+0.95,3.6,4.3,"trim")   # '1889 Memorial Hall' inset panel west
    s.box(CX-6.68,CX-6.5,CY-0.13,CY+0.13,4.3,5.35,"trim")    # stone cross, upright
    s.box(CX-6.68,CX-6.5,CY-0.55,CY+0.55,4.85,5.1,"trim")    # stone cross, arm
    s.box(CX-6.3,CX+6.3,CY-0.09,CY+0.09,7.9,8.2,"trim")      # white roof cresting, E-W ridge
    s.box(CX-0.09,CX+0.09,CY-6.3,CY+6.3,7.9,8.2,"trim")      # white roof cresting, N-S ridge
    for d in (-5.4,-3.6,-1.8,1.8,3.6,5.4):
        s.cone(CX+d,CY,0.16,8.2,8.55,mat="trim",seg=6); s.cone(CX,CY+d,0.16,8.2,8.55,mat="trim",seg=6)
    s.chimney(CX,CY+5.4,6.4,8.6,w=0.75)                    # north gable chimney
    s.box(CX-0.34,CX+0.34,CY-0.24,CY+0.24,9.3,10.05,"trim")  # soldier legs/coat skirt
    s.cyl(CX,CY,0.44,10.0,10.75,mat="trim",seg=12)          # Union soldier torso (statue, not finial)
    s.cyl(CX,CY,0.32,10.75,11.2,mat="trim",seg=12)          # head + cap
    s.box(CX+0.42,CX+0.58,CY-0.07,CY+0.07,9.3,11.0,"accent")  # rifle at side

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Held stage-5 awaiting re-judge; footprint_problem wrong-building; anchor unverified.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-stage5-awaiting-rejudge","footprintProblem":"wrong-building"}))
