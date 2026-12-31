#!/usr/bin/env python3
"""Druidsdream (89000940), Narragansett, Washington County, RI.
Evidence: 2.5-story random-coursed rough pinkish-buff granite house 1884, main block 50x38ft, rear (north) ell 38.5x28.5ft, shallow south gabled pavilion, cruciform plan, steep cross-gable asphalt roof.
Evidence: South 3-bay facade: central pavilion French doors, carved lintel (plain band modelled, no text), 2nd-story French doors with iron rail, attic window; flanking 6/6 sash + gable dormer each side; 2 dormers rear main, dormers both ell sides; 4/4 attic sash.
Evidence: Pairs of slender brick interior end chimneys at three gable ends; west 1-story porch (concave pyramidal copper roof, Adamesque piers), NE ell shed porch, masonry terrace/steps south. Photos ph-01 south, ph-03 doorway detail viewed.
Match: Stored top candidate 80d6eae2 (13.1m2, 2.4m) is a shed fragment, rejected. Chosen 8ac729f0 named 'The Richards Bed and Breakfast' score33.1 dist6.9m area351.5m2: Druidsdream was rehabilitated/operated as a B&B, cruciform outline and 50x38ft main + ell dimensions converge; identity assumptive, footprint oversize vs documented ~278m2 (porch/terrace merged).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -15 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys
from pathlib import Path
REF="89000940"; NAME="Druidsdream"; GERS="8ac729f0-7151-495e-9bf4-1295f13b73f6"
ANG=-15; EAVE=7.2; TOTAL=10.9
WALL=[0.74, 0.62, 0.53]; ROOF=[0.30, 0.29, 0.28]; ACCENT=[0.30, 0.32, 0.34]  # pinkish-buff granite / asphalt / sash glass; brick chimneys below
TEXTURE="stone"
ANCHOR=(-71.46241174, 41.4171729)
FOOTPRINTS=[
 {'gersId': '8ac729f0-7151-495e-9bf4-1295f13b73f6', 'version': 3, 'outline': [[-71.4623917, 41.4171379], [-71.4623689, 41.4172], [-71.4623151, 41.4171888], [-71.4622944, 41.4172452], [-71.4623503, 41.4172567], [-71.4623557, 41.4172419], [-71.4624656, 41.4172646], [-71.4625037, 41.417161], [-71.4625482, 41.4171702], [-71.4625893, 41.4170584], [-71.4623996, 41.4170191], [-71.4623584, 41.417131], [-71.4623917, 41.4171379]]},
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

PTS=footprint_from_wkb("0103000000010000000d000000475c5bd397dd51c0083653c664b54440000cba7397dd51c013f241cf66b544409bbc129296dd51c0f5204e7166b54440ef47403b96dd51c0dd346c4a68b54440ee72b62597dd51c0b944e4aa68b54440a1a75c3c97dd51c0ad82bd2e68b544409ae1500999dd51c0a76329ed68b54440db711ea999dd51c055151a8865b54440b7f4c3639add51c0d2ee46d565b54440b1be26109bdd51c0d4426e2b62b54440beeb7df497dd51c05727c2e160b54440fac1af4797dd51c0ea92718c64b54440475c5bd397dd51c0083653c664b54440",-71.46241174,41.4171729)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-7.6,7.6,-5.8,5.8,0,7.2); s.roof_gable(-7.6,7.6,-5.8,5.8,7.2,10.9,axis="u")
    s.walls(-4.3,4.3,3.0,14.5,0,6.2); s.roof_gable(-4.3,4.3,3.0,14.5,6.2,9.0,axis="v")  # stage-7: rear ell roof subordinated below main 7.2/10.9
    s.walls(-2.0,2.0,-7.3,-5.8,0,7.2); s.roof_gable(-2.0,2.0,-7.3,-5.8,7.2,10.4,axis="v")
    s.box(-4.0,4.0,-8.6,-7.3,0,0.5,mat="trim")
    # stage-2 identity/openings
    for u in (-5.0,5.0):
        s.win(((-7.6,-5.8),(7.6,-5.8)),(u+7.6)/15.2,1.05,1.1,3.2); s.win(((-7.6,-5.8),(7.6,-5.8)),(u+7.6)/15.2,1.05,4.2,6.4)
        s.dormer(u,-4.7,"S",7.35,w=1.15,h=1.5,depth=1.5)
    s.win(((-2.0,-7.3),(2.0,-7.3)),0.5,1.8,0.5,3.1,"door"); s.win(((-2.0,-7.3),(2.0,-7.3)),0.5,1.25,4.1,6.4)
    s.win(((-2.0,-7.3),(2.0,-7.3)),0.5,0.85,7.8,9.5)
    for u in (-5.5,5.5): s.dormer(u,4.7,"N",7.35,w=1.1,h=1.45,depth=1.45)
    for v in (7.5,11.5):
        s.dormer(4.3,v,"E",6.35,w=1.05,h=1.3,depth=1.4); s.dormer(-4.3,v,"W",6.35,w=1.05,h=1.3,depth=1.4)
        s.win(((4.3,3.0),(4.3,14.5)),(v-3.0)/11.5,0.95,1.1,3.1); s.win(((-4.3,14.5),(-4.3,3.0)),(14.5-v)/11.5,0.95,3.9,5.7)
    for u in (-7.2,7.2):
        for v in (-0.85,0.85): s.chimney(u,v,9.6,12.0,w=0.62,mat="trim")
    for u in (-0.85,0.85): s.chimney(u,14.1,8.0,10.0,w=0.62,mat="trim")
    s.pyramid(-8.4,-1.5,1.05,1.95,3.1,4.35,mat="accent")  # stage-9: patina-copper porch roof (documented copper), legible vs asphalt
    for v in (-3.0,-1.5,0.0): s.box(-9.18,-8.82,v-0.18,v+0.18,0.3,3.1,mat="trim")  # Adamesque piers
    s.box(-9.2,-7.6,-3.2,0.2,0,0.32,mat="trim")
    s.win(((-7.6,5.8),(-7.6,-5.8)),0.72,1.15,0.35,2.9,"door")
    for v in (-3.4,1.8):
        s.win(((7.6,-5.8),(7.6,5.8)),(v+5.8)/11.6,1.05,1.1,3.2); s.win(((7.6,-5.8),(7.6,5.8)),(v+5.8)/11.6,1.05,4.2,6.4)
        s.win(((-7.6,5.8),(-7.6,-5.8)),(5.8-v)/11.6,1.05,4.2,6.4)
    s.box(4.3,6.0,11.8,14.5,2.7,3.0,mat="roof"); s.column(5.8,12.1,0,2.7,r=0.12); s.column(5.8,14.2,0,2.7,r=0.12)
    # stage-3 materials/refinement
    s.band(-7.6,7.6,-5.8,5.8,6.9,7.25,mat="trim",off=0.1); s.band(-4.3,4.3,3.0,14.5,5.95,6.25,mat="trim",off=0.09)
    s.band(-7.6,7.6,-5.8,5.8,0,0.6,mat="trim",off=0.07)  # stone watertable, red base removed
    s.box(-1.25,1.25,-7.42,-7.28,3.25,3.65,mat="trim")
    s.rail(((-0.85,-7.42),(0.85,-7.42)),4.05,5.15,n=7)
    s.steps(((-2.0,-8.6),(2.0,-8.6)),0.5,w=2.4,top=0.5,n=3)
    # stage-9: random-coursed granite read as geometry -- thin shadow course
    # lines proud of the wall but behind opening trim (Section 7: random-course
    # ashlar, tooled/scored joints); texture alone renders flat in painter view
    for _h in [0.85+0.55*i for i in range(12)]:
        s.band(-7.6,7.6,-5.8,5.8,_h,_h+0.045,mat="roof",off=0.02)
    for _h in [0.85+0.55*i for i in range(10)]:
        s.band(-4.3,4.3,3.0,14.5,_h,_h+0.045,mat="roof",off=0.02)
    for _h in [0.85+0.55*i for i in range(12)]:
        s.band(-2.0,2.0,-7.3,-5.8,_h,_h+0.045,mat="roof",off=0.02)
    # inscribed stone above west porch ('J.P.H. 1884', plain panel, no text)
    s.box(-7.78,-7.6,-2.25,-0.75,4.55,5.25,mat="trim")
    s.box(-7.84,-7.78,-2.05,-0.95,4.72,5.08,mat="accent")
    # carved-lintel inset panel on pavilion (plain, no text modelled)
    s.box(-1.05,1.05,-7.46,-7.42,3.33,3.57,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 10.9m from nomination stories/form and photos; Overture height 7.858884811401367 treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
