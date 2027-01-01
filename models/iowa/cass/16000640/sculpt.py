#!/usr/bin/env python3
"""Hotel Whitney, 222 Chestnut St. Atlantic (16000640).
Section 7 read: three-story two-part Commercial Style block, rectangular ~140x50 ft, tan brick running bond on west/south, red common brick north/east, corbeled brick cornice with stone coping, brick belt course between first/second stories, west windows in pairs, south windows regular, stone sills, recessed center west entry in black Vitrolite with double doors/transom, side wood door, Vitrolite niche, canopy with brackets/colored-glass fringe/hanger rods, flanking storefronts with dark soldier-course lintels and stucco bulkheads; south first story six storefront-scale openings plus distinct east opening with W nameplates, light brick pilasters. Photos in nomination text viewed (Photos PDF is a 1965-byte placeholder, not digitized). Index candidate was the middle 884 m2 slice of a subdivided block; the northern 603.6 m2 slice is 40x15.3 m = documented 140x50 ft hotel, modelled; footprint_problem one-of-several (block split into stacked Overture slices).
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '165461c7-8a6c-4a40-9251-5e95921e375b', 'version': 1, 'outline': [[-95.012346, 41.4089122], [-95.0128201, 41.4089154], [-95.0128218, 41.4087784], [-95.0123477, 41.408775], [-95.012346, 41.4089122]]},
]
import sys
from pathlib import Path
REF="16000640"; NAME="Hotel Whitney"; GERS="165461c7-8a6c-4a40-9251-5e95921e375b"
EAVE=11.2; TOTAL=11.8
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.5, 0.27, 0.2, 1]; ACCENT=[0.16, 0.15, 0.16, 1]; TEXTURE="brick"  # stage-5: roof mat recoloured red-brown, reused for red common-brick N/E elevations; TEXTURE="brick"
ANCHOR=(-95.01258390, 41.40884525)
WKB="01030000000100000005000000218fe046cac057c0bcf7263c57b44440d08e650bd2c057c056eafe5657b4444041eb8612d2c057c0d6a7c1d952b4444093eb014ecac057c011363cbd52b44440218fe046cac057c0bcf7263c57b44440"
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
    s.B.c=s.T(0,0)  # stage-5 plan centre, outward offsets point out
    s.walls(-19.8,19.8,-7.6,7.6,0,11.2)  # 140x50 ft three-story block, tan brick W/S
    s.seg((-19.8,7.6),(19.8,7.6),0,11.2,mat="roof",off=0.07)  # stage-5: red common brick north elevation, proud overlay
    s.seg((19.8,-7.6),(19.8,7.6),0,11.2,mat="roof",off=0.07)  # stage-5: red common brick east elevation
    s.box(-20.1,20.1,-7.9,7.9,11.2,11.8,mat="accent")  # stage-5: dark roof slab (roof mat now red brick for N/E)
    W=((-19.8,7.6),(-19.8,-7.6)); S=((-19.8,-7.6),(19.8,-7.6)); N=((19.8,7.6),(-19.8,7.6)); E=((19.8,-7.6),(19.8,7.6))
    s.win(W,0.5,2.8,0.25,3.7,kind="door")  # recessed Vitrolite main entry, west center
    for t in (0.16,0.84): s.win(W,t,3.4,0.7,3.9)  # flanking storefronts
    for t in (0.14,0.24,0.40,0.50,0.60,0.76,0.86):  # west windows in pairs
        s.win(W,t,1.05,5.0,7.4); s.win(W,t,1.05,8.5,10.7)
    for i in range(11):
        t=(i+0.5)/11; s.win(S,t,1.15,5.0,7.4); s.win(S,t,1.15,8.5,10.7)  # south regular bays
    for i in range(7):
        t=(i+0.5)/7
        if i<6: s.win(S,t,3.2,0.7,3.9)  # six south storefront-scale openings
        else: s.win(S,t,1.4,1.4,3.6)  # distinct east opening, W nameplates
    for i in range(9):
        t=(i+0.5)/9; s.win(N,t,1.05,5.0,7.4); s.win(N,t,1.05,8.5,10.7)
    for t in (0.3,0.7): s.win(E,t,1.05,5.0,7.4); s.win(E,t,1.05,8.5,10.7)
    s.band(-19.8,19.8,-7.6,7.6,10.55,11.25,off=0.17)  # corbeled cornice, stone coping
    s.band(-19.8,19.8,-7.6,7.6,4.25,4.65,off=0.1)  # brick belt course 1st/2nd
    s.box(-20.15,-19.75,-2.1,2.1,0,4.15,mat="accent")  # black Vitrolite entry surround
    s.box(-21.3,-19.8,-2.3,2.3,3.95,4.25,mat="accent")  # entry canopy
    for v in (-1.9,-0.65,0.65,1.9):  # stage-5: brackets + hanger rods (no ground columns)
        s.box(-20.55,-19.8,v-0.09,v+0.09,3.45,3.95,mat="accent")  # bracket under canopy
        s.column(-21.15,v,4.25,6.3,r=0.035,mat="accent")  # hanger rod to facade
    for i in range(9):  # coloured-glass fringe along canopy edge (alternating trim/accent)
        v=-2.05+i*0.51; s.box(-21.38,-21.22,v,v+0.36,3.58,3.95,mat="trim" if i%2 else "accent")
    s.box(-20.2,-19.78,2.35,3.35,0.4,3.6,mat="accent")  # stage-5: Vitrolite niche beside entry
    s.win(W,0.335,1.0,0.2,3.4,kind="door")  # side wood door
    for t in (0.19,0.31,0.5,0.69,0.81): s.win(W,t,0.9,9.15,10.05,kind="disc",mat="trim")  # cast-plaster medallions, west 3rd story
    for v in (-6.4,-3.4,3.4,6.4): s.box(-20.08,-19.74,v-0.28,v+0.28,4.65,11.05,mat="trim")  # stone pilaster framing, west upper stories
    for i in range(6):  # dark soldier-course lintels + stucco bulkheads, south storefronts
        u=-19.8+(i+0.5)*39.6/7
        s.box(u-1.75,u+1.75,-7.92,-7.6,3.9,4.28,mat="accent"); s.box(u-1.6,u+1.6,-7.9,-7.62,0,0.7,mat="trim")
    for v in (-5.0,5.0):  # west storefront lintels/bulkheads
        s.box(-20.12,-19.8,v-1.85,v+1.85,3.9,4.28,mat="accent"); s.box(-20.1,-19.82,v-1.7,v+1.7,0,0.7,mat="trim")
    for u in (-14,-7,0,7,14): s.box(u-0.3,u+0.3,-7.85,-7.55,0.5,4.25,mat="trim")  # south light-brick pilasters
    for v in (-5.2,5.2): s.box(-20.05,-19.75,v-0.3,v+0.3,7.9,11.0,mat="trim")  # stone pilasters/medallion piers, west
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprint_problem": "one-of-several"}))
