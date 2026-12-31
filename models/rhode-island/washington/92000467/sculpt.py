#!/usr/bin/env python3
"""Dewey Cottage (92000467), South Kingstown, Washington County, RI.
Evidence: 1898 large 3.5-story wood-shingled cross-gabled cottage/inn, 3 bays by 3 bays, L-shaped 2-story multi-gabled rear (east) wing with small back porch; wrap-around porch west elevation around southwest corner to south, bracketed posts, turned baluster rail.
Evidence: Even-butt shingles stories1-2, staggered butt story3, fish-scale/sawtooth dormers; flat-board belt courses and flared shingle courses delineate stories; west pent roof broken by shingled gable over centre door; 2/2 sash with shutters; exterior fire stair south. Photos ph-1 west facade, ph-3 south/east exterior viewed.
Match: Stored candidates are east of the inn (71412302 score25.3 etc.), rejected as neighbours. Chosen f4551af5 from overture-ri-candidates.json at Admiral Dewey Inn exact location 41.378617,-71.549284, area263.7m2 bbox20x18m: main+wing+porch merged outline. Identity assumptive/merged, held. Mapillary panoramas: none within 200m.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys
from pathlib import Path
REF="92000467"; NAME="Dewey Cottage"; GERS="f4551af5-e848-4f8b-9235-3e11bd4614fd"
ANG=5; EAVE=9.5; TOTAL=12.5
WALL=[0.68, 0.60, 0.49]; ROOF=[0.38, 0.35, 0.32]; ACCENT=[0.24, 0.33, 0.29]  # weathered butt shingles / shingle roof / shutter green
TEXTURE="clapboard"  # stage-9: horizontal course texture (no shingle kind in plain_texture; was flat)
ANCHOR=(-71.5491452, 41.37862668)
FOOTPRINTS=[
 {'gersId': 'f4551af5-e848-4f8b-9235-3e11bd4614fd', 'version': 2, 'outline': [[-71.5492588, 41.3786385], [-71.5492497, 41.3785558], [-71.549233, 41.3785437], [-71.5491464, 41.3785491], [-71.5491486, 41.3785693], [-71.5490979, 41.3785724], [-71.5490999, 41.37859], [-71.5490589, 41.3785925], [-71.5490607, 41.3786094], [-71.5490193, 41.3786119], [-71.5490293, 41.378703], [-71.5491117, 41.3786979], [-71.5491129, 41.3787089], [-71.5491868, 41.3787043], [-71.5491847, 41.378685], [-71.5492372, 41.3786818], [-71.5492326, 41.3786401], [-71.5492588, 41.3786385]]},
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
        vm=(v0+v1)/2; n=max(1,int(_math.ceil((u1-u0)/0.75))); nr=4  # stage-9: finer roof panels, valleys sort locally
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
        um=(u0+u1)/2; n=max(1,int(_math.ceil((v1-v0)/0.75))); nr=4  # stage-9: finer roof panels, valleys sort locally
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

PTS=footprint_from_wkb("0103000000010000001200000093c2610e27e351c0d540f33977b044409fb536e826e351c0065b368474b0444093382ba226e351c0adcdb51e74b04440d52df13625e351c01237024c74b044403a692b4025e351c0836275f574b0444059b3846b24e351c08995760f75b04440292fe87324e351c0dc4b1aa375b04440fac4f0c723e351c0650113b875b0444035817dcf23e351c0a67ad74576b04440dc97d82123e351c02f30d05a76b04440ee02ca4b23e351c0d4f2035779b04440765666a524e351c02dc83b2c79b04440f3d36eaa24e351c0211a828879b04440465964e025e351c063adeb6179b04440ab7d95d725e351c02d3e05c078b04440c8efc8b326e351c0934b2da578b0444069b97da026e351c0223a5f4777b0444093c2610e27e351c0d540f33977b04440",-71.5491452,41.37862668)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-9.0,2.0,-5.5,5.5,0,9.5); s.roof_gable(-9.0,2.0,-5.5,5.5,9.5,12.5,axis="u")  # stage-7: main roof primary
    s.walls(-5.6,-1.4,-5.5,5.5,9.5,10.4); s.roof_gable(-5.6,-1.4,-5.5,5.5,10.4,12.3,axis="v")  # cross-gable narrower, ridge below main
    s.walls(2.0,10.0,-5.0,2.5,0,6.4); s.roof_gable(2.0,10.0,-5.0,2.5,6.4,8.7,axis="u")  # rear wing subordinate
    s.walls(6.0,10.0,2.5,6.0,0,6.0); s.roof_gable(6.0,10.0,2.5,6.0,6.0,7.9,axis="v")
    s.box(-11.2,-9.0,-5.5,5.5,0,0.5,mat="trim"); s.box(-11.4,-8.9,-5.7,5.7,3.4,3.7,mat="roof")
    s.box(-11.2,2.0,-7.6,-5.5,0,0.5,mat="trim"); s.box(-11.4,2.1,-7.8,-5.4,3.4,3.7,mat="roof")
    # stage-2 identity/openings
    for v in (-3.6,0,3.6):
        for h0,h1 in ((1.0,3.2),(4.2,6.4),(7.3,9.2)):
            s.win(((-9.0,5.5),(-9.0,-5.5)),(5.5-v)/11.0,0.95 if v else 1.35,h0,h1)  # stage-9: sash narrowed (was over-wide)
    s.win(((-9.0,5.5),(-9.0,-5.5)),0.5,1.25,0.5,3.15,"door")
    # stage-9: pent-roof centre gable at documented scale (ph-1: shingled
    # gable breaking the pent roof over the centre door, echoing 3rd-floor gables)
    s.walls(-10.9,-9.0,-1.7,1.7,3.7,5.0); s.roof_gable(-10.9,-9.0,-1.7,1.7,5.0,6.15,axis="u",over=0.15)
    s.win(((-10.9,-1.7),(-10.9,1.7)),0.5,0.7,4.05,4.85)
    for u in (-6.5,-3.5,-0.5):
        for h0,h1 in ((1.0,3.2),(4.2,6.4),(7.3,9.2)):
            s.win(((-9.0,-5.5),(2.0,-5.5)),(u+9.0)/11.0,0.95,h0,h1)  # stage-9: sash narrowed
    for u in (4.5,8.0):
        s.win(((2.0,-5.0),(10.0,-5.0)),(u-2.0)/8.0,1.05,1.1,3.2); s.win(((2.0,-5.0),(10.0,-5.0)),(u-2.0)/8.0,1.05,4.1,6.0)
        s.dormer(u,-4.2,"S",6.45,w=1.1,h=1.3,depth=1.4)
    s.win(((-5.6,-5.5),(-1.4,-5.5)),0.5,0.8,10.7,11.7)  # attic window in south cross-gable face
    for v in (-5.2,-2.6,0,2.6,5.2): s.column(-11.0,v,0.5,3.4,r=0.12)
    for u in (-8.0,-5.0,-2.0,1.0): s.column(u,-7.4,0.5,3.4,r=0.12)
    # stage-7: exterior fire stair built properly on south wing wall --
    # upper landing, flight down east, mid landing, flight back west, foot steps
    s.box(2.3,3.6,-6.15,-5.05,6.45,6.65,mat="accent")  # upper landing (2nd-floor door level)
    s.box(6.8,8.1,-6.15,-5.05,3.55,3.75,mat="accent")  # mid landing
    for i in range(9):
        h=6.65-(i+1)*0.32; x=3.6+i*0.36
        s.box(x,x+0.4,-6.1,-5.1,h-0.13,h,mat="accent")  # upper treads
        s.box(x,x+0.4,-6.22,-6.04,h-0.58,h-0.13,mat="accent")  # stepped outer stringer
        s.box(x,x+0.4,-6.26,-6.12,h+0.82,h+0.96,mat="accent")  # stepped handrail
    for i in range(9):
        h=3.75-(i+1)*0.32; x=6.4-i*0.36
        s.box(x,x+0.4,-6.1,-5.1,h-0.13,h,mat="accent")  # lower treads
        s.box(x,x+0.4,-6.22,-6.04,h-0.58,h-0.13,mat="accent")
        s.box(x,x+0.4,-6.26,-6.12,h+0.82,h+0.96,mat="accent")
    s.box(2.9,3.6,-6.1,-5.1,0.55,0.72,mat="accent"); s.box(2.55,3.25,-6.1,-5.1,0.25,0.42,mat="accent")  # foot steps to grade
    for u,hh in ((2.45,6.65),(3.45,6.65),(5.2,5.4),(6.95,3.75),(7.95,3.75)):
        s.box(u-0.09,u+0.09,-6.28,-6.1,0,hh,mat="accent")  # support posts to grade
        s.box(u-0.07,u+0.07,-6.28,-6.12,hh,hh+0.95,mat="accent")  # rail posts
    s.rail(((2.3,-6.2),(3.6,-6.2)),6.65,7.6,n=5); s.rail(((6.8,-6.2),(8.1,-6.2)),3.75,4.7,n=5)  # landing rails
    # stage-3 materials/refinement
    for h in (3.5,6.6,9.2): s.band(-9.0,2.0,-5.5,5.5,h,h+0.42,mat="trim",off=0.16)  # flat-board belt courses + flared shingle breaks, proud
    s.band(2.0,10.0,-5.0,2.5,6.15,6.5,mat="trim",off=0.13); s.box(1.88,2.12,-5.6,5.6,0,9.5,mat="trim")  # corner board separates main block from rear wing
    s.band(2.0,10.0,-5.0,2.5,3.55,3.85,mat="trim",off=0.08)
    s.rail(((-11.05,-5.4),(-11.05,5.4)),0.55,1.45,n=15); s.rail(((-11.05,-7.45),(1.9,-7.45)),0.55,1.45,n=17)
    for v in (-3.6,0,3.6):
        for dv in (-0.85,0.85):
            for h0,h1 in ((1.0,3.2),(4.2,6.4),(7.3,9.2)): s.box(-9.14,-9.0,v+dv-0.2,v+dv+0.2,h0,h1,mat="accent")  # shutters, west 3x3 grid
    for u in (-6.5,-3.5,-0.5):
        for du in (-0.72,0.72):  # stage-9: shutters refit to narrowed sash
            for h0,h1 in ((1.0,3.2),(4.2,6.4)): s.box(u+du-0.2,u+du+0.2,-5.64,-5.5,h0,h1,mat="accent")  # shutters, south bays
    # stage-9: shingle course lines as geometry (Section 7 even/staggered butt
    # shingles; belt courses delineate stories) -- tick marks removed, they
    # read as damage spots at render scale
    for _h in [0.7+0.45*i for i in range(13)]:
        s.band(-9.0,2.0,-5.5,5.5,_h,_h+0.035,mat="accent",off=0.015)
    for _h in [0.7+0.45*i for i in range(12)]:
        s.band(2.0,10.0,-5.0,2.5,_h,_h+0.035,mat="accent",off=0.015)
    # porch fascia (pale) so the wrap porch roof reads as a roof, not a slab
    s.box(-11.45,-11.32,-5.7,5.7,3.32,3.72,mat="trim")
    s.box(-11.45,2.12,-7.85,-7.72,3.32,3.72,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m/total 12.5m (stage-7 simplified roof hierarchy) from nomination stories/form and photos; Overture height 5.579532146453857 treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
