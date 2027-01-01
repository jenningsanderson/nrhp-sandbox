#!/usr/bin/env python3
"""Singmaster, C.F. and Mary, House (97001608), 32263 190th St., Keota.
Evidence: NPS nomination Text read + Photos viewed (cache-first iowa nps-cache; fetched paced sequential 2026-12-31, no 429; Hayesville photos in Text PDF, Photos PDF not digitized).
1893 Maplehurst, large 2.5-storey Colonial Revival house, irregular plan approx 60x80 ft, faces south, cross-gabled roof (asphalt), two gabled dormers with pediments on south, boxed eave with wide dentil trim band repeated on gable ends/dormers, lapped horizontal board siding, 74 double-hung sash (south 15-pane 6/9, three in semi-hexagonal second-storey bay), main entrance centred south protruding slightly with panelled door/elliptical fanlight/sidelights, west five wall surfaces with semi-hexagonal first-floor bay with oriel roof and dominant decorated exterior chimney at southern end of west side, small circular west window, central interior ridge chimney, east three doors/screened porch/rear porch, stone/concrete foundation. Photos: white house, south dormer gables, porches, chimneys.
Match/footprint: Footprint bbox 16.8x21.4 m vs nomination approx 18.3x24.4 m (60x80 ft) irregular plan; area 290 m2 consistent with irregular insets, point-in-footprint, south front. footprintProblem: none.
Sculpt origin = footprint ring vertex-mean anchor (-91.98050041111111, 41.381630755555555). No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{"gersId": "8394db4f-5add-4e8e-8949-e26c671068cb", "version": 4, "outline": [[-91.9805921, 41.3816123], [-91.9805892, 41.381533], [-91.9803909, 41.3815371], [-91.9803928, 41.3815902], [-91.9803978, 41.381727], [-91.9805118, 41.3817246], [-91.9805098, 41.3816703], [-91.9805607, 41.3816693], [-91.9805586, 41.381613], [-91.9805921, 41.3816123]]}]
REF="97001608"; NAME="Singmaster, C.F. and Mary, House"; GERS="8394db4f-5add-4e8e-8949-e26c671068cb"
EAVE=7.9; TOTAL=11.6
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.26, 0.33, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-91.98050041,41.38163076)

import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
_kx=111320*math.cos(math.radians(ANCHOR[1]))
PTS=[[(lon-ANCHOR[0])*_kx,(lat-ANCHOR[1])*110540] for lon,lat in FOOTPRINTS[0]["outline"][:-1]]
T,_th=uv_transform(0)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06); _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11); _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.24,h0-0.04,h1+0.09,"trim",0.06); _strips(s,seg,t,w,h0,h1,"accent",0.085)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    _strips(s,seg,t,w*0.7,h1-0.75,h1-0.15,"trim",0.11)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.62
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.15)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.85
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def G(s,seg,t,w,h0,h1):  # tall Gothic lancet, pointed via stacked narrowing strips
    _strips(s,seg,t,w+0.24,h0-0.07,h1-0.5,"trim",0.06); _strips(s,seg,t,w,h0,h1-0.55,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i,ww in enumerate((w*0.82,w*0.55,w*0.26)):
        _strips(s,seg,t,ww,h1-0.55+i*0.18,h1-0.37+i*0.18,"accent",0.085,n=3)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def OCC(s,seg,t,w,h):
    _strips(s,seg,t,w+0.24,h-w/2-0.1,h+w/2+0.1,"trim",0.06,n=3); _strips(s,seg,t,w,h-w/2,h+w/2,"accent",0.09,n=3)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # stage 1: irregular-plan massing in footprint bbox: main block, cross gable, south bay, west bay, east porch
    s.walls(-7.6,7.6,-9.2,9.8,0,7.9)
    s.roof_gable(-7.6,7.6,-9.2,9.8,7.9,11.0,axis="u",over=0.45)  # stage5: main ridge E-W lowered
    s.roof_gable(-3.4,3.4,-9.6,2.0,7.9,11.6,axis="v",over=0.35)  # stage5: cross gable from eave (no white upper box), ridge above main
    s.prism([(-2.5,-9.2),(2.5,-9.2),(3.3,-10.5),(1.7,-11.3),(-1.7,-11.3),(-3.3,-10.5)],3.7,7.4,mat="wall",cap="roof")  # semi-hexagonal 2nd-storey south bay
    s.prism([(-7.6,-4.5),(-7.6,0.5),(-8.9,-0.6),(-9.3,-2.0),(-8.9,-3.4)],0,3.6,mat="wall",cap="roof")  # west semi-hex bay, oriel roof cap
    s.walls(7.6,9.3,-6.5,1.5,0,3.3)  # east screened/rear porch mass
    s.roof_shed_u(7.6,9.5,-6.7,1.7,4.15,3.35,over=0.18)
    s.walls(-1.5,1.5,-10.15,-9.2,0,3.7)  # protruding south entrance
    s.roof_gable(-1.7,1.7,-10.35,-9.0,3.7,4.55,axis="v",over=0.15)
    s.chimney(0.8,1.2,10.2,12.15,w=0.95)  # central interior ridge chimney
    # stage5: tapered, decorated west exterior chimney (3 lifts, bands, cap, flue)
    s.box(-8.7,-7.45,-8.75,-7.05,0,3.6,"wall"); s.box(-8.62,-7.5,-8.67,-7.13,3.6,7.2,"wall")
    s.box(-8.52,-7.55,-8.57,-7.23,7.2,10.45,"wall")
    for h in (3.55,7.15): s.box(-8.78,-7.4,-8.82,-7.0,h,h+0.28,"trim")
    s.box(-8.72,-7.38,-8.77,-7.03,10.45,10.85,"trim"); s.box(-8.32,-7.78,-8.17,-7.63,10.85,11.35,"accent")
    # stage5: larger pedimented south dormers, bespoke regular sash (no X glazing)
    for u in (-5.4,5.4):
        s.walls(u-1.1,u+1.1,-8.6,-6.6,7.95,9.95,sides="EWS")
        s.roof_gable(u-1.1,u+1.1,-8.6,-6.6,9.95,11.15,axis="v",over=0.16)
        s.band(u-1.1,u+1.1,-8.6,-6.6,9.68,9.95,mat="trim",off=0.07)
    # === STAGE2 ===
    S=((-7.6,-9.2),(7.6,-9.2)); N=((7.6,9.8),(-7.6,9.8)); W=((-7.6,9.8),(-7.6,-9.2)); E=((7.6,-9.2),(7.6,9.8))
    D(s,((-1.5,-10.15),(1.5,-10.15)),0.5,1.2,0.3,2.85)  # panelled main door
    for t in (0.18,0.82): R(s,((-1.5,-10.15),(1.5,-10.15)),t,0.42,0.6,2.7)  # sidelights
    A(s,((-1.5,-10.15),(1.5,-10.15)),0.5,1.35,2.9,3.55)  # elliptical fanlight read as arch
    s.steps(((-1.5,-10.15),(1.5,-10.15)),0.5,w=2.4,top=0.3,n=2)
    for t in (0.13,0.3,0.7,0.87):
        R(s,S,t,1.15,1.15,3.25); R(s,S,t,1.15,4.55,6.95)  # south 15-pane sash bays
    for seg,t in (((-3.3,-10.5),(-1.7,-11.3)),0.5),(((-1.7,-11.3),(1.7,-11.3)),0.5),(((1.7,-11.3),(3.3,-10.5)),0.5):
        R(s,seg,t,1.15,4.55,6.95)  # three bay windows, second storey
    for u in (-5.4,5.4): R(s,((u-1.1,-8.6),(u+1.1,-8.6)),0.5,1.25,8.25,9.65)  # dormer sash, regular
    s.pyramid(0,-10.25,3.35,1.15,7.4,8.05)  # stage5: hipped cap on south semi-hex bay (was flat slab)
    s.pyramid(-8.35,-2.0,0.95,2.55,3.6,4.35)  # oriel hip cap on west semi-hex bay
    for v in (-6.5,-2.5,1.5): s.column(9.32,v,0,3.3,r=0.15)  # east screened-porch posts
    s.band(7.6,9.3,-6.5,1.5,3.02,3.3,mat="trim",off=0.07)  # porch frieze
    for t in (0.18,0.42,0.66,0.88):
        R(s,W,t,1.05,4.55,6.95)
        if t>0.4: R(s,W,t,1.05,1.15,3.25)
    OCC(s,W,0.08,0.72,2.1)  # small circular west window, north end first floor
    for t in (0.22,0.5,0.78):
        R(s,N,t,1.05,1.15,3.25); R(s,N,t,1.05,4.55,6.95)
    D(s,N,0.38,1.0,0.25,2.7)  # north entrance
    for t in (0.62,0.82):
        R(s,E,t,1.05,1.15,3.25); R(s,E,t,1.05,4.55,6.95)
    for t in (0.2,0.45,0.7): R(s,((9.3,-6.5),(9.3,1.5)),t,1.5,0.85,2.95)  # screened porch lights, east
    D(s,E,0.55,1.0,0.25,2.7)
    # === STAGE3 ===
    s.band(-7.6,7.6,-9.2,9.8,0,0.85,mat="trim",off=0.09)  # stone/concrete foundation
    s.band(-7.6,7.6,-9.2,9.8,7.35,7.9,mat="trim",off=0.10)  # wide dentil cornice band at roof-wall junction
    # stage5: dentil brackets removed (bowtie ticks); wide dentil band above remains
    s.band(-7.6,7.6,-9.2,9.8,3.55,3.82,mat="trim",off=0.06)  # storey band
    for u in (-7.6,7.6):
        for v in (-9.2,9.8): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.85,7.35,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.9 m, total 11.6 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix pending independent re-judge","footprintProblem":"none"}))
