#!/usr/bin/env python3
"""Reeve Electric Association Plant, RR 1, SW of Hampton (89002307).
Evidence: 1936 REA power plant, grey concrete/reinforced steel, Art Moderne influence: horizontal bands of metal-frame windows, smooth walls, decorative stylized panels around roofline, flat asphalt+gravel roof, basement + large open engine room, windows east/south/west, small north rooms, two small doors + large work door. Photos: south facade five bays of tall grid windows two levels with three lightning-bolt medallions and four air-intake houses in front; east/west large grid windows; contributing foundations/tanks/structures around site not modelled except intake houses.
Match/footprint: Index GERS retained: named 'REA Power Plant Museum', 29.5x18.2 m footprint fits main plant; footprintProblem none. Anchor unverified. footprint_problem none (INDEX_SCHEMA vocab).
Sculpt origin = footprint ring vertex-mean anchor, unverified. Stage-5 fix per JUDGE.md; held awaiting independent re-judge. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f9b887db-e271-45dd-8f75-a502efeb5447', 'version': 2, 'outline': [[-93.2331494, 42.6874165], [-93.2331606, 42.6874167], [-93.2331631, 42.6872825], [-93.2328606, 42.6872795], [-93.2328605, 42.6872887], [-93.2328055, 42.6872882], [-93.2328026, 42.6874409], [-93.2331488, 42.6874444], [-93.2331494, 42.6874165]]},
]
import math, sys
from pathlib import Path
REF="89002307"; NAME='Reeve Electric Association Plant'; GERS="f9b887db-e271-45dd-8f75-a502efeb5447"
ANG=0; EAVE=9.6; TOTAL=10.0
WALL=[0.62,0.6,0.55,1]; ROOF=[0.3,0.3,0.3,1]; ACCENT=[0.16,0.22,0.28,1]; TEXTURE="concrete"
ANCHOR=(-93.2329938875, 42.687357175)
WKB="01030000000100000009000000400576ebeb4e57c08a1d8d43fd574540cfed6f1aec4e57c0b49c3a45fd5745409348ec24ec4e57c07b4e7adff8574540b9612530e74e57c00adb4fc6f8574540ef01ba2fe74e57c087b47c13f95745400d350a49e64e57c09ef64a0ff95745401f5be03ce64e57c066b73b10fe57454081c6f1e8eb4e57c0bfe8972dfe574540400576ebeb4e57c08a1d8d43fd574540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
PTS=[[-14, -9], [16, -9], [16, 10], [-14, 10]]  # modelled-plan pts (outward-normal reference; FOOTPRINTS/WKB = matched polygon)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-13.5,15.4,-8.3,9.3,0,9.6)                     # main plant, footprint-locked
    s.box(-13.5,15.4,-8.3,9.3,9.6,9.8,"roof")              # stage-5: single flat asphalt/gravel roof plane
    for a,b,c,d in ((-13.7,15.6,-8.55,-8.15),(-13.7,15.6,9.15,9.55),(-13.7,-13.3,-8.55,9.55),(15.2,15.6,-8.55,9.55)):
        s.box(a,b,c,d,9.6,10.05,"trim")                    # parapet rim only (no covering slab)
    for x in (-9.5,-3.2,3.2,9.5):                          # four air-intake houses, south front
        s.box(x-1.5,x+1.5,-11.3,-9.6,0,1.7,"trim")
        s.box(x-1.65,x+1.65,-11.45,-9.45,1.7,1.95,"roof")
        for z in (0.45,0.85,1.25): s.box(x-1.25,x+1.25,-11.42,-11.28,z,z+0.16,"accent")  # intake louvers
def openings(s):
    S=((15.4,-8.3),(-13.5,-8.3)); N=((-13.5,9.3),(15.4,9.3))
    E=((15.4,9.3),(15.4,-8.3)); W=((-13.5,-8.3),(-13.5,9.3))
    for x in (-10.5,-5.25,0.95,6.2,11.45):                 # south five bays, two levels
        t=(15.4-x)/28.9
        s.win(S,t,2.45,5.0,8.2); s.win(S,t,2.45,1.0,3.8)   # stage-5: wider tall grid windows
    for x in (-7.9,0.95,9.8):                              # lightning medallions
        s.win(S,(15.4-x)/28.9,1.55,8.25,9.5,kind="disc")    # stage-5: enlarged medallions
        for dx,dz in ((-0.28,0.32),(0.02,0.02),(-0.24,-0.28)):  # stepped lightning bolt on medallion
            s.box(x+dx-0.14,x+dx+0.14,-8.62,-8.48,8.87+dz-0.18,8.87+dz+0.18,"trim")
    for seg in (E,W):
        for y in (-3.5,3.5):
            t=(9.3-y)/17.6 if seg is E else (y+8.3)/17.6
            s.win(seg,t,2.6,5.1,8.1); s.win(seg,t,2.2,1.1,3.7)
    s.win(E,0.5,3.2,0,4.4,kind="door")                     # large work door east
    for x in (-8,2,10): s.win(N,(x+13.5)/28.9,1.6,5.4,7.6)
    s.win(N,0.32,1.1,0,2.7,kind="door"); s.win(W,0.5,1.1,0,2.7,kind="door")
def refinement(s):
    s.band(-13.5,15.4,-8.3,9.3,0,0.9,mat="trim",off=0.09)  # concrete base
    s.band(-13.5,15.4,-8.3,9.3,4.55,4.85,off=0.07)         # horizontal moderne band
    s.band(-13.5,15.4,-8.3,9.3,8.95,9.6,off=0.08)          # stylized roofline panel band
    for x in (-13.5,-7.9,-2.15,3.6,9.35,15.4):             # south panel piers
        s.box(x-0.28,x+0.28,-8.55,-8.25,0.9,8.95,"trim")
    for x in (-10.5,-5.25,0.95,6.2,11.45):                 # stylized roofline panels over bays
        s.box(x-1.1,x+1.1,-8.58,-8.38,8.95,9.6,"accent")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Held stage-5 awaiting re-judge; footprint_problem none; anchor unverified.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-stage5-awaiting-rejudge","footprintProblem":"none"}))
