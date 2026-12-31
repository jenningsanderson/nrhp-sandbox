#!/usr/bin/env python3
"""Huguenot House (W of Taylors Bridge on DE 9, Taylors Bridge).
Evidence: Text Sec.7 + Photos pp.1-2 viewed (front from NE; rear/wing view). 'four-bay brick structure with a lower brick wing to the west'; originally three-bay side-hall, bay + wing added; north front Flemish bond, belt course/pent-eave evidence, portal 'west center bay' with rectangular light + cantilevered shed roof; 'roof on the south facade, like the north, contains no dormers and is terminated by the chimney stacks at the east and west gable walls'; south east-center bay blank; east gable stuccoed with 'two symmetrically placed circular windows in the gable', west gable rectangular; lower wing rebuilt, early Flemish patch at junction. Photos: shutters, shed hood over door, wing with white siding east face + shed lean-to, brick south gable.
MATCH: REASSIGNED: top candidate 8f3e45fc (score 90, point-in-footprint, 734.6 m2 unnamed Microsoft ML diamond) rejected as merged farm-complex blob far larger than a 4-bay house + wing; chosen candidate 1, exact name 'Huguenot House', score 25.0, dist 63.2 m, 272.4 m2, centroid matches published coordinates 39.400454,-75.615802 (798 Taylors Bridge Road) vs candidate centroid 39.40041,-75.61577. NRHP point sits in the southern ML blob, ~63 m south of the named house.
Form (stage-5, shrunk from oversized footprint per judge/Photos): Main u[-3.1,11.5] v[0,8.1] (u=NE axis, north front v+ side) 4 bays at 3.4 m spacing, gable axis u, end chimneys, circular east-gable windows; lower west wing u[-9.6,-3.1] v[-5.0,5.5] gable axis v, white-sided east face + white lean-to on south-east side. Footprint (272 m2) judged too big; model now sits inside it.
Uncertainties: Main/wing split at u=-3.1 inferred from footprint notch; wing north face flush with main front in footprint though Photo p.1 wing is tree-hidden; wing material mixed brick/white siding approximated; anchor unverified, reassigned match flagged.
Frame u at 36 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000545"; NAME="Huguenot House"; GERS="8cef2cc2-3bbd-494d-b557-39e5ab8623fa"
ANG=36; EAVE=6.2; TOTAL=8.9
WALL=[0.42, 0.24, 0.18, 1]  # red brick (Photos pp.1-2), not pale beige
ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.14, 0.17, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-75.6157412, 39.40041721428572)
FOOTPRINTS=[
 {'gersId': '8cef2cc2-3bbd-494d-b557-39e5ab8623fa', 'version': 2, 'outline': [[-75.6156741, 39.4005327], [-75.6159129, 39.4003979], [-75.6158014, 39.4002798], [-75.615726, 39.4003224], [-75.6157817, 39.4003814], [-75.6156182, 39.4004736], [-75.6156741, 39.4005327]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P, Builder, install_panelization
# panelize large walls/openings: painter-sorted flat renderer otherwise
# draws single-quad wall wedges over the south windows
install_panelization(Builder,[True,1.8])
PTS=footprint_from_wkb("01030000000100000007000000a21f573467e752c042bdcfa744b34340cfabf01d6be752c08cf1063d40b343402f75464a69e752c0ed1f555e3cb343400053060e68e752c099edafc33db343406bbea5f768e752c09e769db23fb34340a2f4e04966e752c0a8740bb842b34340a21f573467e752c042bdcfa744b34340",-75.6157412,39.40041721428572)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.3,11.7,-0.2,8.3,0,0.35,mat='trim'); s.box(-9.8,-3.1,-5.2,5.7,0,0.35,mat='trim')
    s.walls(-3.1,11.5,0,8.1,0,6.2)  # main block, 4 bays, 2 story + attic, no dormers
    s.roof_gable(-3.1,11.5,0,8.1,6.2,8.9,axis="u",over=0.3)
    # lower west wing: narrower/shorter than footprint block (Photos p.2);
    # brick gables/west face, white siding on east face (trim, whitened)
    s.walls(-9.6,-3.1,-5.0,5.5,0,4.6,sides="NSW")
    s.seg((-3.1,-5.0),(-3.1,0.0),0,4.6,mat='trim')  # white-sided east face S of main
    s.roof_gable(-9.6,-3.1,-5.0,5.5,4.6,6.4,axis="v",over=0.25)
    s.walls(-3.1,-0.7,-5.0,-0.2,0,2.7,mat='trim')  # white shed lean-to, wing east/south side (Photo p.2)
    s.roof_shed_u(-3.1,-0.5,-5.0,-0.2,3.3,2.7,over=0.15)
def openings(s):
    bays=[-0.8,2.6,6.0,9.4]  # four north-front bays; portal west-center bay u=2.6
    for i,u in enumerate(bays):
        if i==1: s.win(((u-0.6,8.1),(u+0.6,8.1)),0.5,1.2,0.35,2.9,"door")
        else: s.win(((u-0.55,8.1),(u+0.55,8.1)),0.5,1.1,1.0,3.1)
        s.win(((u-0.55,8.1),(u+0.55,8.1)),0.5,1.1,3.9,5.9)
    for i,u in enumerate(bays):  # south face; east-center bay (i=2) blank on first floor per text
        # outward() flips vs footprint centroid (v=-1.16, north of it here),
        # which buried accent behind trim as pale X shapes; build() centres
        # B.c on the main block so south offsets point south
        if i!=2: s.win(((u-0.55,0),(u+0.55,0)),0.5,1.1,1.0,3.1)
        s.win(((u-0.55,0),(u+0.55,0)),0.5,1.1,3.9,5.9)
    s.win(((1.1,0),(2.0,0)),0.5,0.9,0.35,2.8,"door")  # south door (Photo p.2)
    for v in (2.2,5.9):  # east gable: paired windows + circular gable windows
        s.win(((11.5,v-0.5),(11.5,v+0.5)),0.5,1.0,1.0,3.0); s.win(((11.5,v-0.5),(11.5,v+0.5)),0.5,1.0,3.9,5.8)
        s.win(((11.5,v-0.4),(11.5,v+0.4)),0.5,0.75,6.7,7.5,"disc")
    s.B.c=list(s.T(-6.35,0.25))  # wing centre: east-face offsets point east
    for v in (-3.2,0.3,3.8):  # wing west face
        s.win(((-9.6,v-0.5),(-9.6,v+0.5)),0.5,1.0,1.0,2.9)
    for u in (-8.3,-5.6):  # wing south brick gable: two upper windows (Photo p.2)
        s.win(((u-0.45,-5.0),(u+0.45,-5.0)),0.5,0.9,3.1,4.3)
    s.win(((-8.75,-5.0),(-7.85,-5.0)),0.5,0.9,1.0,2.9)  # south gable ground window, W of lean-to
    for v in (-3.9,-1.4):  # white east face upper windows above lean-to roof
        s.win(((-3.1,v-0.45),(-3.1,v+0.45)),0.5,0.9,3.4,4.4)
    s.win(((-2.35,-5.0),(-1.45,-5.0)),0.5,0.9,1.0,2.2)  # lean-to south window
    s.win(((-0.7,-3.2),(-0.7,-2.1)),0.5,1.1,0.2,2.4,"door")  # lean-to east door
    for u in (-8.0,-4.8): s.win(((u-0.5,5.5),(u+0.5,5.5)),0.5,1.0,1.0,2.9)  # wing north face
def refine(s):
    s.band(-3.1,11.5,0,8.1,3.55,3.78,mat='trim',off=0.07)  # belt course / pent-eave line, north front
    s.band(-3.1,11.5,0,8.1,0.35,0.7,mat='trim',off=0.09)  # beveled water table
    # full gable-end chimney stacks (brick) at both main gable ends
    for u0,u1 in ((10.55,11.5),(-3.1,-2.15)):
        s.box(u0,u1,3.3,4.8,6.4,10.0,mat='wall')
        s.box(u0-0.09,u1+0.09,3.21,4.89,9.86,10.0,mat='trim')
    s.chimney(-6.35,4.4,5.2,7.4,w=0.8)  # wing stack near north end of wing ridge
    s.roof_shed_v(1.6,3.6,8.1,9.3,3.35,3.0,over=0.12)  # cantilevered shed hood over north portal
    s.steps(((2.0,8.1),(3.2,8.1)),0.5,w=1.6,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.B.c=list(s.T(4.2,4.05))  # main-block centre for outward() (see openings)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/ridge 8.9 m (2 story + attic, Photos), lower wing eave 4.6/ridge 6.8; Overture height 4.51 m below ridge, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: light brick pattern + baseColorFactor=WALL so flat renderers
    # that ignore the wall texture still read red brick vs white siding;
    # trim (white siding/lean-to/shutters) -> near-white
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=5,wall_color_from_stage=5)
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim":
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.93,0.92,0.88,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
