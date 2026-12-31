#!/usr/bin/env python3
"""Bauder, Jean and Paul, House (100001661), 4775 N. Camino Antonio, Tucson.
Evidence: Joesler house oriented N-S, east principal facade like Sonoran rowhouse: tall unadorned plastered walls, deeply inset tall windows with wrought-iron reja grilles, segmental-arch double entry in alcove up 4 brick steps, flat parapet roofs varying height with burnt-adobe coping and ornate cast-stone canales, rear porch/terrace low-pitch clay mission-tile gables, stuccoed burnt-adobe walls, French doors. Section 7 read; Photos stub, text-only.
MATCH: score 90.0 point-in-footprint, area 617.1m2, no near rival; rambling masses shrunk centred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 40m at 60deg, v depth 22m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001661"; NAME='Bauder, Jean and Paul, House'; GERS="565699b7-364b-4324-8593-c80a241e8e1c"
ANG=60; EAVE=4.8; TOTAL=6.4; W=40; D=22
WALL=[0.91, 0.85, 0.72, 1]; ROOF=[0.55, 0.28, 0.18, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-110.92784938,32.29499448)
FOOTPRINTS=[
 {'gersId': '565699b7-364b-4324-8593-c80a241e8e1c', 'version': 1, 'outline': [[-110.9277474, 32.2951733], [-110.9277289, 32.2952193], [-110.9278488, 32.2952536], [-110.9278752, 32.2951876], [-110.9278147, 32.2951702], [-110.9277942, 32.2950955], [-110.9278698, 32.2949612], [-110.9278883, 32.2949686], [-110.927927, 32.2949001], [-110.9279978, 32.2948607], [-110.9280815, 32.2948822], [-110.9281054, 32.294816], [-110.9280488, 32.2948015], [-110.9279863, 32.294835], [-110.9279549, 32.2947931], [-110.9278834, 32.2948314], [-110.9278965, 32.2948489], [-110.9278485, 32.2948747], [-110.9278334, 32.2948678], [-110.9278165, 32.2948942], [-110.927782, 32.2948874], [-110.9276888, 32.295046], [-110.9277053, 32.2950984], [-110.9276736, 32.2951055], [-110.9276905, 32.2951593], [-110.9277206, 32.2951525], [-110.9277252, 32.295167], [-110.9277474, 32.2951733]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001c000000bd7ca13660bb5bc082131b3dc8254040764309e95fbb5bc0f252fbbec925404081e8eedf61bb5bc05d03b6deca2540403fb1a94e62bb5bc0a51710b5c8254040e04fe85061bb5bc07ce01923c8254040c89aecfa60bb5bc030d978b0c52540408c7c033862bb5bc062cbe149c1254040d4b59b8562bb5bc0672cf587c1254040d384ed2763bb5bc0278b5649bf254040a370e25064bb5bc016b0d3febd25404073a1f2af65bb5bc016962eb3be2540406d0f311466bb5bc0342bdb87bc254040e445cb2665bb5bc0e7a7380ebc254040b568a62064bb5bc0ab5b3d27bd2540406eeaf29c63bb5bc011cbc1c7bb25404015600e7162bb5bc0bd6a0a09bd254040aa6400a862bb5bc07b61d79bbd25404021c9acde61bb5bc07b754474be254040bc48579f61bb5bc05dd2623abe2540401c0c755861bb5bc0da63d817bf25404051f4c0c760bb5bc05180cddebe2540406437d8405fbb5bc066683c11c4254040dbf40c865fbb5bc00c8dccc8c5254040355717015fbb5bc053af5b04c6254040d593f9475fbb5bc01d4eaac7c7254040d53439c65fbb5bc0946a9f8ec7254040346b84d95fbb5bc0e1ed4108c8254040bd7ca13660bb5bc082131b3dc8254040",-110.92784938,32.29499448)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 5 fix: east (+v) Sonoran-rowhouse facade is the tall principal plane;
    # side/rear masses lower and recessed from it, rear tile gable subordinated.
    pwalls(s,-20,-10,-7,6,0,3.9); flat(s,-20,-10,-7,6,3.9)          # NW service wing, recessed
    pwalls(s,-10,12,-8,10,0,5.2); flat(s,-10,12,-8,10,5.2)          # main tall east-facade mass
    pwalls(s,12,20,-6,5,0,3.7); s.roof_gable(12,20,-6,5,3.7,4.9,axis='u',over=0.4)  # rear tile wing, lower
    # principal facade: tall deeply-inset windows with wrought-iron reja grilles
    for u in (-7.5,-3.8,4.8,8.6):
        s.win(((u-0.75,10),(u+0.75,10)),0.5,1.35,0.65,4.25)
        for du in (-0.45,-0.15,0.15,0.45): s.box(u+du-0.035,u+du+0.035,10.08,10.16,0.65,4.25,mat='accent')
        for z in (1.5,2.45,3.4): s.box(u-0.68,u+0.68,10.08,10.16,z,z+0.07,mat='accent')
        s.box(u-0.85,u+0.85,10.0,10.14,4.28,4.48,mat='trim')  # lintel
    # segmental-arch double entry in alcove: pilasters + arch band + 4 brick steps
    s.win(((-1.1,10),(1.9,10)),0.5,2.0,0.45,3.9,'arch')
    for u in (-1.45,2.25): s.box(u-0.22,u+0.22,9.95,10.35,0,4.35,mat='trim')
    s.box(-1.7,2.5,9.95,10.35,4.35,4.62,mat='trim')
    s.steps(((-1.1,10),(1.9,10)),0.5,w=2.8,top=0.45,n=4)
    # secondary elevations: fewer, larger, regular openings (no sharding)
    for seg,ts in [(((-20,-7),(-10,-7)),(0.3,0.7)),(((-10,-8),(12,-8)),(0.18,0.42,0.66,0.88)),
                   (((12,-6),(20,-6)),(0.35,0.75)),(((-20,6),(-10,6)),(0.5,)),(((12,5),(20,5)),(0.5,))]:
        for t in ts: s.win(seg,t,1.3,1.0,3.3)
    s.win(((12,-6),(20,-6)),0.55,1.8,0.2,3.0,'door')  # French doors rear
    s.band(-10,12,-8,10,4.92,5.22,mat='roof',off=0.1)  # burnt-adobe coping on principal mass
    s.band(-20,-10,-7,6,3.68,3.92,mat='roof',off=0.09)
    for u in (-6,0.4,7): s.box(u-0.2,u+0.2,10,10.95,4.45,4.75,mat='trim')  # cast-stone canales, east
    # rear covered porch/terrace attached -v, low tile gable subordinate to facade
    s.roof_gable(-6,8,-11.6,-8,3.0,3.85,axis='u',over=0.3)
    for u in (-5.4,-1.8,1.8,5.4,7.4): s.column(u,-11.3,0,3.0,0.15,mat='trim')
    s.box(-6,8,-11.6,-8,0,0.28,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 6.4m from nomination stories/dimensions and text proportion; Overture height None not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
