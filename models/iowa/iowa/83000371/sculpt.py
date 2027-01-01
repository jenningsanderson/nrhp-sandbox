#!/usr/bin/env python3
"""St. Michael's Church, Cemetery, Rectory and Ancient Order of Hibernians Hall (83000371), E of Parnell on F 52, Parnell.
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch 2026-12-31, no 429).
1867 church (complex with cemetery, 1885 rectory, 1899 A.O.H. Hall - matched church only modelled): imposing three-story bell tower at gable-end (south) entry, small buttresses flank round-arched door, tall round-arch windows length of structure, infilled gable-end windows, decorative brick bands at cornice, tower corbeling, stained glass, cross atop multi-sided tower roof, 13 ft rear (vestry) addition, 1920s stucco scored as brick over light brick, cornice returns removed. Photos: front south face, southeast corner, west side (5-6 tall side windows, cemetery).
Match/footprint: Footprint 16.7x23.9 m N-S polygon, area 341.7 m2: wider than church nave alone and listing is a complex (church+rectory+hall+cemetery); church only modelled inside footprint, rectory/hall flagged not modelled. footprintProblem: one-of-several.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures. HELD: independent judge held stage 5; stage-6 fix
pending independent re-judge (see README/JUDGE.md)."""
FOOTPRINTS=[{'gersId': 'd0cb82a6-6217-4165-8dce-7d194a67f038', 'version': 4, 'outline': [[-91.913886, 41.5901213], [-91.9138905, 41.5900391], [-91.9138557, 41.5900381], [-91.9138628, 41.5899099], [-91.913701, 41.589905], [-91.9136896, 41.5901152], [-91.913886, 41.5901213]]}]
import math, sys
from pathlib import Path
REF="83000371"; NAME="St. Michael's Church, Cemetery, Rectory and Ancient Order of Hibernians Hall"; GERS="d0cb82a6-6217-4165-8dce-7d194a67f038"
ANG=0; EAVE=7.0; TOTAL=20.6
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.28, 0.36, 0.44, 1]; TEXTURE="stucco"
ANCHOR=(-91.91381427,41.59002143)
WKB="010300000001000000070000006d91b41b7dfa56c02516421889cb44400168942e7dfa56c03eeeb66686cb4440d8309e9c7cfa56c06e72535e86cb4440fcc165ba7cfa56c0170be82a82cb4440a454c2137afa56c09a5fcd0182cb444080acf1e379fa56c0ae6f16e588cb44406d91b41b7dfa56c02516421889cb4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.24,h0-0.04,h1+0.09,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    _strips(s,seg,t,w*0.7,h1-0.75,h1-0.15,"trim",0.11)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.62
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.15)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.85
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def OCC(s,seg,t,w,h):
    _strips(s,seg,t,w+0.24,h-w/2-0.1,h+w/2+0.1,"trim",0.06,n=3)
    _strips(s,seg,t,w,h-w/2,h+w/2,"accent",0.09,n=3)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    s.walls(-1.9,7.4,-9.5,8.5,0,7.0)  # nave narrowed inside wide complex footprint (photo proportion vs tower)
    s.roof_gable(-1.9,7.4,-9.5,8.5,7.0,10.6,axis="v",over=0.35)
    s.walls(-1.0,6.5,8.5,10.9,0,5.6)  # rear vestry addition, lower
    s.roof_gable(-1.0,6.5,8.5,10.9,5.6,7.6,axis="v",over=0.25)
    s.walls(0.9,4.6,-12.6,-9.0,0,11.0)  # three-story south tower
    s.walls(1.15,4.35,-12.35,-9.25,11.0,13.6)  # belfry stage
    s.cone(2.75,-10.8,2.25,13.6,19.6,mat="trim",seg=8)  # pale multi-sided (octagonal) spire, photo p.1
    for _p in (((1.45,-12.42),(4.05,-12.42),(2.75,-12.42)),((4.42,-12.1),(4.42,-9.5),(4.42,-10.8)),((1.08,-9.5),(1.08,-12.1),(1.08,-10.8))):
        s.B.g.triangle("wall",P(s.T(*_p[0]),13.55),P(s.T(*_p[1]),13.55),P(s.T(*_p[2]),14.55))  # spire-base gablets
    s.box(2.68,2.82,-10.87,-10.73,19.6,20.6,"trim"); s.box(2.45,3.05,-10.87,-10.73,20.05,20.2,"trim")  # cross
    for u in (0.55,4.6):  # buttresses flanking door, stepped
        s.box(u,u+0.75,-13.05,-12.35,0,2.2,"wall"); s.box(u+0.12,u+0.63,-12.95,-12.35,2.2,4.0,"wall")
    # === STAGE2 ===
    E=((7.4,-9.5),(7.4,8.5)); W=((-1.9,8.5),(-1.9,-9.5)); TF=((4.6,-12.6),(0.9,-12.6))
    BF=((4.35,-12.35),(1.15,-12.35)); BE=((4.35,-12.35),(4.35,-9.25)); BW=((1.15,-9.25),(1.15,-12.35))
    A(s,TF,0.5,1.6,0.45,3.5)  # round-arched entry
    A(s,TF,0.5,0.95,5.2,7.4); A(s,TF,0.5,0.8,8.6,10.4)  # tower windows
    for seg in (BF,BE,BW):  # pale louvered belfry panels (photo), solid arch + louver lines
        s.B.arch(s.T(*seg[0]),s.T(*seg[1]),0.5,1.15,11.4,13.2,"trim")
        for _h in (11.85,12.2,12.55,12.9): _strips(s,seg,0.5,0.95,_h,_h+0.06,"accent",0.14,n=1)
    for seg in (E,W):
        for t in (0.13,0.30,0.47,0.64,0.81): A(s,seg,t,1.05,1.7,5.9)  # tall stained-glass arches
    SG=((7.4,-9.5),(-1.9,-9.5))
    A(s,SG,0.14,0.95,2.2,5.6,mat="wall"); A(s,SG,0.86,0.95,2.2,5.6,mat="wall")  # infilled gable windows
    A(s,SG,0.14,0.7,7.6,9.2); A(s,SG,0.86,0.7,7.6,9.2)
    NG=((-1.0,10.9),(6.5,10.9)); A(s,NG,0.5,1.0,1.8,4.6)
    s.steps(TF,0.5,w=2.6,top=0.45,n=4)
    # === STAGE3 ===
    s.band(-1.9,7.4,-9.5,8.5,6.45,6.95,mat="trim",off=0.08)  # decorative cornice band
    s.band(0.9,4.6,-12.6,-9.0,10.55,11.05,mat="trim",off=0.1)  # tower corbeling
    s.band(1.15,4.35,-12.35,-9.25,13.25,13.62,mat="trim",off=0.1)
    s.band(-1.9,7.4,-9.5,8.5,0,0.7,mat="trim",off=0.07)
    for seg in (((7.4,-9.5),(7.4,8.5)),((-1.9,8.5),(-1.9,-9.5))):
        for i in range(6): s.seg(seg[0],seg[1],1.0+i*0.95,1.07+i*0.95,"roof",0.02)  # scored stucco lines
    # stage-5 fix (same-agent review vs nomination photos)
    for u in (0.55,4.6): s.box(u,u+0.75,-13.05,-12.35,4.0,4.28,"trim")  # buttress caps
    s.band(0.9,4.6,-12.6,-9.0,4.55,4.82,mat="trim",off=0.08)  # tower story band
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m, total 20.6 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":6,"status":"held-pending-independent-rejudge","heldReason":"independent judge HELD stage 5 (see JUDGE.md); stage-6 fix applied, pending independent re-judge"}))
