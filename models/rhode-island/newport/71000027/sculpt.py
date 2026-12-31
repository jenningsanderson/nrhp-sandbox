#!/usr/bin/env python3
"""United Congregational Church (71000027), Newport, Newport County, RI.
Evidence: Nomination: 'large, rectangular masonry structure, its brown Connecticut sandstone walls laid in random ashlar pattern, with regular quoining at the corners... above a basement, of one high, open story internally, containing there a gallery; exterior walls are divided by a belt course at the gallery level, with a tier of large, single, round-arched windows above and smaller, paired windows below'; 'main entrance in the west gable end framed by corner towers has triple arched doorways under triple arched windows'; Lombard Romanesque label mouldings/eave brackets; 'corner towers are square in plan and of unequal height. The south one terminates just above the eaves line, the north one just above the ridge line' (original pyramidal cupola lost in hurricane - flat caps modelled); parish house 1908 adjoins on east, two floors. HABS overall approx 75x125ft, five bays long. Photo 1 west front: twin towers, triple doors, tall triple windows centre-wide, gable oculus, round tower windows, belt courses.
Match: Chosen d26939eb v1 score 109.8 point-in-footprint, area 963.8m2, 43.3x34.2m - merged church+1908 parish house complex; main church modelled at documented 75ft width in west portion, parish house lower at east, footprint too-big/one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -16 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate).Stage-5 judge fix: twin corner towers project clear of the west front with unequal heights reading (south just above eaves, north just above ridge), round tower windows and north louvred arcade; documented ~75 ft nave inset in merged footprint; triple doors differentiated, quoining added, parish-house openings articulated on all sides. No GERS/footprint/anchor change.
Stage-5 judge fix: twin corner towers project clear of the west front with unequal heights reading (south just above eaves, north just above ridge), round tower windows and north louvred arcade; documented ~75 ft nave inset in merged footprint; triple doors differentiated, quoining added, parish-house openings articulated on all sides. No GERS/footprint/anchor change.
Stage-5 judge fix: twin corner towers project clear of the west front with unequal heights reading (south just above eaves, north just above ridge), round tower windows and north louvred arcade; documented ~75 ft nave inset in merged footprint; triple doors differentiated, quoining added, parish-house openings articulated on all sides. No GERS/footprint/anchor change.
"""
import json, sys
from pathlib import Path
REF="71000027"; NAME="United Congregational Church"; GERS="d26939eb-bb65-40ea-9442-fd407934db8d"
ANG=-16; EAVE=11.0; TOTAL=16.75
WALL=[0.46,0.34,0.27]; ROOF=[0.28,0.30,0.34]; ACCENT=[0.13,0.16,0.21]; TRIM=[0.60,0.47,0.38]; TEXTURE="ashlar"
ANCHOR=(-71.31264954, 41.48574201)
FOOTPRINTS=[
 {'gersId': 'd26939eb-bb65-40ea-9442-fd407934db8d', 'version': 1, 'outline': [[-71.3128048, 41.4857334], [-71.312811, 41.4856963], [-71.3127582, 41.4856914], [-71.3127562, 41.4857039], [-71.3125222, 41.4856821], [-71.3125328, 41.4856187], [-71.3124808, 41.4856139], [-71.3124828, 41.4856019], [-71.3123343, 41.485588], [-71.3122914, 41.4858459], [-71.3127251, 41.4858863], [-71.3127242, 41.4858912], [-71.3127909, 41.4858974], [-71.3127995, 41.4858454], [-71.31278, 41.4858436], [-71.3127984, 41.4857328], [-71.3128048, 41.4857334]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001100000009826cfe04d451c096c915832cbe44400fb56d1805d451c0e424de4b2bbe44409323f83a04d451c06779c3222bbe4440c2a7943204d451c013059f8b2bbe444089111d5d00d451c055e0bfd42abe444059bb928900d451c0bc69e9c028be4440302878afffd351c0d37da59828be444000a4dbb7ffd351c00fb0fb3328be4440d2fa0049fdd351c03faa61bf27be44409d741195fcd351c0a6b2cd3230be4440da4823b003d451c08709b48531be4440bdea5cac03d451c004b5ceae31be4440217f1fc404d451c0101bd1e231be444021ad31e804d451c0bef49b2e30be4440f2b5679604d451c0477c821f30be44406f8f94e304d451c0194c0d7e2cbe444009826cfe04d451c096c915832cbe4440",-71.31264954,41.48574201)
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

    # stage-5: twin towers project clear of west front, unequal heights read
    # (south just above eaves 11.0, north just above ridge 15.2); documented
    # inset ~75ft nave width in merged footprint; quoins, parish openings.
    s.walls(-10,13,-11,11,0,11.0); s.roof_gable(-10,13,-11,11,11.0,15.2,axis="u")
    s.walls(-14.5,-9.5,6.8,11.8,0,16.4)    # north tower, above ridge
    s.walls(-14.5,-9.5,-11.8,-6.8,0,12.6)  # south tower, above eaves
    s.box(-14.85,-9.15,6.45,12.15,16.4,16.75,mat="roof")
    s.box(-14.85,-9.15,-12.15,-6.45,12.6,12.95,mat="roof")
    s.walls(13,26.5,-9.5,9.5,0,7.4); s.roof_hip(13,26.5,-9.5,9.5,7.4,9.8,3.6)  # 1908 parish house
    # west front between towers: triple doors (panelled, stepped) + triple windows
    for v in (-3.4,0,3.4):
        s.win(((-10,-11),(-10,11)),(v+11)/22,1.7,0.35,3.7,"arch",mat="roof")
        s.box(-10.22,-10.02,v-0.06,v+0.06,0.35,3.2,mat="trim")
        s.win(((-10,-11),(-10,11)),(v+11)/22,2.3 if v==0 else 1.5,5.2,10.3,"arch")
    s.steps(((-10,-11),(-10,11)),0.5,w=8.6,top=0.35,n=2)
    s.win(((-10,-11),(-10,11)),0.5,1.05,12.3,13.35,"disc")
    for vc,top in ((9.3,16.4),(-9.3,12.6)):
        s.win(((-14.5,vc-2.5),(-14.5,vc+2.5)),0.5,1.15,top-2.5,top-1.35,"disc")
        s.win(((-14.5,vc-2.5),(-14.5,vc+2.5)),0.5,1.25,6.2,9.4,"arch")
        s.win(((-14.5,vc-2.5),(-14.5,vc+2.5)),0.5,0.8,2.0,3.9,"arch")
        # outer side face of each projecting tower
        sgn=1 if vc>0 else -1
        seg=((-14.5,sgn*11.8),(-9.5,sgn*11.8)) if sgn>0 else ((-9.5,-11.8),(-14.5,-11.8))
        s.win(seg,0.5,1.15,6.2,9.4,"arch"); s.win(seg,0.5,0.95,top-2.5,top-1.5,"disc")
    for dv in (-1.5,0,1.5):  # north tower louvred arcade
        s.win(((-14.5,6.8),(-14.5,11.8)),(dv+2.5)/5,0.85,13.7,16.1,"arch")
    for u in (-6,-1,4,9):  # five-bay sides (4 shown + tower bay)
        s.win(((-10,11),(13,11)),(u+10)/23,1.7,5.4,10.2,"arch"); s.win(((13,-11),(-10,-11)),(13-u)/23,1.7,5.4,10.2,"arch")
        for du in (-0.75,0.75):
            s.win(((-10,11),(13,11)),(u+du+10)/23,0.8,1.6,3.9,"arch")
            s.win(((13,-11),(-10,-11)),(13-(u+du))/23,0.8,1.6,3.9,"arch")
    for u in (16,19.8,23.6):  # parish house articulated all sides incl east end
        for seg,t in ((((26.5,-9.5),(13,-9.5)),(26.5-u)/13.5),(((13,9.5),(26.5,9.5)),(u-13)/13.5)):
            s.win(seg,t,1.1,1.2,3.2); s.win(seg,t,1.1,4.5,6.7)
    for v in (-5.5,0,5.5):
        s.win(((26.5,-9.5),(26.5,9.5)),(v+9.5)/19,1.15,1.2,3.2)
        s.win(((26.5,-9.5),(26.5,9.5)),(v+9.5)/19,1.15,4.5,6.7)
    s.win(((26.5,-9.5),(13,-9.5)),0.5,1.4,0.2,2.7,"door")
    s.band(-10,13,-11,11,4.35,4.7,mat="trim",off=0.16)
    s.band(-10,13,-11,11,0,1.0,mat="trim",off=0.14)
    s.band(-14.5,-9.5,6.8,11.8,11.0,11.35,mat="trim",off=0.16)
    s.band(-14.5,-9.5,-11.8,-6.8,11.0,11.35,mat="trim",off=0.16)
    s.band(-14.5,-9.5,6.8,11.8,16.0,16.4,mat="trim",off=0.20)
    s.band(-14.5,-9.5,-11.8,-6.8,12.2,12.6,mat="trim",off=0.20)
    s.brackets(((-10,11),(13,11)),11.0,n=15); s.brackets(((13,-11),(-10,-11)),11.0,n=15)
    # regular quoining: alternating light blocks at tower + nave corners
    for (uu,vv) in ((-14.5,11.8),(-14.5,6.8),(-14.5,-11.8),(-14.5,-6.8)):
        top=16.4 if vv>0 else 12.6
        for i in range(int(top/1.15)):
            if i%2==0: s.box(uu-0.16,uu+0.34,vv-0.34,vv+0.16,i*1.15,i*1.15+0.62,mat="trim")
    return s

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

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11m/ridge 15.2m, south tower 12.95m just above eaves, north tower 16.75m just above ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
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
