#!/usr/bin/env python3
"""Colonial Theatre Complex (100005742), 609-621 Main St. and 21-31 Canal St., Laconia, NH.
Evidence: Not digitized at NPS (Text/Photos return placeholder PNG). Web evidence: 1914 Neocolonial/Neoclassical Colonial Theatre by George L. Griffin for Benjamin Piscopo, 1930s marquee on Main St, Piscopo Block storefronts with recessed entries/glass display/prism transoms, office/residential 2nd-3rd floors, Canal St Annex storefronts, auditorium balcony/boxes/coffered ceiling, 51,000 sq ft complex restored 2016-21. Sources thelaker.com NRHP article + barnraisingmedia.com (URLs in README).
MATCH: Confident complex: 591b304f score39.2 dist0.8m area2157.9m2 OSM outline = whole theatre/Piscopo/annex complex (merged, flagged); smaller neighbours rejected as separate Main/Canal buildings. identity confident, internal subdivision inferred.
Frame: u at 60 deg from east, explicit dimensions rooted in Overture footprint
591b304f-899b-48bc-a9a8-bdf3303a3d42 v1 area 2157.9 m2 score 39.2 dist 0.8 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="100005742"; NAME="Colonial Theatre Complex"; GERS="591b304f-899b-48bc-a9a8-bdf3303a3d42"
ANG=60; EAVE=11.0; TOTAL=14.5
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.65, 0.2, 0.15, 1]; TEXTURE="brick"  # marquee red; glass uses roof mat
ANCHOR=(-71.469791122,43.528686100)
FOOTPRINTS=[{'gersId': '591b304f-899b-48bc-a9a8-bdf3303a3d42', 'version': 1, 'outline': [[-71.4700703, 43.5281998], [-71.4695165, 43.5285197], [-71.4697183, 43.5288182], [-71.4694467, 43.5290526], [-71.4694915, 43.5291397], [-71.4695286, 43.5291265], [-71.4699994, 43.5286038], [-71.4702035, 43.5284003], [-71.4701453, 43.5283143], [-71.4700703, 43.5281998]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000008a54bda115de51c07b60110d9cc34540ac1bef8e0cde51c057659588a6c345404b3558dd0fde51c0ca439550b0c34540c5ed2b6a0bde51c0906edffeb7c34540009013260cde51c0f44185d9bac345405962afc10cde51c03579ca6abac34540f0085d7814de51c04ac5104aa9c34540bebd6bd017de51c02ad9fb9ea2c345408ff74fdc16de51c02b4190cd9fc345408a54bda115de51c07b60110d9cc34540",-71.469791122,43.528686100)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: subdivide merged footprint into Piscopo Block (Main, 3st),
    # theatre auditorium + fly tower (taller, blank), Canal annex (lower).
    s.prism([(-57.8,-7.4),(-30.0,-18.0),(-16.3,10.0),(-44.0,13.0),(-49.9,4.2)],0,11.0,cap='roof')
    s.prism([(-30.0,-18.0),(-4.8,-28.4),(15.6,2.2),(-16.3,10.0)],0,12.5,cap='roof')
    s.prism([(-16.3,10.0),(52.8,6.0),(55.5,4.1),(49.0,-3.8),(15.6,2.2)],0,8.8,cap='roof')
    s.walls(-22.0,-2.0,-20.0,-2.0,12.5,14.5)  # fly tower
    s.box(-22.3,-1.7,-20.3,-1.7,14.5,14.85,mat='trim')  # fly-tower cornice
    for t in (0.35,0.65): s.win(((-22.0,-2.0),(-2.0,-2.0)),t,0.55,13.0,14.1,mat='roof')  # slits
    # Piscopo Block, Main St facade: storefronts, recessed entries, prism transoms
    main=((-44.0,13.0),(-16.3,10.0))
    for t in (0.12,0.32,0.52,0.86):
        s.win(main,t,3.0,0.4,3.4,mat='roof')  # glass display
    for t in (0.22,0.42,0.68):
        s.win(main,t,1.5,0.15,3.2,'door')  # recessed entries
    s.seg(main[0],main[1],3.45,3.95,mat='trim',off=0.09)  # prism-transom band
    for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
        s.win(main,t,1.05,4.6,7.0,mat='roof'); s.win(main,t,1.05,7.8,10.2,mat='roof')
    s.seg(main[0],main[1],10.55,11.0,mat='trim',off=0.1)  # cornice
    s.box(-33.5,-26.5,10.9,11.9,11.0,11.7,mat='wall')  # stepped pediment block
    s.box(-32.0,-28.0,11.0,11.8,11.7,12.2,mat='trim')
    # marquee projecting from Main facade at theatre entry + blade sign
    s.box(-27.0,-19.5,10.5,13.6,3.35,4.15,mat='roof')
    s.box(-27.0,-19.5,13.35,13.65,4.15,5.35,mat='accent')
    s.box(-20.1,-19.5,11.2,13.6,5.35,9.6,mat='accent')  # vertical blade (no lettering)
    for u in (-26.5,-20.0): s.column(u,13.3,0,3.35,r=0.09,mat='trim')
    # Canal St annex: lower, wider storefront bays, one upper row (distinct rhythm)
    canal=((-16.3,10.0),(52.8,6.0))
    for t in (0.1,0.3,0.5,0.7,0.9):
        s.win(canal,t,4.2,0.4,3.4,mat='roof')
        s.win(canal,t,1.2,4.8,7.4,mat='roof')
    for t in (0.2,0.4,0.6,0.8):
        s.win(canal,t,1.5,0.15,3.2,'door')
        s.win(canal,t,1.2,4.8,7.4,mat='roof')
    s.seg(canal[0],canal[1],3.55,3.95,mat='trim',off=0.09)  # annex sign/transom band
    s.seg(canal[0],canal[1],8.35,8.8,mat='trim',off=0.1)  # annex cornice (step down)
    s.box(-17.0,-15.6,9.3,10.7,0,11.2,mat='trim')  # corner pier at subdivision joint
    # stage6: annex wedge no longer blank -- south wall gets bay pilasters,
    # regular upper windows and two service doors; east tip gets windows;
    # a stepped parapet block breaks the long wedge silhouette
    south=((49.0,-3.8),(15.6,2.2))
    for t in (0.12,0.3,0.48,0.66,0.84):
        s.win(south,t,1.2,4.8,7.4,mat='roof')
        s.win(south,t,2.6,0.4,3.3,mat='roof')  # ground-floor openings
    for t in (0.21,0.57,0.93):
        u=49.0+(15.6-49.0)*t; v=-3.8+(2.2+3.8)*t
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,8.8,mat='trim')  # bay pilaster pier
    s.seg(south[0],south[1],3.55,3.95,mat='trim',off=0.09)
    s.seg(south[0],south[1],8.35,8.8,mat='trim',off=0.1)  # south cornice
    tip=((49.0,-3.8),(55.5,4.1))
    for t in (0.35,0.65): s.win(tip,t,1.1,4.8,7.4,mat='roof')
    s.box(38.0,46.0,-1.5,3.5,8.8,9.7,mat='wall')  # stepped annex parapet block
    s.box(38.0,46.0,-1.5,3.5,9.7,10.0,mat='trim')
    # stage6: marquee/pediment legibility -- trim border + bulb strip on
    # fascia, entrance doors + ticket booth under marquee, pediment oculus
    s.box(-27.15,-19.35,13.3,13.75,5.2,5.5,mat='trim')
    s.box(-27.15,-19.35,13.3,13.75,4.0,4.3,mat='trim')
    for u in (-26.0,-24.0,-22.0,-20.0):
        s.box(u-0.14,u+0.14,13.55,13.8,4.55,4.85,mat='trim')  # marquee bulbs
    s.win(main,0.68,2.6,0.15,3.2,mat='roof')  # theatre entrance, dark double door
    s.box(-23.9,-22.7,12.2,13.1,0,2.5,mat='accent')  # ticket booth
    s.box(-24.05,-22.55,12.05,13.25,2.5,2.75,mat='trim')
    s.win(main,0.62,1.1,8.2,9.6,'disc',mat='roof')  # pediment oculus
    s.box(-34.2,-25.8,10.75,12.05,11.0,11.35,mat='trim')  # pediment base trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.5m from nomination form/photo proportion (Overture height None not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
