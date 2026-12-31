#!/usr/bin/env python3
"""Newport Steam Factory (72000030), Newport, Newport County, RI.
Evidence: Nomination: 'rectangular masonry building, about 48 feet by 120 feet, eleven bays long, three-and-a-half stories high with a gable roof. Masonry walls, made of green granite from Jamestown, roughcut and laid in random patterns'; windows evenly north/south long sides, double-hung twelve-light, ground floor taller; 'square entrance and stair tower projects from the center of the north side... now terminates with a low pitched roof about the height of the main roof ridge, originally square wooden belfry arched louvered' (belfry gone, low roof modelled); 'Later brick buildings adjoin the original stone one at both ends, higher on the east and lower on the west'. Photo 1 shows later brick east building foreground, stone mill behind. Main stone block modelled at documented 120x48ft centre of merged footprint, brick ends filling remainder.
Match: REASSIGNED from pool, provisional: top fragment a0f870e0 (score 34.1, 5.9m, area 59.5m2) REJECTED as fragment-scale for 120x48ft factory; chosen 7ba6c339 v1 area 871m2, 59x20m waterfront merged group (stone factory + later brick ends per nomination), west of NRHP point, published coords 41.48417,-71.31611 at its east edge. Documented stone block inset centre, footprint too-big/one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: documented 120x48 ft, 11-bay stone block dominates; brick ends narrowed/lowered/articulated with plain sash (invented arched windows removed); tall chimney removed and heights reconciled (total = ridge 14.8 m); granite toned to rough grey-green. No GERS/footprint/anchor change.
Stage-5 judge fix: documented 120x48 ft, 11-bay stone block dominates; brick ends narrowed/lowered/articulated with plain sash (invented arched windows removed); tall chimney removed and heights reconciled (total = ridge 14.8 m); granite toned to rough grey-green. No GERS/footprint/anchor change.
Stage-5 judge fix: documented 120x48 ft, 11-bay stone block dominates; brick ends narrowed/lowered/articulated with plain sash (invented arched windows removed); tall chimney removed and heights reconciled (total = ridge 14.8 m); granite toned to rough grey-green. No GERS/footprint/anchor change.
Stage-9: granite rough-random articulation -- irregular proud ashlar blocks of varying size/offset/tone in the pier zones and spandrels of both long facades over a darker green-grey wall; brick ends muted/desaturated and pulled in/lowered so they no longer read as saturated-red blocks. No GERS/footprint/anchor change.
Stage-7: granite darkened to rough grey-green (stone texture), flat lintels/sills + string courses + bay piers so window heads read flat, not arched, and random-granite articulation shows; brick ends articulated (string courses, corner quoins/pilasters, east door/loading bay, west oculus), brick tone muted. No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="72000030"; NAME="Newport Steam Factory"; GERS="7ba6c339-086d-41cd-859c-2b97fa7e55f6"
ANG=2; EAVE=11.6; TOTAL=14.8
WALL=[0.42,0.47,0.40]; ROOF=[0.52,0.41,0.34]; ACCENT=[0.24,0.26,0.27]; TRIM=[0.63,0.65,0.58]; TEXTURE="stone"
ANCHOR=(-71.31675019, 41.48424719)
FOOTPRINTS=[
 {'gersId': '7ba6c339-086d-41cd-859c-2b97fa7e55f6', 'version': 1, 'outline': [[-71.316631, 41.4841694], [-71.3166325, 41.4841875], [-71.3164386, 41.4841985], [-71.3164421, 41.4842334], [-71.3163852, 41.484236], [-71.3163902, 41.4842962], [-71.3164482, 41.4842935], [-71.3164523, 41.4843339], [-71.3166442, 41.484323], [-71.3166458, 41.4843419], [-71.3168447, 41.4843323], [-71.316843, 41.4843117], [-71.3170308, 41.484301], [-71.3170273, 41.4842664], [-71.3170918, 41.4842634], [-71.3170861, 41.484196], [-71.3170206, 41.4841991], [-71.3170212, 41.4842062], [-71.3170171, 41.4841657], [-71.3168313, 41.4841762], [-71.3168299, 41.4841597], [-71.316631, 41.4841694]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000160000009679abae43d451c0aa5c4d43f9bd44407216f6b443d451c0e5d022dbf9bd44404a8caf8740d451c0d9226937fabd4440f7a45d9640d451c0c1502c5cfbbd44400fbcb5a73fd451c0dfc5fb71fbbd44409871aebc3fd451c0de49fa6afdbd44403278f3af40d451c02b155454fdbd44409dcf25c140d451c00d6c3aa7febd4440f5dd08e643d451c0aed9ca4bfebd44409cdabeec43d451c08f4a56eafebd44404d1afe2e47d451c0bf72ce99febd4440dcbddc2747d451c0fb4800edfdbd4440c8748d3b4ad451c0c6353e93fdbd44401c5cdf2c4ad451c09d46ff70fcbd44401bb5673b4bd451c02cd3d457fcbd444009617f234bd451c0506d7022fabd4440224ac5104ad451c056a0713cfabd4440e08849134ad451c09ec20078fabd4440753117024ad451c027ac4324f9bd444059f6c9f646d451c03340587cf9bd444047b9eaf046d451c045c5eef1f8bd44409679abae43d451c0aa5c4d43f9bd4440",-71.31675019,41.48424719)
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

    # stage-7: rough grey-green granite (darker, stone texture), flat
    # lintels/string courses/piers; brick ends articulated, tone muted.
    s.walls(-18.3,18.3,-7.3,7.3,0,11.6); s.roof_gable(-18.3,18.3,-7.3,7.3,11.6,14.8,axis="u",mat="accent")
    s.walls(-2.6,2.6,7.3,10.4,0,13.4); s.roof_hip(-2.6,2.6,7.3,10.4,13.4,14.55,1.5,mat="accent")
    s.walls(18.3,25.6,-5.7,5.7,0,11.4,mat="roof"); s.box(18.15,25.75,-5.85,5.85,11.4,11.68,mat="accent")
    s.walls(-24.9,-18.3,-5.5,5.5,0,8.3,mat="roof"); s.roof_gable(-24.9,-18.3,-5.5,5.5,8.3,9.9,axis="u",mat="accent")
    # rough random Jamestown granite: irregular proud ashlar blocks,
    # varying size/offset/tone, in pier zones + spandrels (clear of sash)
    _seed=7
    def _rnd():
        nonlocal _seed; _seed=(_seed*1103515245+12345)%2147483648; return _seed/2147483648
    for _side in (-1,1):
        for _row in range(14):
            _z=0.55+_row*0.78
            for _i in range(10):
                _u=-16.5+_i*3.3+1.65+(_rnd()-0.5)*0.5
                _w=0.85+_rnd()*0.75; _h=0.42+_rnd()*0.30; _off=0.03+_rnd()*0.05
                _mat="trim" if _rnd()<0.45 else "wall"
                if _side<0: s.box(_u-_w/2,_u+_w/2,-7.3-_off,-7.28,_z,_z+_h,mat=_mat)
                else: s.box(_u-_w/2,_u+_w/2,7.28,7.3+_off,_z,_z+_h,mat=_mat)
            for _i in range(11):  # spandrel blocks above/between floors
                if _row%4==3:
                    _u=-16.5+_i*3.3+(_rnd()-0.5)*0.6; _w=0.7+_rnd()*0.6
                    if _side<0: s.box(_u-_w/2,_u+_w/2,-7.36,-7.28,_z,_z+0.5,mat="trim" if _rnd()<0.5 else "wall")
                    elif abs(_u)>3.2: s.box(_u-_w/2,_u+_w/2,7.28,7.36,_z,_z+0.5,mat="trim" if _rnd()<0.5 else "wall")
    for i in range(11):  # eleven bays, taller ground floor, flat lintels
        u=-16.5+i*3.3
        for h0,h1 in ((0.9,4.0),(4.9,7.6),(8.5,11.1)):
            s.win(((18.3,-7.3),(-18.3,-7.3)),(18.3-u)/36.6,1.35,h0,h1)
            s.box(u-0.85,u+0.85,-7.46,-7.28,h1+0.04,h1+0.30,mat="trim")  # flat granite lintel
            s.box(u-0.80,u+0.80,-7.44,-7.28,h0-0.22,h0-0.02,mat="trim")  # sill
            if abs(u)>3.2:
                s.win(((-18.3,7.3),(18.3,7.3)),(u+18.3)/36.6,1.35,h0,h1)
                s.box(u-0.85,u+0.85,7.28,7.46,h1+0.04,h1+0.30,mat="trim")
        s.box(u-0.04,u+0.04,-7.42,-7.30,0.9,4.0,mat="trim")
        if i<10:  # granite pier between bays, random-block articulation
            s.box(u+1.56,u+1.74,-7.40,-7.28,0.7,11.25,mat="trim")
            s.box(u+1.56,u+1.74,7.28,7.40,0.7,11.25,mat="trim")
    for zz in (4.32,7.92):  # string courses at floor lines
        s.band(-18.3,18.3,-7.3,7.3,zz,zz+0.28,mat="trim",off=0.10)
    s.win(((-2.6,10.4),(2.6,10.4)),0.5,1.5,0.2,3.2,"door")
    for h0,h1 in ((4.9,7.6),(8.5,11.1),(11.8,13.1)): s.win(((-2.6,10.4),(2.6,10.4)),0.5,1.15,h0,h1)
    # brick east end articulated: sash + lintels, string courses, quoins, doors
    for u in (20.0,21.95,23.9):
        for h0,h1 in ((1.2,3.9),(5.0,7.7),(8.6,10.9)):
            s.win(((25.6,-5.7),(18.3,-5.7)),(25.6-u)/7.3,1.1,h0,h1)
            s.win(((18.3,5.7),(25.6,5.7)),(u-18.3)/7.3,1.1,h0,h1)
            s.box(u-0.72,u+0.72,-5.86,-5.7,h1+0.03,h1+0.24,mat="trim")
    for v in (-3.4,0,3.4):
        for h0,h1 in ((1.2,3.9),(5.0,7.7),(8.6,10.9)):
            if not (v==0 and h0<2): s.win(((25.6,-5.7),(25.6,5.7)),(v+5.7)/11.4,1.1,h0,h1)
    s.win(((25.6,-5.7),(25.6,5.7)),0.5,1.6,0.15,3.6,"door")  # east entrance
    for zz in (4.32,7.92,11.0): s.band(18.3,25.6,-5.7,5.7,zz,zz+0.26,mat="trim",off=0.10)
    for v in (-5.7,5.7):
        for i in range(10):
            if i%2==0: s.box(25.32,25.72,v-0.32,v+0.32,i*1.14,i*1.14+0.66,mat="trim")  # corner quoins
    for u in (-23.6,-21.6,-19.6):  # brick west end articulated
        for h0,h1 in ((1.2,3.7),(4.9,7.5)):
            s.win(((-18.3,-5.5),(-24.9,-5.5)),(-18.3-u)/6.6,1.05,h0,h1)
            s.win(((-24.9,5.5),(-18.3,5.5)),(u+24.9)/6.6,1.05,h0,h1)
            s.box(u-0.7,u+0.7,-5.66,-5.5,h1+0.03,h1+0.24,mat="trim")
    for v in (-2.7,2.7):
        for h0,h1 in ((1.2,3.7),(4.9,7.5)): s.win(((-24.9,5.5),(-24.9,-5.5)),(5.5-v)/11.0,1.05,h0,h1)
    s.win(((-24.9,5.5),(-24.9,-5.5)),0.5,0.85,8.55,9.35,"disc")  # gable oculus
    s.band(-24.9,-18.3,-5.5,5.5,4.32,4.58,mat="trim",off=0.10)
    s.band(-24.9,-18.3,-5.5,5.5,8.05,8.32,mat="trim",off=0.12)
    s.band(-18.3,18.3,-7.3,7.3,11.25,11.65,mat="trim",off=0.16)
    s.band(-18.3,18.3,-7.3,7.3,0,0.7,mat="trim",off=0.12)
    s.chimney(22.5,0,11.5,12.5,w=0.85,mat="roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stone block 120x48ft eave 11.6m/ridge 14.8m total; brick ends subordinate (east 11.68m, west 9.9m).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
