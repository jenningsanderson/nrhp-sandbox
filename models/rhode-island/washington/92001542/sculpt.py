#!/usr/bin/env python3
"""Washington County Court House (92001542), South Kingstown, Washington County, RI.
Evidence: 1892 cruciform-plan 2.5-story random-course rough-face granite ashlar, cross-gable roof, 4-story pyramidal-roof tower SW corner, circular conical-roof turret NW corner, dark granite watertable/stringcourses/voussoirs.
Evidence: South facade: tower bay west (inset panel, paired windows 2nd, round-arch 3rd, tripartite blind arcade 4th) + 2-bay gable east (1-story round-arch porch off-centre, 2 small 1st windows, 2 large round-arch 2nd, paired attic). West/east central gable sections 3 windows x 3 stories (rectangular/round-arch/small rectangular), chimneys between north/central bays, north barrel dormers x3, east oriel conical roof. Photo ph-1 south facade viewed; interiors not modelled.
Match: Stored candidates east of NRHP point are fragments/neighbours, rejected. Chosen 0c8350c2 from overture-ri-candidates.json at Courthouse Center exact location 41.484188,-71.555902, area363.6m2 bbox20x28m h7.9m: cruciform block+tower merged outline. Identity assumptive/merged, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys
from pathlib import Path
REF="92001542"; NAME="Washington County Court House"; GERS="0c8350c2-24e0-44fb-8a49-ab0c9183925a"
ANG=-12; EAVE=9.0; TOTAL=18.4
WALL=[0.68, 0.62, 0.54]; ROOF=[0.32, 0.34, 0.37]; ACCENT=[0.40, 0.36, 0.31]  # rough-face granite ashlar / slate / darker granite trim
TEXTURE="ashlar"
ANCHOR=(-71.55590594, 41.4842879)
FOOTPRINTS=[
 {'gersId': '0c8350c2-24e0-44fb-8a49-ab0c9183925a', 'version': 2, 'outline': [[-71.5559943, 41.4841254], [-71.5558202, 41.4840967], [-71.5557574, 41.4843105], [-71.5559044, 41.4843347], [-71.555905, 41.4843404], [-71.5559192, 41.484348], [-71.5559362, 41.484345], [-71.5559446, 41.4843336], [-71.5559412, 41.4843236], [-71.5559369, 41.4843211], [-71.5559943, 41.4841254]]},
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
def _seg_pyramid(self,cu,cv,hu,hv,eave,top,mat="roof"):
    c=[(cu-hu,cv-hv),(cu+hu,cv-hv),(cu+hu,cv+hv),(cu-hu,cv+hv)]
    for i in range(4):
        p,q=c[i],c[(i+1)%4]
        for r in range(3):
            f0,f1=r/3,(r+1)/3
            for j in range(3):
                def pt(f,g):
                    bu=p[0]+(q[0]-p[0])*g; bv=p[1]+(q[1]-p[1])*g
                    return (self.T(bu+(cu-bu)*f,bv+(cv-bv)*f),eave+(top-eave)*f)
                a,b=pt(f0,j/3),pt(f0,(j+1)/3); d,e=pt(f1,(j+1)/3),pt(f1,j/3)
                self.B.roof_quad(mat,a,b,d,e)
UVSculptor.pyramid=_seg_pyramid

PTS=footprint_from_wkb("0103000000010000000b000000cbd01d6995e351c0db1434d2f7bd4440325de38e92e351c0ff4c73e1f6bd4440a4607c8791e351c0014eefe2fdbd4440f66c0cf093e351c0b368f0adfebd4440b4ab90f293e351c0d710c1ddfebd4440fccd1f2e94e351c006f1811dffbd4440676a6d7594e351c0957d5704ffbd4440d2d8a89894e351c04e2db6a4febd4440f01f668a94e351c02b57d350febd4440f0085d7894e351c0a2a1da3bfebd4440cbd01d6995e351c0db1434d2f7bd4440",-71.55590594,41.4842879)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-9.0,9.0,-5.0,6.0,0,9.0); s.roof_gable(-9.0,9.0,-5.0,6.0,9.0,11.0,axis="u")  # stage-7: cross arm subordinate, clean planes
    s.walls(-5.0,5.0,-9.0,11.0,0,9.0); s.roof_gable(-5.0,5.0,-9.0,11.0,9.0,12.8,axis="v")  # main south gable primary (ph-1)
    s.walls(-10.4,-6.6,-9.8,-6.0,0,14.6); s.pyramid(-8.5,-7.9,2.05,2.05,14.6,18.4)  # tower slimmed (3.8m) and raised, pyramidal roof
    s.cyl(-6.8,9.2,2.2,0,10.0); s.cone(-6.8,9.2,2.55,10.0,13.6,seg=14)
    s.walls(-2.2,2.2,-11.2,-9.0,0,4.2)
    # stage-9: sloped porch roof (segmented shed slope + fascia), not a flat slab
    for i in range(6):
        a=-2.55+5.1*i/6; b=-2.55+5.1*(i+1)/6
        s.B.roof_quad("roof",(T(a,-11.55),4.28),(T(b,-11.55),4.28),(T(b,-8.9),4.95),(T(a,-8.9),4.95))
    s.box(-2.55,2.55,-11.6,-11.45,4.02,4.32,mat="accent")
    # stage-2 identity/openings
    for u in (2.8,6.8):
        s.win(((-5.0,-9.0),(5.0,-9.0)),(u+5.0)/10.0,1.35,4.9,8.1,"arch"); s.win(((-5.0,-9.0),(5.0,-9.0)),(u+5.0)/10.0,0.85,1.5,3.4)
        s.win(((-5.0,-9.0),(5.0,-9.0)),(u+5.0)/10.0,0.8,9.7,11.0)
    s.win(((-2.2,-11.2),(2.2,-11.2)),0.5,2.1,0.35,3.9,"arch"); s.steps(((-2.2,-11.2),(2.2,-11.2)),0.5,w=2.6,top=0.55,n=4)
    for dv in (-0.85,0.85): s.win(((-10.4,-9.8),(-6.6,-9.8)),(dv+1.9)/3.8,0.75,5.0,7.6)  # paired 2nd-story tower windows
    s.win(((-10.4,-9.8),(-6.6,-9.8)),0.5,0.9,8.6,10.9,"arch")  # round-arch 3rd
    for dv in (-1.15,0,1.15): s.win(((-10.4,-9.8),(-6.6,-9.8)),(dv+1.9)/3.8,0.68,12.0,13.8,"arch",mat="trim")  # tripartite BLIND arcade, 4th (pale infill)
    s.box(-9.55,-7.45,-9.92,-9.8,1.3,3.7,mat="trim")  # inset tower panel, 1st (pale stone, ph-1)
    s.box(-9.65,-7.35,-9.98,-9.92,3.62,3.78,mat="accent"); s.box(-9.65,-7.35,-9.98,-9.92,1.22,1.38,mat="accent")  # panel frame, no dark inset square
    s.win(((2.2,-11.2),(2.2,-9.0)),0.5,1.3,0.6,3.6,"arch"); s.win(((-2.2,-9.0),(-2.2,-11.2)),0.5,1.3,0.6,3.6,"arch")  # porch side round-arch openings
    for side in (-1,1):
        seg=((side*5.0,-9.0),(side*5.0,11.0)) if side>0 else ((-5.0,11.0),(-5.0,-9.0))
        for v in (-2.5,0.5,3.5):
            t=(v+9.0)/20.0 if side>0 else (11.0-v)/20.0
            s.win(seg,t,1.05,1.4,4.0); s.win(seg,t,1.15,4.9,8.0,"arch"); s.win(seg,t,0.85,9.5,11.0)
    # stage-9: barrel-vault dormers (Section 7: three barrel dormers pierce
    # the north roof) -- arc-segmented barrel roof + arch window, replacing
    # gable-dormer approximations at the same positions
    for u in (-3.2,0,3.2):
        s.walls(u-0.58,u+0.58,9.9,11.15,9.15,10.35,sides="EWN")  # closed front face behind arch window
        s.win(((u-0.58,11.15),(u+0.58,11.15)),0.5,0.72,9.35,10.55,"arch")
        for _k in range(5):
            _a0=3.14159*_k/5; _a1=3.14159*(_k+1)/5
            import math as _m
            _x0=u+0.68*_m.cos(_a0); _h0=10.35+0.68*_m.sin(_a0)
            _x1=u+0.68*_m.cos(_a1); _h1=10.35+0.68*_m.sin(_a1)
            s.B.roof_quad("roof",(T(_x0,9.75),_h0),(T(_x0,11.3),_h0),(T(_x1,11.3),_h1),(T(_x1,9.75),_h1))
    s.chimney(-5.6,6.8,10.4,13.4,w=0.9,mat="accent"); s.chimney(5.6,6.8,10.4,13.4,w=0.9,mat="accent")
    s.cyl(7.6,7.8,1.35,4.6,8.6); s.cone(7.6,7.8,1.6,8.6,10.8,seg=12)
    # stage-3 materials/refinement
    for h in (4.35,8.65): s.band(-9.0,9.0,-5.0,6.0,h,h+0.34,mat="accent",off=0.09)
    s.band(-9.0,9.0,-5.0,6.0,0,0.9,mat="accent",off=0.1); s.band(-10.4,-6.6,-9.8,-6.0,14.25,14.62,mat="trim",off=0.12); s.band(-10.4,-6.6,-9.8,-6.0,4.35,4.69,mat="accent",off=0.1); s.band(-10.4,-6.6,-9.8,-6.0,8.65,8.99,mat="accent",off=0.1); s.band(-10.4,-6.6,-9.8,-6.0,11.55,11.85,mat="accent",off=0.1); s.band(-5.0,5.0,-9.0,11.0,4.35,4.69,mat="accent",off=0.09)  # darker granite stringcourses
    for du in (-10.2,-6.8):
        for dv in (-9.6,-6.2): s.cone(du,dv,0.3,14.6,15.7,mat="trim",seg=8)  # corner pinnacles
    # stage-9: cross-arm end walls fenestrated (east/west elevations, Section
    # 7: paired 2nd-story, small 1st, attic in gable) -- east wall was blank
    for _sgn in (1,-1):
        _seg=((9.0,-5.0),(9.0,6.0)) if _sgn>0 else ((-9.0,6.0),(-9.0,-5.0))
        for _v in (-1.3,1.3):
            _t=(_v+5.0)/11.0 if _sgn>0 else (6.0-_v)/11.0
            s.win(_seg,_t,1.05,4.9,8.0,"arch"); s.win(_seg,_t,0.8,1.5,3.4)
        _t=(0.5+5.0)/11.0 if _sgn>0 else (6.0-0.5)/11.0
        s.win(_seg,_t,0.8,9.5,10.6)
    # oriel windows + corbel (east corner oriel, conical roof kept)
    for _a in (-0.7,0.0,0.7):
        import math as _m
        _u=7.6+1.38*_m.sin(_a); _v=7.8+1.38*_m.cos(_a)
        s.box(_u-0.26,_u+0.26,_v-0.26,_v+0.26,5.6,7.9,mat="accent")
    s.cone(7.6,7.8,1.05,3.7,4.65,mat="accent",seg=12)
    # stage-9: random-course ashlar coursing as geometry (dark granite lines
    # behind opening trim; stringcourses/watertable kept)
    for _h in [1.15+0.6*i for i in range(13)]:
        s.band(-5.0,5.0,-9.0,11.0,_h,_h+0.04,mat="accent",off=0.015)
        s.band(-9.0,9.0,-5.0,6.0,_h,_h+0.04,mat="accent",off=0.015)
    for _h in [1.15+0.6*i for i in range(22)]:
        s.band(-10.4,-6.6,-9.8,-6.0,_h,_h+0.04,mat="accent",off=0.015)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m/total 18.4m (stage-7 slim raised tower, clean cross-gable hierarchy) from nomination stories/form and photos; Overture height 7.903295993804932 treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
