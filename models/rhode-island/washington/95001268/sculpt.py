#!/usr/bin/env python3
"""Black Farm (95001268), Hopkinton, Washington County, RI.
Evidence: Late-18th-century 1.5-story wood-frame centre-chimney gambrel-roof dwelling, 5 bays wide x 2 deep, centre south entrance with 3 granite steps, bulkhead SW corner, clapboard south / wood shingles other sides, asphalt roof, plain cornice, modern sash in early plank frames.
Evidence: Early/mid-19th-century 2.5-story ell north, c.1950 1-story ell east of it, exterior brick chimney west. Farm complex (corn crib, barns, guest cottage, cemetery) not modelled; house only. Photos ph-01 overview looking east, ph-03 house looking northeast viewed.
Match: Complex in NRHP polygon: 4 stored candidates score30 polygon-overlap. Chosen southernmost 0a9cfa20 area226.5m2 (house south of outbuildings per text/photo overview); a0bac2f7/b053365d/146b5226 north/east are barns/outbuildings, rejected for house model. Footprint merged house+ells, identity assumptive, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -36 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys
from pathlib import Path
REF="95001268"; NAME="Black Farm"; GERS="0a9cfa20-e524-47da-9cf7-23c27dfb27e4"
ANG=-36; EAVE=4.2; TOTAL=7.4
WALL=[0.86, 0.83, 0.75]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.40, 0.30, 0.26]  # clapboard/shingle off-white / asphalt / brick+sash
TEXTURE="clapboard"
ANCHOR=(-71.72110637, 41.47116948)
FOOTPRINTS=[
 {'gersId': '0a9cfa20-e524-47da-9cf7-23c27dfb27e4', 'version': 2, 'outline': [[-71.7211794, 41.4712674], [-71.7212439, 41.4712005], [-71.7211371, 41.4711427], [-71.7211655, 41.4711132], [-71.7211167, 41.4710868], [-71.7210882, 41.4711164], [-71.7210192, 41.471079], [-71.7209627, 41.4711377], [-71.7210585, 41.4711894], [-71.7210428, 41.4712057], [-71.7211274, 41.4712514], [-71.7211351, 41.4712435], [-71.7211794, 41.4712674]]},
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

PTS=footprint_from_wkb("0103000000010000000d0000002163a4cd27ee51c0e2557b7d52bc444021bc2cdc28ee51c0efad484c50bc4440ab1b391c27ee51c0e41f6c674ebc44403960579327ee51c0615bf56f4dbc44405dc6a8c626ee51c0e5c97f924cbc444004221f4f26ee51c0fc4dcd8a4dbc444070f2b62d25ee51c08c6a11514cbc4440b288bc4024ee51c0d2b47a3d4ebc44402e008dd225ee51c0669c2bef4fbc44400b41b39025ee51c02a98e77750bc4440f8cf89f326ee51c0dc9843f751bc4440da9fd51327ee51c0ee79feb451bc44402163a4cd27ee51c0e2557b7d52bc4440",-71.72110637,41.47116948)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-7.0,7.0,-4.0,4.0,0,4.2)
    # true gambrel: steep lower slope eave->(v=+-2.15,h=6.25), shallow upper ->ridge 7.4, segmented along u
    for i in range(12):
        a=-7.3+14.6*i/12; b=-7.3+14.6*(i+1)/12
        s.B.roof_quad("roof",(T(a,-4.3),4.15),(T(b,-4.3),4.15),(T(b,-2.15),6.25),(T(a,-2.15),6.25))
        s.B.roof_quad("roof",(T(a,-2.15),6.25),(T(b,-2.15),6.25),(T(b,0),7.4),(T(a,0),7.4))
        s.B.roof_quad("roof",(T(b,4.3),4.15),(T(a,4.3),4.15),(T(a,2.15),6.25),(T(b,2.15),6.25))
        s.B.roof_quad("roof",(T(b,2.15),6.25),(T(a,2.15),6.25),(T(a,0),7.4),(T(b,0),7.4))
    for u in (-7.0,7.0):  # gambrel gable-end profile (pentagon, fan)
        prof=[(u,-4.0,4.2),(u,-2.15,6.25),(u,0,7.4),(u,2.15,6.25),(u,4.0,4.2)]
        for k in range(1,4): s.B.g.triangle("wall",P(T(u,-4.0),4.2),P(T(prof[k][0],prof[k][1]),prof[k][2]),P(T(prof[k+1][0],prof[k+1][1]),prof[k+1][2]))
    s.walls(-2.6,2.6,4.0,10.4,0,4.9); s.roof_gable(-2.6,2.6,4.0,10.4,4.9,6.6,axis="v")  # stage-7: north ell subordinated below gambrel ridge 7.4
    s.walls(2.6,7.4,6.0,9.8,0,2.9)
    # stage-9: east-ell shed roof trimmed/segmented with fascia (no overhang
    # flap); ell fenestrated + corner boards below so it is not a blank box
    for i in range(6):
        a=2.5+5.0*i/6; b=2.5+5.0*(i+1)/6
        for r in range(3):
            v0=5.9+4.0*r/3; v1=5.9+4.0*(r+1)/3; h0=3.52-0.62*r/3; h1=3.52-0.62*(r+1)/3
            s.B.roof_quad("roof",(T(a,v0),h0),(T(b,v0),h0),(T(b,v1),h1),(T(a,v1),h1))
    s.box(2.5,7.5,5.82,5.98,3.28,3.56,mat="trim")  # south fascia
    # stage-2 identity/openings
    for u in (-5.4,-2.7,2.7,5.4):
        s.win(((-7.0,-4.0),(7.0,-4.0)),(u+7.0)/14.0,1.0,1.15,3.35)  # stage-7: NO south dormers -- plain gambrel slope (ph-03)
    s.win(((-7.0,-4.0),(7.0,-4.0)),0.5,1.15,0.35,3.0,"door"); s.steps(((-1.4,-4.0),(1.4,-4.0)),0.5,w=1.7,top=0.45,n=3)
    for v in (-2.0,2.0):
        s.win(((7.0,-4.0),(7.0,4.0)),(v+4.0)/8.0,0.95,1.15,3.35); s.win(((-7.0,4.0),(-7.0,-4.0)),(4.0-v)/8.0,0.95,4.6,6.2)
    s.win(((-7.0,4.0),(-7.0,-4.0)),0.5,0.7,5.7,6.7)  # west gambrel attic window (ph-03)
    s.chimney(0,0,6.6,8.7,w=1.05,mat="accent"); s.chimney(-7.45,0,0,8.1,w=0.85,mat="accent")
    for v in (6.0,9.2):
        s.win(((2.6,4.0),(2.6,10.4)),(v-4.0)/6.4,0.95,1.1,3.2); s.win(((2.6,4.0),(2.6,10.4)),(v-4.0)/6.4,0.95,3.4,4.7)
        s.win(((-2.6,10.4),(-2.6,4.0)),(10.4-v)/6.4,0.95,3.4,4.7)
    s.win(((-2.6,10.4),(2.6,10.4)),0.5,1.0,1.1,3.2); s.win(((-2.6,10.4),(2.6,10.4)),0.5,1.0,3.4,4.7)
    s.box(-6.6,-4.9,-5.15,-4.0,0,1.05,mat="trim")  # SW bulkhead (ph-03)
    s.roof_gable(-6.6,-4.9,-5.15,-4.0,1.05,1.7,axis="v",over=0.12)  # bulkhead gable roof
    # stage-3 materials/refinement
    s.band(-7.0,7.0,-4.0,4.0,3.95,4.28,mat="trim",off=0.1); s.band(-7.0,7.0,-4.0,4.0,0,0.55,mat="trim",off=0.08)  # stone foundation, red base removed
    s.band(-2.6,2.6,4.0,10.4,4.65,4.92,mat="trim",off=0.09)
    s.box(-7.0,7.0,-4.14,-4.0,4.28,4.62,mat="roof")
    # stage-9: east ell openings (plain sash, inferred placement -- ell form
    # documented, fenestration not; labelled in README) + corner boards
    s.win(((7.4,6.0),(7.4,9.8)),0.5,0.95,1.05,2.55)
    s.win(((2.6,6.0),(7.4,6.0)),0.62,0.95,1.05,2.55)
    s.win(((2.6,9.8),(7.4,9.8)),0.5,0.9,1.05,2.5)
    for _u,_v in ((2.6,6.0),(7.4,6.0),(7.4,9.8),(2.6,9.8)):
        s.box(_u-0.09,_u+0.09,_v-0.09,_v+0.09,0,2.9,mat="trim")
    # clapboard south (fine course lines, south face only) vs shingle ells
    # (coarser butt courses) -- Section 7 material differentiation
    for _h in [0.75+0.34*i for i in range(10)]:
        s.seg((-7.0,-4.0),(7.0,-4.0),_h,_h+0.03,mat="accent",off=0.03)
    for _h in [0.75+0.48*i for i in range(9)]:
        s.band(-2.6,2.6,4.0,10.4,_h,_h+0.035,mat="accent",off=0.015)
    for _h in (0.75,1.23,1.71,2.19):
        s.band(2.6,7.4,6.0,9.8,_h,_h+0.035,mat="accent",off=0.015)
    # plain cornice strengthened: gable-end returns
    for _u in (-7.12,7.12): s.box(_u-0.1,_u+0.1,-4.1,4.1,3.95,4.3,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 7.4m from nomination stories/form and photos; Overture height 4.615877151489258 treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
