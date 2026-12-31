#!/usr/bin/env python3
"""Bell, Isaac, House (72000022), Newport, Newport County, RI.
Evidence: Nomination: 1882-83 McKim, Mead & White, 'three-storey, gabled structure of wooden balloon-frame construction upon a stone basement. Its first floor is faced in brick, while the upper wall surfaces, and sloping roofs were covered by shingles'; fronts east to Bellevue Ave with major porches, entrance south Perry St; 'east front features two large, windowed third-storey gables side by side above a range of seven windows and a south-eastern corner oriel... first floor three large windows and one wide triple window, floor-length; porch across front railed in brick; north-east corner porch rounded projection with second-storey steep-roofed porch railed in shingles; south-east rectangular gabled projection... slender, tapered columns of bamboo-like form; very tall irregularly-placed chimneys; small-paned (20 over 20) third-floor windows with wooden lunettes'. SW bay contains almost semicircular study. Photo 1 confirms shingle gables, round bay, conical porch roof, wraparound porch columns, tall chimney. NOTE shared footprint: 97001276 Bell, Isaac, Jr., House, same address 70 Perry St, same GERS/footprint - same building may serve both refs; sculpted here on 72000022 evidence alone.
Match: Chosen 3c6a3857 v3 score 107.2 point-in-footprint named 'Isaac Bell House', area 560.3m2, 29.4x28.0m incl porches. Shared with 97001276 (same address/footprint) - flagged, not resolved here.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: open columned porches replace the solid podium (thin deck, brick railing, slender bamboo-like columns, steps); NE rounded porch/SW semicircular study/SE gabled porch at documented scale; shingle-vs-brick contrast sharpened, small-pane mullions added. Shared GERS with 97001276 kept flagged, unresolved. No GERS/footprint/anchor change.
Stage-5 judge fix: open columned porches replace the solid podium (thin deck, brick railing, slender bamboo-like columns, steps); NE rounded porch/SW semicircular study/SE gabled porch at documented scale; shingle-vs-brick contrast sharpened, small-pane mullions added. Shared GERS with 97001276 kept flagged, unresolved. No GERS/footprint/anchor change.
Stage-5 judge fix: open columned porches replace the solid podium (thin deck, brick railing, slender bamboo-like columns, steps); NE rounded porch/SW semicircular study/SE gabled porch at documented scale; shingle-vs-brick contrast sharpened, small-pane mullions added. Shared GERS with 97001276 kept flagged, unresolved. No GERS/footprint/anchor change.
Stage-9: material contrast separated (pale warm shingle walls, much darker shingle roofs, redder-but-muted brick first floor/chimneys); 20-over-20 mullions thickened/proud so panes read, muntin crosses on the seven-window range; SW semicircular study glazed on true tangent planes at five angles with brick base/shingle water-table rings, not a blank silo. Shared GERS flag kept. No GERS/footprint/anchor change.
Stage-7: brick tone muted (trim slot desaturated) and first-floor brick band made flush (off 0.03) so floor-length openings sit proud of it -- brick-faced storey, not a podium; NE rounded porch shrunk (r2.42->1.85, cone r2.15) to documented scale; porches opened (raised thin deck on piers, lower brick railing, slender columns); 20-over-20 mullion grids + larger lunettes. Shared GERS flag kept. No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="72000022"; NAME="Bell, Isaac, House"; GERS="3c6a3857-bae7-4a80-889d-4a3612c313a0"
ANG=-4; EAVE=9.2; TOTAL=15.2
WALL=[0.64,0.55,0.42]; ROOF=[0.29,0.26,0.23]; ACCENT=[0.10,0.13,0.17]; TRIM=[0.55,0.37,0.28]; TEXTURE="clapboard"
ANCHOR=(-71.30918914, 41.47944017)
FOOTPRINTS=[
 {'gersId': '3c6a3857-bae7-4a80-889d-4a3612c313a0', 'version': 3, 'outline': [[-71.3090528, 41.4794026], [-71.3090424, 41.4794909], [-71.3090278, 41.4794915], [-71.3090119, 41.4795], [-71.3090011, 41.4795129], [-71.3089993, 41.4795286], [-71.3090035, 41.4795435], [-71.3090177, 41.4795541], [-71.3090345, 41.4795588], [-71.309244, 41.4795725], [-71.3092413, 41.4795955], [-71.309341, 41.4796021], [-71.3093517, 41.479511], [-71.309274, 41.4795059], [-71.309278, 41.4794716], [-71.3092574, 41.4794703], [-71.3092628, 41.4794239], [-71.3092709, 41.4794245], [-71.3092693, 41.4794381], [-71.3093279, 41.479442], [-71.3093307, 41.4794182], [-71.3093128, 41.479417], [-71.3093151, 41.479398], [-71.3093115, 41.4793866], [-71.3093015, 41.4793772], [-71.3092852, 41.4793713], [-71.3092726, 41.4793575], [-71.3092393, 41.4793554], [-71.3092219, 41.4793672], [-71.3092177, 41.4793597], [-71.3092089, 41.4793539], [-71.3091987, 41.4793506], [-71.3091716, 41.4793488], [-71.3091606, 41.4793519], [-71.3091511, 41.4793569], [-71.3091447, 41.4793621], [-71.3090198, 41.4793539], [-71.3090144, 41.4794001], [-71.3090528, 41.4794026]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000270000002f2f6585c7d351c0064f7c105dbd4440f344c659c7d351c0641d33f55fbd444082a3891cc7d351c0e19a3bfa5fbd4440ca24d9d9c6d351c04c37894160bd444065bb8cacc6d351c04cc1bfad60bd444029ffffa4c6d351c0933f733161bd44405fb69db6c6d351c033c170ae61bd4440a6d82cf2c6d351c0d4145c0762bd44407cb5a338c7d351c02741c92e62bd4440fe9e58a7cad351c0cec7b5a162bd4440a484059ccad351c086e7a56263bd4440f793313eccd351c0e54b039a63bd4440919d126bccd351c04089cf9d60bd444033e02c25cbd351c0995e077360bd4440d4d7f335cbd351c02eae4c535fbd4440f2c28cdfcad351c0a0f364485fbd4440a4f732f6cad351c0dcb529c35dbd4440b0462c18cbd351c0593332c85dbd4440094a7611cbd351c06bfa473a5ebd4440628f3f07ccd351c0172aff5a5ebd44408609fe12ccd351c0b80d59935dbd4440fd0eeac7cbd351c0be1248895dbd44402daa8fd1cbd351c048e2e5e95cbd4440b63176c2cbd351c00092448a5cbd4440a4c68498cbd351c05a396a3b5cbd4440c2c82654cbd351c00c12ec095cbd444021a34d1fcbd351c0d1cb28965bbd4440d408a293cad351c09c148b845bbd44403feda64acad351c0366387e75bbd44400a360939cad351c09c429da85bbd444075482014cad351c0e3daf5775bbd4440ce1d58e9c9d351c0b328475c5bbd444087b6ad77c9d351c03cb02d4d5bbd44408d8d8a49c9d351c042e32e675bbd44406f01b221c9d351c0544e20915bbd4440d50eda06c9d351c09038bfbc5bbd444041b4fbfac6d351c0e3daf5775bbd44408e7f55e4c6d351c07d9983fb5cbd44402f2f6585c7d351c0064f7c105dbd4440",-71.30918914,41.47944017)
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

    # stage-7: muted brick tone, flush brick first floor (openings proud,
    # not a podium), NE turret at documented scale, porches open on piers,
    # 20-over-20 grids + lunettes read. Shared GERS flag kept.
    s.walls(-7,10,-7,12,0,9.2); s.roof_gable(-7,10,-7,12,9.2,13.6,axis="v")
    # east porch OPEN: raised thin deck on brick piers, low brick railing
    s.box(10,13.6,-7,12,0.42,0.62,mat="trim")
    for v in range(-6,13,3): s.box(13.2,13.62,v-0.22,v+0.22,0,0.42,mat="trim")
    s.box(13.34,13.6,-7,12,0.62,1.22,mat="trim")       # brick railing, lower
    s.box(13.28,13.66,-7,12,1.22,1.34,mat="wall")      # railing coping
    s.box(10,13.6,-7.26,-7,0.62,1.22,mat="trim"); s.box(10,13.6,12,12.26,0.62,1.22,mat="trim")
    for v in range(-6,13,3): s.column(13.42,v,0.62,4.35,r=0.08,mat="wall")
    for u in (11.2,12.6): s.column(u,-7.15,0.62,4.35,r=0.08,mat="wall"); s.column(u,12.15,0.62,4.35,r=0.08,mat="wall")
    s.roof_shed_u(9.9,13.95,-7.45,12.45,5.35,4.35)
    s.steps(((13.6,-7),(13.6,12)),0.5,w=2.4,top=0.62,n=3)
    # NE rounded porch at documented scale: open lower, shingled upper
    for a in range(-80,91,34):
        uu=11.9+1.95*_m.cos(_m.radians(a)); vv=10.2+1.95*_m.sin(_m.radians(a))
        s.column(uu,vv,0.62,3.5,r=0.08,mat="wall")
    s.cyl(11.9,10.2,2.02,3.5,3.72,mat="roof",seg=16)
    s.cyl(11.9,10.2,1.85,3.72,5.9,mat="wall",seg=16)
    s.cone(11.9,10.2,2.15,5.9,8.0,seg=16)
    for a in (-50,0,50):
        _r=_m.radians(a); uu=11.9+1.92*_m.cos(_r); vv=10.2+1.92*_m.sin(_r)
        _tu,_tv=-_m.sin(_r),_m.cos(_r)
        s.win(((uu-0.45*_tu,vv-0.45*_tv),(uu+0.45*_tu,vv+0.45*_tv)),0.5,0.72,4.2,5.55)
    # SW semicircular study bay, low conical shingle roof
    s.cyl(-8.6,-5.2,3.0,0,7.3,mat="wall",seg=20); s.cone(-8.6,-5.2,3.35,7.3,9.7,seg=20)
    s.cyl(-8.6,-5.2,3.08,0,0.7,mat="accent",seg=20)      # stone basement ring
    s.cyl(-8.6,-5.2,3.10,0.7,3.4,mat="trim",seg=20)      # brick first-floor ring
    s.cyl(-8.6,-5.2,3.16,3.4,3.62,mat="wall",seg=20)     # shingle water-table ring
    s.cyl(-8.6,-5.2,3.14,7.05,7.35,mat="wall",seg=20)    # eave ring under cone
    # SE gabled porch: open, raised deck on piers
    s.box(10,14.0,-10.4,-7,0.42,0.62,mat="trim")
    for v in (-10.1,-8.7,-7.3): s.box(13.6,14.02,v-0.22,v+0.22,0,0.42,mat="trim")
    s.box(13.74,14.0,-10.4,-7,0.62,1.22,mat="trim")
    for v in (-10.1,-8.7,-7.3): s.column(13.82,v,0.62,3.6,r=0.08,mat="wall")
    s.roof_gable(9.9,14.25,-10.65,-6.75,3.6,5.5,axis="u")
    for vc in (0.5,7.5):  # two east third-storey gables, 20-over-20 + lunette
        s.walls(6.5,10.4,vc-2.7,vc+2.7,7.8,11.2); s.roof_gable(6.5,10.4,vc-2.7,vc+2.7,11.2,13.9,axis="u")
        for dv in (-1.5,0,1.5):
            s.win(((10.4,vc-2.7),(10.4,vc+2.7)),(dv+2.7)/5.4,1.05,8.6,10.9)
            for gv in (-0.26,0,0.26): s.box(10.48,10.60,vc+dv+gv-0.045,vc+dv+gv+0.045,8.6,10.9,mat="wall")
            for gz in (9.18,9.75,10.32): s.box(10.48,10.60,vc+dv-0.5,vc+dv+0.5,gz-0.045,gz+0.045,mat="wall")
        s.win(((10.4,vc-2.7),(10.4,vc+2.7)),0.5,1.6,11.45,12.5,"arch")  # lunette
        for gv in (-0.4,0,0.4): s.box(10.48,10.60,vc+gv-0.045,vc+gv+0.045,11.5,12.35,mat="wall")
    for i in range(7):
        v=-5.4+i*2.7; s.win(((10,-7),(10,12)),(v+7)/19,1.25,4.9,7.5)
        s.box(10.08,10.18,v-0.05,v+0.05,4.9,7.5,mat="wall")
        s.box(10.08,10.18,v-0.6,v+0.6,6.15,6.25,mat="wall")
    s.prism([(10,-6.4),(11.55,-5.5),(11.55,-3.1),(10,-2.2)],4.4,7.8,mat="wall",cap="roof")
    for v in (-3,2,8): s.win(((10,-7),(10,12)),(v+7)/19,1.5,0.55,3.25)  # floor-length, proud of brick
    for dv in (-1.3,0,1.3): s.win(((10,-7),(10,12)),(5+dv+7)/19,1.1,0.55,3.25)
    s.win(((10,-7),(-7,-7)),0.28,1.4,0.3,2.9,"door")
    s.roof_shed_v(3.5,7.5,-8.6,-7,3.5,3.1)
    for u in (-5,-1,3,7):
        s.win(((10,-7),(-7,-7)),(10-u)/17,1.15,4.9,7.5)
        s.win(((-7,12),(10,12)),(u+7)/17,1.15,4.9,7.5); s.win(((-7,12),(10,12)),(u+7)/17,1.15,1.0,3.4)
    for v in (-4,0,4,8): s.win(((-7,12),(-7,-7)),(12-v)/19,1.15,4.9,7.5)
    for a in (155,190,225,260,295):  # study glazing on true tangent planes
        _r=_m.radians(a); uu=-8.6+3.14*_m.cos(_r); vv=-5.2+3.14*_m.sin(_r)
        _tu,_tv=-_m.sin(_r),_m.cos(_r)
        _seg=((uu-0.55*_tu,vv-0.55*_tv),(uu+0.55*_tu,vv+0.55*_tv))
        s.win(_seg,0.5,0.95,1.15,3.25); s.win(_seg,0.5,0.95,4.55,6.85)
    s.band(-7,10,-7,12,0.7,3.4,mat="trim",off=0.03)   # brick-faced first floor, flush
    s.band(-7,10,-7,12,3.4,3.58,mat="wall",off=0.09)  # shingle skirt/water table above brick
    s.band(-7,10,-7,12,0,0.7,mat="accent",off=0.05)   # stone basement
    s.chimney(-2,9,11.5,15.2,w=1.05,mat="trim"); s.chimney(5,-3,11.0,14.6,w=0.95,mat="trim")
    s.chimney(-5,2,10.5,13.8,w=0.85,mat="trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three storeys eave 9.2m, gables 13.9m, tall brick chimneys 15.2m; open columned porches.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
