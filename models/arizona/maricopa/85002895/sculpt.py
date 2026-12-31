#!/usr/bin/env python3
"""Rehbein Grocery (85002895), 1231 Grand Ave., Phoenix.
Evidence: 1924 Rehbein Grocery: brick/tan+beige brick, 60(w)x80ft documented (form), flat built-up roof parapet with sign panel, chamfered corner entry, wood display storefront, late canopy wrapping the corner, large blank side-wall sign panel, 1/1 wood double-hung windows (2-3 visible per face), brick/stucco addition east. Form+1983 photo viewed: 2-story corner block with 1-story wing on Grand Ave diagonal.
Match: score 39.8, 1.0m, diagonal L footprint modelled as corner block + wing ranges only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 44deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002895"; NAME="Rehbein Grocery"; GERS="d65bad11-6eb2-4877-ba24-0c0982f8cfa6"
ANG=44; EAVE=7.2; TOTAL=7.9
WALL=[0.66, 0.48, 0.38, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.08929342,33.45665147); CENTRE=(2, 2)
FOOTPRINTS=[{'gersId': 'd65bad11-6eb2-4877-ba24-0c0982f8cfa6', 'version': 1, 'outline': [[-112.0893684, 33.456551], [-112.089324, 33.4565127], [-112.0891363, 33.4566643], [-112.0891989, 33.4567182], [-112.0891594, 33.4567501], [-112.089261, 33.4568376], [-112.0893696, 33.4567503], [-112.0893699, 33.4566588], [-112.0893412, 33.4565906], [-112.0893305, 33.4565816], [-112.0893684, 33.456551]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000b000000efd23c36b8055cc061fa5e4370ba4040deaf027cb7055cc0b55a16026fba4040bc58bd68b4055cc018e0ccf973ba4040b5954d6fb5055cc0763ef2bd75ba404062c8a0c9b4055cc0edf88ac976ba4040baf3c473b6055cc0a4ca8ba779ba40406c50453bb8055cc0177838cb76ba4040cb6f873cb8055cc01eb7a9cb73ba4040de0b27c4b7055cc09c548f8f71ba404043024697b7055cc049fa0f4471ba4040efd23c36b8055cc061fa5e4370ba4040",-112.08929342,33.45665147)
T,_th=uv_transform(ANG)

def segN(u0,u1,v): return ((u0,v),(u1,v))
def segS(u0,u1,v): return ((u1,v),(u0,v))
def segE(u,v0,v1): return ((u,v0),(u,v1))
def segW(u,v0,v1): return ((u,v1),(u,v0))
def wins(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def store(s,seg,n,h0=0.25,h1=3.0):
    # plate-glass storefront as <=1.05m dark sub-panels with trim backing
    for i in range(n): s.win(seg,(i+0.5)/n,1.05,h0,h1)
def flatroof(s,u0,u1,v0,v1,h):
    n=max(1,int((u1-u0)/1.7))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a+0.02,b-0.02,v0+0.45,v1-0.45,h-0.28,h-0.06,mat="roof")
def parapet(s,u0,u1,v0,v1,h0,h1,mat="wall"):
    s.band(u0,u1,v0,v1,h0,h1,mat=mat,off=0.07)
def flatblock(s,u0,u1,v0,v1,h,par=0.55):
    s.walls(u0,u1,v0,v1,0,h); parapet(s,u0,u1,v0,v1,h-par,h); flatroof(s,u0,u1,v0,v1,h)
def tower(s,u0,u1,v0,v1,floors,fh,base=4.2,winw=1.0):
    """Flat-roof office tower: storefront base, dense regular upper bays all faces."""
    h=base+floors*fh
    flatblock(s,u0,u1,v0,v1,h,par=0.7)
    s.band(u0,u1,v0,v1,base-0.35,base,mat="trim",off=0.09)
    nu=max(3,int((u1-u0)/2.6)); nv=max(3,int((v1-v0)/2.6))
    store(s,segN(u0+1,u1-1,v1),max(3,int((u1-u0)/1.6)),0.3,base-0.7)
    store(s,segS(u0+1,u1-1,v0),max(3,int((u1-u0)/1.6)),0.3,base-0.7)
    store(s,segE(u1,v0+1,v1-1),max(3,int((v1-v0)/1.6)),0.3,base-0.7)
    store(s,segW(u0,v0+1,v1-1),max(3,int((v1-v0)/1.6)),0.3,base-0.7)
    for f in range(floors):
        z0=base+f*fh+0.75; z1=z0+fh-1.35
        wins(s,segN(u0,u1,v1),nu,winw,z0,z1); wins(s,segS(u0,u1,v0),nu,winw,z0,z1)
        wins(s,segE(u1,v0,v1),nv,winw,z0,z1); wins(s,segW(u0,v0,v1),nv,winw,z0,z1)
    return h
def hip_panel(s,u0,u1,v0,v1,eave,ridge,inset,over=0.3):
    u0-=over;u1+=over;v0-=over;v1+=over; vm=(v0+v1)/2; a,b=u0+inset,u1-inset
    n=max(2,int((u1-u0)/1.7))
    for i in range(n):
        x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n
        def rx(x): return min(max(x,a),b)
        s.B.roof_quad("roof",(s.T(x0,v0),eave),(s.T(x1,v0),eave),(s.T(rx(x1),vm),ridge),(s.T(rx(x0),vm),ridge))
        s.B.roof_quad("roof",(s.T(x1,v1),eave),(s.T(x0,v1),eave),(s.T(rx(x0),vm),ridge),(s.T(rx(x1),vm),ridge))

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(*CENTRE)
    # Stage 7 fix (round 3): photo's chamfered corner entry (NE corner,
    # u=16.3/v=12.6) with canopy wrapping north->chamfer->east and the
    # large side-wall (east) sign panel, replacing the east-face door and
    # north-only canopy/sign. Upper openings thinned to the photo's 2-3
    # tall 1/1 double-hung per visible face; invented regular rows on the
    # unseen south wing wall and east upper wall removed. Connected L
    # from stage 6 kept (corner block / east addition / wing overlap);
    # documented dims 60(w)x80 ft.
    flatblock(s,4,12,-2,12.6,7.2,par=0.55)         # corner block
    # East addition, lower, with NE corner cut to a chamfer
    # (14.3,12.6)-(16.3,10.6): custom walls/parapet/roof, no square corner.
    cham=((14.3,12.6),(16.3,10.6))
    s.seg((12,12.6),(14.3,12.6),0,5.6)             # north, to chamfer
    s.seg(*cham,0,5.6)                             # chamfer face
    s.seg((16.3,-0.8),(16.3,10.6),0,5.6)           # east, from chamfer
    s.seg((16.3,-0.8),(12,-0.8),0,5.6)             # south
    for p,q in [((12,12.6),(14.3,12.6)),cham,((16.3,-0.8),(16.3,10.6)),
                ((16.3,-0.8),(12,-0.8))]:
        s.seg(p,q,5.1,5.6,mat="wall",off=0.07)     # parapet strip
    s.prism([(12.45,-0.35),(15.85,-0.35),(15.85,10.41),(14.11,12.15),
             (12.45,12.15)],5.32,5.54,mat="roof",cap="roof")  # inset roof
    flatblock(s,-12.5,6,-8.9,-1,4.4,par=0.5)       # 1-storey wing, joined
    # North parapet sign panel (documented) + large blank side-wall sign
    # panel on the east wall beside the chamfer, two stacked panels as in
    # the photo, no invented lettering; small blank sign below it.
    s.box(5,11,12.45,12.74,6.45,7.1,mat="trim")    # parapet sign panel
    s.box(16.18,16.5,7.0,10.45,3.75,5.45,mat="trim")  # large side sign
    s.box(16.18,16.54,7.0,10.45,4.55,4.68,mat="wall") # panel divider
    s.box(16.18,16.42,8.8,10.3,1.9,2.6,mat="trim")    # small sign below
    # Late canopy wrapping the corner: north run, diagonal chamfer slab
    # and east run, all embedded into their walls and overlapping at the
    # chamfer ends so nothing floats.
    s.box(4.2,14.55,12.45,13.25,3.3,3.55,mat="trim")   # north canopy
    s.prism([(14.25,12.55),(16.35,10.45),(17.0,11.1),(14.9,13.2)],
            3.3,3.55,mat="trim",cap="trim")            # chamfer canopy
    s.box(16.15,16.95,2.8,10.75,3.3,3.55,mat="trim")   # east canopy
    store(s,segN(4.5,14.2,12.6),6,0.3,3.2)         # north display windows
    store(s,segN(-11,-7,-1),3,0.3,3.0)             # wing storefront, sparse
    store(s,segN(-4,2.5,-1),4,0.3,3.0)
    s.win(cham,0.5,1.3,0.15,3.1,'door')            # chamfered corner entry
    s.win(cham,0.5,0.85,3.9,5.25)                  # window over entry
    wins(s,segN(5,11,12.6),2,0.9,4.3,6.3)          # 2 tall 1/1 north
    wins(s,segW(4,1,11),3,0.9,4.3,6.3)            # 3 tall 1/1 west
    wins(s,segE(16.3,3.2,6.2),2,0.9,1.5,3.0)      # 2 east windows, awning
    wins(s,segW(-12.5,-7,-2),1,0.9,1.5,3.2)       # wing west end
    s.box(-12.3,3.8,-1.15,-0.88,3.25,3.5,mat="trim") # wing canopy fascia
    s.band(4,12,-2,12.6,3.55,3.85,mat="trim",off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=7,wall_color_from_stage=7))
if __name__=="__main__":
    main()
