#!/usr/bin/env python3
"""Co-Op Block and J. N. Ireland Bank (79000804), Main and Bannock Sts., Malad City, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
Co-op Block (1893 L-shaped wings, angled faces on Main and Bannock) + J.N. Ireland Bank flat-iron corner section (1907), brick originally red now whitewashed, two stories. Corner bank: Second Renaissance Revival, plain cornices, square-headed second-story windows with stepped brick courses and flat pilasters, wide horizontal first-story bands, narrow corner entrance wall with round-arched door up curved steps flanked by Ionic columns on tall bases supporting entablature/flat cornice, tall round-arched window above with balustrade and voussoir brickwork, cornice ornament with volutes/finial knobs, 'BANK' pediment (lettering not modelled). 1893 wings: near-identical facades, metal cornices on paired brackets over shopfronts, paired segmental-arched double-hung sash with transoms/keystones in each bay, stepped/toothed brick courses, central pediment (one surviving), carved grotesque faces at corners. Photo 1 (view from southeast) and Photo 3 (from south) viewed.
MATCH: Point-in-footprint, corrected score 90.0, dist 0.0 m, area 1437.7 m2, diagonal L/flat-iron outline modelled as footprint prism; margin over next candidate (16.0).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: rectangular trim bands that floated across the diagonal L/flat-iron footprint removed; all bands now follow the diagonal/east/corner footprint edges segment by segment. 1893 Co-Op wing differentiated from the 1907 bank: paired segmental-arched sash + shopfronts with transom strips and surviving central pediment slab on the diagonal vs square/flat-headed bank windows with pilasters and wide first-story bands; corner entrance with Ionic columns on tall bases, entablature, BANK pediment block and finials. Invented identical rear grids replaced with sparse openings.STAGE-6 (2026-12-30): roof silhouette rebuilt as a flat/low roof hidden
behind parapet cornices -- footprint prism capped flat below a raised
parapet band following every footprint edge, no pitched roof slabs;
documented BANK and central pediments retained as thin parapet pediments.
Shopfronts articulated with glazing divisions/transoms/stallrisers and
cornice brackets enlarged so they read at elevation scale.
"""
import math, sys
from pathlib import Path
REF="79000804"; NAME="Co-Op Block and J. N. Ireland Bank"; GERS="27e899e6-061e-4764-913a-62b4c25b9521"
ANG=0.0; EAVE=8.2; TOTAL=9.4
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.55, 0.42, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-112.245631462, 42.186366231)
FOOTPRINTS=[
 {'gersId': "27e899e6-061e-4764-913a-62b4c25b9521", 'version': 2, 'outline': [[-112.245428, 42.186366], [-112.245421, 42.186559], [-112.245712, 42.186565], [-112.245717, 42.186424], [-112.245539, 42.186421], [-112.245541, 42.186373], [-112.245798, 42.186379], [-112.245794, 42.186472], [-112.245904, 42.186474], [-112.245912, 42.186283], [-112.24552, 42.186053], [-112.245467, 42.186052], [-112.245456, 42.18634], [-112.245428, 42.186366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000007461a417b50f5cc00d8b51d7da1745401a3048fab40f5cc022e3512ae1174540060fd3beb90f5cc004caa65ce11745408fc4cbd3b90f5cc04298dbbddc1745401fb935e9b60f5cc0d124b1a4dc174540f03499f1b60f5cc0c0ed0912db17454005db8827bb0f5cc0a2d45e44db17454065e3c116bb0f5cc053cf8250de174540287d21e4bc0f5cc0f3c64961de1745406a6caf05bd0f5cc08066101fd8174540e4a08499b60f5cc04e29af95d0174540d34f38bbb50f5cc07dad4b8dd0174540d926158db50f5cc0e4f736fdd91745407461a417b50f5cc00d8b51d7da174540",-112.245631462,42.186366231)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-23.14,17.36,-34.74,21.97
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def segwin(s,seg,t,w,h0,h1):
    # Rectangular sash with a shallow segmental (not pointed/round) head.
    a,b=s.T(*seg[0]),s.T(*seg[1])
    def out(hh0,hh1,rise):
        o=[(-.5,hh0),(.5,hh0),(.5,hh1-rise)]
        for i in range(1,6):
            ang=math.pi*i/6; o.append((0.5*math.cos(ang),hh1-rise+rise*math.sin(ang)))
        o.append((-.5,hh1-rise)); return o
    s.B.poly(a,b,t,w+0.26,out(h0-0.04,h1+0.13,0.16),"trim",0.055)
    s.B.poly(a,b,t,w,out(h0,h1,0.13),"accent",0.075)
    s.B.poly(a,b,t,0.06,[(-.5,h0),(.5,h0),(.5,h1-0.1),(-.5,h1-0.1)],"trim",0.09)
    s.B.poly(a,b,t,w+0.24,[(-.5,h0-0.14),(.5,h0-0.14),(.5,h0-0.02),(-.5,h0-0.02)],"trim",0.09)
def flatwin(s,seg,t,w,h0,h1):
    # Square/flat-headed window with a plain soldier-course lintel strip.
    s.win(seg,t,w,h0,h1)
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.3,[(-.5,h1+0.02),(.5,h1+0.02),(.5,h1+0.2),(-.5,h1+0.2)],"trim",0.09)
def build():
    s=UVSculptor(PTS,T,_th)
    # Flat/low roof hidden behind parapet cornices: prism walls to eave,
    # flat cap set below a raised parapet band on every footprint edge.
    s.prism(PTS,0,EAVE,mat="wall")
    cu=sum(q[0] for q in PTS)/len(PTS); cv=sum(q[1] for q in PTS)/len(PTS)
    for i in range(len(PTS)):
        a,b=PTS[i],PTS[(i+1)%len(PTS)]
        s.B.g.triangle("roof",[cu,EAVE-0.35,-cv],[a[0],EAVE-0.35,-a[1]],
                       [b[0],EAVE-0.35,-b[1]])
        s.B.strip(s.T(*a),s.T(*b),EAVE,EAVE+0.55,"wall",0.02)   # parapet
        s.B.strip(s.T(*a),s.T(*b),EAVE+0.55,EAVE+0.72,"trim",0.1)  # parapet cornice
    DIAG=((9.19,-34.62),(-23.14,-9.2))    # 1893 Co-Op wing, Main St face
    EAST=((13.57,-34.74),(14.47,-2.9))    # 1907 Ireland Bank east face
    CORN=((9.19,-34.62),(13.57,-34.74))   # flat-iron corner entrance wall
    # Trim bands follow the diagonal footprint edges segment by segment --
    # no rectangular band() across the L/flat-iron outline.
    for seg in (DIAG,EAST,CORN):
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.strip(a,b,4.25,4.65,"trim",0.1)
        s.B.strip(a,b,7.75,EAVE,"trim",0.12)
    for seg in (EAST,CORN):               # bank wide first-story bands
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.strip(a,b,1.15,1.5,"trim",0.1); s.B.strip(a,b,2.95,3.3,"trim",0.1)
    # 1893 wing: paired segmental-arched sash per bay over shopfronts
    for t in (0.14,0.3,0.46,0.62,0.78,0.92):
        segwin(s,DIAG,t-0.02,0.95,4.9,7.4); segwin(s,DIAG,t+0.02,0.95,4.9,7.4)
        s.win(DIAG,t,3.0,1.15,3.55)                          # shopfront glazing
        a,b=s.T(*DIAG[0]),s.T(*DIAG[1])
        s.B.poly(a,b,t,3.1,[(-.5,0.35),(.5,0.35),(.5,1.1),(-.5,1.1)],"wall",0.08)  # stallriser
        s.B.poly(a,b,t,3.1,[(-.5,3.6),(.5,3.6),(.5,3.92),(-.5,3.92)],"trim",0.09)  # transom
        a,b=s.T(*DIAG[0]),s.T(*DIAG[1])
        s.B.poly(a,b,t,3.2,[(-.5,3.95),(.5,3.95),(.5,4.2),(-.5,4.2)],"trim",0.09)
    # 1907 bank: square/flat-headed windows, pilasters, differentiated rhythm
    for t in (0.16,0.38,0.6,0.82):
        flatwin(s,EAST,t,1.5,4.9,7.4)
        s.win(EAST,t,1.9,0.7,3.7)
    for t in (0.05,0.27,0.49,0.71,0.93):
        u=13.57+(14.47-13.57)*t; v=-34.74+31.84*t
        s.box(u-0.28,u+0.28,v-0.28,v+0.28,0.4,7.75,mat="wall")
        s.box(u-0.4,u+0.4,v-0.4,v+0.4,7.3,7.75,mat="trim")
    # Corner entrance: round-arched door/window, Ionic columns on tall bases
    s.win(CORN,0.5,1.8,0.5,3.9,"arch")
    s.win(CORN,0.5,1.55,4.7,7.7,"arch")
    for u,v in ((9.9,-35.15),(12.9,-35.2)):
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,0.55,mat="trim")
        s.column(u,v,0.55,4.3,0.2)
    s.box(9.0,13.9,-35.65,-34.15,4.3,4.72,mat="trim")       # entablature
    s.box(9.9,12.9,-35.45,-34.35,EAVE,9.15,mat="wall")      # BANK pediment block
    s.box(10.5,12.3,-35.3,-34.5,9.15,9.55,mat="trim")
    for u in (9.7,13.1): s.cyl(u,-34.9,0.17,8.2,9.0,mat="trim",seg=8)  # finial knobs
    s.steps(CORN,0.5,w=2.6,top=0.5,n=3)
    # Surviving central pediment on the 1893 wing, as a thin slab on the diagonal
    s.prism([(-10.6,-20.9),(-4.9,-25.4),(-4.55,-24.95),(-10.25,-20.45)],EAVE,8.72,mat="wall")
    s.prism([(-9.2,-21.9),(-6.3,-24.25),(-5.95,-23.8),(-8.85,-21.45)],8.72,9.02,mat="trim")
    s.brackets(DIAG,4.25,n=16); s.brackets(EAST,4.25,n=12)
    s.brackets(DIAG,7.75,n=16); s.brackets(EAST,7.75,n=12)
    s.brackets(CORN,7.75,n=4)
    # Rear/north faces: sparse, no invented regular grid
    for t in (0.3,0.62):
        s.win(((17.36,21.31),(-6.64,21.97)),t,1.4,4.9,7.3)
    for t in (0.35,0.68):
        s.win(((-23.14,-9.2),(-22.48,11.91)),t,1.4,4.9,7.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.4m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
