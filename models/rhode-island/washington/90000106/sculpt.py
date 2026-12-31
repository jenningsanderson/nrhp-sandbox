#!/usr/bin/env python3
"""Perry--Carpenter Grist Mill (90000106), South Kingstown, Washington County, RI.
Evidence: Plain 1-story rectangular roughly 38x20ft post-and-beam mill oriented east-west; western section flank-gable roof, eastern turbine extension shed roof; wood shingles walls and roof, stone/concrete foundation.
Evidence: Single entrance north elevation, single 6/6 double-hung window in each elevation except blank west; plain flat-board surrounds. Steep slope leaves full-height basement exposed/open on south, carried on large square timber posts. Photos ph-01 north, ph-03 south/west viewed (red front in later sources not in nomination photos; weathered shingle modelled).
Match: NRHP point (-71.57263,41.38580) is ~800m SE of the mill; stored candidates there are neighbours, rejected. Nomination UTM 19/284690/4585260 (NAD27) converts to (-71.57474,41.39196); chosen a4695228 from overture-ri-candidates.json at that location, bbox 7.7x5.6m area43.4m2 vs documented 11.6x6.1m/71m2: partial footprint (gable section), shed extension modelled beyond it. Identity assumptive/partial, held. Mapillary panoramas: none within 300m of corrected location.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys
from pathlib import Path
REF="90000106"; NAME="Perry--Carpenter Grist Mill"; GERS="a4695228-9dc4-4c78-9e95-df5c0849c821"
ANG=-3; EAVE=5.2; TOTAL=6.9
WALL=[0.58, 0.50, 0.41]; ROOF=[0.47, 0.40, 0.32]; ACCENT=[0.28, 0.24, 0.20]  # weathered wood shingles walls+roof
TEXTURE="clapboard"  # stage-9: horizontal course texture (plain_texture has no shingle kind; was flat)
ANCHOR=(-71.57488135, 41.39206172)
FOOTPRINTS=[
 {'gersId': 'a4695228-9dc4-4c78-9e95-df5c0849c821', 'version': 1, 'outline': [[-71.5748337, 41.3920855], [-71.5749257, 41.3920889], [-71.574929, 41.3920379], [-71.574837, 41.3920346], [-71.5748337, 41.3920855]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization, P
# Stage-5 fix round (judge W7): panelize long walls/openings so regular bays
# read (painter-sorted single quads drew triangular shards over openings),
# openings offset proud, explicit documented base colour via stage-5 texture.
PANEL=[True,0.6]; install_panelization(Builder,PANEL)
# Stage-7 fix round (stage-5 re-judge): glazing/opening planes subdivided
# into <=0.28m cells and offset further proud, wall panelization finer (0.6m),
# roof/box planes segmented -- painter-sorted single quads interleaved
# wall panels through panes/roofs (shattered triangular shards). Plain
# dark glazing and stage-5 colours/panelization/offsets kept in kind.
import math as _math
_orig_poly=Builder.poly
def _cell_poly(self,a,b,t,width,outline,mat,off=0.07):
    if len(outline)==4 and {round(p[0],3) for p in outline}<={-0.5,0.5}:
        h0=min(p[1] for p in outline); h1=max(p[1] for p in outline)
        if h1>h0:
            L=_math.hypot(b[0]-a[0],b[1]-a[1]) or 1
            nx=max(1,int(_math.ceil(width/0.28))); ny=max(1,int(_math.ceil((h1-h0)/0.28)))
            for i in range(nx):
                for j in range(ny):
                    ha=h0+(h1-h0)*j/ny; hb=h0+(h1-h0)*(j+1)/ny
                    _orig_poly(self,a,b,t+((i+0.5)/nx-0.5)*width/L,width/nx,[(-.5,ha),(.5,ha),(.5,hb),(-.5,hb)],mat,0.02+off*1.8)
            return
    return _orig_poly(self,a,b,t,width,outline,mat,0.02+off*1.8)
Builder.poly=_cell_poly
_orig_box=UVSculptor.box
def _seg_box(self,u0,u1,v0,v1,h0,h1,mat="trim"):
    nu=max(1,int(_math.ceil(abs(u1-u0)/2.0))); nv=max(1,int(_math.ceil(abs(v1-v0)/2.0)))
    nh=max(1,int(_math.ceil(abs(h1-h0)/2.0))) if nu==nv==1 else 1
    for i in range(nu):
        for j in range(nv):
            for k in range(nh):
                _orig_box(self,u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,
                          v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,
                          h0+(h1-h0)*k/nh,h0+(h1-h0)*(k+1)/nh,mat)
UVSculptor.box=_seg_box
def _seg_gable(self,u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall"):
    # segmented clean roof planes + strip-subdivided gable triangles
    if axis=="u":
        vm=(v0+v1)/2; n=max(1,int(_math.ceil((u1-u0)/1.5))); nr=2
        for i in range(n):
            a=u0-over+(u1-u0+2*over)*i/n; b=u0-over+(u1-u0+2*over)*(i+1)/n
            for r in range(nr):
                f0,f1=r/nr,(r+1)/nr
                self.B.roof_quad(mat,(self.T(a,v0-over+(vm-v0+over)*f0),eave+(ridge-eave)*f0),
                    (self.T(b,v0-over+(vm-v0+over)*f0),eave+(ridge-eave)*f0),
                    (self.T(b,v0-over+(vm-v0+over)*f1),eave+(ridge-eave)*f1),
                    (self.T(a,v0-over+(vm-v0+over)*f1),eave+(ridge-eave)*f1))
                self.B.roof_quad(mat,(self.T(b,v1+over-(v1+over-vm)*f0),eave+(ridge-eave)*f0),
                    (self.T(a,v1+over-(v1+over-vm)*f0),eave+(ridge-eave)*f0),
                    (self.T(a,v1+over-(v1+over-vm)*f1),eave+(ridge-eave)*f1),
                    (self.T(b,v1+over-(v1+over-vm)*f1),eave+(ridge-eave)*f1))
        for u in (u0,u1):
            m=max(2,int(_math.ceil((v1-v0)/1.2)))
            for i in range(m):
                va=v0+(v1-v0)*i/m; vb=v0+(v1-v0)*(i+1)/m
                ha=ridge-abs(va-vm)/((v1-v0)/2)*(ridge-eave); hb=ridge-abs(vb-vm)/((v1-v0)/2)*(ridge-eave)
                self.B.g.quad(gable,P(self.T(u,va),eave),P(self.T(u,vb),eave),P(self.T(u,vb),hb),P(self.T(u,va),ha))
    else:
        um=(u0+u1)/2; n=max(1,int(_math.ceil((v1-v0)/1.5))); nr=2
        for i in range(n):
            a=v0-over+(v1-v0+2*over)*i/n; b=v0-over+(v1-v0+2*over)*(i+1)/n
            for r in range(nr):
                f0,f1=r/nr,(r+1)/nr
                self.B.roof_quad(mat,(self.T(u1+over-(u1+over-um)*f0,a),eave+(ridge-eave)*f0),
                    (self.T(u1+over-(u1+over-um)*f0,b),eave+(ridge-eave)*f0),
                    (self.T(u1+over-(u1+over-um)*f1,b),eave+(ridge-eave)*f1),
                    (self.T(u1+over-(u1+over-um)*f1,a),eave+(ridge-eave)*f1))
                self.B.roof_quad(mat,(self.T(u0-over+(um-u0+over)*f0,b),eave+(ridge-eave)*f0),
                    (self.T(u0-over+(um-u0+over)*f0,a),eave+(ridge-eave)*f0),
                    (self.T(u0-over+(um-u0+over)*f1,a),eave+(ridge-eave)*f1),
                    (self.T(u0-over+(um-u0+over)*f1,b),eave+(ridge-eave)*f1))
        for v in (v0,v1):
            m=max(2,int(_math.ceil((u1-u0)/1.2)))
            for i in range(m):
                ua=u0+(u1-u0)*i/m; ub=u0+(u1-u0)*(i+1)/m
                ha=ridge-abs(ua-um)/((u1-u0)/2)*(ridge-eave); hb=ridge-abs(ub-um)/((u1-u0)/2)*(ridge-eave)
                self.B.g.quad(gable,P(self.T(ua,v),eave),P(self.T(ub,v),eave),P(self.T(ub,v),hb),P(self.T(ua,v),ha))
UVSculptor.roof_gable=_seg_gable

PTS=footprint_from_wkb("01030000000100000005000000e0884913cae451c02fde8fdb2fb2444050c82995cbe451c0f34f15f82fb24440682101a3cbe451c071a5434c2eb24440f8e12021cae451c042f394302eb24440e0884913cae451c02fde8fdb2fb24440",-71.57488135,41.39206172)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-5.8,1.5,-3.0,3.0,2.3,5.2)
    # stage-9: main gable roof west overhang only, east end flush at u=1.5 with
    # its gable triangle above the shed roof (ph-01) -- no overhang flap
    # tangling into the turbine-extension shed roof planes
    for i in range(12):
        a=-6.1+7.6*i/12; b=-6.1+7.6*(i+1)/12
        for r in range(3):
            f0,f1=r/3,(r+1)/3
            s.B.roof_quad("roof",(T(a,-3.3+3.3*f0),5.2+1.7*f0),(T(b,-3.3+3.3*f0),5.2+1.7*f0),
                          (T(b,-3.3+3.3*f1),5.2+1.7*f1),(T(a,-3.3+3.3*f1),5.2+1.7*f1))
            s.B.roof_quad("roof",(T(b,3.3-3.3*f0),5.2+1.7*f0),(T(a,3.3-3.3*f0),5.2+1.7*f0),
                          (T(a,3.3-3.3*f1),5.2+1.7*f1),(T(b,3.3-3.3*f1),5.2+1.7*f1))
    for u in (-5.8,1.5):
        for i in range(6):
            va=-3.0+6.0*i/6; vb=-3.0+6.0*(i+1)/6
            ha=6.9-abs(va)/3.0*1.7; hb=6.9-abs(vb)/3.0*1.7
            s.B.g.quad("wall",P(T(u,va),5.2),P(T(u,vb),5.2),P(T(u,vb),hb),P(T(u,va),ha))
    # stage-9: extension N/S wall tops slope with the shed roof (segmented
    # quads, no stepped sawtooth), shed roof one clean segmented plane from
    # the gable wall (u=1.5, h=5.02, just below eave) to east eave h=4.18
    for i in range(8):
        a=1.5+4.3*i/8; b=1.5+4.3*(i+1)/8
        ha=5.02-(a-1.5)*(0.84/4.3)-0.03; hb=5.02-(b-1.5)*(0.84/4.3)-0.03
        s.B.g.quad("wall",P(T(a,-3.0),2.3),P(T(b,-3.0),2.3),P(T(b,-3.0),hb),P(T(a,-3.0),ha))
        s.B.g.quad("wall",P(T(b,3.0),2.3),P(T(a,3.0),2.3),P(T(a,3.0),ha),P(T(b,3.0),hb))
    s.walls(1.5,5.8,-3.0,3.0,2.3,4.25,sides="E")
    for i in range(8):
        a=1.5+4.55*i/8; b=1.5+4.55*(i+1)/8
        ha=5.02-(a-1.5)*(0.84/4.3); hb=5.02-(b-1.5)*(0.84/4.3)
        for j in range(4):
            va=-3.25+6.5*j/4; vb=-3.25+6.5*(j+1)/4
            s.B.roof_quad("roof",(T(a,va),ha),(T(b,va),hb),(T(b,vb),hb),(T(a,vb),ha))
    s.box(1.42,1.56,-3.1,3.1,4.95,5.12,mat="accent")  # flashing at shed/gable junction
    s.box(-5.8,5.8,2.72,3.0,0,2.3,mat="accent"); s.box(5.52,5.8,-3.0,3.0,0,2.3,mat="accent")  # stage-7: dark stone foundation, pale solid toned down
    # stage-9: flat north grade terrace at door-sill level (ph-01 flat lawn
    # at the north entrance) with a short outer slope down to south grade --
    # replaces the crude dark staircase; no cheek flaps
    s.box(-6.1,6.1,3.0,6.2,0,2.26,mat="roof")
    for i in range(10):
        a=-6.1+12.2*i/10; b=-6.1+12.2*(i+1)/10
        s.B.roof_quad("roof",(T(a,6.2),2.26),(T(b,6.2),2.26),(T(b,7.7),0),(T(a,7.7),0))
    for u in (-5.4,-2.7,0,2.7,5.4): s.box(u-0.24,u+0.24,-3.02,-2.54,0,2.3,mat="accent")  # large square south posts, open between (ph-03)
    s.box(-5.8,5.8,-3.05,-2.5,2.02,2.32,mat="accent")  # south sill beam over the open basement
    s.seg((-5.8,-0.7),(5.8,-0.7),0,2.3,mat="accent")  # recessed dark basement back wall; void stays open between posts and wall
    # stage-2 identity/openings
    s.win(((-5.8,3.0),(5.8,3.0)),(0.4+5.8)/11.6,1.05,2.35,4.55)  # plain dark north door at grade, no transom hole
    s.box(-0.25,1.05,3.0,3.55,2.18,2.36,mat="trim")  # stone stoop at north grade
    s.win(((-5.8,3.0),(5.8,3.0)),(-2.2+5.8)/11.6,0.95,3.15,4.75)
    s.win(((5.8,-3.0),(-5.8,-3.0)),(5.8+2.2)/11.6,0.95,3.15,4.75)
    s.win(((5.8,-3.0),(5.8,3.0)),0.5,0.9,3.0,4.35)  # east 6/6; west elevation stays blank
    s.box(-4.7,-4.45,-0.12,0.12,6.65,7.45,mat="accent")
    # stage-3 materials/refinement
    s.band(-5.8,1.5,-3.0,3.0,4.95,5.22,mat="trim",off=0.08); s.band(-5.8,5.8,-3.0,3.0,2.18,2.42,mat="accent",off=0.07)
    s.box(-4.4,-3.4,3.0,3.12,3.9,4.3,mat="trim")  # stage-9: sign panel west of window (ph-01), clear of door/window
    s.box(3.2,5.6,-2.2,-1.95,0,0.5,mat="accent"); s.box(3.2,5.6,0.6,0.85,0,0.5,mat="accent"); s.box(5.35,5.6,-2.2,0.85,0,0.5,mat="accent")  # turbine pit as open void inside stone curb
    # stage-9: wood-shingle butt courses as geometry on walls (both sections)
    for _h in (2.75,3.2,3.65,4.1,4.55):
        s.band(-5.8,5.8,-3.0,3.0,_h,_h+0.04,mat="accent",off=0.02)
    # granite-slab pier beside the SE turbine pit (Section 7), pale stone
    for _v in (-1.7,-0.7,0.3): s.box(3.05,3.3,_v,_v+0.85,0,1.1,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/total 6.9m (stage-5 lowered to 1 story over open basement) from nomination stories/form and photos; Overture height 3.7508738040924072 treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
