#!/usr/bin/env python3
"""Temple House, 502 S. Main St., Osceola (96000361). Evidence: nomination Section 7 + Photos viewed. 1892 Queen Anne, 2.5-storey wood frame on brick foundation over partially raised basement, cross-gabled asphalt roof, asymmetrical massing, fish-scale shingles in gables, tall panelled brick chimney, east facade 3 vertical bays (recessed centre, left porch, right pedimented projecting dormer over extended porch, semicircular small-paned gable window, lattice/hood on brackets), south facade large gable with small-light sash in fish-scale, 3 windows under + 1 each side, gabled porch, horizontal wood siding. Photos east/south/north/west + porch detail; garage noncontributing, not modelled.
Match/footprint: see README (footprintProblem recorded there, never unchecked).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[{'gersId': '22fd558d-23b3-4a54-9523-4ba251c95005', 'version': 2, 'outline': [[-93.766005, 41.0292889], [-93.7660061, 41.0293293], [-93.7659713, 41.0293299], [-93.7659728, 41.0293845], [-93.7661943, 41.029381], [-93.7661917, 41.029286], [-93.766005, 41.0292889]]}]
import math, sys
from pathlib import Path
REF='96000361'; NAME='Temple, Marcellus Luther and Julia Protzman, House'; GERS='22fd558d-23b3-4a54-9523-4ba251c95005'
EAVE=7.2; TOTAL=10.6
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-93.76605687, 41.02933327)
WKB='01030000000100000007000000a4e4d539067157c062d119bdbf8344405602733e067157c044280010c18344402dcb7cac057157c0c1a50815c18344400968c7b2057157c031410ddfc28344406c38d153097157c0d80fb1c1c2834440dd7de948097157c0861dc6a4bf834440a4e4d539067157c062d119bdbf834440'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def _sculptor(): return UVSculptor(PTS,T,_th,gable_panel_step=1.2)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.8
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.8
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def massing(s):
    s.walls(-9.5,4.6,-5.2,5.5,0,7.2)                       # main 2.5-storey block
    s.roof_gable(-9.5,4.6,-5.2,5.5,7.2,10.3,axis="u",over=0.35)
    s.walls(4.6,7.2,-0.4,5.5,0,6.4)                        # east projecting bay (footprint NE)
    s.roof_gable(4.6,7.2,-0.4,5.5,6.4,9.6,axis="u",over=0.3)  # east-facing cross gable
    s.walls(-2.5,2.5,-5.2,-3.4,0,6.8)                      # south gable projection
    s.roof_gable(-2.5,2.5,-5.6,-1.0,6.8,9.8,axis="v",over=0.3)
    # SE extended porch in footprint notch + south gabled porch
    s.box(4.6,7.4,-5.2,-0.4,0,0.75,"trim"); s.roof_shed_u(4.5,7.6,-5.4,-0.2,3.9,3.3,over=0.15)
    for v in (-4.9,-2.8,-0.7): s.column(7.15,v,0.75,3.35,r=0.13)
    s.rail(((7.15,-4.9),(7.15,-3.4)),0.75,1.6,n=14); s.rail(((7.15,-2.2),(7.15,-0.7)),0.75,1.6,n=14)  # turned balusters, denser (stage 5)
    s.box(-8.5,-3.5,-7.0,-5.2,0,0.75,"trim"); s.roof_gable(-8.7,-3.3,-7.2,-5.0,3.5,4.7,axis="v",over=0.15)
    for u in (-8.2,-6.0,-3.8): s.column(u,-6.8,0.75,3.5,r=0.13)
    s.chimney(-6.5,4.2,7.0,11.0,w=0.85,mat="roof")
def openings(s):
    E=((7.2,-0.4),(7.2,5.5)); S=((-9.5,-5.2),(4.6,-5.2)); N=((4.6,5.5),(-9.5,5.5)); W=((-9.5,5.5),(-9.5,-5.2))
    for t in (0.25,0.5,0.75): R(s,E,t,0.95,4.3,6.0)       # dormer-bay three windows
    A(s,E,0.5,2.0,6.9,8.9)                                # semicircular small-paned gable window, enlarged to read (stage 5)
    D(s,((4.6,-5.2),(4.6,-0.4)),0.5,1.2,0.75,3.0)        # east entry under porch
    for t in (0.18,0.38,0.58,0.82): R(s,S,t,1.0,1.4,3.6); R(s,S,t,1.0,4.4,6.5)
    R(s,((-2.5,-5.2),(2.5,-5.2)),0.5,1.3,7.0,8.7)        # south gable small-light sash
    for t in (0.15,0.35,0.55,0.8): R(s,N,t,1.0,1.4,3.6); R(s,N,t,1.0,4.4,6.5)
    for t in (0.3,0.7): R(s,W,t,1.0,4.2,6.2)
    R(s,W,0.5,1.6,1.2,2.8); D(s,W,0.85,1.0,0.4,2.7)       # west rear entry
    for t in (0.2,0.5,0.8): R(s,S,t,0.8,0.25,0.95)        # basement lights
def refinement(s):
    s.band(-9.5,4.6,-5.2,5.5,0,0.8,mat="roof",off=0.09)   # brick foundation
    s.band(4.6,7.2,-0.4,5.5,0,0.8,mat="roof",off=0.09)
    for seg in (((-9.5,-5.2),(4.6,-5.2)),((4.6,5.5),(-9.5,5.5)),((7.2,-0.4),(7.2,5.5))):
        for i in range(7): s.seg(seg[0],seg[1],1.1+i*0.85,1.16+i*0.85,"roof",0.025)  # siding lines
    # fish-scale gable fields: staggered regular rows east + south (stage 5)
    E=((7.2,-0.4),(7.2,5.5))
    for r,h in enumerate((6.28,6.52,6.76)):
        _strips(s,E,0.5,3.9,h,h+0.2,"roof" if r%2 else "trim",0.055,n=13)
    for seg in (((7.2,0.5),(7.2,1.45)),((7.2,3.65),(7.2,4.6))):  # lattice fields flanking gable window
        for h in (7.15,7.55,7.95):
            _strips(s,seg,0.5,0.9,h,h+0.16,"trim",0.06,n=4)
        for t in (0.2,0.5,0.8):
            _strips(s,seg,t,0.09,7.0,8.25,"trim",0.075,n=1)
    _strips(s,((-2.2,-5.2),(2.2,-5.2)),0.5,3.8,6.9,7.35,"roof",0.05,n=13)
    _strips(s,((-2.2,-5.2),(2.2,-5.2)),0.5,3.8,7.38,7.58,"trim",0.05,n=13)
    # bracketed hood over semicircular window + pediment/entablature over dormer 3 windows
    s.B.roof_quad("roof",(s.T(7.2,1.15),9.05),(s.T(7.2,3.95),9.05),(s.T(8.0,3.95),8.55),(s.T(8.0,1.15),8.55))
    for v in (1.45,2.55,3.65): s.box(7.2,7.75,v-0.09,v+0.09,8.05,8.58,"trim")
    _strips(s,E,0.5,4.6,6.08,6.28,"trim",0.09,n=10)
    s.B.g.triangle("trim",P(s.T(7.28,0.55),6.28),P(s.T(7.28,4.55),6.28),P(s.T(7.28,2.55),6.95))
    s.brackets(((7.2,-0.2),(7.2,5.3)),6.35,n=9)           # porch/gable brackets
    # porch grillework frieze: regular vertical grille bars under east porch roof
    for i in range(17):
        v=-4.85+i*0.26
        s.box(7.08,7.22,v-0.035,v+0.035,2.72,3.32,"trim")
    s.box(7.05,7.25,-5.0,-0.55,3.28,3.42,"trim"); s.box(7.05,7.25,-5.0,-0.55,2.66,2.78,"trim")
    s.rail(((-8.2,-6.8),(-3.8,-6.8)),0.75,1.6,n=16)       # south porch balustrade
    # ridge caps separate cross-gable roof planes (stage 5)
    s.box(-9.7,4.8,0.02,0.28,10.28,10.48,"trim"); s.box(4.4,7.5,2.42,2.68,9.58,9.78,"trim")
    s.box(-0.13,0.13,-5.8,-0.8,9.78,9.98,"trim")
    s.steps(((7.4,-5.2),(7.4,-0.4)),0.5,w=1.8,top=0.75,n=3)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Temple, Marcellus Luther and Julia Protzman, House: eave 7.2 m, total 10.6 m; held pending re-judge (stage 5); footprint_problem none.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":'none'}))
