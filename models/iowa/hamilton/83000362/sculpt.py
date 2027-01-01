#!/usr/bin/env python3
"""State Bank of Stratford, Stratford (83000362). Evidence: 1917-18 Georgian/Colonial Revival, Boyd & Moore; two-story brick bank block with storefronts/offices/apartments; pedimented entrance portico, elliptical arched windows, brick quoining at corners, dentilated cornice; nomination photo captions: main entrance east elevation, south/west elevations secondary (NPS indexed captions + summaries; pdfhost 503, photos not viewed).
Match: Assumptive nearest 18.2 m east (in Shakespeare St frontage); outline 11.0x12.2 m / 131 m2 is plausible for the bank block but small for all documented uses and Overture height 3.0 m contradicts two stories; 464 m2 NW candidate rejected as neighbouring commercial mass. Identity not proven, held unsure-match; anchor unverified.
u east, v north (axis-aligned outline). Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix (2026-12-31, photos now cached/viewed): elongated 24x12.2 m block westward from east front (adjacent 464 m2 NW candidate checked in extract: across-street neighbour, no west footprint), east pedimented portico + storefront + arched window, long south arched ground bays with paired upper windows, flush east quoins; footprint covers only east part, held too-small."""
FOOTPRINTS=[
 {'gersId': '1dc07e00-6ff2-4653-b527-6597fe26f500', 'version': 3, 'outline': [[-93.9176573, 42.2705461], [-93.9175259, 42.2705471], [-93.9175274, 42.2706563], [-93.9176588, 42.2706553], [-93.9176573, 42.2705461]]},
]
import math, sys
from pathlib import Path
REF="83000362"; NAME='State Bank of Stratford'; GERS="1dc07e00-6ff2-4653-b527-6597fe26f500"
ANG=0; EAVE=7.6; TOTAL=8.5
WALL=[0.45, 0.24, 0.18, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.2, 0.26, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-93.91759235,42.27060120)
WKB="01030000000100000005000000e21bafe5ba7a57c0b9c72d41a1224540e96e8dbeb87a57c08a439149a1224540c50bd8c4b87a57c06a7a9adda4224540beb8f9ebba7a57c09afe36d5a4224540e21bafe5ba7a57c0b9c72d41a1224540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    # Elongated block: narrow east front (12.2 m) x ~24 m west. Adjacent 464 m2
    # candidate checked in Overture extract: 29.5x27.8 m NW across street, not
    # this building; no west footprint exists, so documented/photo length is
    # modelled westward from the footprint east edge. Held too-small.
    s.walls(-18.5,5.5,-6.1,6.1,0,EAVE)
    s.box(-18.5,5.5,-6.1,6.1,EAVE-0.15,EAVE,"roof")
    s.box(5.5,7.1,-2.5,1.3,0,0.45,"trim")                 # portico podium (east)
    s.box(5.5,7.25,-2.75,1.55,3.55,3.95,"trim")           # portico entablature
    s.roof_gable(5.45,7.3,-2.75,1.55,3.95,4.9,axis="u",over=0.1)  # pediment
def openings(s):
    E=((5.5,-6.1),(5.5,6.1)); S=((-18.5,-6.1),(5.5,-6.1))
    N=((5.5,6.1),(-18.5,6.1)); W=((-18.5,6.1),(-18.5,-6.1))
    s.win(E,(-0.6+6.1)/12.2,1.6,0.45,3.3,"door")          # main entrance under portico
    s.win(E,(3.9+6.1)/12.2,3.4,0.7,3.25)                  # east storefront (north of portico)
    s.win(E,(-4.4+6.1)/12.2,1.3,0.9,3.3,"arch")           # tall arched window (south)
    for v in (-4.4,-1.5,1.5,4.4):                         # paired upper windows, east
        for dv in (-0.55,0.55): s.win(E,(v+dv+6.1)/12.2,0.75,4.7,6.9)
    for u in (-16,-13,-10,-7,-4,-1):                      # long south elevation, regular bays
        s.win(S,(u+18.5)/24.0,1.25,0.95,3.35,"arch")      # arched ground windows
        for du in (-0.55,0.55): s.win(S,(u+du+18.5)/24.0,0.75,4.7,6.9)  # paired upper
        for du in (-0.55,0.55): s.win(N,(5.5-(u+du))/24.0,0.75,4.7,6.9)
    for u in (-14.5,-8.5,-2.5): s.win(N,(5.5-u)/24.0,1.1,1.0,3.2,"arch")
    s.win(W,0.5,1.25,0.95,3.35,"arch")
    for dv in (-0.55,0.55): s.win(W,(6.1-dv)/12.2,0.75,4.7,6.9)
    for v in (-2.15,0.95): s.column(6.85,v,0.45,3.55,r=0.20)  # portico columns
    s.steps(E,(-0.6+6.1)/12.2,w=2.6,top=0.45,n=3)
def refinement(s):
    s.band(-18.5,5.5,-6.1,6.1,3.82,4.12,off=0.10)         # string course
    s.band(-18.5,5.5,-6.1,6.1,7.05,7.32,off=0.14)         # dentilated cornice
    s.band(-18.5,5.5,-6.1,6.1,EAVE,TOTAL,mat="wall",off=0.10)  # parapet
    s.band(-18.5,5.5,-6.1,6.1,TOTAL-0.22,TOTAL,off=0.16)
    for v in (-6.1,6.1):                                  # flush quoins, east corners only
        for h in (0.6,2.0,3.4,4.8,6.2): s.box(5.32,5.58,v-0.26,v+0.26,h,h+0.62,"trim")
    s.box(5.5,5.72,2.0,5.8,3.35,3.8,"trim")               # storefront sign band

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 7.6 m, total 8.5 m; held pending re-judge (stage 5).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
                      extras={"held":True,"stage":5,"status":"held-pending-re-judge"}))
