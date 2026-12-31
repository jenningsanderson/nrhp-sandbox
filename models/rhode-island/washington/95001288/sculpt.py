#!/usr/bin/env python3
"""Westerly Downtown Historic District (Boundary Increase) (95001288), Westerly, Washington County, RI.
Evidence: Boundary increase adds Westerly Fire Station (1927), 7 Union St: long flat-roofed brick structure, 2 levels, 6 bays long, corner office block with hose-drying tower, first level 5 truck bays with buttressed piers, panelled wooden truck-bay doors, iron strap hinges, original metal casement sash second level, exterior light fixtures. Photo ph-1 west facade viewed. District otherwise not modelled.
Match: Chosen stored candidate 6160b405 named 'Westerly Fire Department' score33.8 area641.5m2, the contributing building added by the boundary increase; top candidate 48bfbafe Westerly Transition Academy and 1461m2 fcbf086e rejected as other district buildings. Identity name-convergent, held for judge.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -21 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys
from pathlib import Path
REF="95001288"; NAME="Westerly Downtown Historic District (Boundary Increase)"; GERS="6160b405-0ce4-4ac4-8cb0-f04e448fc14e"
ANG=-21; EAVE=8.5; TOTAL=13.7  # stage-9: hose-tower upper stage raised
WALL=[0.44, 0.25, 0.21]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.20, 0.22, 0.25]  # dark brick / flat roof / panelled doors+casements
TEXTURE="brick"
ANCHOR=(-71.82988416, 41.37628147)
FOOTPRINTS=[
 {'gersId': '6160b405-0ce4-4ac4-8cb0-f04e448fc14e', 'version': 3, 'outline': [[-71.8296969, 41.3763559], [-71.8298812, 41.3764087], [-71.8298793, 41.3764125], [-71.8299381, 41.3764294], [-71.8299615, 41.3763834], [-71.8299572, 41.3763822], [-71.8300474, 41.376205], [-71.8300439, 41.376204], [-71.8300659, 41.3761607], [-71.8298334, 41.376094], [-71.8298084, 41.376143], [-71.8298139, 41.3761445], [-71.8297297, 41.3763098], [-71.8297215, 41.3763075], [-71.8296969, 41.3763559]]},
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

PTS=footprint_from_wkb("0103000000010000000f000000edc506c119f551c00d141d6e2cb044402d6409c61cf551c0063708292eb04440274811be1cf551c01ea7e8482eb04440154db1b41df551c05f20add62eb044401adcd6161ef551c0efe0cc542db044401ac5cd041ef551c0f5e5bb4a2db044404f48217f1ff551c0bccb457c27b04440a32f73701ff551c0ec4fe27327b044409681b9cc1ff551c02e45a80826b0444039888cfd1bf551c0651c23d923b044408dfcb0941bf551c046cf2d7425b044400a91c2ab1bf551c0ff08c38025b044404681994a1af551c0081566eb2ab0444070d234281af551c0a9de1ad82ab04440edc506c119f551c00d141d6e2cb04440",-71.82988416,41.37628147)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    # stage-1 massing
    s.walls(-9.0,9.0,-18.0,18.0,0,8.5)
    for i in range(9): s.box(-9.25,9.25,-18.25+36.5*i/9,-18.25+36.5*(i+1)/9,8.5,9.0,mat="roof")  # true flat roof, segmented parapet slab
    # stage-7: corner office/hose tower mirrored to documented end (ph-1 left),
    # within the same footprint; stepped brick parapet, thin coping, dark cap
    s.walls(-9.0,-3.5,11.5,18.0,0,11.6)
    # stage-9: upper hose-tower stage at full height (ph-1: louver stage
    # rises a full level above the main roof), stepped in from tower walls
    s.walls(-8.7,-3.9,12.1,17.7,11.6,13.4)
    s.box(-8.85,-3.75,11.95,17.85,13.4,13.58,mat="trim")  # thin stone coping, no oversize pale slab
    s.box(-8.6,-4.0,12.2,17.6,13.58,13.72,mat="roof")  # dark flat cap
    s.box(-9.7,-8.9,11.2,12.3,0,11.6,mat="wall"); s.box(-9.7,-8.9,16.9,18.0,0,11.6,mat="wall")  # tower corner piers
    s.box(-9.8,-8.8,11.1,12.4,8.5,8.95,mat="trim"); s.box(-9.8,-8.8,16.8,18.1,8.5,8.95,mat="trim")  # pier stone caps
    # stage-2 identity/openings
    for v in (7.5,2.0,-3.5,-9.0,-14.5):  # five truck bays, mirrored with tower
        s.win(((-9.0,-18.0),(-9.0,18.0)),(v+18.0)/36.0,2.6,5.55,7.85)  # stage-9: casements narrowed (was over-large/dark)
    for v in (10.2,4.75,-0.75,-6.25,-11.75,-17.2):
        s.box(-9.85,-8.95,v-0.55,v+0.55,0,8.5,mat="wall")
    s.win(((-9.0,-18.0),(-9.0,18.0)),(14.75+18.0)/36.0,1.35,0.25,3.35)  # office door, plain dark
    s.win(((-9.0,-18.0),(-9.0,18.0)),(14.75+18.0)/36.0,1.15,5.55,7.85)
    # stage-9: hose-tower louver in the raised upper stage (ph-1), tall dark
    # panel with pale slats + stone surround, legible at render scale
    s.box(-8.86,-8.7,13.82,15.68,11.72,13.28,mat="trim")  # stone surround
    s.box(-8.94,-8.86,14.0,15.5,11.88,13.14,mat="accent")  # dark louver panel
    for h in (12.06,12.32,12.58,12.84): s.box(-9.0,-8.94,14.08,15.42,h,h+0.12,mat="trim")  # pale slats
    for v in (-12.0,-4.0,4.0,12.0):
        s.win(((9.0,18.0),(9.0,-18.0)),(18.0-v)/36.0,2.6,5.55,7.85); s.win(((9.0,18.0),(9.0,-18.0)),(18.0-v)/36.0,2.2,1.2,3.8)
    for u in (-4.5,0,4.5): s.win(((-9.0,18.0),(9.0,18.0)),(u+9.0)/18.0,1.6,5.55,7.85)
    for u in (-4.5,0,4.5): s.win(((-9.0,-18.0),(9.0,-18.0)),(u+9.0)/18.0,1.6,5.55,7.85)
    # stage-3 materials/refinement
    s.band(-9.0,9.0,-18.0,18.0,8.18,8.55,mat="trim",off=0.11); s.band(-9.0,9.0,-18.0,18.0,4.62,4.95,mat="trim",off=0.08)
    s.band(-9.0,9.0,-18.0,18.0,0,0.65,mat="accent",off=0.07)
    for v in (10.2,4.75,-0.75,-6.25,-11.75,-17.2):
        s.box(-9.95,-8.85,v-0.68,v+0.68,8.5,8.95,mat="trim"); s.box(-9.95,-8.85,v-0.68,v+0.68,4.62,5.02,mat="trim")
    s.box(-9.16,-9.02,13.4,16.1,3.55,4.35,mat="trim")  # office sign panel (plain)
    for v in (7.5,2.0,-3.5,-9.0,-14.5):  # stage-7: panelled WOOD truck doors (ph-1), not shattered glass
        s.box(-9.24,-9.04,v-1.85,v+1.85,0.18,4.35,mat="accent")  # door slab
        s.box(-9.32,-9.24,v-0.09,v+0.09,0.18,4.35,mat="roof")  # centre stile
        for h in (1.15,2.15,3.15): s.box(-9.32,-9.24,v-1.85,v+1.85,h,h+0.16,mat="roof")  # panel rails
        for dv in (-0.95,0.95):
            for h in (2.45,3.45):
                s.box(-9.34,-9.26,v+dv-0.34,v+dv+0.34,h,h+0.55,mat="trim")  # small door lights, pale frames
                s.box(-9.38,-9.34,v+dv-0.24,v+dv+0.24,h+0.1,h+0.45,mat="accent")  # dark glazing
        s.box(-9.4,-8.95,v-2.0,v+2.0,4.35,4.68,mat="trim")  # stone lintel
        for dv in (-1.7,1.7):
            for h in (0.7,2.0,3.3): s.box(-9.36,-9.28,v+dv-0.28,v+dv+0.28,h,h+0.12,mat="trim")  # strap hinges
        s.box(-9.35,-9.05,v-0.16,v+0.16,4.78,5.1,mat="trim")  # light fixture
    # stage-9: metal-casement mullion grids (pale, proud of glazing) over bays
    for v in (7.5,2.0,-3.5,-9.0,-14.5):
        for dv in (-0.65,0.0,0.65): s.box(-9.22,-9.14,v+dv-0.035,v+dv+0.035,5.6,7.8,mat="trim")
        for h in (6.15,6.7,7.25): s.box(-9.22,-9.14,v-1.25,v+1.25,h,h+0.07,mat="trim")
    # brick shadow courses (geometry; brick texture alone renders flat)
    for _h in [1.1+0.62*i for i in range(12)]:
        s.band(-9.0,9.0,-18.0,18.0,_h,_h+0.04,mat="accent",off=0.015)
    for _h in (9.2,9.82,10.44,11.06):
        s.band(-9.0,-3.5,11.5,18.0,_h,_h+0.04,mat="accent",off=0.015)
    # stone coping strip at main roof edge breaks the flat roof slab (ph-1 caps)
    s.band(-9.0,9.0,-18.0,18.0,8.92,9.08,mat="trim",off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.5m/total 13.7m (stage-9 raised hose-tower upper stage with louver) from nomination stories/form and photos; Overture height 6.176321029663086 treated as ML estimate, not canonical.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
