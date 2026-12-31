#!/usr/bin/env python3
"""S. Hata Building (91001087), 318 Kamehameha Ave, Hilo. Evidence: two-story reinforced-concrete
109x60 ft main block (1912), five bays, fourteen round-arched second-floor windows (3+8+3),
pilasters, plate-glass storefronts, metal awning on wrought-iron brackets, frieze/parapet with
pediment-shaped end bays; connected rear two-story wood building facing Punahoa St (1919, 14 lower
bays, 13 upper double-hung, drop siding, corrugated shed awning, bracketed cornice hiding shed roof);
two-story wood residential block above the roofed link. Photos: front from Kamehameha (1981) and
rear from Punahoa (1991) viewed. OSM-named footprint is the merged 3-building complex (1184 m2,
3 floors); main arched facade on SE long edge, rear wood facade on NW segmented edge.
Local frame u NE along facades, v NW. Anchor = footprint ring vertex-mean. No args."""
import math, sys
from pathlib import Path
REF = "91001087"; NAME = "S. Hata Building"
GERS = "ebc9ae50-e424-4572-ae0b-959a71d7b9f3"
FOOTPRINTS=[
 {'gersId': 'ebc9ae50-e424-4572-ae0b-959a71d7b9f3', 'version': 1, 'outline': [[-155.0854175, 19.7237448], [-155.0854679, 19.7237167], [-155.0852321, 19.7235173], [-155.0849134, 19.7237086], [-155.0851767, 19.7238859], [-155.0852561, 19.7238349], [-155.085334, 19.7237914], [-155.0854175, 19.7237448]]},
]
ANG = 32; EAVE = 8.2; TOTAL = 11.2
WALL = [0.82, 0.78, 0.7, 1]; ROOF = [0.6, 0.59, 0.56, 1]  # concrete-grey roof
ACCENT = [0.34, 0.25, 0.17, 1]; TEXTURE = "stucco"  # accent = warm wood: rear/residential
ANCHOR = (-155.0852769, 19.72374305)
WKB = "0103000000010000000800000032207bbdbb6263c06aa6d65647b93340736b2d27bc6263c0ad11667f45b933403942ab38ba6263c01997056e38b93340c07f4e9cb76263c07dd580f744b93340339c7cc4b96263c018891a9650b933401b29006bba6263c01434773e4db9334094675e0ebb6263c04520a8644ab9334032207bbdbb6263c06aa6d65647b93340"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    # main concrete block: SE facade v=-23.5, depth ~18.5 m (60 ft), NE end
    # cut by the merged polygon's slanted NE boundary
    # prism cap closes the whole main block incl. slanted NE end, behind parapet
    s.prism([(-9.2,-23.5),(30.3,-23.4),(22.0,-5.0),(-9.0,-5.0)],0,8.2,"wall",cap="roof")
    # rear 1919 wood block facing Punahoa (NW segmented edge v~8)
    s.prism([(-18.5,8.1),(17.3,7.8),(14.0,-4.0),(-12.0,-4.0)],0,7.8,"accent")  # wood, vs concrete front
    s.roof_shed_v(-16,16,-4.0,8.0,7.5,8.3,over=0.25)  # shed slopes down to link
    # two-story wood residential block above the link (1991 rear photo)
    s.walls(-2,12,-6.0,2.0,7.6,10.6,mat="accent")  # wood residential block
    s.roof_hip(-2,12,-6.0,2.0,10.6,11.2,inset=3.0,over=0.4)

def openings(s):
    front=((-9.2,-23.5),(30.3,-23.4))   # Kamehameha facade, 39.5 m in footprint
    # fourteen arched windows: end bays 3 each, middle bays 8
    us=[-6.5,-4.3,-2.1, 1.5,4.0,6.5,9.0,12.0,14.5,17.0,19.5, 23.0,25.2,27.4]
    for u in us:
        s.win(front,(u+9.2)/39.5,1.05,4.6,7.3,"arch")
    for a,b in zip(us,us[1:]):  # inscribed discs between arches (text)
        s.win(front,((a+b)/2+9.2)/39.5,0.42,6.78,7.22,"disc",mat="accent")
    # storefronts: plate glass bays + inset double doors, centre stair door
    for u in (-5.5,2.5,18.5,26.0):
        s.win(front,(u+9.2)/39.5,4.6,0.55,3.35)
    for u in (-0.5,10.5,22.0):
        s.win(front,(u+9.2)/39.5,1.7,0.1,3.3,"door")
    rear=((17.3,7.8),(-18.5,8.1))       # Punahoa facade
    for i in range(13):                  # thirteen upper double-hung, random rhythm
        u=15.0-i*2.55+(0.35 if i%3==1 else 0)
        s.win(rear,(17.3-u)/35.8,0.95,4.5,6.7,mat="trim")
    for i in range(14):                  # fourteen documented lower bays, narrower
        u=15.6-i*2.42
        kind="door" if i%2==0 else "rect"
        s.win(rear,(17.3-u)/35.8,1.15 if kind=="door" else 1.55,0.15,3.2,kind,mat="trim")
    for vseg in (((30.3,-23.4),(22.0,-5.0)),((-9.2,-23.5),(-9.0,-5.0))):
        for t in (0.35,0.7):
            s.win(vseg,t,1.1,4.6,6.9)
    # residential block windows, both long sides
    for seg in (((-2,2.0),(12,2.0)),((12,-6.0),(-2,-6.0))):
        for t in (0.18,0.38,0.58,0.78):
            s.win(seg,t,1.0,8.3,10.1,mat="trim")

def materials(s):
    front_u=[-8.6,-1.2,5.2,15.8,21.6,29.4]  # pilasters demarcating five bays
    for u in front_u:
        s.box(u-0.32,u+0.32,-23.85,-23.35,0,8.2,"trim")
    s.box(-9.2,30.3,-23.8,-23.3,7.45,8.2,"trim")        # frieze + belt course
    for u in (-5.0,25.5):                                 # true shallow pediments, end bays
        for v in (-23.8,-23.3):
            s.B.g.triangle("trim",P(s.T(u-3.4,v),8.2),P(s.T(u+3.4,v),8.2),P(s.T(u,v),9.05))
        for a,b in ((u-3.4,u),(u,u+3.4)):                 # sloping pediment faces
            ha,hb=(8.2,9.05) if a<u else (9.05,8.2)
            s.B.g.quad("trim",P(s.T(a,-23.8),ha),P(s.T(b,-23.8),hb),
                       P(s.T(b,-23.3),hb),P(s.T(a,-23.3),ha))
    # metal awning between floors on curvilinear brackets
    s.roof_shed_v(-9.0,30.0,-25.6,-23.4,3.55,4.05,over=0.05)
    s.brackets(((-9.0,-23.6),(30.0,-23.6)),3.6,n=18)
    # rear corrugated shed awning + bracketed cornice, drop-siding bands
    s.roof_shed_v(-18.0,17.0,8.0,10.0,4.05,3.6,over=0.05)
    s.box(-18.5,17.3,7.7,8.25,7.25,7.8,"trim")
    for h in (1.6,3.9,6.9):
        s.box(-18.5,17.3,7.85,8.18,h,h+0.14,"trim")

def build():
    s = UVSculptor(PTS, T, _th)
    s.shed_v_step = 100.0  # one continuous shed plane per awning/roof, no strips
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Main parapet 8.2 m, residential block above link to 11.2 m; two-story concrete + rear wood.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
