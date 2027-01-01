#!/usr/bin/env python3
"""Atlantic High School, 1100 Linn St. Atlantic (02001248).
Section 7 read: 1937 Keffer & Jones Moderne, U-shaped, no additions to historic school; three-story classroom central block, tall one-story gymnasium wing, two-story junior-high/auditorium wing; light brown brick common bond, limestone belt-courses/coping/entrance facades, continuous limestone sills/lintels, symmetrical north front with projecting entrances (main at right/east, stone surround, vertical panels, chevrons to coping, inscribed plaque), groups of four windows between entrances separated by brick pilasters; south facade forms U with auditorium/gym entrances. 1965 junior high east is non-contributing. Photos viewed. Overture footprint 3823 m2 merges historic U with 1965 east building, so model is historic U only within west/central outline; footprint_problem too-big.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '01d38734-de1c-4783-af8d-abab59db955c', 'version': 2, 'outline': [[-95.0071239, 41.3995512], [-95.0071809, 41.3995518], [-95.007184, 41.3993946], [-95.0071703, 41.3993944], [-95.0071751, 41.3991496], [-95.0070942, 41.3991487], [-95.007094, 41.3991568], [-95.0070456, 41.3991564], [-95.0070458, 41.3991464], [-95.0070015, 41.399146], [-95.0070012, 41.3991639], [-95.006847, 41.3991625], [-95.0068473, 41.3991448], [-95.0068055, 41.3991445], [-95.006802, 41.399394], [-95.0067679, 41.3993937], [-95.0067681, 41.3993822], [-95.0065434, 41.3993806], [-95.0065433, 41.3993906], [-95.0065135, 41.3993904], [-95.0065164, 41.3991464], [-95.0061905, 41.3991442], [-95.006162, 41.39913], [-95.0060643, 41.3991273], [-95.0060556, 41.3991344], [-95.006006, 41.3991338], [-95.0060051, 41.3991813], [-95.0059651, 41.3991808], [-95.00596, 41.3994454], [-95.0059593, 41.399479], [-95.006093, 41.3994804], [-95.0060914, 41.3995626], [-95.0061675, 41.3995634], [-95.0061679, 41.3995424], [-95.0063382, 41.3995442], [-95.0067938, 41.3995492], [-95.0070147, 41.3995516], [-95.0070143, 41.3995716], [-95.0070754, 41.3995722], [-95.0071234, 41.3995728], [-95.0071239, 41.3995512]]},
]
import sys
from pathlib import Path
REF="02001248"; NAME="Atlantic High School"; GERS="01d38734-de1c-4783-af8d-abab59db955c"
EAVE=13.0; TOTAL=13.6
WALL=[0.62, 0.45, 0.32, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.78, 0.72, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-95.00663296, 41.39933390)
WKB="010300000001000000290000004761cdb774c057c0ed89647e24b34440f9a9e0a675c057c06a076d8324b344407c43e1b375c057c07999bc5c1fb3444029006b7a75c057c04f1a0f5b1fb344401df68c8e75c057c0121b875517b34440713f3b3b74c057c0d65efa4d17b34440dc7f643a74c057c0eefcec9117b344402a65636f73c057c09bfe918e17b34440bf243a7073c057c07728af3a17b3444078616bb672c057c0242a543717b34440194229b572c057c0351f7ccd17b34440d844662e70c057c012a5bdc117b344403864a82f70c057c02a2f432d17b34440b5fb55806fc057c06bf0be2a17b3444008e3a7716fc057c0fc1bb4571fb34440684aa1e26ec057c03ddd2f551fb34440fd0978e36ec057c061cdb7f41eb344404c4002356bc057c014d44be71eb3444082e096346bc057c037aa2e3b1fb34440e15e99b76ac057c00e2b81391fb34440cf38c3c36ac057c07728af3a17b34440f0c2d66c65c057c0adb13a2817b34440971e4df564c057c01e6d1cb116b34440158b845b63c057c06c38769a16b344404afd063763c057c0b35a05d616b344401b65fd6662c057c036ddfcd016b34440fd06376362c057c05f56725f18b34440b65a71bb61c057c07798405b18b3444063450da661c057c0d1c4e00621b34440daa61da361c057c02a38bc2022b3444003efe4d363c057c04eb27a2c22b344405cf22ecd63c057c035da05de24b3444014b35e0c65c057c0dbd6bbe424b344403d320c0e65c057c0c4ae923424b34440cb6d56d867c057c03b27ac4324b344403234434f6fc057c04d929d6d24b34440d7c5c8ed72c057c04188bf8124b34440ad461bec72c057c08834852925b34440cbe660ec73c057c005b28d2e25b344405382b4b574c057c0822f963325b344404761cdb774c057c0ed89647e24b34440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])  # stage-5: panel step kept (large plan)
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
    s.B.c=s.T(-3,2)  # stage-5 plan centre, outward offsets point out
    s.walls(-44,38,5.5,25,0,13)  # three-story north classroom block
    s.box(-44.3,38.3,5.2,25.3,13,13.6,mat="roof")
    s.walls(-46,-17,-21,5.5,0,10.5)  # tall one-story gymnasium wing (west leg of U)
    s.roof_gable(-46,-17,-21,5.5,10.5,12.9,axis="v",over=0.25)  # stage-5: gable roof (ridge N-S) behind south false front
    for i in range(12): s.box(-46.2+29.4*i/12,-46.2+29.4*(i+1)/12,-21.45,-20.75,0,11.5,mat="wall")  # stage-5: horizontal brick false front (segmented so painter render does not overdraw doors)
    s.box(-46.35,-16.65,-21.55,-20.65,11.5,11.85,mat="trim")  # false-front limestone coping
    s.walls(11,40,-21,5.5,0,9.5)  # two-story auditorium/junior-high wing (east leg)
    s.box(10.7,40.3,-21.3,5.8,9.5,10.1,mat="roof")
    s.walls(-35,-27,25,26.6,0,13.4,sides="NEW")  # west projecting entrance
    s.walls(20,29,25,26.6,0,13.8,sides="NEW")  # main (east) projecting entrance
    s.box(19.8,29.2,24.9,26.8,13.8,14.2,mat="trim")
    N=((-44,25),(38,25)); S=((38,5.5),(-44,5.5))
    for gx in (-22,-8,6):  # groups of four windows between entrances
        for k in range(4):
            u=gx+k*2.1; t=(u+44)/82
            for h0,h1 in [(1.6,4.2),(5.4,8.0),(9.2,11.8)]: s.win(N,t,1.25,h0,h1)
    for u in (-41,-38.5,33,36):
        t=(u+44)/82
        for h0,h1 in [(1.6,4.2),(5.4,8.0),(9.2,11.8)]: s.win(N,t,1.25,h0,h1)
    s.win(((-35,26.6),(-27,26.6)),0.5,2.6,0.2,3.4,kind="door")
    s.win(((20,26.6),(29,26.6)),0.5,3.4,0.2,3.8,kind="door")  # three-door main entrance, stone surround
    for t in (0.3,0.5,0.7): s.win(((20,26.6),(29,26.6)),t,0.9,5.2,11.9)  # vertical entrance panels
    for t in (0.2,0.4,0.6,0.8): s.win(((11,-21),(40,-21)),t,1.6,2.2,7.8)  # auditorium tall windows
    for u in (-40.5,-31.5,-22.5):  # stage-5: three sets of double doors, gym south
        s.win(((-46,-21.45),(-17,-21.45)),(u+46)/29,3.0,0.2,3.8,kind="door")
        s.win(((-46,-21.45),(-17,-21.45)),(u+46)/29,2.2,5.6,8.6)  # balcony window above each door set
    for u in (-45.2,-36,-27,-17.8):  # stone-capped pilasters separating door sets
        s.box(u-0.45,u+0.45,-21.75,-21.35,0,9.6,mat="wall"); s.box(u-0.6,u+0.6,-21.8,-21.3,9.6,10.0,mat="trim")
    for v in (-16,-9,-2,3):  # stage-5: U-court inner elevations (proud accent boxes; outward() is convex-only)
        for h0,h1 in [(1.8,4.4),(6.0,8.6)]:
            s.box(-17.02,-16.72,v-0.65,v+0.65,h0,h1,mat="accent")  # gym east court face
            s.box(10.72,11.02,v-0.65,v+0.65,h0,h1,mat="accent")  # auditorium west court face
    s.win(((11,-21),(40,-21)),0.5,3.2,0.2,3.6,kind="door")  # auditorium south entrance
    for u in range(-40,36,6):
        t=(u+44)/82
        for h0,h1 in [(1.6,4.2),(5.4,8.0),(9.2,11.8)]: s.win(S,t,1.25,h0,h1)
    for h in (4.45,8.25,12.15): s.band(-44,38,5.5,25,h,h+0.32,off=0.1)  # limestone belt courses
    s.band(-46,-17,-21,5.5,9.9,10.5,off=0.1); s.band(11,40,-21,5.5,8.9,9.5,off=0.1)  # limestone coping
    for u in (-24.5,-10.5,3.5,17.5): s.box(u-0.35,u+0.35,24.9,25.25,1.2,12.2,mat="wall")  # brick pilasters
    s.box(29.4,32.6,24.95,25.2,3.2,5.0,mat="trim")  # inscribed stone plaque beside main entrance
    for k in range(3): s.box(21.2+k*2.6,22.4+k*2.6,26.55,26.8,12.1,13.5,mat="trim")  # chevrons to coping
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprint_problem": "too-big"}))
