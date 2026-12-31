#!/usr/bin/env python3
"""Pioneer Theater--Auditorium (04001528), 100 S. Virginia St., Reno.
Evidence read/viewed: 1961 Pioneer Theater-Auditorium: reinforced concrete, five post-tensioned concrete arches support gold-anodized aluminium geodesic dome 140ft diameter 500 faceted panels, stage loft steel/stucco rises behind dome, stucco under side arches, Low-E glass under front arches, plaza entrances. Photo1 gold geodesic dome, arches, stage loft behind.
MATCH: Top 7c5630a4 score105 dist0 area1898m2 name Pioneer Center point-in-footprint; shared with 13000011 point, resolved: this is Pioneer, library reassigned to exact-name candidate.
Frame: u at 0deg from east, u -26..26m, v -21..21m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81140715, 39.524285758333335), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.20); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="04001528"; NAME='Pioneer Theater--Auditorium'; GERS="7c5630a4-e027-43e9-8e28-80228b9a945b"
ANG=0; EAVE=2.2; TOTAL=16.8
U0,U1,V0,V1=-26,26,-21,21
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.78, 0.58, 0.22, 1]; ACCENT=[0.35, 0.42, 0.5, 1]; TEXTURE="stucco"
ANCHOR=(-119.81140715,39.524285758333335)
FOOTPRINTS=[
 {'gersId': '7c5630a4-e027-43e9-8e28-80228b9a945b', 'version': 3, 'outline': [[-119.8112656, 39.5244723], [-119.8112617, 39.5244631], [-119.811307, 39.5244699], [-119.8113861, 39.5244772], [-119.811474, 39.5244772], [-119.8115585, 39.5244684], [-119.811596, 39.5244617], [-119.8116362, 39.5243975], [-119.8116684, 39.5243282], [-119.8116879, 39.5242589], [-119.8116946, 39.5242175], [-119.8116429, 39.5241767], [-119.8115725, 39.5241337], [-119.8115089, 39.5241024], [-119.8115021, 39.5240991], [-119.8114317, 39.5240727], [-119.8113814, 39.5240908], [-119.811315, 39.5241213], [-119.8112467, 39.5241627], [-119.8111943, 39.5241994], [-119.8111613, 39.5242256], [-119.8111576, 39.5242168], [-119.8110066, 39.5242548], [-119.8111146, 39.5245103], [-119.8112656, 39.5244723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000ab178dc6ebf35dc0361488e821c34340d57f31b6ebf35dc0b93a5b9b21c3434004013274ecf35dc0421e66d421c3434075fbf6bfedf35dc0b3bfa21122c343407ae3a430eff35dc0b3bfa21122c343409d121093f0f35dc08ae4d0c721c343401f645930f1f35dc096c09c8f21c34340fbcff5d8f1f35dc0554d10751fc34340964c0460f2f35dc06eafbb2f1dc34340c543ceb1f2f35dc0871167ea1ac34340bf55e8cdf2f35dc0d53e1d8f19c34340f5e10ff5f1f35dc0a0e9db3818c343404f75c8cdf0f35dc0a11d26d016c343406e7a06c3eff35dc0a7e095c915c34340a90881a6eff35dc0782ee7ad15c34340039c397feef35dc0fb9c71d014c343404b6540acedf35dc03711476815c3434045f0bf95ecf35dc08951216816c343403a5f4777ebf35dc03b246bc317c34340e74c7f9beaf35dc09aca47f718c34340f9d11511eaf35dc0eddc0fd319c34340b8f99001eaf35dc0c3013e8919c34340c5f53988e7f35dc0b16202c81ac34340b813364de9f35dc024754c2723c34340ab178dc6ebf35dc0361488e821c34340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # geodesic dome approx: stacked faceted rings (cone segments) gold
    s.cyl(0,-2,21.3,0,2.2,mat='wall',seg=24)
    for i,(r0,r1,h0,h1) in enumerate([(21.3,20.2,2.2,5.5),(20.2,17.8,5.5,8.8),(17.8,14.2,8.8,11.8),(14.2,9.5,11.8,14.0),(9.5,4.0,14.0,15.5)]):
        s.cone(0,-2,r0,h0,h1,mat='roof',seg=12)  # faceted geodesic tiers
        s.cyl(0,-2,r1+.06,h1-.14,h1,mat='trim',seg=24)
    s.walls(-11,11,V0-2,V0+7,0,16.2)  # reduced stage loft
    s.box(-11.5,11.5,V0-2.5,V0+7.5,16.2,16.75,mat='trim')
    for u in range(-10,11,2): s.box(u-.14,u+.14,V0+6.9,V0+7.12,1.0,15.6,mat='trim')
    for cx in (-19,-9.5,0,9.5,19):  # five post-tensioned arches
        for dx in (-3.4,3.4): s.box(cx+dx-.55,cx+dx+.55,15.8,17.6,0,7.6,mat='trim')
        s.box(cx-3.95,cx+3.95,16.15,17.25,7.0,7.95,mat='trim')
        s.B.poly(s.T(cx-3.4,17.65),s.T(cx+3.4,17.65),.5,6.8,
                 [(-.5,4.6),(-.42,4.6),(0,7.0),(.42,4.6),(.5,4.6),(0,7.55)],"trim",0.06)
        s.box(cx-3.1,cx+3.1,16.55,16.85,.15,6.9,mat='accent')  # Low-E glass under arch
    for t in (.2,.5,.8): s.win(Bk,t,2.4,2.0,6.0)
    s.box(-16,16,V1,V1+3.5,0,.5,mat='trim')
    s.steps(F,.5,w=10,top=.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 2.2m/total 15.5m from nomination form, photo proportion and Overture height 3.2765917778015137.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.20)"}))
if __name__=="__main__":
    main()
