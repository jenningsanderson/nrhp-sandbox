#!/usr/bin/env python3
"""Ocracoke Light Station (77000110), SR 1326, Ocracoke.
Evidence: 1823 Ocracoke Light Station: conical whitewashed brick tower, 69ft to focal plane / 75ft above sea level, 5ft walls at base tapering, west doorway, four 2x3 sash windows (2 north, 2 south at base/half height), iron gallery with double railing, circular lens room with 12 trapezoidal panes, cast-iron dome/finial. REAL NPS Text+Photos PDFs read/viewed (photo: tower + keepers quarters from south, 1976). Keepers quarters/oil house are separate footprints, not modelled - one-of-several.
MATCH: score 54.4, dist 3.9m, area 49.7m2 named Ocracoke Lighthouse, margin 21.8; matched footprint is tower only (8m diameter), keeper context flagged not sculpted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.9m at -60.7deg, v depth 8.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000110"; NAME='Ocracoke Light Station'; GERS="7630558d-676d-495f-b326-8d8e8c845a42"
ANG=-60.71; EAVE=19.8; TOTAL=23.5; W=7.88; D=8.00
U0=-3.85; U1=4.03; V0=-3.85; V1=4.15; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.93, 0.92, 0.89, 1]; ROOF=[0.16, 0.17, 0.19, 1]; ACCENT=[0.14, 0.16, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.98603325789475,35.108978326315786)
FOOTPRINTS=[{'gersId': '7630558d-676d-495f-b326-8d8e8c845a42', 'version': 2, 'outline': [[-75.9859934, 35.1089966], [-75.9860032, 35.109006], [-75.9860163, 35.1090122], [-75.9860312, 35.1090144], [-75.9860461, 35.1090123], [-75.9860593, 35.1090062], [-75.9860692, 35.1089969], [-75.9860746, 35.1089853], [-75.9860755, 35.1089779], [-75.9860744, 35.1089705], [-75.9860686, 35.1089591], [-75.9860585, 35.1089499], [-75.9860451, 35.1089441], [-75.9860301, 35.1089423], [-75.9860153, 35.1089448], [-75.9860023, 35.1089512], [-75.9859928, 35.1089609], [-75.9859879, 35.1089726], [-75.9859881, 35.108985], [-75.9859934, 35.1089966]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001400000099c40f841aff52c00630c099f38d414016702aad1aff52c0ad889ae8f38d4140ab741ce41aff52c0b9ee9c1cf48d41407b359b221bff52c08365112ff48d41404bf619611bff52c04eae731df48d4140aa5a77981bff52c0d70748eaf38d4140f265fdc11bff52c0c56e449cf38d4140a49aa3d81bff52c0549ff53af38d4140c2f869dc1bff52c04e3ee2fcf28d414010dbccd71bff52c048ddcebef28d4140332779bf1bff52c0018d2d5ff28d4140575c1c951bff52c084b30012f28d41406338e85c1bff52c0cc4b59e1f18d4140c817fe1d1bff52c055d33fd2f18d4140c3b6eadf1aff52c0de8838e7f18d4140f81164a91aff52c0136ee81cf28d4140db858b811aff52c07805476ef28d41401c30fe6c1aff52c07e946cd0f28d4140b1efd46d1aff52c095607138f38d414099c40f841aff52c00630c099f38d4140",-75.98603325789475,35.108978326315786)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
    # Smooth conical whitewashed shaft (photo evidence): one frustum,
    # base diameter 7.7 m tapering to 3.7 m at the gallery, no stepped ledges.
    s.B.g.cylinder('wall',[0,0,0],3.85,EAVE,segments=28,radius_top=1.85)
    # Four small 2x3 sash windows (2 S, 2 N), inset on the tapered shaft:
    # shaft radius at window mid-height is 3.54 m (low) / 2.64 m (high).
    s.box(-0.35,0.35,-3.62,-3.42,2.4,3.8,mat='accent')  # south window low
    s.box(-0.35,0.35,-2.72,-2.52,11.3,12.7,mat='accent')  # south window high
    s.box(-0.35,0.35,3.42,3.62,2.4,3.8,mat='accent')  # north window low
    s.box(-0.35,0.35,2.52,2.72,11.3,12.7,mat='accent')  # north window high
    s.box(-3.79,-3.55,-0.5,0.5,0.1,2.6,mat='accent')  # west doorway
    # Brick pediment over the west doorway (photo evidence): triangular
    # gablet, front face proud of the shaft, slopes returning to it.
    g=s.B.g
    g.triangle('wall',P(T(-3.9,-0.85),2.6),P(T(-3.9,0.85),2.6),P(T(-3.9,0),3.35))
    g.quad('roof',P(T(-3.9,-0.85),2.6),P(T(-3.9,0),3.35),P(T(-3.3,0),3.35),P(T(-3.3,-0.85),2.6))
    g.quad('roof',P(T(-3.9,0),3.35),P(T(-3.9,0.85),2.6),P(T(-3.3,0.85),2.6),P(T(-3.3,0),3.35))
    s.cyl(0,0,3.15,19.8,20.25,mat='trim',seg=28)  # gallery deck
    # Iron gallery double railing: posts + mid and top rails at r=3.0 m.
    for i in range(24):
        a=2*math.pi*i/24
        s.cyl(3.0*math.cos(a),3.0*math.sin(a),0.035,20.25,21.25,mat='accent',seg=6)
        am=a+math.pi/24; mx,my=T(3.0*math.cos(am),3.0*math.sin(am))
        yaw=-(math.radians(ANG)+am+math.pi/2)  # tangent in glTF xz-plane
        for h0,h1 in ((20.65,20.73),(21.15,21.25)):
            g.box('accent',[mx,(h0+h1)/2,-my],[0.80,h1-h0,0.05],yaw=yaw)
    # Circular lens room, smaller than before, with 12 trapezoidal panes:
    # tapered glazing frustum divided by 12 mullions between sill/head rings.
    s.cyl(0,0,1.5,20.25,20.45,mat='roof',seg=24)  # lantern sill ring
    g.cylinder('accent',[0,20.45,0],1.45,1.5,segments=24,radius_top=1.25)
    for i in range(12):
        a=2*math.pi*i/12; u,v=1.36*math.cos(a),1.36*math.sin(a)
        s.box(u-0.045,u+0.045,v-0.045,v+0.045,20.45,21.95,mat='roof')  # mullion
    s.cyl(0,0,1.38,21.95,22.15,mat='roof',seg=24)  # lantern head ring
    s.cone(0,0,1.65,22.15,23.5,mat='roof',seg=24)  # cast-iron dome
    s.cyl(0,0,0.16,23.5,24.1,mat='accent',seg=8)  # finial (above total, small)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower shaft to gallery 19.8m (65ft), lantern/dome top 23.5m (~77ft); Overture height 3.61m rejected. Base diameter 7.6m tapering to 3.7m per NPS diameter figures, rooted in 8m footprint.',photo_credit="NRHP nomination / NC HPO extract (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
