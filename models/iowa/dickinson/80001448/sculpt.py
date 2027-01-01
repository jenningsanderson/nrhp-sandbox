#!/usr/bin/env python3
"""Spirit Lake Public Library, 1801 Hill Ave., Spirit Lake (80001448).
Evidence: 1912 Carnegie library, approx 55x40 ft, main floor over raised basement, hard brick with stone trim, shallow hip roof (shingles over orig tile), tripartite west frontispiece slightly projecting with stone 'Carnegie library' panel, engaged stone pillars with ball finials, stone parapet coping, Tudor-arched transom over 6-panel door with sidelights in stone frame reached by brick steps, tall rectilinear windows with transom panels grouped in threes under drip moldings on all elevations, rear stack area slightly narrower, small basement windows. Photos: north+west, main (W), north+east elevations viewed.
Match/footprint: Index GERS kept, footprintProblem too-big: 30.9x24.6 m / 747.6 m2 polygon is far larger than the 16.8x12.2 m historic library (later addition/merged mass east+north); historic west block modelled at west edge of polygon, offset west of vertex-mean anchor. Anchor unverified. footprint_problem too-big (INDEX_SCHEMA vocab).
Sculpt origin = footprint ring vertex-mean anchor, unverified. Stage-5 fix per JUDGE.md; held awaiting independent re-judge. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9d732177-9d3b-4d43-9d47-28f3dcf33c98', 'version': 1, 'outline': [[-95.1017215, 43.4222649], [-95.1021006, 43.4222678], [-95.1021031, 43.4220473], [-95.1018795, 43.4220476], [-95.1017247, 43.4220449], [-95.1017215, 43.4222649]]},
]
import math, sys
from pathlib import Path
REF="80001448"; NAME='Spirit Lake Public Library'; GERS="9d732177-9d3b-4d43-9d47-28f3dcf33c98"
ANG=0; EAVE=6.2; TOTAL=7.45
WALL=[0.42,0.2,0.16,1]; ROOF=[0.3,0.28,0.26,1]; ACCENT=[0.16,0.2,0.24,1]; TEXTURE="brick"
ANCHOR=(-95.10190588, 43.422134500000006)
WKB="0103000000010000000600000034f3e49a82c657c0d6dfb7c60cb64540ba79f4d088c657c0b2930bdf0cb645407ed470db88c657c0bc6e5ba505b645408028983185c657c07aaddfa705b6454082ec50a882c657c0c878399105b6454034f3e49a82c657c0d6dfb7c60cb64540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
PTS=[[-16, -9], [-3, -9], [-3, 9], [-16, 9]]  # modelled-plan pts (outward-normal reference; FOOTPRINTS/WKB = matched polygon)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-15.5,-3.3,-8.4,8.4,0,6.2)                    # 55x40ft historic block, front west
    s.walls(-16.45,-15.5,-2.6,2.6,0,7.0)                  # projecting centre frontispiece (stage-5: deeper)
    s.walls(-6.2,-3.3,-6.6,6.6,0,6.2)                     # narrower rear stack area (east)
    s.roof_hip(-15.5,-3.3,-8.4,8.4,6.2,6.95,inset=4.2,over=0.35)  # stage-5: flattened shallow hip behind parapet
    for a,b,c,d in ((-15.75,-3.05,-8.65,-8.3),(-15.75,-3.05,8.3,8.65),(-15.75,-15.4,-8.65,8.65),(-3.4,-3.05,-8.65,8.65)):
        s.box(a,b,c,d,6.05,6.3,"trim")                     # stone parapet coping rim only
    s.box(-16.65,-15.3,-2.9,2.9,7.0,7.22,"trim")          # frontispiece coping
    s.box(-17.9,-16.45,-1.9,1.9,0,1.35,"trim")            # entrance landing
def openings(s):
    W=((-15.5,8.4),(-15.5,-8.4)); E=((-3.3,-6.6),(-3.3,6.6))
    N=((-15.5,8.4),(-3.3,8.4)); S=((-3.3,-8.4),(-15.5,-8.4))
    for y in (-6.6,-5.4,-4.2,4.2,5.4,6.6):               # west triple groups
        s.win(W,(8.4-y)/16.8,0.85,2.2,5.6)
    s.win(((-16.45,2.6),(-16.45,-2.6)),0.5,1.6,1.35,3.9,kind="door")
    s.win(((-16.45,2.6),(-16.45,-2.6)),0.5,1.9,4.0,5.25,kind="arch")  # Tudor transom
    for y in (-1.35,1.35): s.win(((-16.45,2.6),(-16.45,-2.6)),(2.6-y)/5.2,0.5,1.5,3.7)  # sidelights
    for seg in (N,S):
        for x in (-13.2,-11.9,-10.6,-7.6,-6.3,-5.0):
            t=(x+15.5)/12.2 if seg is N else ( -3.3-x)/12.2
            s.win(seg,t,0.85,2.2,5.6)
    for y in (-4.2,0,4.2): s.win(E,(y+6.6)/13.2,1.0,2.2,5.6)
    for y in (-5.4,5.4): s.win(W,(8.4-y)/16.8,0.9,0.35,1.1)  # basement
    s.steps(((-16.45,1.9),(-16.45,-1.9)),0.5,w=3.6,top=1.35,n=6)
def refinement(s):
    s.band(-15.5,-3.3,-8.4,8.4,0,0.85,mat="trim",off=0.1)  # stage-5: shrunk raised-basement band
    s.band(-15.5,-3.3,-8.4,8.4,0.85,1.02,off=0.09)
    for y in (-6.6,-5.4,-4.2,4.2,5.4,6.6): s.box(-15.68,-15.42,y-0.58,y+0.58,5.62,5.8,"trim")  # drip moldings, west triples
    s.band(-15.5,-3.3,-8.4,8.4,5.85,6.2,off=0.1)           # cornice/drip line
    s.box(-16.62,-16.38,-2.5,2.5,5.35,6.1,"trim")          # Carnegie library stone panel
    for y in (-2.6,2.6):                                   # engaged pillars + ball finials (stage-5: balls, not cones)
        s.cyl(-16.45,y,0.3,1.35,7.0,mat="trim",seg=12)
        s.cyl(-16.45,y,0.38,7.0,7.28,mat="trim",seg=12)
        s.cyl(-16.45,y,0.27,7.28,7.45,mat="trim",seg=12)
    s.chimney(-4.6,5.2,6.4,8.3,w=0.8)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Held stage-5 awaiting re-judge; footprint_problem too-big; anchor unverified.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-stage5-awaiting-rejudge","footprintProblem":"too-big"}))
