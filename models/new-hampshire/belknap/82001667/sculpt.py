#!/usr/bin/env python3
"""Laconia Passenger Station (82001667), Veterans Sq., Laconia.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
1892 Romanesque Revival granite station ~100x40ft: central 3-story rotunda/tower, two apse-like ancillary wings NE/SW, SE porte-cochere with T-gable, long broad hip-roofed platform canopy NW; rusticated light-gray granite, red sandstone trim; 8-faceted modified hip tower roof with finial, paired windows below roofline, slit apertures at beveled corners, rounded hip wing roofs, tall stone chimney NE tower wall. Photo 1 from south viewed. Footprint includes canopy/platform.
MATCH: CONFIDENT exact-name candidate 6ce83cc0 score57.5 dist7.5m area1427m2 incl. canopy; named alternatives (post office/clinic) rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 66deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001667"; NAME="Laconia Passenger Station"; GERS="6ce83cc0-e197-4e96-be16-acfe084c8ca1"
ANG=66; EAVE=5.5; TOTAL=16.0
WALL=[0.62, 0.6, 0.57, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.55, 0.32, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-71.47186907999999, 43.52906196)
FOOTPRINTS=[{'gersId': '6ce83cc0-e197-4e96-be16-acfe084c8ca1', 'version': 2, 'outline': [[-71.4716985, 43.5294031], [-71.4718683, 43.5294582], [-71.4722469, 43.5288449], [-71.4720808, 43.528791], [-71.4720573, 43.5288291], [-71.4720034, 43.5289162], [-71.4719958, 43.5289285], [-71.4719739, 43.5289285], [-71.4719515, 43.5289301], [-71.471926, 43.528938], [-71.4719028, 43.5289495], [-71.471884, 43.5289647], [-71.4718672, 43.5289814], [-71.4718541, 43.5289985], [-71.4718409, 43.5290197], [-71.4717428, 43.5289935], [-71.4716942, 43.5290866], [-71.4717921, 43.5291134], [-71.4717667, 43.5291552], [-71.4717573, 43.5291746], [-71.4717527, 43.5291941], [-71.4717533, 43.5292124], [-71.4717588, 43.5292307], [-71.4717708, 43.5292471], [-71.4717869, 43.52926], [-71.4716985, 43.5294031]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a000000a0c4e74e30de51c05573147bc3c345403921191733de51c0adcc4a49c5c34540cbc80f4b39de51c005148f30b1c345407344639236de51c0a6b5696cafc34540a355d22f36de51c029d604acb0c3454074a6bf4d35de51c08ca9aa86b3c345405c36df2d35de51c00fb6d8edb3c34540324404d234de51c00fb6d8edb3c345401573107434de51c05caf44fbb3c3454074081c0934de51c04ace893db4c345400339cda733de51c027de019eb4c345405de0f25833de51c0869e831db5c3454087037c1233de51c09d989aa9b5c34540f2fe89db32de51c008910c39b6c34540939a2ca432de51c04938e3eab6c34540e787b60831de51c0f6251b0fb6c34540a0adde3c30de51c03ce0151cb9c34540b7007ed731de51c00c70e6fcb9c34540e1f5f46c31de51c011418b5bbbc345408dc9874531de51c0db6f48febbc345402e933c3231de51c03a5edca1bcc34540edd1c03431de51c09f515f3bbdc345406a66d24b31de51c00445e2d4bdc345404c4d277e31de51c05d00755ebec34540998baec131de51c05d8aabcabec34540a0c4e74e30de51c05573147bc3c34540",-71.47186907999999,43.52906196)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3,23,-4,3.2,0,5.5)
    # stage5: curved apse wing ends (cylinders) + octagonal rotunda mass
    s.cyl(-3,-0.4,3.6,0,5.5,mat='wall',seg=16)
    s.cyl(23,-0.4,3.6,0,5.5,mat='wall',seg=16)
    import math as _m
    oct_pts=[(12+6.3*_m.cos(_m.radians(a)),-0.5+4.3*_m.sin(_m.radians(a))) for a in range(0,360,45)]
    s.prism(oct_pts,0,11.0)
    s.cone(12,-0.5,4.9,11.0,15.4,mat='roof',seg=8)  # 8-faceted tower roof
    s.roof_hip(-6.6,7,-4,3.2,5.5,8.2,3.0,over=0.4)  # rounded-hip wing roofs
    s.roof_hip(17,26.6,-4,3.2,5.5,8.0,2.6,over=0.4)
    # stage6: canopy shortened/narrowed/lowered so it no longer dominates;
    # platform slab grounds it inside the complex footprint
    s.box(-14,20,3.2,12.5,0,0.35,mat='trim')  # platform slab
    s.roof_hip(-14,20,3.2,12.5,4.2,5.9,4.0,over=0.3)
    s.box(-14,20,12.2,12.65,3.8,4.25,mat='accent')  # canopy fascia, red sandstone
    s.box(-14.3,-13.85,3.2,12.5,3.8,4.25,mat='accent')  # end fascia
    # wing arched windows, regular; apse windows on curved ends
    for u in (-1,2,20,22):
        s.win(((-3,-4),(23,-4)),(u+3)/26,1.3,1.2,4.3,'arch',mat='roof')
    for seg in [((-6.6,-1.5),(-4.5,-3.6)),((26.6,-1.5),(24.5,-3.6)),
                ((-6.6,0.7),(-4.5,2.8)),((26.6,0.7),(24.5,2.8))]:
        s.win(seg,0.5,1.1,1.2,4.3,'arch',mat='roof')
    # tower: large arches below, PAIRED windows below roofline, slit apertures
    for seg in [((6,-4.5),(18,-4.5)),((18,3.5),(6,3.5))]:
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.5,1.4,5.2,'arch',mat='roof')
            for dt in (-0.045,0.045): s.win(seg,t+dt,0.62,8.6,10.5,'arch',mat='roof')
    for seg in [((18.3,-0.5),(16.5,-3.5)),((5.7,-0.5),(7.5,-3.5)),
                ((18.3,-0.5),(16.5,2.5)),((5.7,-0.5),(7.5,2.5))]:
        s.win(seg,0.5,0.32,6.2,9.8,mat='roof')  # slit apertures at beveled corners
    s.win(((-3,-4),(23,-4)),15/26,1.8,0.3,3.35,'door')  # door on rotunda axis u=12
    for u in range(-12,20,6): s.column(u,12.1,0.35,4.2,r=0.26,mat='accent')
    for u in range(-12,20,6): s.column(u,3.9,0.35,4.2,r=0.2,mat='accent')
    # stage6: porte-cochere CENTRED on rotunda axis (u=12, was u=3)
    s.roof_gable(7,17,-12,-4.2,4.8,7.4,axis='v',over=0.3)
    s.roof_gable(8,16,-12.4,-8.5,4.8,6.9,axis='u',over=0.25)  # T cross-gable
    for u in (7.5,16.5):
        for v in (-11.4,-5.0): s.column(u,v,0,4.8,r=0.34,mat='wall')
    s.win(((8,-12),(16,-12)),0.5,3.6,0.3,4.4,'arch',mat='roof')  # porte arch opening
    s.box(7.8,16.2,-12.25,-11.95,4.4,4.85,mat='accent')  # sandstone arch band
    s.box(7,17,-12.2,-4.2,0,0.18,mat='trim')  # porte-cochere drive slab
    # red sandstone trim bands against rusticated granite
    s.band(6,18,-4.5,3.5,10.55,11.05,mat='accent',off=0.12)
    s.band(6,18,-4.5,3.5,5.6,6.0,mat='accent',off=0.1)
    s.band(-3,23,-4,3.2,5.15,5.55,mat='accent',off=0.08)
    s.band(-3,23,-4,3.2,0,0.55,mat='accent',off=0.06)  # watertable
    s.chimney(17.2,2.8,10.5,14.2,w=1.1,mat='wall')  # tall stone chimney
    s.cone(12,-0.5,0.35,15.4,16.0,mat='accent',seg=8)  # finial
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5 (wings)/total 16.0m tower; nomination rotunda interior ~50ft to ceiling peak.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
