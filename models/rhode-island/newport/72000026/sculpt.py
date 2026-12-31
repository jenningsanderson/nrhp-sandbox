#!/usr/bin/env python3
"""Cotton, Dr. Charles, House (72000026), Newport, Newport County, RI.
Evidence: Nomination: 'two-and-one-half-story, five-bay-wide house is set on a stone foundation, is covered by beaded clapboards and capped by a gable-on-hip roof of slate... one large, brick, central chimney and a second brick interior chimney slightly to the rear. The house faces south... west end faces towards Thames Street'; four-panel central door flat pilasters modillioned pediment; six-over-six sash, molded sills/caps; modillion cornice breaks to cap second-story main facade windows; small hip dormers sides/rear; rear ell shingled mainly one story full width, small section two stories; open bracketted one-story porch turned posts at west end, pergola/shed east. Photo 1 south front five bays, pediment door, two chimneys, slate roof. House MOVED 1977 across parking lot to 32 Church Street (Newport Restoration Foundation) - modelled at current location.
Match: REASSIGNED from pool, provisional: assumptive top ba79a191 (score 25.2, 14.8m) at original Cotton's Court site REJECTED - house was moved in 1977 to 32 Church St; chosen 4cc48c39 v2 area 127m2, 15x10m at published exact moved location 41.487589,-71.314004, immediately east of named John Langley House (also moved). Original-site candidates are now parking/other buildings.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: brick chimneys at documented scale (accent slot; glazing = roof slot), modillioned pediment over central door, cornice breaking over second-floor windows, solidified ell/porch/dormers. Post-move source not found in cache (nomination predates move): 1977 move / 32 Church St labelled UNVERIFIED, held unsure-match. No GERS/footprint/anchor change.
Stage-5 judge fix: brick chimneys at documented scale (accent slot; glazing = roof slot), modillioned pediment over central door, cornice breaking over second-floor windows, solidified ell/porch/dormers. Post-move source not found in cache (nomination predates move): 1977 move / 32 Church St labelled UNVERIFIED, held unsure-match. No GERS/footprint/anchor change.
Stage-5 judge fix: brick chimneys at documented scale (accent slot; glazing = roof slot), modillioned pediment over central door, cornice breaking over second-floor windows, solidified ell/porch/dormers. Post-move source not found in cache (nomination predates move): 1977 move / 32 Church St labelled UNVERIFIED, held unsure-match. No GERS/footprint/anchor change.
Stage-7: openings/features polish -- gable-on-hip made to read (steeper hip slopes, larger raised gable cap), hip dormers coherent/dark-glazed, corner pilasters, window sills/caps and 6/6 mullion grids, stronger door pediment/modillions. 1977 move to 32 Church St remains UNVERIFIED, held unsure-match (label kept). No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="72000026"; NAME="Cotton, Dr. Charles, House"; GERS="4cc48c39-6fa5-4e1f-91bb-7cf2bc1ed84e"
ANG=-5; EAVE=6.2; TOTAL=9.9
WALL=[0.83,0.77,0.67]; ROOF=[0.30,0.32,0.36]; ACCENT=[0.52,0.30,0.24]; TRIM=[0.92,0.90,0.85]; TEXTURE="clapboard"
ANCHOR=(-71.31394685, 41.48762900)
FOOTPRINTS=[
 {'gersId': '4cc48c39-6fa5-4e1f-91bb-7cf2bc1ed84e', 'version': 2, 'outline': [[-71.3140285, 41.4876739], [-71.3140373, 41.4875949], [-71.3138652, 41.4875841], [-71.3138564, 41.4876631], [-71.3140285, 41.4876739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000c460fe0a19d451c06fce2d196cbe4440584ee72f19d451c023997a8269be44408f56105e16d451c059c6e12769be4440fb68273916d451c0a5fb94be6bbe4440c460fe0a19d451c06fce2d196cbe4440",-71.31394685,41.48762900)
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

    # stage-7: gable-on-hip reads (steep hip + larger gable cap), coherent
    # hip dormers, pilasters/sills/6-6 grids, pediment strengthened.
    # 1977 move UNVERIFIED, held unsure-match -- label kept, not resolved.
    s.walls(-6.2,6.2,-4.4,2.6,0,6.2)
    mansard(-6.2,6.2,-4.4,2.6,6.2,8.35,2.15)  # steep hip slopes of gable-on-hip
    s.roof_gable(-4.45,4.45,-2.55,0.75,8.28,9.45,axis="u")  # gable cap reads
    s.walls(-6.2,6.2,2.6,4.6,0,3.1); s.roof_hip(-6.2,6.2,2.6,4.6,3.1,4.2,1.6)
    s.walls(3.8,6.2,2.6,4.6,3.1,5.6); s.roof_hip(3.8,6.2,2.6,4.6,5.6,6.5,1.0)
    door2(((-6.2,-4.4),(6.2,-4.4)),0.5,1.15,0.35,2.7)
    s.box(-1.02,-0.74,-4.68,-4.36,0.3,3.08,mat="trim"); s.box(0.74,1.02,-4.68,-4.36,0.3,3.08,mat="trim")
    s.box(-1.28,1.28,-4.72,-4.34,3.08,3.34,mat="trim")  # entablature
    for i in range(7): s.box(-1.08+i*0.36-0.08,-1.08+i*0.36+0.08,-4.74,-4.52,2.84,3.08,mat="trim")
    polyface(((-6.2,-4.4),(6.2,-4.4)),0.5,2.65,[(-0.5,3.34),(0.5,3.34),(0,4.02)],"trim",off=0.34)  # pediment
    for u in (-4.7,-2.35,0,2.35,4.7):
        if u: s.win(((-6.2,-4.4),(6.2,-4.4)),(u+6.2)/12.4,1.05,1.0,2.9,mat="roof")
        s.win(((-6.2,-4.4),(6.2,-4.4)),(u+6.2)/12.4,1.05,3.9,5.8,mat="roof")
        s.box(u-0.74,u+0.74,-4.64,-4.32,5.8,6.06,mat="trim")  # cornice break cap
        s.box(u-0.66,u+0.66,-4.58,-4.34,0.86,1.0,mat="trim")   # sill
        for gv in (-0.18,0.18): s.box(u+gv-0.025,u+gv+0.025,-4.53,-4.47,3.9,5.8,mat="trim")  # 6/6 grid
        for gz in (4.38,4.85,5.32): s.box(u-0.5,u+0.5,-4.53,-4.47,gz-0.025,gz+0.025,mat="trim")
    for cx in (-6.2,6.2):  # corner pilasters, front
        s.box(cx-0.22,cx+0.22,-4.56,-4.38,0.55,5.95,mat="trim")
    for v in (-2.6,0.6):
        s.win(((-6.2,2.6),(-6.2,-4.4)),(2.6-v)/7,1.0,1.0,2.9,mat="roof")
        s.win(((-6.2,2.6),(-6.2,-4.4)),(2.6-v)/7,1.0,3.9,5.8,mat="roof")
        s.win(((6.2,-4.4),(6.2,2.6)),(v+4.4)/7,1.0,3.9,5.8,mat="roof")
        s.win(((6.2,-4.4),(6.2,2.6)),(v+4.4)/7,1.0,1.0,2.9,mat="roof")
    for u in (-4,0,4): s.win(((6.2,4.6),(-6.2,4.6)),(6.2-u)/12.4,0.95,1.0,2.7,mat="roof")
    s.box(-8.0,-6.2,-3.4,1.6,0,0.35,mat="trim"); s.roof_shed_u(-8.1,-6.1,-3.6,1.8,3.15,3.75)
    for v in (-3.2,-0.9,1.4):
        s.column(-7.85,v,0.35,3.15,r=0.09)
        s.cyl(-7.85,v,0.15,1.55,1.8,mat="trim",seg=8)
    s.brackets(((-8.05,-3.5),(-8.05,1.7)),3.12,n=6)
    dormer2(-5.85,-0.9,"W",6.5,w=1.15,h=1.35,depth=1.3,mat="roof")
    dormer2(5.85,-0.9,"E",6.5,w=1.15,h=1.35,depth=1.3,mat="roof")
    dormer2(0,2.25,"N",6.5,w=1.15,h=1.35,depth=1.3,mat="roof")
    s.band(-6.2,6.2,-4.4,4.6,0,0.55,mat="trim",off=0.12)
    s.band(-6.2,6.2,-4.4,2.6,5.95,6.25,mat="trim",off=0.18)
    s.brackets(((-6.2,-4.58),(6.2,-4.58)),5.95,n=13)
    s.chimney(0,-0.9,8.4,9.9,w=1.05,mat="accent")
    s.chimney(0.4,1.9,7.6,9.55,w=0.85,mat="accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-and-a-half storeys eave 6.2m, ridge 9.4m, brick chimneys 9.9m. Glazing=roof slot, brick=accent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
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
