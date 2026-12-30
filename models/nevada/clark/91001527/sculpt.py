#!/usr/bin/env python3
"""Desert Valley Museum (31 W. Mesquite Blvd., Mesquite).
Evidence: Desert Valley Museum / Mesquite Museum-Library (1941 NYA). NPS Text Section 7 + Photos 1-2 viewed: one-story L-shaped 53x53 ft, concrete foundation, 16-inch rubble stone walls, flat parapet capped concrete, pine-pole roof with poles projecting ~6 in (vigas), asymmetrical five-bay facade with east/west entrances + windows between + third window east, 6/1 double-hung sash, concrete lintels/transoms, entrances west/south inside L, protruding fireplace/chimney east wall rising ~2 ft above roof, drainage spouts. Brick garage NW not modelled.
MATCH: ACCEPT top: score 52.9, 2.4 m, named Virgin Valley Heritage Museum, 261.8 m2, margin 29.5; 18.1x17.7 m converges with documented 53x53 ft L.
Frame u at -90 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001527"; NAME='Desert Valley Museum'; GERS="d8fbed5a-9be8-4bc8-a39a-96d1e6c6ea80"
ANG=-90; EAVE=3.5; TOTAL=4.6
WALL=[0.62, 0.55, 0.48, 1]; ROOF=[0.55, 0.5, 0.44, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-114.068797425, 36.80423245)
FOOTPRINTS=[
 {'gersId': 'd8fbed5a-9be8-4bc8-a39a-96d1e6c6ea80', 'version': 2, 'outline': [[-114.0686793, 36.8041434], [-114.0686803, 36.8043066], [-114.0687753, 36.8043061], [-114.0687743, 36.8042542], [-114.0688573, 36.8042537], [-114.0688573, 36.8042267], [-114.0688783, 36.8042266], [-114.0688773, 36.8041423], [-114.0686793, 36.8041434]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000061dadc3d65845cc0aa25c22bee66424049980e4265845cc07d7ac784f3664240721184d066845cc095bc9580f36642408a5352cc66845cc0d85537cdf1664240d1e5722868845cc0ef9705c9f1664240d1e5722868845cc0f68887e6f0664240dc79878068845cc061c9b0e5f0664240f4bb557c68845cc045ea8722ee66424061dadc3d65845cc0aa25c22bee664240",-114.068797425,36.80423245)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-8.2,10.0,-7.3,10.6,0,0.4,mat='trim')
    s.walls(-8.0,9.8,-7.0,3.5,0.4,3.5)  # main bar of L
    s.walls(-8.0,1.5,3.5,10.4,0.4,3.5)  # top of L
    s.box(-8.25,10.05,-7.25,3.75,3.5,3.75,mat='trim')  # flat parapet cap
    s.box(-8.25,1.75,3.5,10.65,3.5,3.75,mat='trim')
    s.box(-7.8,9.6,-6.8,3.3,3.45,3.6,mat='roof')
    W((-8.0,-7.0),(9.8,-7.0),[0.14,0.86],1.1,0.4,2.8,'door')  # two facade entrances
    W((-8.0,-7.0),(9.8,-7.0),[0.36,0.56,0.7],1.05,1.15,2.85)
    W((9.8,-7.0),(9.8,3.5),[0.35,0.72],1.05,1.15,2.85)
    W((-8.0,10.4),(-8.0,-7.0),[0.25,0.55,0.85],1.05,1.15,2.85)
    W((1.5,10.4),(1.5,3.5),[0.5],1.05,0.4,2.8,'door')  # inside-L entrance
    s.chimney(10.05,-1.8,2.2,4.6,1.0,mat='accent')  # protruding fireplace chimney, E wall
    for i in range(9):
        u=-7.0+i*2.0; s.box(u-0.11,u+0.11,-7.45,-6.9,3.18,3.4,mat='accent')  # viga ends
    s.band(-8.0,9.8,-7.0,3.5,3.28,3.5,mat='trim',off=0.06)

    # Stage-5 fix: five-bay facade with lintels/transoms, projecting vigas on
    # three elevations, canales, east fireplace chimney, both inside-L entrances.
    for u in (-5.51,0.41,2.77,4.46,7.49):
        s.box(u-0.72,u+0.72,-7.18,-6.92,2.82,3.08,mat='trim')  # concrete lintels
        s.box(u-0.05,u+0.05,-7.16,-6.94,1.15,2.85,mat='trim')  # 6/1 sash mullion
    for i in range(6):
        v=-5.5+i*1.9; s.box(9.65,10.35,v-0.11,v+0.11,3.18,3.4,mat='accent')  # vigas, E
        u=-6.5+i*1.9; s.box(u-0.11,u+0.11,3.35,4.05,3.18,3.4,mat='accent')  # vigas, inside L
    for (u,v) in [(-8.0,-7.0),(9.8,-7.0),(9.8,3.5),(-8.0,10.4)]:
        s.box(u-0.16,u+0.16,v-0.55,v+0.55,3.55,3.78,mat='accent')  # canales / drainage spouts
    s.box(9.55,10.55,-2.75,-0.85,0.4,3.5,mat='wall')  # protruding fireplace mass, E
    W((1.5,3.5),(9.8,3.5),[0.22],1.05,0.4,2.8,'door')  # second inside-L entrance
    W((1.5,3.5),(9.8,3.5),[0.55,0.82],1.05,1.15,2.85)
    s.band(-8.0,1.5,3.5,10.4,3.28,3.5,mat='trim',off=0.06)  # parapet cap, L top
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet/eave 3.5 m, chimney 4.6 m from photos; Overture height 3.33 m consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
