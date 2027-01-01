#!/usr/bin/env python3
"""American Legion Memorial Building, 201 Poplar St. Atlantic (06001121).
Section 7 read: 1929-30 Atlantic Armory, two-story brick/stone-veneered tile, Modernistic/Art Deco, 103x62 ft exclusive of 1953 vehicle storage 81x29 ft at south side; two-story front head house (entry/stairs/offices), two-story open drill hall bulk, raised central stone pavilion on symmetrical main (east) facade with flanking red-brick wings, broad square engaged columns with stepped concentric-square capitals, stone cornice with inscription and bull/Classical motifs continued along side wings/walls, three two-story entrance bays with fluted engaged columns, doors below windows above, stone spandrels naming WWI battles; drill-hall end walls gable profile, roof vaulted/semicircular, east gable hidden by head house; vehicle storage flat roof, finished east facade, five square windows on sidewall, large garage door west end, concrete-block south/west walls. Photos viewed. Index candidate was a 60 m2 ML fragment; the 2559 m2 rectangle is the whole parcel/block incl. parking, far larger than 103x62+vehicle plan, so building is modelled at its documented size against the rectangle's east/north edges; footprint_problem too-big (placement against those edges is the main uncertainty).
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '730c03d9-98f1-44c5-9dc4-2e8624f9a5bb', 'version': 2, 'outline': [[-95.0142691, 41.4087036], [-95.0142664, 41.4081564], [-95.0137627, 41.4081578], [-95.0137654, 41.408705], [-95.0142691, 41.4087036]]},
]
import sys
from pathlib import Path
REF="06001121"; NAME="American Legion Memorial Building"; GERS="730c03d9-98f1-44c5-9dc4-2e8624f9a5bb"
EAVE=10.8; TOTAL=12.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.8, 0.74, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-95.01401590, 41.40843070)
WKB="01030000000100000005000000fa75f1c8e9c057c0f5e0496650b44440a05b9ebde9c057c099d30a783eb44440e699f27ce1c057c0bc4dc9833eb444403fb44588e1c057c0185b087250b44440fa75f1c8e9c057c0f5e0496650b44440"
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
    s.B.c=s.T(5,16)  # stage-5 plan centre, outward offsets point out
    # documented 103x62 ft plan set against east/north edges of oversize parcel rectangle
    s.walls(12.5,21,11.5,30.4,0,10.8)  # two-story head house, east front
    s.box(12.2,21.3,11.2,30.7,10.8,11.35,mat="roof")
    s.walls(-10.4,12.5,11.5,30.4,0,8.6,sides="NSW")  # drill hall walls
    for i in range(9):  # stage-5: low vaulted/semicircular drill-hall roof (stepped barrel, ridge 10.1 < head house, behind parapet)
        v0=11.5+18.9*i/9; v1=11.5+18.9*(i+1)/9; vm=(v0+v1)/2
        h=8.6+1.5*(1-((vm-20.95)/9.45)**2)**0.5
        s.box(-10.65,12.75,v0,v1,8.45,h,mat="roof")
    s.walls(-10.4,14.3,2.7,11.5,0,4.6,sides="SEW")  # 1953 vehicle storage, south side
    s.box(-10.7,14.6,2.4,11.8,4.6,5.05,mat="roof")
    E=((21,11.5),(21,30.4)); N=((12.5,30.4),(21,30.4)); S=((21,11.5),(12.5,11.5))
    for t in (0.38,0.5,0.62):  # three two-story entrance bays, raised central pavilion
        s.win(E,t,1.7,1.5,4.6,kind="door"); s.win(E,t,1.5,6.0,9.3)
    for t in (0.14,0.24,0.76,0.86):
        s.win(E,t,1.3,1.9,4.4); s.win(E,t,1.3,6.2,9.1)  # flanking brick side wings
    for seg in [((-10.4,30.4),(12.5,30.4)),((12.5,11.5),(-10.4,11.5))]:
        for t in (0.15,0.35,0.55,0.75,0.92): s.win(seg,t,1.5,3.4,7.6)  # drill-hall industrial sash
    for t in (0.15,0.32,0.5,0.68,0.85): s.win(((-10.4,2.7),(14.3,2.7)),t,1.5,1.7,3.7)  # five square vehicle-storage windows
    s.win(((-10.4,11.5),(-10.4,2.7)),0.5,3.6,0.15,3.9,kind="door")  # large west garage door
    for i in range(8): s.box(20.85,21.3,17.6+6.7*i/8,17.6+6.7*(i+1)/8,0,11.15,mat="wall")  # stage-5: pavilion toned to brick field, segmented (was overpowering cream slab overdrawing bays)
    s.box(21.28,21.45,17.6,18.05,0,11.15,mat="trim"); s.box(21.28,21.45,23.85,24.3,0,11.15,mat="trim")  # stone pavilion edge piers
    s.box(21.28,21.45,17.6,24.3,10.55,11.15,mat="trim")  # stone pavilion head band
    for t in (0.38,0.5,0.62):  # stage-5: battle-name spandrel panels between doors and windows above
        v=11.5+18.9*t; s.box(21.3,21.52,v-0.95,v+0.95,4.75,5.85,mat="trim")
    for t in (0.2,0.35,0.65,0.8): s.win(E,t,0.8,10.0,10.8,kind="disc",mat="accent")  # bull/Classical cornice motifs suggested
    for v in (17.9,20.2,21.8,24.0): s.box(21.3,21.62,v-0.32,v+0.32,1.2,10.6,mat="trim")  # engaged columns
    for v in (17.9,24.0): s.box(21.25,21.7,v-0.55,v+0.55,9.7,10.65,mat="trim")  # stepped square capitals
    s.band(12.5,21,11.5,30.4,9.85,10.85,off=0.17)  # inscribed stone cornice, bull/Classical motifs
    s.band(-10.4,12.5,11.5,30.4,7.9,8.65,off=0.13)  # cornice continued along drill-hall side walls
    s.band(-10.4,21,11.5,30.4,0,1.25,off=0.1)  # stone water table / raised basement
    s.box(19.5,21.5,11.5,30.4,0,1.5,mat="trim"); s.steps(((21.5,17.6),(21.5,24.3)),0.5,w=4.2,top=1.5,n=5)  # raised monumental entrance
    s.chimney(-8.5,27.5,9.5,14.0,w=1.1,mat="wall")
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprint_problem": "too-big"}))
