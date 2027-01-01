#!/usr/bin/env python3
"""Hepburn, Col. William Peters, House, 321 W. Lincoln St. Clarinda (73000736). Evidence: Two-storey frame house (Hepburn residence c.1867-1916), sand-brick foundation, dark-green bevel siding with white trim/corner boards (originally all white); gable on south end with E-W ridge and gable on west side with N-S ridge; one-storey flat-roofed veranda along east facade with mansard-roofed tower near its midpoint, bracketed mansard cornice, round projecting window surrounds in each tower face; west one-storey screened porch + NW wing; 4/4 sash with entablature heads, some louvered shutters; front door east, walk south to W. Lincoln St. Photos: front (south) and north view showing tower/maple. Match: **Reassigned**: index match `6746e52a` (123.8 m2, 2.0 m from NRHP point) rejected in favour of named footprint. Chosen `7ae94b3a` named William P. Hepburn House (186.0 m2, OSM+ML, centroid ~92 m NE of NRHP point): L outline = main block plus east veranda/tower block, north of W. Lincoln St. **footprintProblem: none**; sculptor footprint-fit estimate 3.5/5. Anchor unverified. Anchor = footprint ring vertex-mean, unverified. Stage-5 judge fix applied; held pending independent re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '7ae94b3a-d8af-48ee-9cfd-4d4b523ccd0a', 'version': 2, 'outline': [[-95.0417073, 40.741844], [-95.0418368, 40.7418443], [-95.0418373, 40.74172], [-95.0416469, 40.7417196], [-95.0416466, 40.7417828], [-95.0417075, 40.741783], [-95.0417073, 40.741844]]},
]
import math, sys
from pathlib import Path
REF="73000736"; NAME='Hepburn, Col. William Peters, House'; GERS="7ae94b3a-d8af-48ee-9cfd-4d4b523ccd0a"
ANG=0; EAVE=7.0; TOTAL=12.0
WALL=[0.17, 0.29, 0.21, 1]; ROOF=[0.22, 0.22, 0.22, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-95.04173040, 40.74178228); CENTER=(-1.0, 0)
WKB="0103000000010000000700000049601855abc257c0ee5d83bef45e44403cf14174adc257c0ac9c07c1f45e444030d05a76adc257c0026553aef05e4440b55ec257aac257c0af66f8aaf05e4440563f8056aac257c01f5e21bdf25e4440de1fef55abc257c048ddcebef25e444049601855abc257c0ee5d83bef45e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT / "pipeline")); sys.path.insert(0,str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-9.0,2.0,-6.9,6.85,0,EAVE)  # two-storey frame main block
    s.roof_gable(-9.0,2.0,-6.9,0.4,EAVE,9.65,axis="u",over=0.45)  # south gable, E-W ridge
    s.roof_gable(-9.0,2.0,-0.4,6.85,EAVE,9.45,axis="v",over=0.45)  # west gable, N-S ridge
    s.box(2.0,7.05,-6.9,0.05,0,0.6,mat="trim")  # east veranda deck, full east facade south half in outline
    s.box(1.85,7.25,-7.05,0.2,3.55,3.95,mat="roof")  # flat veranda roof
    s.walls(3.1,6.25,-5.25,-2.1,0,8.55)  # mansard-roofed tower at veranda midpoint
    s.pyramid(4.68,-3.68,1.95,1.95,8.55,11.35,mat="roof")  # mansard cap
    s.cone(4.68,-3.68,0.16,11.3,12.0,mat="trim",seg=8)  # finial
    s.walls(-11.3,-9.0,-1.5,5.6,0,3.5)  # west screened porch / NW wing
    s.roof_shed_u(-11.5,-8.9,-1.7,5.8,3.45,4.05,over=0.18)
def openings(s):
    S=((2.0,-6.9),(-9.0,-6.9)); E=((2.0,-6.9),(2.0,6.85))
    N=((-9.0,6.85),(2.0,6.85)); W=((-9.0,6.85),(-9.0,-6.9))
    for u in (-6.8,-3.9,-0.8):  # south front to W. Lincoln, shuttered 4/4 sash
        t=(2.0-u)/11.0
        s.win(S,t,1.05,1.05,3.35); s.win(S,t,1.05,4.25,6.55)
        for du in (-0.78,0.78): s.box(u+du-0.24,u+du+0.24,-7.06,-6.9,1.05,3.35,mat="trim")
    s.win(E,( -3.68+6.9)/13.75,1.2,0.6,3.35,kind="door")  # front door east, in tower bay
    for v in (2.6,5.2):
        t=(v+6.9)/13.75; s.win(E,t,1.05,1.05,3.35); s.win(E,t,1.05,4.25,6.55)
    s.win(E,(-5.9+6.9)/13.75,1.0,4.25,6.55)
    for u in (-6.6,-3.6,-0.6):
        t=(u+9.0)/11.0; s.win(N,t,1.05,1.05,3.35); s.win(N,t,1.05,4.25,6.55)
    for v in (-4.6,3.4):
        t=(6.85-v)/13.75; s.win(W,t,1.05,1.05,3.35); s.win(W,t,1.05,4.25,6.55)
    # tower: round window in each mansard face + casements below
    s.B.c=s.T(4.68,-3.68)  # outward reference = tower centre for its faces
    s.win(((6.25,-5.25),(6.25,-2.1)),0.5,0.85,9.05,9.9,kind="disc")
    s.win(((3.1,-2.1),(3.1,-5.25)),0.5,0.85,9.05,9.9,kind="disc")
    s.win(((3.1,-5.25),(6.25,-5.25)),0.5,0.85,9.05,9.9,kind="disc")
    s.win(((6.25,-2.1),(3.1,-2.1)),0.5,0.85,9.05,9.9,kind="disc")
    s.win(((6.25,-5.25),(6.25,-2.1)),0.5,1.0,4.6,7.2)
    s.win(((3.1,-5.25),(6.25,-5.25)),0.5,1.0,1.05,3.35)
    s.B.c=s.T(*CENTER)
    for v in (-6.7,-5.6,-1.7,-0.15):  # veranda posts
        s.column(6.9,v,0.6,3.55,r=0.12)
    s.rail(((7.0,-6.85),(7.0,-5.35)),0.6,1.5,n=5)
    s.rail(((7.0,-2.0),(7.0,0.0)),0.6,1.5,n=6)
    s.steps(((7.05,0.05),(7.05,-6.9)),0.78,w=1.8,top=0.6,n=3)
def refinement(s):
    s.band(-9.0,2.0,-6.9,6.85,0,0.55,mat="trim",off=0.09)  # sand-brick foundation
    s.band(-9.0,2.0,-6.9,6.85,EAVE-0.34,EAVE,off=0.12)  # boxed cornice, plain frieze
    s.band(3.1,6.25,-5.25,-2.1,8.18,8.55,off=0.14)  # bracketed tower cornice
    s.brackets(((6.32,-5.25),(6.32,-2.1)),8.2,n=5)
    for u,v in ((-9.0,-6.9),(-9.0,6.85),(2.0,6.85)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,0,EAVE,mat="trim")  # white corner boards
    # Stage-5: louvered shutters + white entablature heads on every sash, all elevations
    for u in (-6.8,-3.9,-0.8):  # south (lower shutters already in openings; add upper + heads)
        for dv in (-0.78,0.78): s.box(u+dv-0.24,u+dv+0.24,-7.06,-6.9,4.25,6.55,mat="trim")
        for h in (3.42,6.62): s.box(u-0.72,u+0.72,-7.1,-6.88,h,h+0.26,mat="trim")
    for v in (2.6,5.2):  # east, north of tower/veranda
        for h0,h1 in ((1.05,3.35),(4.25,6.55)):
            for dv in (-0.78,0.78): s.box(2.0,2.16,v+dv-0.24,v+dv+0.24,h0,h1,mat="trim")
            s.box(1.98,2.2,v-0.72,v+0.72,h1+0.07,h1+0.33,mat="trim")
    for dv in (-0.75,0.75): s.box(2.0,2.16,-5.9+dv-0.24,-5.9+dv+0.24,4.25,6.55,mat="trim")
    s.box(1.98,2.2,-6.62,-5.18,6.62,6.88,mat="trim")
    for u in (-6.6,-3.6,-0.6):  # north
        for h0,h1 in ((1.05,3.35),(4.25,6.55)):
            for du in (-0.78,0.78): s.box(u+du-0.24,u+du+0.24,6.85,7.01,h0,h1,mat="trim")
            s.box(u-0.72,u+0.72,6.83,7.05,h1+0.07,h1+0.33,mat="trim")
    for v in (-4.6,3.4):  # west
        for h0,h1 in ((1.05,3.35),(4.25,6.55)):
            for dv in (-0.78,0.78): s.box(-9.16,-9.0,v+dv-0.24,v+dv+0.24,h0,h1,mat="trim")
            s.box(-9.2,-8.98,v-0.72,v+0.72,h1+0.07,h1+0.33,mat="trim")
    for u,v in ((-9.0,-6.9),(-9.0,6.85),(2.0,6.85),(2.0,-6.9)):  # white corner boards, all corners
        s.box(u-0.17,u+0.17,v-0.17,v+0.17,0,EAVE,mat="trim")
    for u,v in ((3.1,-5.25),(3.1,-2.1),(6.25,-5.25),(6.25,-2.1)):  # tower corner boards
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,8.55,mat="trim")
    s.brackets(((3.03,-5.25),(3.03,-2.1)),8.2,n=5)  # bracketed mansard cornice, remaining faces
    s.brackets(((3.1,-5.32),(6.25,-5.32)),8.2,n=5); s.brackets(((6.25,-2.03),(3.1,-2.03)),8.2,n=5)
    for v in (-0.5,1.8,4.1):  # screened west porch: screen panels + posts (stage-5)
        s.win(((-11.3,5.6),(-11.3,-1.5)),(5.6-v)/7.1,1.7,0.7,3.2)
        s.column(-11.25,v-1.15,0,3.5,r=0.11)
    s.chimney(-8.2,-3.4,8.2,10.3,w=0.72)  # interior end chimney, west gable
    s.chimney(4.68,-3.68,10.6,11.7,w=0.55)  # tower fireplace chimney (later)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(*CENTER)  # outward-normal reference = building centre
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 fix (shutters/entablature heads/white trim, tower cornice, screened porch) held pending re-judge; veranda/tower split inside named L outline estimated; west porch modelled protruding.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
