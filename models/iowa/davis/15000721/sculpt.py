#!/usr/bin/env python3
"""Bloomfield Public Library, Bloomfield (15000721). Bespoke sculpt from NPS nomination
Text/Photos (see README evidence); no generator, no photo textures.
Index GERS c83f1b26 point-in-footprint, but outline 12.8x33.1 m / 404.8 m2 vs documented 17.4x10.7 m: too-big, evidently merged with building to south (post office lot is south per nomination). Named candidate c4c0dc95 to south rejected as that southern building despite OSM name. Modelled northern 17.4 m portion centred near NRHP point; anchor is full-ring vertex-mean, unverified.
u east, v north (m from anchor). Anchor = primary footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself (stage-5 candidate, HELD pending re-judge)."""
FOOTPRINTS=[
 {'gersId': 'c83f1b26-f885-494e-bd7a-ed717ef2f95d', 'version': 1, 'outline': [[-92.4165911, 40.7522532], [-92.4165839, 40.752551], [-92.4167289, 40.752553], [-92.4167361, 40.7522552], [-92.4165911, 40.7522532]]},
]
import sys
from pathlib import Path
REF="15000721"; NAME='Bloomfield Public Library'; GERS="c83f1b26-f885-494e-bd7a-ed717ef2f95d"
ANG=0; EAVE=5.4; TOTAL=8.4
WALL=[0.62, 0.36, 0.26, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-92.41666000, 40.75240310)
WKB="010300000001000000050000008093b76da91a57c0da2736d54960444092a2844fa91a57c03ac95697536044401333b1afab1a57c0dbc01da8536044400124e4cdab1a57c07b1ffde5496044408093b76da91a57c0da2736d549604440"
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
    s.walls(-5.35,5.35,-0.6,16.4,0,EAVE)  # documented 10.7 x 17.4 m northern portion of merged outline
    s.roof_gable(-5.35,5.35,-0.6,16.4,EAVE,TOTAL,axis="v",over=0.45)  # ridge N-S, gables N/S
    s.walls(5.35,7.75,5.7,10.1,0,4.6)  # east entrance vestibule projecting 8 ft
    s.roof_gable(5.35,7.75,5.7,10.1,4.6,6.1,axis="u",over=0.3)  # vestibule gable facing east

def openings(s):
    E=((7.75,5.7),(7.75,10.1)); Ef=((5.35,-0.6),(5.35,16.4)); W=((-5.35,16.4),(-5.35,-0.6)); N=((-5.35,16.4),(5.35,16.4)); S=((5.35,-0.6),(-5.35,-0.6))
    s.win(E,0.5,1.5,1.15,3.7,"door"); s.steps(E,0.5,w=2.6,top=1.15,n=5)
    for v in (2.6,13.2):  # triple windows flanking entrance (stage 5: three lights + multi-light top sash)
        for dv in (-1.25,0,1.25):
            s.win(Ef,(v+dv+0.6)/17.0,0.95,2.35,4.55)
            s.win(Ef,(v+dv+0.6)/17.0,0.95,4.65,5.12)  # multi-light top sash row
        for dv in (-1.15,0,1.15): s.win(Ef,(v+dv+0.6)/17.0,0.95,0.55,1.55)  # basement windows
    for v in (3.2,7.9,12.6): s.win(W,(16.4-v)/17.0,1.15,2.5,4.6); s.win(W,(16.4-v)/17.0,1.0,0.55,1.55)  # west 5/level approx (3 shown + ends below)
    for v in (0.9,15.0): s.win(W,(16.4-v)/17.0,1.15,2.5,4.6)
    for u in (-3.2,0,3.2): s.win(S,(5.35-u)/10.7,1.35,2.5,4.55); s.win(S,(5.35-u)/10.7,1.0,0.55,1.55)  # south 3
    for u in (-3.0,2.8): s.win(N,(u+5.35)/10.7,1.35,2.5,4.55); s.win(N,(u+5.35)/10.7,1.0,0.55,1.55)  # north 2
    s.win(N,0.5,0.9,5.9,7.2)  # half-timbered gable light
    s.win(S,0.5,0.9,5.9,7.2)

def refinement(s):
    s.band(-5.35,5.35,-0.6,16.4,0,1.95,mat="wall",off=0.1)  # high brick foundation
    s.band(-5.35,5.35,-0.6,16.4,1.95,2.22,off=0.14)  # limestone beltcourse / sill line
    s.band(-5.35,5.35,-0.6,16.4,0.35,0.55,off=0.12)  # watertable
    for u,v in ((-5.35,-0.6),(5.35,-0.6),(-5.35,16.4),(5.35,16.4),(7.75,5.7),(7.75,10.1)):
        for h0 in (0,0.62,1.24,1.86):  # limestone quoins beltcourse-to-ground only (stage 5, was full-height piers)
            s.box(u-0.24,u+0.24,v-0.24,v+0.24,h0,min(h0+0.44,2.22),"trim")
    # herringbone panel below each east triple window, between basement lights and beltcourse sill (stage 5)
    for v in (2.6,13.2):
        s.box(5.36,5.52,v-1.85,v+1.85,1.58,1.95,"roof")
        for i in range(7):
            vv=v-1.5+i*0.5; s.box(5.52,5.60,vv-0.11,vv+0.11,1.62+(i%2)*0.14,1.80+(i%2)*0.14,"trim")
    # half-timbered gables N/S: dark timbers + Tudor vergeboards/pendant (stage 5)
    for vv,sgn in ((16.4,1),(-0.6,-1)):
        v0,v1=(vv,vv+0.16) if sgn>0 else (vv-0.16,vv)
        s.box(-3.6,3.6,v0,v1,5.38,5.62,"accent")
        for u in (-3.2,-1.6,1.6,3.2):
            top=8.4-abs(u)/5.35*3.0; s.box(u-0.11,u+0.11,v0,v1,5.4,top-0.25,"accent")
        for i in range(9):  # stepped vergeboard following both gable slopes
            u=-4.8+i*1.2; h=8.4-abs(u)/5.35*3.0
            s.box(u-0.34,u+0.34,v0-0.05*sgn,v1+0.14*sgn,h-0.28,h-0.02,"trim")
        s.box(-0.13,0.13,v0,v1,7.55,8.35,"accent")  # pendant drop at apex
    for i in range(7):  # vestibule east gable vergeboard + pendant
        v=5.95+i*0.65; h=6.1-abs(v-7.9)/2.2*1.5
        s.box(7.72,7.98,v-0.2,v+0.2,h-0.24,h,"trim")
    s.box(7.74,7.96,7.78,8.02,5.35,6.05,"accent")
    s.box(7.45,7.95,5.5,10.3,4.25,4.6,"trim")  # entrance classical cornice
    for v in (6.1,9.7): s.box(7.3,7.8,v-0.14,v+0.14,3.75,4.3,"trim")  # cornice brackets
    s.chimney(-2.6,12.5,6.6,9.0,w=0.85)  # rear-slope brick chimney
    s.brackets(((5.35,-0.6),(5.35,16.4)),EAVE-0.15,n=14)  # exposed rafter ends, east
    s.brackets(((-5.35,16.4),(-5.35,-0.6)),EAVE-0.15,n=14)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Northern documented 17.4x10.7m portion of merged footprint; 1 storey on high foundation, N-S gable ridge, east vestibule.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"too-big"}))
