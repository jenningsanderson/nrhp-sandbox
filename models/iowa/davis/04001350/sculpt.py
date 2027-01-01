#!/usr/bin/env python3
"""Wishard, Henry, House, Bloomfield (04001350). Evidence: NPS nomination Text Section 7 read + Photos viewed (cache-first, paced fetch 2026-12-31, no 429). 1908 Queen Anne/late Victorian, buff iron-infused brick, hand-chipped limestone foundation + water table, jack arches + rusticated limestone sills, pyramidal hipped clay-tile roof, large interior brick crown chimney centre, south front half-hexagonal turret with six windows (three per story, leaded transoms) crowned by front-gable pediment with red tile tympanum, wrap-around porch east two-thirds of front + east side (614sqft, shed roof/balcony above, seven Doric columns on limestone pedestals, brick rail, six limestone steps), east back porch, west hipped porte-cochere on two Doric columns, eight west windows, darker-brick quoining. Photo confirms turret west front, porch east, balcony rail, hip roof, chimney. Match: Top candidate 2e7bee93 (score 38.0, dist 2.0m, 212m2) is plain 12.4x17.0m rectangle covering main block only; porch/turret/porte-cochere projections absent: footprintProblem too-small; documented projections modelled around rectangle, porte-cochere extends west beyond footprint. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix per JUDGE.md (2026-12-31 HELD 3.20): front-gable pediment with red-tile tympanum over half-hex turret (gable triangle south, proud of hip), solid brick porch rail with step gap, strengthened balcony rail, enlarged crown chimney with pots, porte-cochere entablature/pedestals, darker quoining; too-small rectangle footprint documented. HELD pending re-judge."""
FOOTPRINTS=[{'gersId': '2e7bee93-cce3-443d-a7c4-fa759266dc24', 'version': 4, 'outline': [[-92.419961, 40.751453], [-92.419814, 40.751453], [-92.419814, 40.751607], [-92.419961, 40.751607], [-92.419961, 40.751453]]}]
import math, sys
from pathlib import Path
REF="04001350"; NAME='Wishard, Henry, House'; GERS="2e7bee93-cce3-443d-a7c4-fa759266dc24"
ANG=0; EAVE=7.6; TOTAL=11.6
WALL=[0.74, 0.6, 0.42, 1]; ROOF=[0.48, 0.26, 0.2, 1]; ACCENT=[0.24, 0.3, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-92.41988750, 40.75153000)
WKB="010300000001000000050000001c261aa4e01a57c094bda59c2f604440ca198a3bde1a57c094bda59c2f604440ca198a3bde1a57c0eb387ea8346044401c261aa4e01a57c0eb387ea8346044401c261aa4e01a57c094bda59c2f604440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.2,h0-0.06,h1+0.06,"trim",0.055); _strips(s,seg,t,w,h0,h1,mat,0.08)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.105); _strips(s,seg,t,0.07,h0,h1,"trim",0.105,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.2,h0-0.03,h1+0.07,"trim",0.055); _strips(s,seg,t,w,h0,h1,"accent",0.08)
    _strips(s,seg,t,w*0.6,h1-0.8,h1-0.16,"trim",0.105)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.105,n=1)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.9
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.16)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.26,o,"trim",0.04); _strips(s,seg,t,w,h0,spring,"accent",0.08)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.92
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.08,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.105,n=1)

def massing(s):
    s.walls(-6.2,4.4,-5.2,8.5,0,7.6)                  # main two-story brick block
    s.roof_hip(-6.2,4.4,-5.2,8.5,7.6,11.0,inset=4.6,over=0.4)  # pyramidal hipped tile roof
    s.prism([(-6.9,-5.2),(-6.3,-7.0),(-4.6,-7.7),(-2.9,-7.0),(-2.3,-5.2)],0,7.6,mat="wall")  # half-hexagonal turret, SW front
    # front-gable pediment over turret (stage 5): gable triangle faces south with red-tile
    # tympanum, ridge runs north into hip; replaces pyramid token hidden under hip overhang
    s.roof_gable(-6.9,-2.3,-7.85,-4.9,7.6,9.65,axis="v",over=0.22,gable="roof")
    s.B.g.triangle("trim",P(s.T(-6.25,-8.09),7.82),P(s.T(-2.95,-8.09),7.82),P(s.T(-4.6,-8.09),9.28))  # tympanum frame
    s.B.g.triangle("roof",P(s.T(-5.95,-8.13),7.95),P(s.T(-3.25,-8.13),7.95),P(s.T(-4.6,-8.13),9.05))  # red-tile tympanum
    s.box(-1.2,6.2,-8.5,-5.2,0,0.85,"trim")           # wrap porch deck, south-east
    s.box(4.4,6.2,-8.5,3.5,0,0.85,"trim")             # porch deck, east side
    s.roof_shed_v(-1.2,6.2,-8.6,-5.0,3.75,4.15,over=0.1)  # porch shed roof / balcony floor
    s.roof_shed_u(4.3,6.3,-8.5,3.5,4.15,3.75,over=0.1)
    s.walls(-9.6,-6.2,-1.5,3.5,3.1,3.7,mat="trim")    # west porte-cochere roof band (beyond footprint)
    s.roof_hip(-9.6,-6.2,-1.5,3.5,3.7,5.1,inset=1.5,over=0.25)

def openings(s):
    for seg in (((-6.3,-7.0),(-4.6,-7.7)),((-4.6,-7.7),(-2.9,-7.0)),((-6.9,-5.2),(-6.3,-7.0))):  # turret six windows, three per story
        R(s,seg,0.5,0.85,1.5,3.3); R(s,seg,0.5,0.85,4.7,6.7)
    S=((4.4,-5.2),(-1.2,-5.2))
    D(s,S,0.55,1.5,0.85,3.3)                          # front entrance on porch
    for t in (0.18,0.88): R(s,S,t,1.15,1.5,3.3); R(s,S,t,1.15,4.7,6.7)
    R(s,S,0.55,1.3,4.6,6.9)                           # balcony door-window above porch
    E=((4.4,-5.2),(4.4,8.5)); W=((-6.2,8.5),(-6.2,-5.2)); N=((-6.2,8.5),(4.4,8.5))
    for t in (0.18,0.42,0.66,0.88):
        R(s,E,t,1.1,1.5,3.3); R(s,E,t,1.1,4.7,6.7)
        R(s,W,t,1.1,1.5,3.3); R(s,W,t,1.1,4.7,6.7)
    for t in (0.25,0.55,0.85): R(s,N,t,1.15,1.5,3.3); R(s,N,t,1.15,4.7,6.7)
    s.steps(((-1.2,-8.5),(6.2,-8.5)),0.42,w=2.8,top=0.85,n=6)  # six limestone steps

def refinement(s):
    s.band(-6.2,4.4,-5.2,8.5,0,0.95,mat="trim",off=0.13)   # limestone foundation + water table
    s.band(-6.2,4.4,-5.2,8.5,7.25,7.65,off=0.18)
    for x in (-0.6,1.6,3.8,6.0): s.column(x,-8.25,0.85,3.75,r=0.17)  # Doric porch columns south
    for y in (-5.5,-2.5,0.5,3.2): s.column(6.0,y,0.85,3.75,r=0.17)   # east porch columns
    # brick porch rail (stage 5): solid buff-brick parapet between columns, gap at steps
    s.box(-1.2,0.35,-8.55,-8.25,0.85,1.78,"wall"); s.box(3.45,6.2,-8.55,-8.25,0.85,1.78,"wall")
    s.box(5.9,6.2,-8.5,3.5,0.85,1.78,"wall")
    s.box(-1.25,0.4,-8.6,-8.2,1.78,1.92,"trim"); s.box(3.4,6.25,-8.6,-8.2,1.78,1.92,"trim")  # limestone coping
    s.box(5.85,6.25,-8.55,3.55,1.78,1.92,"trim")
    # balcony rail strengthened (stage 5): dense balusters + solid top/bottom rails
    s.rail(((-1.2,-8.45),(6.2,-8.45)),4.15,5.0,n=30)
    s.rail(((6.15,-8.5),(6.15,3.5)),4.15,5.0,n=34)
    s.box(-1.2,6.2,-8.58,-8.32,4.92,5.08,"trim"); s.box(6.02,6.28,-8.5,3.5,4.92,5.08,"trim")
    s.box(-1.2,6.2,-8.58,-8.32,4.12,4.28,"trim"); s.box(6.02,6.28,-8.5,3.5,4.12,4.28,"trim")
    for y in (-1.2,3.2):                              # porte-cochere Doric columns + pedestals (verified stage 5)
        s.column(-9.35,y,0.55,3.15,r=0.24); s.box(-9.7,-9.0,y-0.35,y+0.35,0,0.6,"trim")
    s.box(-9.75,-6.1,-1.65,3.65,3.05,3.38,"trim")     # porte-cochere entablature
    s.chimney(-0.9,1.8,9.2,11.6,w=1.95)               # large crown chimney centre roof, enlarged (stage 5)
    for dx in (-0.5,0.5):
        for dy in (-0.5,0.5): s.box(-0.9+dx-0.2,-0.9+dx+0.2,1.8+dy-0.2,1.8+dy+0.2,11.6,12.0,"wall")  # chimney pots
    for x,y in ((-6.2,-5.2),(4.4,-5.2),(4.4,8.5),(-6.2,8.5)):
        s.box(x-0.28,x+0.28,y-0.28,y+0.28,0.95,7.6,"roof")   # darker-brick quoining (stage 5)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1908 Queen Anne/late Victorian, buff iron-infused brick, hand-chipped limestone foundation + water table, jack arches + rusticated limestone sills, pyramidal hipped clay-tile roof,')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"too-small"}))
