#!/usr/bin/env python3
"""Cass County Court House, 5 W. 7th St. Atlantic (03000819).
Section 7 read: 1934 PWA Moderne, original 135x70 ft, front north, glazed gray brick, Bedford limestone foundation/cut stone, central section seven bays 3.5 stories ~38-40 ft, original 1.5-story wings at west/east ends half central height, raised basement, stepped brick pilasters, dentiled stone band, cast-bronze lettering, three tall center windows with decorative grills and Art Deco eagle block, rounded stone cornice bands, limestone entrance steps between cut-stone balustrades with Art Deco light standards, bronze/copper doors under transom with grillwork, stepped brickwork, fan-pattern entrance hood; east/west 3-story sections six narrow windows; south nine bays, center entrance canopy; ca.1984 correctional wing at west end ~70x83 ft matching brick, few windows. Photos viewed. Index candidate was a separate west 532 m2 block (garage/parking side); named candidate 'Cass County Courthouse' 1336.6 m2 is the courthouse merged with correctional wing, modelled as original plus lower west wing; footprint_problem too-big.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '93d4ff3c-380e-4280-96f0-9485e37131c9', 'version': 2, 'outline': [[-95.0141052, 41.4036505], [-95.0142966, 41.4036512], [-95.0142971, 41.403564], [-95.0143125, 41.4035641], [-95.0143133, 41.4034248], [-95.0139641, 41.4034236], [-95.013964, 41.4034384], [-95.0136589, 41.4034373], [-95.013659, 41.4034211], [-95.0135627, 41.4034208], [-95.0135615, 41.4036174], [-95.0136633, 41.4036177], [-95.0136633, 41.4036102], [-95.0141055, 41.4036118], [-95.0141052, 41.4036505]]},
]
import sys
from pathlib import Path
REF="03000819"; NAME="Cass County Court House"; GERS="93d4ff3c-380e-4280-96f0-9485e37131c9"
EAVE=12.2; TOTAL=12.8
WALL=[0.71, 0.69, 0.63, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.2, 0.23, 0.27, 1]; TEXTURE="brick"  # stage-5: lighter glazed gray brick, dark bronze/glass accent; TEXTURE="brick"
ANCHOR=(-95.01393764, 41.40353235)
WKB="0103000000010000000f000000072d7f19e7c057c0cc41d0d1aab344406a5c493ceac057c0de7eafd7aab344405e3b623eeac057c0e6eb32fca7b3444023dbf97eeac057c07aab09fda7b3444076d95482eac057c09b32816ca3b344405b34aec9e4c057c0a1377062a3b3444091d442c9e4c057c0acf996dea3b34440283394c9dfc057c047be5cd5a3b34440f392ffc9dfc057c01882774da3b34440823c1636dec057c05943f34aa3b3444005bf0d31dec057c05c8c26bca9b34440f3a908dcdfc057c01acbaabea9b34440f3a908dcdfc057c080aac07fa9b34440664cc11ae7c057c0cda32c8da9b34440072d7f19e7c057c0cc41d0d1aab34440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])  # stage-5 fine panels
# Stage-5 systemic fix: Builder.poly fan-triangulated regular rectangular
# windows; painter-sorted render overdrew fans as irregular shards. Emit
# 4-point outlines as one regular quad, others as offset-boosted fans,
# proud of wall panels; bands likewise proud.
def _quad_poly(self, a, b, t, width, outline, mat, off=0.07):
    n, L = self.outward(a, b); d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
    off = off*5.0 + 0.10
    cx = a[0] + (b[0]-a[0])*t + n[0]*off; cy = a[1] + (b[1]-a[1])*t + n[1]*off
    pts3 = [[cx + d[0]*u*width, h, -(cy + d[1]*u*width)] for u, h in outline]
    if len(pts3) == 4:
        self.g.quad(mat, *pts3, normal=[n[0], 0, -n[1]])
    else:
        cen = [sum(p[i] for p in pts3)/len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i + 1) % len(pts3)], normal=[n[0], 0, -n[1]])
Builder.poly = _quad_poly
_orig_strip = Builder.strip
def _proud_strip(self, a, b, h0, h1, mat, off):
    return _orig_strip(self, a, b, h0, h1, mat, off*2.4 + 0.14)
Builder.strip = _proud_strip

PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,-1)  # stage-5 plan centre, outward offsets point out
    s.walls(-1,23,-12,9,0,12.2)  # central 3.5-story section, seven bays
    s.box(-1.3,23.3,-12.3,9.3,12.2,12.8,mat="roof")
    s.walls(23,31.3,-12,9,0,6.2,sides="NES")  # east 1.5-story wing
    s.box(22.8,31.6,-12.3,9.3,6.2,6.7,mat="roof")
    s.walls(-10,-1,-12,9,0,6.2,sides="NWS")  # west original wing
    s.box(-10.3,-0.8,-12.3,9.3,6.2,6.7,mat="roof")
    s.walls(-31.3,-10,-12,13,0,6.6,sides="NWS")  # ca.1984 correctional wing, west
    s.box(-31.6,-9.8,-12.3,13.3,6.6,7.1,mat="roof")
    N=((-1,9),(23,9)); S=((23,-12),(-1,-12))
    for i in range(7):
        t=(i+0.5)/7
        if 2<=i<=4: s.win(N,t,1.7,4.6,11.2)  # three tall center courtroom windows
        else:
            s.win(N,t,1.4,1.8,4.3); s.win(N,t,1.4,6.2,8.6); s.win(N,t,1.4,9.4,11.4)
    s.win(N,0.5,2.6,0.4,3.9,kind="door")  # bronze/copper double doors + transom
    for i in range(9):
        t=(i+0.5)/9; s.win(S,t,1.35,1.8,4.3); s.win(S,t,1.35,6.2,8.6); s.win(S,t,1.35,9.4,11.4)
    s.win(S,0.5,2.2,0.3,3.6,kind="door")
    for seg in [((31.3,-12),(31.3,9)),((-1,9),(-1,-12))]:
        pass
    E=((31.3,-12),(31.3,9))
    for t in (0.25,0.5,0.75): s.win(E,t,1.2,1.8,4.6)
    for seg in [((23,-12),(23,9)),((-1,9),(-1,-12))]:  # stage-5: six narrow windows, 3-storey side sections (above wing roofs)
        for i in range(6): s.win(seg,(i+0.5)/6,0.7,7.0,11.0)
    s.win(((-31.3,13),(-10,13)),0.5,1.4,0.3,2.8,kind="door")  # correctional basement entrance, sparse openings
    s.band(-1,23,-12,9,11.55,12.25,off=0.16)  # rounded stone cornice bands
    s.band(-10,31.3,-12,9,5.65,6.25,off=0.13); s.band(-31.3,-10,-12,13,6.05,6.65,off=0.13)
    s.band(-31.3,31.3,-12,9,0,1.15,off=0.1)  # Bedford limestone foundation / raised basement
    for i in range(8):  # stepped brick pilasters between seven bays
        u=-1+i*24/7; s.box(u-0.32,u+0.32,8.9,9.3,4.4,11.6,mat="wall")
    s.box(8.6,13.4,8.95,9.22,11.0,11.55,mat="trim")  # lettering band over center bays
    for i in range(14):  # stage-5: cast-bronze lettering suggested as dark letter ticks (not literal text)
        u=8.85+i*0.33; s.box(u,u+0.17,9.2,9.36,11.12,11.44,mat="accent")
    s.box(10.35,11.65,8.95,9.4,9.55,10.85,mat="trim")  # stage-5: Art Deco eagle block over centre windows
    s.box(8.9,10.4,9.0,9.32,10.05,10.45,mat="trim"); s.box(11.6,13.1,9.0,9.32,10.05,10.45,mat="trim")  # eagle wings
    s.win(N,0.5,0.85,9.85,10.7,kind="disc",mat="accent")  # eagle body disc
    for i in (2,3,4):  # stage-5: decorative grills over three tall centre windows
        u=-1+(i+0.5)*24/7
        for du in (-0.55,0,0.55): s.box(u+du-0.045,u+du+0.045,9.02,9.22,4.6,11.2,mat="accent")
        s.box(u-0.85,u+0.85,9.02,9.22,7.85,7.98,mat="accent")
    for i in range(24):  # stage-5: dentiled stone band under north cornice
        u=-0.7+i*0.98; s.box(u,u+0.45,8.95,9.3,11.18,11.52,mat="trim")
    s.box(9.2,12.8,9,11.6,0,0.55,mat="trim"); s.steps(((9.2,11.6),(12.8,11.6)),0.5,w=3.4,top=0.9,n=4)  # limestone entrance steps
    for u in (8.9,13.1):
        s.box(u-0.28,u+0.28,9,11.6,0,1.25,mat="trim")  # cut-stone balustrades
        s.column(u,10.9,1.25,3.1,r=0.09,mat="accent"); s.box(u-0.24,u+0.24,10.66,11.14,3.1,3.75,mat="trim")  # Art Deco light standards
    s.box(9.0,13.0,9,10.1,4.05,4.35,mat="accent")  # fan-pattern entrance hood
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprint_problem": "too-big"}))
