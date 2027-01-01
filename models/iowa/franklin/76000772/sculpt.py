#!/usr/bin/env python3
"""Franklin County Courthouse, Central Ave. and 1st St. NW, Hampton (76000772).
Evidence: 1890-91 Romanesque Revival, massive red brick+limestone, 102x76 ft, central tower 133 ft, battered rusticated high stone foundation, two stories+attic, machicolated cornice, circular corner features of four central pavilions with parapeted gables and carved stone, clusters of circular chimneys, 1st-floor rectangular windows with rusticated stone surrounds, 2nd/attic stone circular+segmental arches, stone south porch Richardsonian bulk, hipped slate roof, domed clock tower iron-framed pressed metal with clock faces four sides, four classical figures at tower corners, Blind Justice originally atop dome. Photos viewed: south/east elevations with stone porch, tower, statue.
Match/footprint: Index GERS kept, footprintProblem too-small: matched 26.3x7.1 m / 186.1 m2 polygon is only a central strip segment of the segmented courthouse footprint; full 31.1x23.2 m courthouse modelled centred on that strip. Anchor unverified. footprint_problem too-small (INDEX_SCHEMA vocab).
Sculpt origin = footprint ring vertex-mean anchor, unverified. Stage-5 fix per JUDGE.md; held awaiting independent re-judge. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '364fd340-439b-445e-9057-6a091dc8fdcb', 'version': 1, 'outline': [[-93.209086, 42.7413468], [-93.2088432, 42.741347], [-93.2088434, 42.7414109], [-93.209072, 42.7414103], [-93.2091652, 42.74141], [-93.2091651, 42.7413467], [-93.209086, 42.7413468]]},
]
import math, sys
from pathlib import Path
REF="76000772"; NAME='Franklin County Courthouse'; GERS="364fd340-439b-445e-9057-6a091dc8fdcb"
ANG=0; EAVE=12.0; TOTAL=40.5
WALL=[0.5,0.24,0.18,1]; ROOF=[0.32,0.34,0.38,1]; ACCENT=[0.18,0.2,0.24,1]; TEXTURE="brick"
ANCHOR=(-93.20902915, 42.74137861666667)
WKB="010300000001000000070000004b033faa614d57c0447fb273e45e45407d7fdeaf5d4d57c06dfe5f75e45e4540123fb5b05d4d57c0ef32688de65e454099a0866f614d57c072b55f88e65e4540865d6ff6624d57c0b476db85e65e4540bcfd03f6624d57c0afbfdb72e45e45404b033faa614d57c0447fb273e45e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,3.2])
PTS=[[-14, -12], [18, -12], [18, 12], [-14, 12]]  # modelled-plan pts (outward-normal reference; FOOTPRINTS/WKB = matched polygon)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-13.5,17.6,-11.6,11.6,0,12.0)                  # 102x76ft main block
    s.walls(-1.0,5.1,-13.4,13.4,0,12.6)                    # N+S central pavilions
    s.walls(-15.2,19.3,-3.0,3.0,0,12.6)                    # E+W central pavilions
    for cx,cy in ((-1.0,-13.4),(5.1,-13.4),(-1.0,13.4),(5.1,13.4),
                  (-15.2,-3.0),(-15.2,3.0),(19.3,-3.0),(19.3,3.0)):
        s.cyl(cx,cy,1.15,0,12.6,mat="wall",seg=14)         # circular pavilion corners
    s.roof_hip(-13.5,17.6,-11.6,11.6,12.0,16.6,inset=6.0,over=0.4)
    s.roof_gable(-1.0,5.1,-13.4,13.4,12.6,15.6,axis="v",over=0.3)   # parapeted pavilion gables N-S
    s.roof_gable(-15.2,19.3,-3.0,3.0,12.6,15.2,axis="u",over=0.3)
    s.walls(-2.2,6.3,-4.25,4.25,12.0,20.0)                 # tower base
    s.walls(-1.6,5.7,-3.65,3.65,20.0,26.0)                 # belfry
    s.walls(-1.9,6.0,-3.95,3.95,26.0,31.0)                 # clock stage
    for r,z0,z1 in ((4.6,31.0,32.2),(4.25,32.2,33.6),(3.65,33.6,35.0),(2.8,35.0,36.2),(1.8,36.2,37.2),(0.95,37.2,38.0)):
        s.cyl(2.05,0,r,z0,z1,mat="roof",seg=24)            # stage-5: stepped dome profile, not a cone
    s.box(-1.2,5.3,-16.2,-13.4,0,5.2,"wall")               # Richardsonian stone south porch
    s.box(-0.6,4.7,-15.6,-13.4,5.2,6.0,"trim")
    s.roof_gable(-1.2,5.3,-16.2,-13.4,6.0,7.1,axis="v",over=0.25)  # porch gable
    for cx in (-1.2,5.3): s.cyl(cx,-16.2,0.42,0,5.2,mat="trim",seg=12)  # porch corner columns
def openings(s):
    S=((17.6,-11.6),(-13.5,-11.6)); N=((-13.5,11.6),(17.6,11.6))
    E=((17.6,11.6),(17.6,-11.6)); W=((-13.5,-11.6),(-13.5,11.6))
    for seg,L in ((S,31.1),(N,31.1)):
        for x in (-10.5,-7.5,11.5,14.5):
            t=(17.6-x)/L if seg is S else (x+13.5)/L
            s.win(seg,t,1.3,3.2,6.4); s.win(seg,t,1.3,7.2,10.6,kind="arch")
            s.win(seg,t,0.9,10.9,12.0,kind="arch")
    for seg in (E,W):
        for y in (-8.5,-5.5,5.5,8.5):
            t=(11.6-y)/23.2 if seg is E else (y+11.6)/23.2
            s.win(seg,t,1.3,3.2,6.4); s.win(seg,t,1.3,7.2,10.6,kind="arch")
    for seg in (((5.1,-13.4),(-1.0,-13.4)),((-1.0,13.4),(5.1,13.4))):
        for t in (0.25,0.75):
            s.win(seg,t,1.2,7.2,10.8,kind="arch"); s.win(seg,t,0.9,11.0,12.4,kind="arch")
    for t in (0.22,0.5,0.78): s.win(((5.3,-16.2),(-1.2,-16.2)),t,1.25,0.6,4.6,kind="arch")  # porch arches
    s.win(((-1.0,13.4),(5.1,13.4)),0.5,1.8,0.6,4.2,kind="door")     # north entry
    for seg in (((5.7,-3.65),(-1.6,-3.65)),((-1.6,3.65),(5.7,3.65)),
                ((5.7,3.65),(5.7,-3.65)),((-1.6,-3.65),(-1.6,3.65))):
        for t in (0.28,0.5,0.72): s.win(seg,t,1.1,20.7,25.4,kind="arch")  # belfry arches (stage-5 enlarged)
    for seg in (((6.0,-3.95),(-1.9,-3.95)),((-1.9,3.95),(6.0,3.95)),
                ((6.0,3.95),(6.0,-3.95)),((-1.9,-3.95),(-1.9,3.95))):
        s.win(seg,0.5,2.7,26.9,29.9,kind="disc")           # clock faces, four sides (stage-5 enlarged)
    s.steps(((5.3,-16.2),(-1.2,-16.2)),0.5,w=4.2,top=0.6,n=4)
def refinement(s):
    s.band(-13.5,17.6,-11.6,11.6,0,2.6,mat="trim",off=0.16)  # battered rusticated foundation
    s.band(-13.5,17.6,-11.6,11.6,6.55,6.9,off=0.1)
    s.band(-13.5,17.6,-11.6,11.6,11.35,12.0,off=0.18)       # machicolated cornice
    s.band(-2.2,6.3,-4.25,4.25,19.5,20.0,off=0.14)
    s.band(-1.9,6.0,-3.95,3.95,30.4,31.0,off=0.16)
    for cx,cy in ((-9,-7),(-9,7),(13,-7),(13,7)):           # circular chimney clusters
        for dx,dy in ((0,0),(0.95,0),(0.48,0.85)):
            s.cyl(cx+dx,cy+dy,0.42,13.6,17.4,mat="wall",seg=10)
    for z in (1.3,2.6,3.9): s.box(-1.35,5.45,-16.35,-16.05,z,z+0.28,"trim")  # rusticated porch bands
    for cx,cy in ((-1.6,-3.65),(5.7,-3.65),(-1.6,3.65),(5.7,3.65)):  # tower corner figures
        s.cyl(cx,cy,0.46,26.0,28.6,mat="trim",seg=10)
        s.cyl(cx,cy,0.34,28.6,29.3,mat="trim",seg=10)       # figure heads
    s.cyl(2.05,0,0.6,38.0,38.4,mat="trim",seg=12)           # Blind Justice pedestal
    s.cyl(2.05,0,0.4,38.4,39.8,mat="trim",seg=12)           # statue figure (not spire/finial)
    s.cyl(2.05,0,0.3,39.8,40.3,mat="trim",seg=12)           # head
    s.box(1.15,2.95,-0.09,0.09,39.45,39.62,"trim")          # outstretched arm / scales beam
    for cx in (1.25,2.85): s.box(cx-0.22,cx+0.22,-0.22,0.22,39.05,39.2,"trim")  # scales pans

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Held stage-5 awaiting re-judge; footprint_problem too-small; anchor unverified.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-stage5-awaiting-rejudge","footprintProblem":"too-small"}))
