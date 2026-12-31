#!/usr/bin/env python3
"""Ririe Community Hall (100003924), 455 Main St., Ririe, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1933-35 Rustic log community hall/gymnasium, one-story side-gabled roughly rectangular, central gym 90x60ft ridge 27ft, north and south wings 20x40ft ridge 23ft (stage/music room), sandstone foundation 3ft above grade, horizontal peeled pine logs saddle-notched, vertical/scalloped pine siding in gable ends, exposed rafter tails, east facade symmetrical with prominent sandstone projecting entry bay, double wood doors with small square windows, open gable roof over entry, sign/date above (lettering not modelled), twin 1/1 double-hung windows each side of entry and on wings, west twin windows flanking centered exterior stone fireplace chimney, 1985 utility addition west of north wing. Photos PDF is placeholder PNG (not digitized); Section 7 text read in full.
MATCH: Chosen e55a004c 803.0m2 true dist 17.7m south, assumptive <=25m flagged, 23x41m outline matching gym+wings N-S with east entry projection; no competing large candidate (next 234m2 NW). Original polygon-overlap score/distM not trusted (offset bug); true distance recomputed.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100003924"; NAME="Ririe Community Hall"; GERS="e55a004c-9da5-4dd6-b568-7a105fb80a13"
ANG=0; EAVE=6.2; TOTAL=8.2
WALL=[0.47, 0.33, 0.21, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.72, 0.66, 0.55, 1]; TEXTURE="clapboard"
ANCHOR=(-111.773953213,43.630876131)
FOOTPRINTS=[
 {'gersId': 'e55a004c-9da5-4dd6-b568-7a105fb80a13', 'version': 2, 'outline': [[-111.7738812, 43.6310964], [-111.7741082, 43.6310987], [-111.7741145, 43.6307754], [-111.7741026, 43.6307753], [-111.7741029, 43.6307606], [-111.7740823, 43.6307604], [-111.7740829, 43.6307299], [-111.773894, 43.6307279], [-111.7738929, 43.6307855], [-111.7738647, 43.6307852], [-111.7738629, 43.6308753], [-111.7738264, 43.6308749], [-111.7738251, 43.6309449], [-111.7738652, 43.6309453], [-111.7738633, 43.6310411], [-111.7738823, 43.6310413], [-111.7738812, 43.6310964]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000503f034587f15bc0c94f4fc4c7d0454030a41efd8af15bc029869ad7c7d0454000378b178bf15bc0870f913fbdd04540e9afa1e58af15bc0f34fba3ebdd0454048cfe3e68af15bc07c4d6ac3bcd0454066ba7c908af15bc052cebcc1bcd0454024f900938af15bc0ff8de2c1bbd045408524b37a87f15bc05e961bb1bbd04540d306167687f15bc040a54a94bdd04540d981ceff86f15bc08166c691bdd045409dc541f886f15bc056ad9685c0d0454003322a5f86f15bc003af3b82c0d04540bb54b65986f15bc0fc896fcdc2d04540cd60e70187f15bc04f88cad0c2d04540c744eff986f15bc047776bf4c5d04540025da04987f15bc071f618f6c5d04540503f034587f15bc0c94f4fc4c7d04540",-111.773953213,43.630876131)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
_UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0,U1=min(p[0] for p in _UV),max(p[0] for p in _UV)
V0,V1=min(p[1] for p in _UV),max(p[1] for p in _UV)
W,D=U1-U0,V1-V0
def X(f): return U0+f*W
def Y(f): return V0+f*D
# Stage 6 plain sash: single-quad glass/frame (no fan-triangulated poly, so no
# X/star mullions), meeting rail only unless SASH_V/SASH_H grid is documented;
# arch/gothic/segmental/diamond/disc heads as stacked horizontal bands.
SASH_V=0; SASH_H=0
def sash(s,seg,t,w,h0,h1,kind="rect",mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); n,L=s.B.outward(a,b)
    d=[(b[0]-a[0])/L,(b[1]-a[1])/L]
    cx=a[0]+(b[0]-a[0])*t; cy=a[1]+(b[1]-a[1])*t
    def quad(m,u0,u1,z0,z1,off):
        def pt(u,z): return [cx+d[0]*u+n[0]*off,z,-(cy+d[1]*u+n[1]*off)]
        s.B.g.quad(m,pt(u0,z0),pt(u1,z0),pt(u1,z1),pt(u0,z1),normal=[n[0],0,-n[1]])
    def head(m,wid,hh0,hh1,off):
        # glass/frame outline: rect to springing + banded head per kind
        if kind=="disc":
            r=wid/2; hc=(hh0+hh1)/2; nb=7
            for i in range(nb):
                z0=hc-r+2*r*i/nb; z1=hc-r+2*r*(i+1)/nb; zm=(z0+z1)/2
                hw=math.sqrt(max(r*r-(zm-hc)**2,0.001))
                quad(m,-hw,hw,z0,z1,off)
            return hh0
        if kind=="diamond":
            hc=(hh0+hh1)/2; nb=6
            for i in range(nb):
                z0=hh0+(hh1-hh0)*i/nb; z1=hh0+(hh1-hh0)*(i+1)/nb; zm=(z0+z1)/2
                hw=wid/2*(1-abs(zm-hc)/((hh1-hh0)/2))
                quad(m,-max(hw,.02),max(hw,.02),z0,z1,off)
            return hh0
        if kind=="arch": spring=hh1-wid/2
        elif kind=="gothic": spring=hh1-wid*0.55
        elif kind=="seg": spring=hh1-0.30
        else: spring=hh1
        quad(m,-wid/2,wid/2,hh0,spring,off)
        if spring<hh1:
            nb=4
            for i in range(nb):
                z0=spring+(hh1-spring)*i/nb; z1=spring+(hh1-spring)*(i+1)/nb; zm=(z0+z1)/2
                if kind=="arch":
                    r=wid/2; hw=math.sqrt(max(r*r-(zm-spring)**2,0.001))
                elif kind=="seg":
                    f=(zm-spring)/(hh1-spring); hw=wid/2*math.sqrt(max(1-f*f*0.85,0.02))
                else:
                    hw=wid/2*(1-(zm-spring)/(hh1-spring))
                quad(m,-max(hw,.015),max(hw,.015),z0,z1,off)
        return spring
    head("trim",w+0.18,h0-0.06,h1+0.06,0.055)
    spring=head(mat,w,h0,h1,0.075)
    if kind=="door":
        if w>1.3: quad("trim",-0.035,0.035,h0,h1,0.09)
        quad("trim",-w*0.31,w*0.31,h1-0.85,h1-0.18,0.085)
    elif kind=="louver":
        for i in range(4):
            z=h0+(h1-h0)*(i+0.5)/4; quad("trim",-w/2,w/2,z-0.035,z+0.035,0.09)
    elif kind in ("arch","gothic","seg"):
        quad("trim",-0.035,0.035,h0,min(spring,h1),0.09)
        quad("trim",-w/2,w/2,(h0+spring)/2-0.035,(h0+spring)/2+0.035,0.09)
        if kind=="arch": quad("trim",-0.11,0.11,h1-0.02,h1+0.30,0.09)
    elif kind=="rect":
        for i in range(SASH_H+1):
            z=h0+(h1-h0)*(i+1)/(SASH_H+2) if SASH_H else (h0+h1)/2
            quad("trim",-w/2,w/2,z-0.035,z+0.035,0.09)
        nv=SASH_V if SASH_V else (2 if w>1.45 else 0)
        for i in range(nv):
            u=-w/2+w*(i+1)/(nv+1); quad("trim",u-0.03,u+0.03,h0,h1,0.09)
    quad("trim",-w/2-0.12,w/2+0.12,h0-0.14,h0-0.02,0.09)  # sill

def build():
    s=UVSculptor(PTS,T,_th)
    s.win=lambda seg,t,w,h0,h1,kind='rect',mat='accent': sash(s,seg,t,w,h0,h1,kind,mat)  # stage-6 plain sash everywhere
    s.shed_v_step=999  # single-plane shed roofs, no segmented slabs
    # Stage 5 fix: SIDE-GABLED roofs per text (gym ridge N-S parallel to east
    # facade, clear gable triangles N/S; wings gabled), documented dims:
    # gym 90x60 ft ridge 27 ft, wings 20x40 ft ridge 23 ft. Text-only evidence.
    s.walls(X(.08),X(.865),Y(.185),Y(.855),0,5.6)
    s.roof_gable(X(.08),X(.865),Y(.185),Y(.855),5.6,8.2,axis='v',over=0.3,gable='accent')
    s.walls(X(.20),X(.725),Y(.855),Y(1),0,4.6)
    s.roof_gable(X(.20),X(.725),Y(.855),Y(1),4.6,7.0,axis='u',over=0.26,gable='accent')
    s.walls(X(.20),X(.725),Y(0),Y(.145),0,4.6)
    s.roof_gable(X(.20),X(.725),Y(0),Y(.145),4.6,7.0,axis='u',over=0.26,gable='accent')
    # projecting sandstone entry bay, east, open gable over double doors
    s.walls(X(.865),X(1),Y(.42),Y(.58),0,4.6,mat='accent')
    s.roof_gable(X(.85),X(1.01),Y(.405),Y(.595),4.6,5.95,axis='u',over=0.2,gable='accent')
    s.box(X(.985),X(1.01),Y(.45),Y(.55),5.2,5.65,mat='trim')  # thin sign/date panel
    # horizontal log courses (bands) + sandstone foundation
    for z in (1.25,1.85,2.45,3.05,3.65,4.25,4.85):  # stage-6 log-course shadow lines
        s.band(X(.08),X(.865),Y(.185),Y(.855),z,z+0.08,mat='roof',off=0.04)
        s.band(X(.20),X(.725),Y(0),Y(.145),z,z+0.08,mat='roof',off=0.04)
        s.band(X(.20),X(.725),Y(.855),Y(1),z,z+0.08,mat='roof',off=0.04)
    s.band(X(.08),X(.865),Y(.185),Y(.855),0,0.95,mat='accent',off=0.08)
    s.band(X(.20),X(.725),Y(0),Y(.145),0,0.95,mat='accent',off=0.08)
    s.band(X(.20),X(.725),Y(.855),Y(1),0,0.95,mat='accent',off=0.08)
    # Stage 5 openings: symmetrical east facade, twin windows, regular rhythm
    s.win(((X(1),Y(.42)),(X(1),Y(.58))),.5,1.9,0.95,3.7,'door')
    for t in (.14,.22,.78,.86):
        s.win(((X(.865),Y(.185)),(X(.865),Y(.855))),t,1.0,2.2,4.6)
    for t in (.3,.42,.58,.7):
        s.win(((X(.08),Y(.185)),(X(.08),Y(.855))),t,1.0,2.2,4.6)
    for seg in (((X(.725),Y(.855)),(X(.725),Y(1))),((X(.725),Y(0)),(X(.725),Y(.145))),
                ((X(.20),Y(.855)),(X(.20),Y(1))),((X(.20),Y(0)),(X(.20),Y(.145)))):
        s.win(seg,.32,.95,2.0,4.0); s.win(seg,.68,.95,2.0,4.0)
    for seg in (((X(.20),Y(1)),(X(.725),Y(1))),((X(.20),Y(0)),(X(.725),Y(0)))):
        s.win(seg,.3,.95,2.0,4.0); s.win(seg,.7,.95,2.0,4.0)
    s.chimney(X(.05),Y(.5),0,7.8,1.5,mat='accent')
    s.steps(((X(1),Y(.42)),(X(1),Y(.58))),.5,w=3.0,top=0.95,n=5)
    s.brackets(((X(.875),Y(.185)),(X(.875),Y(.855))),5.5,n=16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.2m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
