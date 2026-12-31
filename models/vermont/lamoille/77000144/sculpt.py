#!/usr/bin/env python3
"""Nye Block (77000144), Johnson, Lamoille County, VT.
Evidence: 1868-69, 2-story clapboard, full mansard, ochre/brown polychrome, granite/rock foundation (Sec.7) 40ft NE main facade, 126ft SE Railroad St facade, ~20ft rear, angled SE (~25deg) and NW (~10deg) sides — wedge plan Four-bay 2-story porch across NE front, chamfered posts, sawn brackets, turned balustrade; imbricated polychrome slate mansard, slate hipped cap, 3 panelled stove chimneys Recessed storefront: two plate-glass windows flanking recessed door+transom; 2/2 sash elsewhere, bracketed sills/entablatures; mansard windows in axis with bays below (photos 1-2 viewed)
Match: Chosen 0dcc9429 score38.6 dist1.4m commercial wedge at Main/Railroad; db39c4bf (20.7m, 2020m2) and ee645f06 (20.8m) rejected as neighbours/oversize. Footprint depth short vs Sec.7 — see footprintProblem.
Footprint: partial/truncated footprint: Overture wedge is ~22m deep vs documented 126ft (38.4m) Railroad St facade; front 40ft facade and angled sides match, rear portion missing from footprint — modelled to footprint plan, identity confident
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
refinement, stage-5 fix (true sloped mansard with dormer windows set in the
slope, polychrome banding). Pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF="77000144"; NAME="Nye Block"; GERS="0dcc9429-93f6-4b85-8d31-213ae5a1bcb2"
ANG=0; EAVE=6.4; TOTAL=11.0
WALL=[0.78, 0.58, 0.32]; ROOF=[0.32, 0.3, 0.34]; ACCENT=[0.35, 0.22, 0.14]; TEXTURE="clapboard"
ANCHOR=(-72.6811969, 44.635592700000004)
FOOTPRINTS=[
 {'gersId': '0dcc9429-93f6-4b85-8d31-213ae5a1bcb2', 'version': 2, 'outline': [[-72.6812485, 44.6356676], [-72.6813584, 44.6355116], [-72.6812124, 44.6354596], [-72.6811414, 44.6355606], [-72.6811503, 44.6355635], [-72.6810903, 44.6356495], [-72.6811764, 44.6356796], [-72.6811975, 44.6356496], [-72.6812485, 44.6356676]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bdfc4e93992b52c03b90508e5d514640b63643609b2b52c0441db171585146404de8e4fb982b52c0f1f67bbd56514640e83c19d2972b52c025d0bb0c5a514640478a6df7972b52c002840f255a514640dc07c5fb962b52c0001c7bf65c514640a633e664982b52c0005efaf25d5146407c2766bd982b52c095db51f75c514640bdfc4e93992b52c03b90508e5d514640",-72.6811969,44.635592700000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    P=[(-4.1,8.3),(-12.8,-9.0),(-1.2,-14.7),(4.4,-3.5),(8.4,6.3),(1.6,9.6)]
    s.prism(P,0,6.4,mat="wall")
    # Stage 5: true sloped mansard (was two stepped vertical prism tiers).
    # Slope = frustum from the wall plate (6.4 m) to an inset polygon at
    # 9.0 m, in three polychrome slate bands (roof/accent/roof for the
    # documented imbricated polychrome slate); slate hipped cap above.
    CEN=(-0.62,-0.5)
    def inset(poly,k): return [(CEN[0]+(x-CEN[0])*k,CEN[1]+(y-CEN[1])*k) for x,y in poly]
    def frustum(p0,h0,p1,h1,mat):
        for i in range(len(p0)):
            a,b=p0[i],p0[(i+1)%len(p0)]; c,d=p1[(i+1)%len(p1)],p1[i]
            s.B.roof_quad(mat,(s.T(*a),h0),(s.T(*b),h0),(s.T(*c),h1),(s.T(*d),h1))
    bands=[(1.00,6.4),(0.96,7.3),(0.92,8.15),(0.88,9.0)]
    for (k0,h0),(k1,h1),mat in zip(bands,bands[1:],("roof","accent","roof")):
        frustum(inset(P,k0),h0,inset(P,k1),h1,mat)
    frustum(inset(P,0.88),9.0,inset(P,0.48),10.2,"roof")  # hipped cap
    s.prism(inset(P,0.48),10.2,10.27,mat="roof",cap="roof")
    F=((8.4,6.3),(-4.1,8.3)); SE=((8.4,6.3),(4.4,-3.5)); SE2=((4.4,-3.5),(-1.2,-14.7)); NW=((-4.1,8.3),(-12.8,-9.0))
    for t in (0.28,0.72):
        s.win(F,t,2.6,0.7,3.0); s.win(F,t,1.0,3.9,5.9)
    s.win(F,0.5,1.6,0.15,3.0,"door"); s.win(F,0.93,1.1,0.15,2.8,"door")
    for seg,n in ((SE,3),(SE2,4),(NW,6)):
        for i in range(n):
            t=(i+0.5)/n
            s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,3.9,5.9)
    s.win(SE2,0.18,2.4,0.7,3.0)
    # Dormer windows set IN the mansard slope, in axis with bays below
    # (Sec.7 counts: SE 5+4, NW 6; front 2 over the storefront, rear 2).
    # Each pane is a quad lying in the slope plane, offset 0.07 m outward,
    # with a trim surround behind it -- not a vertical window on a tier.
    def slope_win(a,b,t,w=0.85):
        # plan point on the slope at height h: interpolate wall-plate -> inset top
        def pt(tt,h,off):
            k=1.00-(1.00-0.88)*(h-6.4)/2.6
            pa=inset([a],k)[0]; pb=inset([b],k)[0]
            x=pa[0]+(pb[0]-pa[0])*tt; y=pa[1]+(pb[1]-pa[1])*tt
            dx,dy=pb[0]-pa[0],pb[1]-pa[1]; L=math.hypot(dx,dy) or 1
            nx,ny=dy/L,-dx/L
            if (x-CEN[0])*nx+(y-CEN[1])*ny<0: nx,ny=-nx,-ny
            return (x+nx*off,y+ny*off),(dx/L,dy/L)
        for wid,h0,h1,off,mat in ((w+0.24,6.82,8.78,0.045,"trim"),(w,6.95,8.65,0.075,"accent")):
            (cx0,cy0),d0=pt(t,h0,off); (cx1,cy1),d1=pt(t,h1,off)
            lo=[(cx0-d0[0]*wid/2,cy0-d0[1]*wid/2),(cx0+d0[0]*wid/2,cy0+d0[1]*wid/2)]
            hi=[(cx1+d1[0]*wid/2,cy1+d1[1]*wid/2),(cx1-d1[0]*wid/2,cy1-d1[1]*wid/2)]
            s.B.roof_quad(mat,(s.T(*lo[0]),h0),(s.T(*lo[1]),h0),(s.T(*hi[0]),h1),(s.T(*hi[1]),h1))
    REAR=((-12.8,-9.0),(-1.2,-14.7))
    # front slope is two footprint edges meeting at (1.6,9.6): one dormer each
    slope_win((8.4,6.3),(1.6,9.6),0.5); slope_win((1.6,9.6),(-4.1,8.3),0.5)
    for seg,n in ((SE,5),(SE2,4),(NW,6),(REAR,2)):
        for i in range(n): slope_win(seg[0],seg[1],(i+0.5)/n)
    # two-story front porch (NE) + SE return
    s.prism([(8.6,6.5),(-4.3,8.5),(-5.6,10.8),(7.3,8.8)],3.15,3.4,mat="trim",cap="trim")
    s.prism([(8.6,6.5),(-4.3,8.5),(-5.6,10.8),(7.3,8.8)],6.15,6.4,mat="trim",cap="trim")
    for i in range(5):
        t=i/4; s.column(7.3-12.9*t,8.8+2.0*t,0,6.15,r=0.13)
    s.prism([(8.6,6.5),(4.6,-3.5),(6.6,-4.3),(10.4,5.6)],3.15,3.4,mat="trim",cap="trim")
    for i in range(4):
        t=i/3; s.column(10.4-3.8*t,5.6-9.9*t,0,3.15,r=0.13)
    s.steps(F,0.5,w=2.2,top=0.45,n=3)
    s.prism([(x*1.01,y*1.01) for x,y in P],0,0.7,mat="accent")  # granite foundation
    s.rail(((7.3,8.8),(-5.6,10.8)),3.4,4.3,n=17)
    s.brackets(F,6.15,n=10); s.brackets(SE,6.15,n=7)
    for x,y in ((-3.5,1.0),(0,-5.0),(2.5,1.5)): s.chimney(x,y,9.6,11.0,w=0.7,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m (2 stories), sloped mansard 6.4-9.0m, hipped cap to 10.2m, chimneys 11.0m from photo proportions; Overture height 5.76m is eave-ish under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
