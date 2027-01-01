#!/usr/bin/env python3
"""Ida County Courthouse, 401 Moorehead St., Ida Grove (74000787).
Evidence: nomination Section 7 + Photos viewed (NPS cache-first). Built 1883, part-Gothic/part-Italianate 2-story brick, irregular plan from pavilions + large square tower, hip roof, decorative wood brackets + dentilation, tower high-pitched Gothic roof, tall slender regularly spaced windows with ornamental stone headings, stone sills + story-level bands, basement jail cells, courtroom 2nd floor. Photos: west main entry + tower, south face long elevation, tower detail with arched window + bracketed eaves.
Match/footprint: see README (footprintProblem evidence recorded there, never
left unchecked). Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c4a08efb-c462-49eb-958c-ac25241f29d1', 'version': 1, 'outline': [[-95.4679558, 42.3420726], [-95.4679764, 42.3420738], [-95.4679842, 42.3420037], [-95.467944, 42.3419918], [-95.4679449, 42.3419692], [-95.467872, 42.3419676], [-95.4678731, 42.341939], [-95.4676901, 42.341935], [-95.4676887, 42.3419714], [-95.4676244, 42.34197], [-95.4676236, 42.3419893], [-95.4675907, 42.3419886], [-95.4675872, 42.3420771], [-95.4676141, 42.342089], [-95.4677001, 42.342091], [-95.4676986, 42.3421258], [-95.4677374, 42.3421267], [-95.4677535, 42.3421386], [-95.4677964, 42.3421425], [-95.4678769, 42.3421286], [-95.4678797, 42.342103], [-95.4679519, 42.3421073], [-95.4679558, 42.3420726]]},
]
import math, sys
from pathlib import Path
REF="74000787"; NAME="Ida County Courthouse"; GERS="c4a08efb-c462-49eb-958c-ac25241f29d1"
ANG=0; EAVE=8.8; TOTAL=21.7
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.3, 0.38, 0.44, 1]; TEXTURE="brick"
ANCHOR=(-95.46778926,42.34204553)
WKB="010300000001000000170000004e3ee2fcf2dd57c0c9edf208c92b454030534953f3dd57c0c3e80313c92b4540dd820074f3dd57c0354ef9c6c62b4540011764cbf2dd57c006402663c62b45401f752acff2dd57c0a11e91a5c52b4540b4ad669df1dd57c053252598c52b454067cb03a2f1dd57c00d1d3ba8c42b45406e0a75a2eedd57c0cb2dad86c42b45405ccd959ceedd57c06b9505b8c52b4540f233e48eeddd57c0481b47acc52b45409e35898beddd57c07d8a2d4ec62b45407b1a8b01eddd57c06b4d4e48c62b4540ce01ddf2ecdd57c0f29ab22ec92b454081a9b063eddd57c022a98592c92b4540807566cceedd57c0c3a04ca3c92b4540a4d81bc6eedd57c0150f39c7ca2b45406e07d968efdd57c051cbc5ceca2b4540bb4560acefdd57c080d99832cb2b4540f0cb4f60f0dd57c02d095053cb2b45407203f4b1f1dd57c05d03b6deca2b4540967db2bdf1dd57c0876ef607ca2b454078a686ecf2dd57c0879c082cca2b45404e3ee2fcf2dd57c0c9edf208c92b4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)


def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    # regular rectangle as vertical strips: no bowtie/X fan overdraw in render
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    # flush regular sash: plain trim frame, glass, meeting rail, centre stile
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    R(s,seg,t,w,h1+0.14,h1+0.58)  # transom
def A(s,seg,t,w,h0,h1):
    # segmental-arch sash: arched hoodmold behind regular strip glass + sill
    r=w/2; spring=h1-r*0.55
    L0=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(7):  # arched hoodmold as regular strips, no fan streaks
        x=((i+0.5)/7-0.5)*(w+0.3); top=spring+math.sqrt(max(0.01,(r+0.15)**2-x*x))*0.82+0.08
        _strips(s,seg,t+x/L0,(w+0.3)/7,h0-0.05,top,"trim",0.045,n=1)
    _strips(s,seg,t,w,h0,spring,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # irregular pavilion plan = footprint polygon itself
    plan=[(-13.7,3.0),(-15.4,3.1),(-16.0,-4.6),(-12.7,-5.9),(-12.8,-8.4),(-6.8,-8.6),(-6.9,-11.8),(8.2,-12.2),(8.3,-8.2),(13.6,-8.4),(13.6,-6.2),(16.3,-6.3),(16.6,3.5),(14.4,4.8),(7.3,5.0),(7.5,8.9),(4.3,9.0),(2.9,10.3),(-0.6,10.7),(-7.2,9.2),(-7.4,6.4),(-13.4,6.8)]
    s.prism(plan,0,8.8,mat="wall")
    # inset main hip + separate pavilion hip caps (no oversized slab)
    s.roof_hip(-11.5,13.8,-9.8,7.8,8.95,10.9,6.0,over=0.2)
    s.roof_hip(-6.9,8.2,-12.2,-8.6,8.8,9.9,1.6,over=0.4)   # south pavilion
    s.roof_hip(13.6,16.6,-6.3,3.5,8.8,9.9,1.4,over=0.4)    # east pavilion
    s.roof_hip(-7.2,7.5,6.4,9.2,8.8,9.9,1.3,over=0.4)      # north pavilion
    # large square tower, west end, steep Gothic spire
    s.walls(-16.0,-10.2,-4.6,3.1,0,13.0)
    s.walls(-15.6,-10.6,-4.2,2.7,13.0,14.2)
    s.pyramid(-13.1,-0.75,2.7,3.7,14.2,21.0)
    s.cyl(-13.1,-0.75,0.16,21.0,21.7,mat="trim",seg=8)
    s.chimney(9,2,9.8,11.8,w=0.8,mat="wall")
    # west entry porch
    s.box(-17.3,-16.0,-2.7,1.0,0,0.6,"trim")
    s.roof_shed_u(-17.4,-15.9,-2.8,1.1,3.95,4.55,over=0.12)
    for v in (-2.4,-0.75,0.7): s.column(-17.05,v,0.6,4.0,r=0.13)
    S=((-6.9,-11.8),(8.2,-12.2)); S2=((8.3,-8.2),(16.3,-6.3)); N=((7.5,8.9),(-7.2,9.2)); E=((16.6,3.5),(16.3,-6.3))
    TW=((-16.0,3.1),(-16.0,-4.6)); TS=((-16.0,-4.6),(-10.2,-4.6))
    D(s,TW,0.5,1.6,0.6,3.6); s.steps(TW,0.5,w=2.8,top=0.6,n=3)
    A(s,TW,0.5,1.2,5.2,8.2); A(s,TW,0.5,1.3,9.6,12.6)
    A(s,TS,0.5,1.2,5.2,8.2); A(s,TS,0.5,1.3,9.6,12.6)
    for seg,ts in ((S,(0.12,0.32,0.52,0.72,0.9)),(N,(0.15,0.38,0.62,0.85)),(E,(0.25,0.55,0.85))):
        for t in ts:  # tall slender regular sash, stone headings/sills
            A(s,seg,t,1.0,1.4,4.2); A(s,seg,t,1.0,5.1,8.1)
    for t in (0.3,0.7): A(s,S2,t,1.0,1.4,4.2); A(s,S2,t,1.0,5.1,8.1)
    # stone story bands, bracketed/dentil eaves, tower banding
    for h in (4.45,8.35):
        s.seg((-6.9,-11.8),(8.2,-12.2),h,h+0.32,"trim",0.1)
        s.seg((7.5,8.9),(-7.2,9.2),h,h+0.32,"trim",0.1)
        s.seg((16.6,3.5),(16.3,-6.3),h,h+0.32,"trim",0.1)
    s.brackets(S,8.8,n=16); s.brackets(N,8.8,n=15); s.brackets(E,8.8,n=10); s.brackets(S2,8.8,n=9)
    s.brackets(((-15.6,2.7),(-15.6,-4.2)),14.2,n=7); s.brackets(((-15.6,-4.2),(-10.6,-4.2)),14.2,n=6)
    s.band(-16.0,-10.2,-4.6,3.1,8.8,9.15,mat="trim",off=0.1)
    s.band(-15.6,-10.6,-4.2,2.7,13.0,13.35,mat="trim",off=0.14)
    for seg in (S,N,E,S2): s.seg(seg[0],seg[1],0,0.8,"trim",0.05)  # foundation band on pavilion faces
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story brick, eave 8.8 m, pavilion hip roofs to 10.9 m; square west tower with steep Gothic spire to 21.7 m (photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix built, HELD pending independent re-judge; named match, irregular pavilion footprint modelled as-is; anchor unverified"}))
