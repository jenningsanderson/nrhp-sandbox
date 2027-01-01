#!/usr/bin/env python3
"""Wilson, Asa, House, Bloomfield (82000404). Bespoke sculpt from NPS nomination
Text/Photos (see README evidence); no generator, no photo textures.
Index GERS c8472bc2 (OSM commercial, 3.9 m, 348.5 m2) outline 8.8x42.1 m is a merged strip along S. Washington, far longer than the boxlike house: too-big. House-sized southern portion modelled at strip's south end nearest NRHP point (point sits just south of strip, suggesting split/merged row); west-side candidate c0817b70 rejected - photos show front facing west, house east of street. Anchor full-ring vertex-mean, unverified; split line estimated.
u east, v north (m from anchor). Anchor = primary footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself (stage-5 candidate, HELD pending re-judge)."""
FOOTPRINTS=[
 {'gersId': 'c8472bc2-91b2-4ce2-8164-0adcc2b28933', 'version': 1, 'outline': [[-92.4128865, 40.7501443], [-92.4128808, 40.7505244], [-92.4129795, 40.7505248], [-92.4129794, 40.7504479], [-92.4129847, 40.7501451], [-92.4128865, 40.7501443]]},
]
import sys
from pathlib import Path
REF="82000404"; NAME='Wilson, Asa, House'; GERS="c8472bc2-91b2-4ce2-8164-0adcc2b28933"
ANG=0; EAVE=7.3; TOTAL=9.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-92.41294218, 40.75035730)
WKB="010300000001000000060000006f9d7fbb6c1a57c0f2e379ba046044405d4997a36c1a57c0ce6cfc2e11604440c89a91416e1a57c0216b573211604440fd3a26416e1a57c00aed41ad0e604440e50f61576e1a57c098e02fc1046044406f9d7fbb6c1a57c0f2e379ba04604440"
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
    s.walls(-3.6,5.0,-23.5,-14.0,0,EAVE)  # boxlike 2-storey house, southern portion of merged strip
    s.roof_hip(-3.6,5.0,-23.5,-14.0,EAVE,TOTAL,inset=2.6,over=0.45)
    s.walls(5.0,9.2,-22.3,-15.6,0,3.4)  # one-storey rear (east) appendage
    s.roof_hip(5.0,9.2,-22.3,-15.6,3.4,4.9,inset=1.7,over=0.35)
    s.box(-5.6,-3.6,-23.5,-14.0,0,0.55,"trim")  # stacked porch deck, west front
    s.box(-5.75,-3.5,-23.65,-13.85,3.55,3.85,"trim")  # second-storey porch floor/roof of first
    s.box(-5.75,-3.5,-23.65,-13.85,7.0,7.35,"roof")  # porch top roof at eave

def openings(s):
    Wf=((-3.6,-14.0),(-3.6,-23.5)); N=((5.0,-14.0),(-3.6,-14.0)); S=((-3.6,-23.5),(5.0,-23.5)); E=((9.2,-22.3),(9.2,-15.6))
    s.win(Wf,0.28,1.15,0.55,3.35,"door"); s.win(Wf,0.72,1.25,0.95,3.35)  # front door + long window, ground
    s.win(Wf,0.28,1.15,4.15,6.8,"door"); s.win(Wf,0.72,1.25,4.15,6.8)  # stacked porch upper door/window
    s.steps(((-5.6,-14.0),(-5.6,-23.5)),0.28,w=2.0,top=0.55,n=3)
    for u in (-1.6,1.2,3.8): t=(5.0-u)/8.6; s.win(N,t,1.1,0.95,3.3); s.win(N,t,1.1,4.1,6.75)  # north side long sash
    for u in (-1.2,2.2): t=(u+3.6)/8.6; s.win(S,t,1.1,0.95,3.3); s.win(S,t,1.1,4.1,6.75)
    s.win(E,0.5,1.15,0.9,2.7)  # rear appendage window
    for v in (-23.1,-20.4,-17.7,-14.4):  # slender fluted porch columns, both tiers (stage 5: capitals/bases/brackets)
        s.column(-5.35,v,0.55,3.55,r=0.16); s.column(-5.35,v,3.85,7.0,r=0.16)
        for h in (0.55,3.3,3.85,6.72): s.box(-5.62,-5.08,v-0.27,v+0.27,h,h+0.24,"trim")
        s.box(-5.6,-3.7,v-0.13,v+0.13,3.28,3.55,"trim"); s.box(-5.6,-3.7,v-0.13,v+0.13,6.68,7.0,"trim")  # brackets to house
    s.rail(((-5.5,-23.4),(-5.5,-14.1)),0.65,1.6,n=26); s.rail(((-5.5,-23.4),(-5.5,-14.1)),3.95,4.9,n=26)
    for vv in (-23.4,-14.1):  # porch side rails, both tiers
        s.rail(((-5.5,vv),(-3.7,vv)),0.65,1.6,n=6); s.rail(((-5.5,vv),(-3.7,vv)),3.95,4.9,n=6)
    s.box(-5.82,-5.55,-23.7,-13.8,3.55,3.9,"trim"); s.box(-5.82,-5.55,-23.7,-13.8,7.0,7.38,"trim")  # porch fasciae
    # shutters separated from glazing: dark roof-mat panels flanking front/side long windows (stage 5)
    for v in (-21.6,-16.0):
        for h0,h1 in ((0.95,3.35),(4.15,6.8)):
            for dv in (-0.95,0.95): s.box(-3.74,-3.6,v+dv-0.26,v+dv+0.26,h0,h1,"roof")
    for u in (-1.6,1.2,3.8):
        for h0,h1 in ((0.95,3.3),(4.1,6.75)):
            for du in (-0.92,0.92): s.box(u+du-0.26,u+du+0.26,-14.14,-14.0,h0,h1,"roof")

def refinement(s):
    s.band(-3.6,5.0,-23.5,-14.0,0,0.55,mat="trim",off=0.09)  # foundation
    s.band(-3.6,5.0,-23.5,-14.0,EAVE-0.38,EAVE,off=0.15)  # Italianate cornice
    s.brackets(((-3.6,-14.0),(-3.6,-23.5)),EAVE-0.38,n=14)
    s.brackets(((-3.6,-23.5),(5.0,-23.5)),EAVE-0.38,n=14)
    s.brackets(((5.0,-14.0),(-3.6,-14.0)),EAVE-0.38,n=10)
    s.chimney(0.4,-15.2,8.3,10.3,w=0.8)  # front chimney, original location

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Boxlike Italianate 2-storey clapboard, hip roof, stacked west porches, rear appendage; southern portion of merged strip.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"too-big"}))
