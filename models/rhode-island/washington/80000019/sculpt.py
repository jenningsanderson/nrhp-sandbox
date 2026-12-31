#!/usr/bin/env python3
"""Flying Horse Carousel (80000019), Westerly, Washington County, RI.
Evidence: c.1876 Dare carousel at Watch Hill: twenty wooden horses two abreast suspended by chains from wooden sweeps, sheltered by a decagonal hip-roofed pavilion with cobblestone piers; asphalt-shingle roof, low picket fence on two-foot cinderblock base partially enclosing spaces between piers.
Evidence: Match-boarded central housing (white, stencil patterns) conceals motor; scalloped wooden canopy edging; concrete floor. Photo 1 viewed: stone piers, broad hip roof, picket fence, entrance arch/signage (lettering not modelled).
Match: Candidate 6e653b61 'Watch Hill Carousel' score 133.8, point-in-footprint, polygon-overlap 1.00, name-sim 0.55, area ~205 m2 decagon. Confident match; still held awaiting independent judge per tranche instruction (status held, no score claimed).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="80000019"; NAME="Flying Horse Carousel"; GERS="6e653b61-900d-455f-8b72-41f877e7e9c0"
ANG=0; EAVE=3.35; TOTAL=7.8
WALL=[0.62, 0.57, 0.50]; ROOF=[0.40, 0.35, 0.30]; ACCENT=[0.30, 0.18, 0.12]; TEXTURE="stone"  # cobblestone piers / asphalt shingle / dark horse+sign; trim=cream pickets+housing
ANCHOR=(-71.8581706, 41.309117058333335)
FOOTPRINTS=[
 {'gersId': '6e653b61-900d-455f-8b72-41f877e7e9c0', 'version': 3, 'outline': [[-71.8582246, 41.3090539], [-71.8581753, 41.3090421], [-71.8581248, 41.3090504], [-71.8580865, 41.3090765], [-71.8580708, 41.3091135], [-71.8580818, 41.3091515], [-71.8581166, 41.3091802], [-71.8581659, 41.309192], [-71.8582164, 41.3091838], [-71.8582547, 41.3091576], [-71.8582704, 41.3091206], [-71.8582594, 41.3090826], [-71.8582246, 41.3090539]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000da67df26edf651c0c39904148fa744400aef1758ecf651c0284b08b18ea74440bdf84784ebf651c06968a8f68ea74440e7a8a3e3eaf651c028bb99d18fa74440c3e9c9a1eaf651c045a0fa0791a74440bd12edcfeaf651c03201bf4692a74440e749e361ebf651c00ec97f3793a74440b7c2aa30ecf651c0a9177c9a93a7444004b97a04edf651c0fcb9b25593a74440da081fa5edf651c0a9a7ea7992a74440fdc7f8e6edf651c08cc2894391a74440039fd5b8edf651c09f61c50490a74440da67df26edf651c0c39904148fa74440",-71.8581706,41.309117058333335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.B.c=T(0,0)  # stage-5: fence/opening planes proud, outward from pavilion centre
    # stage-1 massing: steep decagonal hip roof, eaves pulled back to pier line
    import math as _m
    _pts=[(8.1*_m.cos(_m.radians(18+36*i)),8.1*_m.sin(_m.radians(18+36*i))) for i in range(10)]
    s.cyl(0,0,8.15,0,0.18,mat='trim',seg=10)  # concrete floor
    for _u,_v in _pts:
        s.cyl(_u,_v,0.66,0,1.1,mat='wall',seg=9); s.cyl(_u,_v,0.58,1.1,3.35,mat='wall',seg=9)  # rough cobblestone piers, slightly battered
    s.cone(0,0,8.55,3.35,7.8,mat='roof',seg=10); s.cyl(0,0,0.06,7.8,8.6,mat='accent',seg=6); s.box(-0.45,0.45,-0.05,0.05,8.42,8.52,mat='accent')  # finial/weathervane bar
    _eave=[(8.45*_m.cos(_m.radians(18+36*i)),8.45*_m.sin(_m.radians(18+36*i))) for i in range(10)]
    s.prism(_eave,3.02,3.35,mat='trim')  # canopy fascia
    for i in range(40):  # scalloped canopy edging
        _a=_m.radians(9*i); s.cyl(8.38*_m.cos(_a),8.38*_m.sin(_a),0.27,2.82,3.08,mat='trim',seg=8)
    # stage-2 identity: match-boarded central housing + 20 suspended horses two abreast
    import math as _m
    s.cyl(0,0,1.95,0.18,3.0,mat='trim',seg=10); s.cone(0,0,2.05,3.0,3.55,mat='accent',seg=10)
    for i in range(10):
        _a=_m.radians(18+36*i); _u,_v=1.97*_m.cos(_a),1.97*_m.sin(_a)
        s.B.g.box('accent',[_u,1.6,-_v],[0.16,2.5,0.08],yaw=-(_a+_m.pi/2))  # housing board/stencil stripes
    for i in range(10):
        _a=_m.radians(36*i+8); _tx,_ty=-_m.sin(_a),_m.cos(_a)  # tangent = direction of travel
        for _r in (3.55,5.55):  # two abreast, two rows/sizes
            _u,_v=_r*_m.cos(_a),_r*_m.sin(_a); _s=1.0 if _r<4 else 1.12
            s.B.g.box('accent',[_u,1.62,-_v],[1.65*_s,0.62,0.38],yaw=-(_a+_m.pi/2))  # body, tangent to travel
            s.B.g.box('accent',[_u+_tx*0.92*_s,2.08,-(_v+_ty*0.92*_s)],[0.66*_s,0.78,0.30],yaw=-(_a+_m.pi/2))  # neck/head
            s.B.g.box('accent',[_u-_tx*0.9*_s,1.78,-(_v-_ty*0.9*_s)],[0.44,0.66,0.18],yaw=-(_a+_m.pi/2))  # tail/rump
            s.B.g.box('trim',[_u,2.0,-_v],[0.66,0.17,0.46],yaw=-(_a+_m.pi/2))  # saddle
            for _lx,_ly in ((0.62,0.14),(0.62,-0.14),(-0.62,0.14),(-0.62,-0.14)):  # dangling legs
                _px=_u+_tx*_lx*_s-_ty*_ly; _py=_v+_ty*_lx*_s+_tx*_ly
                s.cyl(_px,_py,0.055,0.86,1.38,mat='accent',seg=6)
            s.cyl(_u-_tx*0.55,_v-_ty*0.55,0.03,1.75,3.15,mat='accent',seg=5)  # rump chain
            s.cyl(_u+_tx*0.62,_v+_ty*0.62,0.035,2.1,3.15,mat='accent',seg=5)  # pommel bar
    # stage-3: white picket fence on pale two-foot cinderblock base; entrance arch SE bay
    import math as _m
    _pts=[(8.1*_m.cos(_m.radians(18+36*i)),8.1*_m.sin(_m.radians(18+36*i))) for i in range(10)]
    for i in range(10):
        if i==7: continue  # entrance bay
        _a,_b=_pts[i],_pts[(i+1)%10]
        s.seg(_a,_b,0,0.61,'trim',off=0.02); s.seg(_a,_b,0.61,1.45,'trim',off=-0.03)  # cinderblock base (two feet) + picket fence plane behind pickets
        s.rail((_a,_b),0.61,1.52,n=13)
        s.seg(_a,_b,1.40,1.52,'trim',off=0.06); s.seg(_a,_b,0.66,0.76,'trim',off=0.06)
    _ea=_m.radians(288); _ex,_ey=10.0*_m.cos(_ea),10.0*_m.sin(_ea); _tx,_ty=-_m.sin(_ea),_m.cos(_ea)
    for _sgn in (-1,1):  # cobblestone entrance piers
        s.cyl(_ex+_tx*1.7*_sgn,_ey+_ty*1.7*_sgn,0.48,0,3.55,mat='wall',seg=9)
        s.B.g.box('trim',[_ex+_tx*0.85*_sgn,3.85,-(_ey+_ty*0.85*_sgn)],[2.1,0.34,0.36],yaw=-_ea)  # arch arms, radial
    s.B.g.box('accent',[_ex,4.18,-_ey],[2.7,0.6,0.16],yaw=-(_ea+_m.pi/2))  # plain sign band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.35m/total 7.8m from documented storeys/form and nomination photos; Overture height 4.244632244110107.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
