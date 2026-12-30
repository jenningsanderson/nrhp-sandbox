#!/usr/bin/env python3
"""MANUAL bespoke: McGee House (94000903), 1933, Craftsman/English Cottage.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12). Evidence:
one-story stucco residence, hipped-gable (jerkinhead) roof, wide bracketed
eaves, eyebrow dormer east(front) lighting closet, front porch stuccoed
supports connected by arches, four-over-one wood double-hung windows, full
concrete basement (raised, 5 porch steps), central + south decorative-brick
chimneys (south external, tall, photo pp.1,7), hipped-gable dormer west.
Photos: east long facade w/ inset arched porch southern half + eyebrow above,
north gable plain w/ small window, south gable paired+single windows flanking
chimney. Garage at rear (2nd contributing building, photos pp.9,11) NOT
modeled - house only.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon 17.3x9.0m long axis E-W is
transposed/merged vs evidence (east front is LONG facade, ridge N-S); house
sculpted to evidence 12.6(N-S, tilted to street grid) x 8.8(E-W)m placed at
east/centre of polygon, extending beyond it N-S, western polygon area (likely
garage/neighbour) left empty. Eave 3.7m ridge 7.0m chimneys 8.2m (Overture
5.21m height ambiguous vs 1-story+roof; photo proportion)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'e5a23c3c-d2f2-45c3-a7d3-8dd8e86bb295','version':2,
  'outline':[[-114.314847,48.204471],[-114.314826,48.204391],[-114.314597,48.204418],[-114.314619,48.204499],[-114.314847,48.204471]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000903", "e5a23c3c-d2f2-45c3-a7d3-8dd8e86bb295"
EU=(0.984,0.179); EV=(-0.179,0.984); ORIGIN=(2.2,0.2)  # u east, v north (street tilt)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
U,V,EAVE,RIDGE=4.4,6.3,3.7,7.0; YAW=math.atan2(-EU[1],EU[0])
def build():
    pts,b=footprint(GERS)
    B=Builder([T(-U,-V),T(U,-V),T(U,V),T(-U,V)]); g=B.g
    def panel(seg,t,w,h0,h1,mat,off=0.08):
        B.poly(seg[0],seg[1],t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def box_uv(u,v,w,d,h0,h1,mat="wall"):
        c=T(u,v); g.box(mat,[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,d],yaw=YAW)
    # walls: east split around inset porch (v -4.6..-0.4, back wall u=2.55)
    segs=[S(U,-V,U,-4.6),S(U,-0.4,U,V),S(2.55,-4.6,2.55,-0.4),
          S(2.55,-4.6,U,-4.6),S(U,-0.4,2.55,-0.4),
          S(-U,V,-U,-V),S(U,V,-U,V),S(-U,-V,U,-V)]
    for seg in segs:
        B.wall(seg[0],seg[1],EAVE,"wall")
        B.strip(seg[0],seg[1],0,0.9,"trim",0.06)           # concrete basement
    # jerkinhead roof: E/W slopes, clipped gable ends
    for sgn in (1,-1):
        a,b_=(S(sgn*(U+0.55),-V-0.45,sgn*(U+0.55),V+0.45) if sgn>0
              else S(sgn*(U+0.55),V+0.45,sgn*(U+0.55),-V-0.45))
        # slope quad eave->ridge (ridge v -4.7..4.7) + end hip triangles handled below
        if sgn>0:
            g.quad("roof",P(T(U+0.55,-V-0.45),EAVE),P(T(U+0.55,V+0.45),EAVE),
                   P(T(0,4.7),RIDGE),P(T(0,-4.7),RIDGE),u=6,v=3)
        else:
            g.quad("roof",P(T(-U-0.55,V+0.45),EAVE),P(T(-U-0.55,-V-0.45),EAVE),
                   P(T(0,-4.7),RIDGE),P(T(0,4.7),RIDGE),u=6,v=3)
    for sgn in (1,-1):  # clipped-gable hip cap + stucco gable trapezoid
        v=sgn*V
        g.quad("roof",P(T(-U-0.55,sgn*(V+0.45)),EAVE),P(T(U+0.55,sgn*(V+0.45)),EAVE),
               P(T(0,sgn*4.7),RIDGE),P(T(0,sgn*4.7),RIDGE),u=4,v=2) if sgn>0 else \
        g.quad("roof",P(T(U+0.55,sgn*(V+0.45)),EAVE),P(T(-U-0.55,sgn*(V+0.45)),EAVE),
               P(T(0,sgn*4.7),RIDGE),P(T(0,sgn*4.7),RIDGE),u=4,v=2)
        # gable wall: trapezoid eave width -> narrow top at h5.75
        quad=[T(-U,v),T(U,v),T(2.05,v),T(-2.05,v)]
        g.quad("wall",P(quad[0],EAVE-0.05),P(quad[1],EAVE-0.05),P(quad[2],5.75),P(quad[3],5.75),u=3,v=1)
    # eave brackets (Craftsman) east/west/north/south
    for v in [x*1.05 for x in range(-5,6)]:
        box_uv(U+0.28,v,0.55,0.14,3.28,3.68,"accent"); box_uv(-U-0.28,v,0.55,0.14,3.28,3.68,"accent")
    for u in (-3.2,-1.6,0,1.6,3.2):
        box_uv(u,V+0.28,0.14,0.55,3.28,3.68,"accent"); box_uv(u,-V-0.28,0.14,0.55,3.28,3.68,"accent")
    # porch: floor, steps east, stucco piers + arches + spandrel
    box_uv(3.5,-2.5,2.1,4.4,0.78,0.95,"trim")
    for i in range(5):
        box_uv(U+0.35+i*0.34,-2.5,0.36,1.7,0,0.95-i*0.19,"trim")
    for v in (-4.6,-2.5,-0.4):
        box_uv(U-0.05,v,0.55,0.55,0.9,3.05,"wall")
        box_uv(U-0.05,v,0.72,0.72,2.92,3.10,"trim")
    seg=S(U,-4.6,U,-0.4); B.strip(seg[0],seg[1],3.35,EAVE,"wall",0.02)
    for vc in (-3.55,-1.45):  # arch rings between piers, segmented stucco
        for i in range(9):
            ang=math.pi*i/8; v=vc+0.98*math.cos(ang); h=2.42+0.95*math.sin(ang)
            box_uv(U-0.05,v,0.42,0.34,h-0.14,h+0.14,"wall")
    # porch back wall door (beveled glass) + window; railing panels
    back=S(2.55,-4.6,2.55,-0.4)
    B.door(back[0],back[1],0.62,w=1.05,h0=0.95,h1=3.05,transom=False)
    B.rect(back[0],back[1],0.22,1.15,1.55,3.0,mullions=1)
    for vc in (-3.55,-1.45):
        panel(S(U,-4.6,U,-0.4),(vc+4.6)/4.2,1.55,1.62,1.78,"trim",0.03)
        panel(S(U,-4.6,U,-0.4),(vc+4.6)/4.2,1.55,0.98,1.08,"trim",0.03)
    def win(seg,t,w=1.05,h0=1.55,h1=3.0): B.rect(seg[0],seg[1],t,w,h0,h1,mullions=1)
    east_n=S(U,-0.4,U,V); win(east_n,0.38); win(east_n,0.74)
    win(S(U,-V,U,-4.6),0.5)
    north=S(U,V,-U,V); win(north,0.5,w=0.85,h0=1.8,h1=2.95)
    panel(north,0.5,0.7,4.15,4.95,"accent",0.07)           # gable window
    south=S(-U,-V,U,-V); win(south,0.20); win(south,0.34); win(south,0.82)
    west=S(-U,V,-U,-V)
    for t in (0.16,0.40,0.66,0.88): win(west,t)
    # basement windows
    for seg,t in [(east_n,0.55),(north,0.28),(south,0.55)]:
        B.rect(seg[0],seg[1],t,0.75,0.28,0.72,mullions=1)
    # eyebrow dormer east slope above porch (landmark): arched light + curved cap
    eseg=S(3.05,-4.3,3.05,-0.7)
    B.arch(eseg[0],eseg[1],0.5,3.0,4.50,5.62,mat="accent")
    for i in range(9):
        ang=math.pi*i/8; v=-2.5+1.78*math.cos(ang); h=5.05+0.78*math.sin(ang)
        box_uv(3.30-0.40*math.sin(ang),v,1.0,0.55,h,h+0.22,"roof")
    # west hipped-gable dormer
    box_uv(-3.15,0.6,1.5,1.9,4.35,5.55,"wall")
    B.gable(-3.95,-2.35,-0.55,1.75,5.55,6.25,axis="x",mat="roof",over=0.18) if False else None
    # dormer roof in local uv: two slopes ridge along u
    g.quad("roof",P(T(-4.05,-0.5),5.55),P(T(-2.25,-0.5),5.55),P(T(-2.25,0.6),6.3),P(T(-4.05,0.6),6.3),u=2,v=1)
    g.quad("roof",P(T(-2.25,1.7),5.55),P(T(-4.05,1.7),5.55),P(T(-4.05,0.6),6.3),P(T(-2.25,0.6),6.3),u=2,v=1)
    B.rect(S(-3.92,1.55,-3.92,-0.35)[0],S(-3.92,1.55,-3.92,-0.35)[1],0.5,0.95,4.65,5.45,mullions=1)
    # chimneys: south external decorative brick + central
    box_uv(0.9,-V-0.26,0.95,0.55,0,8.2,"accent")
    box_uv(0.9,-V-0.26,1.12,0.72,7.95,8.2,"trim")
    for h in (2.2,3.4,4.6,5.8):
        panel(S(-U,-V,U,-V),(0.9+U)/(2*U),0.45,h,h+0.45,"trim",0.56)
    box_uv(0,1.6,0.72,0.72,6.2,8.0,"accent"); box_uv(0,1.6,0.88,0.88,7.82,8.0,"trim")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"McGee House",GERS,B,
      [0.86,0.80,0.68,1],[0.34,0.32,0.30,1],[0.32,0.22,0.18,1],EAVE,8.2,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Stucco Craftsman cottage, jerkinhead roof (ridge 7.0m), bracketed wide eaves, eyebrow dormer east, inset arched stucco porch w/ steps, 4-over-1 windows, raised concrete basement, south external + central brick chimneys (total 8.2m), west dormer. MAJOR footprint mismatch: polygon 17.3x9.0m E-W transposed/merged vs evidence N-S ridge/east long facade; house 12.6x8.8m at east/centre of polygon extending beyond N-S; rear garage (2nd contributing) not modeled. No generator, no photo textures.",
      texture="stucco")
