#!/usr/bin/env python3
"""Covell, William King, III, House (72000027), Newport, Newport County, RI.
Evidence: Nomination: 1870 Fehmer & Emerson Villa Edna, 'two-and-one-half-story house, capped by an angular mansard roof flaring at the eaves, rests on a granite and brick foundation. Light strips of horizontal and vertical boarding... against the clapboarded walls' stick style; cubical main block broken by 'off-center, projecting, low mansard-roofed entrance tower' entrance in side of tower; 'wide, one-story piazza with a slightly pitched roof extends around three sides'; fenestration single/grouped large panes; 'bracketed dormers above the street facade which are provided with wooden railed balconies reminiscent of Swiss chalets'; basement full story at rear. Photo 1: elevated piazza Y-bracket posts/railing, mansard dormers, tower dormer balcony right, grouped windows. Main block inset within 20x23m footprint incl piazza.
Match: Chosen ead04efb v3 score 40.0 point-in-footprint, area 376.6m2, 20.2x22.5m incl piazza; main block inset, footprint too-big for main block alone.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: angular flaring mansard with flat deck replaces hip read; entrance tower detailed (projecting bay, side entrance, stick strips, enlarged balcony dormer); piazza Y-brackets on three sides and stick-style strips on all facades; black chimney replaced by brick. No GERS/footprint/anchor change.
Stage-5 judge fix: angular flaring mansard with flat deck replaces hip read; entrance tower detailed (projecting bay, side entrance, stick strips, enlarged balcony dormer); piazza Y-brackets on three sides and stick-style strips on all facades; black chimney replaced by brick. No GERS/footprint/anchor change.
Stage-5 judge fix: angular flaring mansard with flat deck replaces hip read; entrance tower detailed (projecting bay, side entrance, stick strips, enlarged balcony dormer); piazza Y-brackets on three sides and stick-style strips on all facades; black chimney replaced by brick. No GERS/footprint/anchor change.
Stage-9: piazza Y-brackets single tier only (second dangling tier removed), arms shorter/thicker/proud in brown accent so they read as brackets not shards; piazza roof raised and depth cut to 1.9m, deck thinned, so the ground floor behind the columns is visible; mansard deck tiled with edge rim only, no triangular deck plane. No GERS/footprint/anchor change.
Stage-7: true angular mansard (two-slope profile: steep flared lower slope + shallow upper slope to flat deck with rim, eave cornice lip) instead of hip read, on main block and tower; piazza depth cut 2.8->2.2m, Y-bracket posts enlarged/thickened with a second Y tier below the deck so brackets read; basement band toned/flush. No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="72000027"; NAME="Covell, William King, III, House"; GERS="ead04efb-c400-4aff-b3b8-06ae0dcc3ad6"
ANG=5; EAVE=8.6; TOTAL=12.9
WALL=[0.90,0.86,0.78]; ROOF=[0.26,0.27,0.30]; ACCENT=[0.48,0.34,0.28]; TRIM=[0.91,0.87,0.79]; TEXTURE="clapboard"
ANCHOR=(-71.32125550, 41.49412777)
FOOTPRINTS=[
 {'gersId': 'ead04efb-c400-4aff-b3b8-06ae0dcc3ad6', 'version': 3, 'outline': [[-71.3211586, 41.4942297], [-71.3213764, 41.4942141], [-71.3213524, 41.4940259], [-71.3211346, 41.4940414], [-71.3211586, 41.4942297]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000500000011f5ccdc8dd451c01f1b37eb42bf444033ed516e91d451c06d5c5a6842bf44406e1fa80991d451c040f09d3d3cbf44404c2723788dd451c05eefa3bf3cbf444011f5ccdc8dd451c01f1b37eb42bf4440",-71.32125550,41.49412777)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    import math as _m
    def mansard(u0,u1,v0,v1,h0,h1,inset,mat="roof",flare=0.0):
        # decked/angular mansard: steep panelized slopes to a flat deck (not a hip)
        prof=[(h0,-flare),(h0+0.55*(h1-h0),inset*0.42),(h1,inset)] if flare else [(h0,0.0),(h1,inset)]
        for (ha,ia),(hb,ib) in zip(prof,prof[1:]):
            A=[(u0+ia,v0+ia),(u1-ia,v0+ia),(u1-ia,v1-ia),(u0+ia,v1-ia)]
            B=[(u0+ib,v0+ib),(u1-ib,v0+ib),(u1-ib,v1-ib),(u0+ib,v1-ib)]
            for k in range(4):
                p,q=A[k],A[(k+1)%4]; r,t=B[(k+1)%4],B[k]
                n=max(1,int(_m.hypot(q[0]-p[0],q[1]-p[1])/1.1))
                for i in range(n):
                    f0,f1=i/n,(i+1)/n
                    s.B.roof_quad(mat,(s.T(p[0]+(q[0]-p[0])*f0,p[1]+(q[1]-p[1])*f0),ha),
                        (s.T(p[0]+(q[0]-p[0])*f1,p[1]+(q[1]-p[1])*f1),ha),
                        (s.T(r[0]+(t[0]-r[0])*(1-f1),r[1]+(t[1]-r[1])*(1-f1)),hb),
                        (s.T(r[0]+(t[0]-r[0])*(1-f0),r[1]+(t[1]-r[1])*(1-f0)),hb))
        s.box(u0+inset,u1-inset,v0+inset,v1-inset,h1-0.09,h1,mat=mat)  # flat deck
    def polyface(seg,t,width,outline,mat,off=0.10):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,width,outline,mat,off)

    def dormer2(u,v,face,hb,w=1.3,h=1.6,depth=1.4,mat="roof"):
        if face in "SN":
            sgn=1 if face=="S" else -1; v1=v+sgn*depth
            s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),hb,hb+h,sides="EW"+("S" if face=="S" else "N"))
            s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),hb+h,hb+h+w*0.55,axis="v",over=0.12)
            seg=((u-w/2,v),(u+w/2,v))
        else:
            sgn=1 if face=="W" else -1; u1=u+sgn*depth
            s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,hb,hb+h,sides="NS"+("W" if face=="W" else "E"))
            s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,hb+h,hb+h+w*0.55,axis="u",over=0.12)
            seg=((u,v-w/2),(u,v+w/2))
        s.win(seg,0.5,w*0.62,hb+0.25,hb+h-0.15,mat=mat)
    def door2(seg,t,w,h0,h1,mat="roof"):
        polyface(seg,t,w+0.2,[(-.5,h0-0.04),(.5,h0-0.04),(.5,h1+0.08),(-.5,h1+0.08)],"trim",off=0.07)
        polyface(seg,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off=0.11)
        polyface(seg,t,0.08,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",off=0.14)

    # stage-7: TRUE mansard (steep flared lower + shallow upper + flat deck
    # rim, not a hip), piazza slimmer, Y-brackets read (two tiers).
    def mansard2(u0,u1,v0,v1,h0,h1,inset,flare=0.4):
        # two-slope angular mansard: near-vertical flared lower slope to
        # 62% height, then shallow slope to a flat deck with trim rim
        prof=[(h0,-flare),(h0+0.62*(h1-h0),inset*0.80),(h1,inset)]
        for (ha,ia),(hb,ib) in zip(prof,prof[1:]):
            A=[(u0+ia,v0+ia),(u1-ia,v0+ia),(u1-ia,v1-ia),(u0+ia,v1-ia)]
            B=[(u0+ib,v0+ib),(u1-ib,v0+ib),(u1-ib,v1-ib),(u0+ib,v1-ib)]
            for k in range(4):
                p,q=A[k],A[(k+1)%4]; r,t=B[(k+1)%4],B[k]
                n=max(1,int(_m.hypot(q[0]-p[0],q[1]-p[1])/1.1))
                for i in range(n):
                    f0,f1=i/n,(i+1)/n
                    s.B.roof_quad("roof",(s.T(p[0]+(q[0]-p[0])*f0,p[1]+(q[1]-p[1])*f0),ha),
                        (s.T(p[0]+(q[0]-p[0])*f1,p[1]+(q[1]-p[1])*f1),ha),
                        (s.T(r[0]+(t[0]-r[0])*(1-f1),r[1]+(t[1]-r[1])*(1-f1)),hb),
                        (s.T(r[0]+(t[0]-r[0])*(1-f0),r[1]+(t[1]-r[1])*(1-f0)),hb))
        # flat deck tiled in small quads + rim as edge strips only (no
        # overlapping slabs = no triangular deck plane)
        _du,_dv=u1-u0-2*inset,v1-v0-2*inset
        _nu,_nv=max(1,int(_du/0.7)),max(1,int(_dv/0.7))
        for _i in range(_nu):
            for _j in range(_nv):
                _a=u0+inset+_du*_i/_nu; _b=u0+inset+_du*(_i+1)/_nu
                _c=v0+inset+_dv*_j/_nv; _d=v0+inset+_dv*(_j+1)/_nv
                s.B.roof_quad("roof",(s.T(_a,_c),h1),(s.T(_b,_c),h1),(s.T(_b,_d),h1),(s.T(_a,_d),h1))
        s.box(u0+inset-0.14,u1-inset+0.14,v0+inset-0.14,v0+inset+0.02,h1-0.18,h1,mat="trim")
        s.box(u0+inset-0.14,u1-inset+0.14,v1-inset-0.02,v1-inset+0.14,h1-0.18,h1,mat="trim")
        s.box(u0+inset-0.14,u0+inset+0.02,v0+inset,v1-inset,h1-0.18,h1,mat="trim")
        s.box(u1-inset-0.02,u1-inset+0.14,v0+inset,v1-inset,h1-0.18,h1,mat="trim")
    s.walls(-6.5,6.5,-6.5,6.5,0,8.6)
    s.band(-6.5,6.5,-6.5,6.5,8.28,8.62,mat="trim",off=0.30)  # flared eave cornice lip
    mansard2(-6.5,6.5,-6.5,6.5,8.6,12.2,2.9,flare=0.45)
    s.walls(6.5,9.3,1.5,6.0,0,9.6)  # off-centre entrance tower
    s.band(6.5,9.3,1.5,6.0,9.32,9.62,mat="trim",off=0.26)
    mansard2(6.5,9.3,1.5,6.0,9.6,11.7,1.15,flare=0.32)
    # piazza three sides, depth 2.2m (was 2.8): deck, shed roofs, rails
    s.box(-8.4,6.5,-8.4,-6.5,2.82,3.0,mat="accent"); s.box(-8.4,-6.5,-6.5,6.5,2.82,3.0,mat="accent")
    s.box(-8.4,6.5,6.5,8.4,2.82,3.0,mat="accent")
    s.roof_shed_v(-8.55,6.6,-8.6,-6.35,6.05,6.6); s.roof_shed_v(-8.55,6.6,6.35,8.6,6.6,6.05)
    s.roof_shed_u(-8.6,-6.35,-8.55,8.55,6.05,6.6)
    def ypost(seg,t,zb=5.05,zt=6.05):
        # single-tier Y bracket: short thick brown arms + stem, proud of
        # the column line, spanning 1.1m -- legible, not dangling shards
        for sgn in (-1,1):
            polyface(seg,t,1.1,[(sgn*0.5,zt),(sgn*0.28,zt),(sgn*0.02,zb+0.18),(sgn*0.20,zb)],"accent",off=0.17)
        polyface(seg,t,1.1,[(-0.10,zb-0.55),(0.10,zb-0.55),(0.10,zt),(-0.10,zt)],"accent",off=0.17)
    for v in range(-8,9,4):
        s.column(-8.18,v,3.0,6.05,r=0.12); ypost(((-8.18,-8.4),(-8.18,8.4)),(v+8.4)/16.8)
        s.column(-8.18,v,0.35,2.82,r=0.11)
    for u in range(-8,7,4):
        for vv in (-8.18,8.18):
            s.column(u,vv,3.0,6.05,r=0.12); s.column(u,vv,0.35,2.82,r=0.11)
        ypost(((-8.4,-8.18),(6.5,-8.18)),(u+8.4)/14.9); ypost(((6.5,8.18),(-8.4,8.18)),(6.5-u)/14.9)
    s.rail(((-8.25,-8.25),(-8.25,8.25)),3.0,3.9,n=18); s.rail(((-8.25,-8.25),(6.4,-8.25)),3.0,3.9,n=16)
    s.rail(((-8.25,8.25),(6.4,8.25)),3.0,3.9,n=16)
    for v in (-4.5,-1.5,4.8):
        s.win(((6.5,-6.5),(6.5,6.5)),(v+6.5)/13,1.25,3.6,6.0,mat="roof")
        s.win(((6.5,-6.5),(6.5,6.5)),(v+6.5)/13,1.25,6.7,8.3,mat="roof")
    s.prism([(9.3,2.3),(10.15,3.0),(10.15,4.6),(9.3,5.3)],3.4,8.9,mat="wall",cap="roof")
    for v in (3.35,4.25): s.win(((10.15,2.3),(10.15,5.3)),(v-2.3)/3.0,0.72,4.2,6.1,mat="roof"); s.win(((10.15,2.3),(10.15,5.3)),(v-2.3)/3.0,0.72,6.8,8.5,mat="roof")
    door2(((9.3,1.5),(6.5,1.5)),0.5,1.5,3.0,5.6)
    s.brackets(((9.2,1.32),(6.6,1.32)),5.75,n=4); s.steps(((9.3,1.5),(6.5,1.5)),0.5,w=1.9,top=3.0,n=5)
    s.win(((6.5,6.0),(9.3,6.0)),0.5,1.15,6.7,8.5,mat="roof")
    for v in (-4.2,-0.6,3.0):  # dormers in steep mansard slope, balconies
        dormer2(6.38,v,"E",8.85,w=1.5,h=1.85,depth=1.7,mat="roof")
        s.box(6.55,7.5,v-0.82,v+0.82,8.95,9.1,mat="trim")
        s.rail(((7.45,v-0.82),(7.45,v+0.82)),9.1,9.85,n=6)
        s.brackets(((6.6,v-0.8),(6.6,v+0.8)),8.95,n=3)
    dormer2(9.12,3.75,"E",9.85,w=1.8,h=1.95,depth=1.6,mat="roof")
    s.box(9.35,10.3,2.88,4.62,9.95,10.1,mat="trim"); s.rail(((10.25,2.92),(10.25,4.58)),10.1,10.85,n=6)
    for v in (-4,0,4):
        s.win(((-6.5,6.5),(-6.5,-6.5)),(6.5-v)/13,1.5,3.6,6.0,mat="roof")
        s.win(((-6.5,6.5),(-6.5,-6.5)),(6.5-v)/13,1.25,6.7,8.3,mat="roof")
        s.win(((-6.5,-6.5),(-6.5,6.5)),(v+6.5)/13,1.0,0.7,2.3,mat="roof")
    for u in (-4,0,4):
        s.win(((6.5,-6.5),(-6.5,-6.5)),(6.5-u)/13,1.25,3.6,6.0,mat="roof")
        s.win(((-6.5,6.5),(6.5,6.5)),(u+6.5)/13,1.25,3.6,6.0,mat="roof")
        s.win(((6.5,-6.5),(-6.5,-6.5)),(6.5-u)/13,1.25,6.7,8.3,mat="roof")
        s.win(((-6.5,6.5),(6.5,6.5)),(u+6.5)/13,1.25,6.7,8.3,mat="roof")
    s.band(-6.5,6.5,-6.5,6.5,0,0.9,mat="accent",off=0.06)  # granite/brick foundation, toned
    for zz in (3.35,6.35):
        s.band(-6.5,6.5,-6.5,6.5,zz,zz+0.2,mat="trim",off=0.09)
        s.band(6.5,9.3,1.5,6.0,zz,zz+0.2,mat="trim",off=0.09)
    for u in (-6.5,-3.25,0,3.25,6.5):
        s.box(u-0.09,u+0.09,-6.62,-6.5,2.6,8.6,mat="trim"); s.box(u-0.09,u+0.09,6.5,6.62,2.6,8.6,mat="trim")
    for v in (-6.5,-3.25,0,3.25,6.5): s.box(-6.62,-6.5,v-0.09,v+0.09,2.6,8.6,mat="trim")
    for v in (1.5,3.75,6.0): s.box(9.3,9.42,v-0.09,v+0.09,2.6,9.6,mat="trim")
    s.chimney(-3,3.6,11.2,12.9,w=0.9,mat="accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, angular flaring mansard deck 12.2m, brick chimney 12.9m. Glazing=roof slot.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=9,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; dd=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in dd["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(dd,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
