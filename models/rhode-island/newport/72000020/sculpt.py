#!/usr/bin/env python3
"""Perry Mill (72000020), Newport, Newport County, RI.
Evidence: Nomination: 1835 Alexander McGregor, 'monumental, rectangular, stone structure set with its east end to Thames Street... three stories tall with a flat roof, nineteen bays long and four bays wide across the streetfront'; native stone random ashlar warm sandy-brown, white granite quoins and sills/lintels of six-over-six sash; originally four stories with basilican monitor roof and Greek Revival tower, removed; 'tower has been replaced with a simple brick stair tower on the south side', brick tower/loading dock rear north, plate-glass storefront in Thames end. Photo 1: east stone front 4 bays, quoins, storefront, tall brick south tower, long south facade regular sash. Modelled at present 3-storey flat-roof state, 14 long bays fitted to 27m footprint (19 bays would not fit footprint length - flagged).
Match: Chosen 7feb472b v1 score 90.0 point-in-footprint, area 425.1m2, 27.2x20.2m incl towers. Identity confident; bay count vs footprint length discrepancy flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: 19 narrow bays (1.37 m spacing) fitted within the footprint length and depth narrowed for long-mill proportions/squat fix; invented arched tower windows removed (plain brick stair tower with slit sash), neutral dark flat roof (brick = roof slot), north dock articulated with loading door. No GERS/footprint/anchor change.
Stage-5 judge fix: 19 narrow bays (1.37 m spacing) fitted within the footprint length and depth narrowed for long-mill proportions/squat fix; invented arched tower windows removed (plain brick stair tower with slit sash), neutral dark flat roof (brick = roof slot), north dock articulated with loading door. No GERS/footprint/anchor change.
Stage-5 judge fix: 19 narrow bays (1.37 m spacing) fitted within the footprint length and depth narrowed for long-mill proportions/squat fix; invented arched tower windows removed (plain brick stair tower with slit sash), neutral dark flat roof (brick = roof slot), north dock articulated with loading door. No GERS/footprint/anchor change.
Stage-9: bay spacing widened within the footprint (19 bays at 1.43m centres over the full 27.5m modelled length, sash narrowed to 0.64m) with proud stone piers between every bay so piers, not glazing, set the rhythm; depth narrowed to 8.0m and eave raised to 11.9m for mill proportions. No GERS/footprint/anchor change.
Stage-7: main depth narrowed to 8.8m and eave raised to 11.6m within the footprint for less squat mill proportions; Thames (east) end fully fenestrated 4 bays x 3 floors + storefront/door, west end fenestrated; 19-bay rhythm kept/documented (1.37m centres in 26.5m footprint length) with narrow sash separated by stone piers, not a white grid. No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="72000020"; NAME="Perry Mill"; GERS="7feb472b-9c03-4eb2-89a9-2c33fbab6924"
ANG=3; EAVE=11.9; TOTAL=12.85
WALL=[0.62,0.50,0.38]; ROOF=[0.50,0.30,0.22]; ACCENT=[0.24,0.25,0.27]; TRIM=[0.88,0.86,0.80]; TEXTURE="ashlar"
ANCHOR=(-71.31490228, 41.48405089)
FOOTPRINTS=[
 {'gersId': '7feb472b-9c03-4eb2-89a9-2c33fbab6924', 'version': 1, 'outline': [[-71.3150562, 41.4841554], [-71.3150384, 41.4839832], [-71.314973, 41.483987], [-71.3149738, 41.4839954], [-71.3148762, 41.484001], [-71.3148748, 41.483987], [-71.3147295, 41.4839954], [-71.3147427, 41.4841234], [-71.3148765, 41.4841156], [-71.3148817, 41.4841655], [-71.3150562, 41.4841554]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000b000000bbd97ae129d451c04597dccdf8bd4440fd3ed29629d451c01ee85729f3bd4440df87838428d451c036583849f3bd44403386de8728d451c00c35af8ff3bd44407b5281ee26d451c09b1da9bef3bd44406915a2e826d451c036583849f3bd44408865338724d451c00c35af8ff3bd4440e7c990be24d451c03a1d6dc1f7bd4440da71c3ef26d451c0e1bdfe7ff7bd4440f8e6920527d451c0fe2c9622f9bd4440bbd97ae129d451c04597dccdf8bd4440",-71.31490228,41.48405089)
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

    # stage-7: less squat WITHIN footprint -- depth 10.4->8.8m, eave
    # 11.0->11.6m, towers pulled in; Thames end fenestrated; 19 documented
    # bays at 1.37m centres (footprint-compressed, flagged) as narrow sash
    # with stone piers between, thin trim only (no white grid).
    def sash(seg,t,w,h0,h1):
        polyface(seg,t,w+0.12,[(-.5,h0-0.05),(.5,h0-0.05),(.5,h1+0.05),(-.5,h1+0.05)],"trim",off=0.055)
        polyface(seg,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"accent",off=0.09)
        polyface(seg,t,w,[(-.5,(h0+h1)/2-0.035),(.5,(h0+h1)/2-0.035),(.5,(h0+h1)/2+0.035),(-.5,(h0+h1)/2+0.035)],"trim",off=0.115)
        polyface(seg,t,0.06,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",off=0.115)
    s.walls(-13.6,13.9,-4.0,4.0,0,11.9)
    s.box(-13.85,14.15,-4.25,4.25,11.9,12.2,mat="accent")  # neutral flat roof
    s.walls(6.5,9.5,-7.2,-3.8,0,12.6,mat="roof")   # plain brick south stair tower
    s.box(6.3,9.7,-7.4,-3.6,12.6,12.85,mat="trim")
    s.walls(-3,1,3.8,7.0,0,7.5,mat="roof")          # north brick dock/tower
    s.box(-3.2,1.2,3.7,7.2,7.5,7.75,mat="accent")
    # Thames (east) end: documented 4 bays wide, all three floors + storefront
    for v in (-3.0,-1.0,1.0,3.0):
        sash(((13.9,-4.0),(13.9,4.0)),(v+4.0)/8.0,0.95,5.0,7.8)
        sash(((13.9,-4.0),(13.9,4.0)),(v+4.0)/8.0,0.95,8.6,11.3)
    for v in (-3.0,-1.0,1.0):  # plate-glass storefront bays
        polyface(((13.9,-4.0),(13.9,4.0)),(v+4.0)/8.0,1.6,[(-.5,0.25),(.5,0.25),(.5,3.8),(-.5,3.8)],"trim",off=0.06)
        polyface(((13.9,-4.0),(13.9,4.0)),(v+4.0)/8.0,1.45,[(-.5,0.4),(.5,0.4),(.5,3.65),(-.5,3.65)],"accent",off=0.10)
    s.win(((13.9,-4.0),(13.9,4.0)),(3.0+4.0)/8.0,1.2,0.15,3.65,"door")
    s.box(13.9,14.12,-3.9,3.9,3.95,4.45,mat="trim")  # plain storefront sign band, no lettering
    # west end fenestrated too (was near-blank in opposite views)
    for v in (-3.0,-1.0,1.0,3.0):
        sash(((-13.6,4.0),(-13.6,-4.0)),(4.0-v)/8.0,0.9,5.0,7.8)
        sash(((-13.6,4.0),(-13.6,-4.0)),(4.0-v)/8.0,0.9,8.6,11.3)
    for v in (-2.0,2.0): sash(((-13.6,4.0),(-13.6,-4.0)),(4.0-v)/8.0,1.0,1.1,3.9)
    # nineteen bays long: documented count, 1.37m centres in footprint length
    for i in range(19):
        u=-12.87+i*1.43
        for h0,h1 in ((1.3,4.1),(5.1,7.9),(8.7,11.35)):
            if not (6.2<u<9.8): sash(((13.9,-4.0),(-13.6,-4.0)),(13.9-u)/27.5,0.64,h0,h1)
            if not (-3.3<u<1.3): sash(((-13.6,4.0),(13.9,4.0)),(u+13.6)/27.5,0.64,h0,h1)
    for i in range(20):  # proud stone piers between bays set the rhythm
        u=-13.585+i*1.43
        if not (6.2<u<9.8): s.box(u-0.17,u+0.17,-4.14,-3.98,0.4,11.55,mat="wall")
        if not (-3.3<u<1.3): s.box(u-0.17,u+0.17,3.98,4.14,0.4,11.55,mat="wall")
    for h0,h1 in ((1.6,3.4),(5.0,6.8),(8.4,10.2),(11.0,12.2)):
        sash(((9.5,-7.2),(6.5,-7.2)),0.5,0.62,h0,h1)
    sash(((9.5,-7.2),(9.5,-3.8)),0.5,0.62,5.0,6.8)
    s.win(((-3,7.0),(1,7.0)),0.5,2.2,0.2,3.4,"door")  # loading door
    for u in (-2.2,0.2): sash(((-3,7.0),(1,7.0)),(u+3)/4,0.8,4.6,6.8)
    s.band(-13.6,13.9,-4.0,4.0,11.5,11.92,mat="trim",off=0.16)
    s.band(-13.6,13.9,-4.0,4.0,4.45,4.65,mat="trim",off=0.08)  # string course
    for v in (-4.0,4.0):  # white granite quoins, alternating blocks
        for i in range(10):
            if i%2==0:
                s.box(13.58,14.22,v-0.34,v+0.34,i*1.19,i*1.19+0.68,mat="trim")
                s.box(-13.92,-13.28,v-0.34,v+0.34,i*1.19,i*1.19+0.68,mat="trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three storeys flat roof eave 11.6m; plain brick stair tower 12.85m. 19 bays at 1.37m within footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
