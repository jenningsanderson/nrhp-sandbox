#!/usr/bin/env python3
"""Shiloh Church (71000026), Newport, Newport County, RI.
Evidence: Nomination: 'stands at the south-west corner of Mary and School Streets'; school house '40 ft. long and 28 ft. wide; a tower of eight ft. square, rising out of the body of the building at the east end, eight ft. above the roof'; 'two arched windows at the west end ... and three such windows on each side'; 'rectangular Georgian structure, gable-end to the street', fieldstone foundation, granite stoop, shingle/clapboard, stained glass in arched windows; 'short tower over the entrance has a boldly projecting classical cornice. Above it the octagonal cupola or belfry has open arches between slender, plain supports... concave umbrella roof with a turned, ball-capped finial'; 1884 annex on south side, greater height, 'adjoined parallel rectangle of two storeys carrying a third floor within a decked mansard roof with bracketted cornice', garrison overhang, central three-window angular bay/oriel at front second floor, paired dormer at mansard front. Photo 1 confirms all: white clapboard, east gable entrance with flanking arched windows and large arched window above, 3 arched north windows, mansard annex left/south.
Match: REASSIGNED from pool, provisional: top point-in-footprint candidate 8d6089af (score 90.0) REJECTED - it lies ~60m north of the named building; chosen f5792b4b v4 named 'Shiloh Church' (name-sim 1.00, score 25.0 in match file, area 96.2m2, 15.4x7.8m) whose centroid (-71.311904,41.488276) matches published exact location 41.488276,-71.311904 and the Mary/School corner in the nomination. Annex is a separate adjacent footprint immediately south (modelled in place, not the GERS footprint).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: annex rebuilt as subordinate decked mansard (steep slopes, flat deck, bracketted cornice, garrison overhang, enlarged paired dormers); belfry arches open between slender supports with recessed louvred core and concave umbrella roof profile; church plan reconciled to documented 40x28 ft; invented door plaque and black chimney removed. No GERS/footprint/anchor change.
Stage-5 judge fix: annex rebuilt as subordinate decked mansard (steep slopes, flat deck, bracketted cornice, garrison overhang, enlarged paired dormers); belfry arches open between slender supports with recessed louvred core and concave umbrella roof profile; church plan reconciled to documented 40x28 ft; invented door plaque and black chimney removed. No GERS/footprint/anchor change.
Stage-5 judge fix: annex rebuilt as subordinate decked mansard (steep slopes, flat deck, bracketted cornice, garrison overhang, enlarged paired dormers); belfry arches open between slender supports with recessed louvred core and concave umbrella roof profile; church plan reconciled to documented 40x28 ft; invented door plaque and black chimney removed. No GERS/footprint/anchor change.
Stage-9: annex further shrunk/lowered (7.2x4.45m plan, deck 7.05m below church ridge 7.2m, east face set back 3.2m, south face pulled in) so it is subordinate from south/west too, west face fenestrated; mansard deck tiled in small roof quads with no overlapping rim slab, so no intersecting triangular deck planes. No GERS/footprint/anchor change.
Stage-7: annex shrunk/set back/lowered so it is subordinate to the church (8.0x5.2m plan, deck 7.55m vs church ridge 7.2m/belfry 11.8m), deck rim + bracketted cornice bands read, paired east dormers enlarged/coherent with dark glazing. No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="71000026"; NAME="Shiloh Church"; GERS="f5792b4b-5213-4a5a-b171-5b68b2aa8828"
ANG=-3; EAVE=4.8; TOTAL=11.8
WALL=[0.94,0.93,0.89]; ROOF=[0.30,0.30,0.32]; ACCENT=[0.13,0.15,0.18]; TRIM=[0.86,0.84,0.79]; TEXTURE="clapboard"
ANCHOR=(-71.31194384, 41.48827611)
FOOTPRINTS=[
 {'gersId': 'f5792b4b-5213-4a5a-b171-5b68b2aa8828', 'version': 4, 'outline': [[-71.3118148, 41.4883018], [-71.3119763, 41.4883109], [-71.3119782, 41.4882922], [-71.3119966, 41.4882933], [-71.3119999, 41.4882609], [-71.3119814, 41.4882599], [-71.3119825, 41.4882495], [-71.311821, 41.4882404], [-71.3118148, 41.4883018]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000009000000291a10c6f4d351c0fac962ac80be44402268716bf7d351c0e2e3b8f880be444028846973f7d351c029f2da5b80be4440a55d96c0f7d351c08f2d156580be4440bdb66dcef7d351c030b54a557fbe4440757dd580f7d351c06039e74c7fbe4440289b7285f7d351c0e964a9f57ebe44402f4d11e0f4d351c0014b53a97ebe4440291a10c6f4d351c0fac962ac80be4440",-71.31194384,41.48827611)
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
        # flat deck tiled in small quads (no single slab = no triangular
        # painter planes across the deck)
        _du,_dv=u1-u0-2*inset,v1-v0-2*inset
        _nu,_nv=max(1,int(_du/0.6)),max(1,int(_dv/0.6))
        for _i in range(_nu):
            for _j in range(_nv):
                _a=u0+inset+_du*_i/_nu; _b=u0+inset+_du*(_i+1)/_nu
                _c=v0+inset+_dv*_j/_nv; _d=v0+inset+_dv*(_j+1)/_nv
                s.B.roof_quad(mat,(s.T(_a,_c),h1),(s.T(_b,_c),h1),(s.T(_b,_d),h1),(s.T(_a,_d),h1))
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

    # stage-7: church 40x28ft; annex SUBORDINATE (smaller plan, set back from
    # east front, lower deck), decked mansard with rim/cornice read, coherent
    # paired dormers; open belfry kept. No GERS/anchor change.
    s.walls(-1.6,10.6,-4.25,4.25,0,4.8); s.roof_gable(-1.6,10.6,-4.25,4.25,4.8,7.2,axis="u")
    s.walls(8.16,10.6,-1.22,1.22,0,8.6)  # 8ft-square east tower
    s.box(7.85,10.9,-1.52,1.52,8.6,8.95,mat="trim")  # bold classical cornice
    s.brackets(((10.9,-1.5),(10.9,1.5)),8.6,n=4)
    # annex: 8.0x5.2m (was 9.7x6.2), east face set back 2.4m behind church
    # front, garrison overhang, deck 7.55m -- greater than church eave/ridge
    # but plainly subordinate to tower/belfry and in plan.
    s.walls(0.45,7.2,-8.85,-4.55,0,2.65)
    s.walls(0.2,7.4,-9.0,-4.4,2.65,5.15)
    s.band(0.2,7.4,-9.0,-4.4,2.48,2.76,mat="trim",off=0.16)   # garrison belt
    s.band(0.2,7.4,-9.0,-4.4,4.88,5.18,mat="trim",off=0.22)   # bracketted cornice
    s.brackets(((7.4,-9.0),(7.4,-4.4)),4.88,n=6); s.brackets(((7.4,-9.0),(0.2,-9.0)),4.88,n=8)
    mansard(0.2,7.4,-9.0,-4.4,5.15,7.05,1.25,flare=0.30)      # steep slope, tiled flat deck
    # open belfry: slender supports, recessed louvred core, arched head rail
    s.cyl(9.38,0,0.52,8.95,10.62,mat="accent",seg=8)
    for zz in (9.35,9.8,10.25): s.cyl(9.38,0,0.58,zz,zz+0.09,mat="trim",seg=8)
    for a in range(8):
        uu=9.38+1.05*_m.cos(a*_m.pi/4+_m.pi/8); vv=1.05*_m.sin(a*_m.pi/4+_m.pi/8)
        s.column(uu,vv,8.95,10.68,r=0.085)
    s.cyl(9.38,0,1.22,10.62,10.82,mat="trim",seg=8)
    prof=[(1.42,10.8),(1.16,11.02),(0.78,11.24),(0.34,11.44),(0.05,11.58)]
    for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
        for a in range(16):
            a0,a1=a*_m.pi/8,(a+1)*_m.pi/8
            s.B.roof_quad("roof",(s.T(9.38+r0*_m.cos(a0),r0*_m.sin(a0)),h0),
                (s.T(9.38+r0*_m.cos(a1),r0*_m.sin(a1)),h0),
                (s.T(9.38+r1*_m.cos(a1),r1*_m.sin(a1)),h1),
                (s.T(9.38+r1*_m.cos(a0),r1*_m.sin(a0)),h1))
    s.cyl(9.38,0,0.06,11.5,11.8,mat="accent",seg=6); s.cyl(9.38,0,0.15,11.58,11.74,mat="trim",seg=8)
    # east front: double door, flanking + large arched windows
    s.win(((10.6,-4.25),(10.6,4.25)),0.5,1.7,0.25,2.75,"door")
    s.win(((10.6,-4.25),(10.6,4.25)),0.20,0.95,1.0,3.3,"arch"); s.win(((10.6,-4.25),(10.6,4.25)),0.80,0.95,1.0,3.3,"arch")
    s.win(((10.6,-1.22),(10.6,1.22)),0.5,1.45,4.6,7.5,"arch")
    s.steps(((10.6,-4.25),(10.6,4.25)),0.5,w=2.2,top=0.3,n=2)
    for u in (0.8,4.2,7.2): s.win(((-1.6,4.25),(10.6,4.25)),(u+1.6)/12.2,0.95,1.2,3.7,"arch")
    for u in (0.8,4.2): s.win(((10.6,-4.25),(-1.6,-4.25)),(10.6-u)/12.2,0.95,1.2,3.7,"arch")
    for v in (-2.0,2.0): s.win(((-1.6,4.25),(-1.6,-4.25)),(4.25-v)/8.5,0.95,1.2,3.7,"arch")
    # annex oriel (smaller) + coherent paired dormers, dark glazing, aligned
    s.prism([(7.4,-8.15),(7.95,-7.6),(7.95,-5.85),(7.4,-5.3)],2.8,4.95,mat="wall",cap="roof")
    for v in (-7.45,-6.72,-6.0): s.win(((7.95,-8.15),(7.95,-5.3)),(v+8.15)/2.85,0.58,3.2,4.65)
    dormer2(7.22,-7.75,"E",5.32,w=1.15,h=1.35,depth=1.35,mat="accent")
    dormer2(7.22,-5.65,"E",5.32,w=1.15,h=1.35,depth=1.35,mat="accent")
    dormer2(3.8,-8.82,"S",5.32,w=1.15,h=1.35,depth=1.35,mat="accent")
    s.win(((7.2,-8.85),(7.2,-4.55)),0.16,0.9,0.2,2.25,"door"); s.win(((7.2,-8.85),(7.2,-4.55)),0.84,0.8,0.85,2.3)
    for u in (1.5,3.8,6.1):
        s.win(((7.2,-8.85),(0.45,-8.85)),(7.2-u)/6.75,0.85,0.85,2.35)
        s.win(((7.4,-9.0),(0.2,-9.0)),(7.4-u)/7.2,0.85,3.25,4.8)
    for v in (-7.9,-5.6):  # west face fenestrated, not a blank slab
        s.box(0.28,0.46,v-0.45,v+0.45,0.85,2.35,mat="accent")
        s.box(0.03,0.21,v-0.45,v+0.45,3.25,4.8,mat="accent")
    s.band(-1.6,10.6,-4.25,4.25,0,0.55,mat="trim",off=0.12)
    s.band(0.2,7.4,-9.0,-4.4,0,0.45,mat="trim",off=0.10)
    s.band(-1.6,10.6,-4.25,4.25,4.55,4.85,mat="trim",off=0.14)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Church 40x28ft eave 4.8m/ridge 7.2m, belfry+finial 11.8m; annex decked mansard deck 7.55m, subordinate.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
