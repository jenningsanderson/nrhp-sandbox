#!/usr/bin/env python3
"""S.D. Robinett Building (09000029), 148 S. Main, Greensburg.
Evidence: NPS nomination Text PDF Section 7 read; Photos PDF not digitized
(1-page placeholder), Mapillary search 300m returned 0 panoramas, so text-only.
1915 two-story red-brick commercial building, rectangular, sloping flat
asphalt roof behind parapet, west (short) front symmetrically composed:
central single-leaf full-glazed door + full-height sidelights + large transom,
flanked by tall narrow storefront windows with transoms, awning frame;
second floor two pairs of 1/1 double-hung windows; cast-stone signboard
'S. D. Robinett 1915' below projecting concrete/cast-stone cornice around
front+south; crenelated brick parapet, concrete coping. South (long)
elevation: storefront west, inset infilled former storefront panel, blank
wall, single-leaf door at east end, second story five paired-window groups.
East rear: short one-story 1990s vault extension, second story two 2/2
windows + multipane fixed remnant. North party wall: glass-block window
second floor east of central chimney; three brick chimneys visible.
MATCH: score 56.4, dist 3.8m, name 'S.D. Robinett Building' sim 0.81,
margin 28.2 over 1479.8m2 neighbour; 25.3x8.0m rectangle = west short
front / south long side as described. Anchor = footprint ring vertex-mean
(collinear north-edge vertex included), never NRHP point.
Frame: u east (depth 25.27m), v north (width 7.97m); front at u=U0 (west),
south at v=V0. Heights inferred from two-story form (no Overture height).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000029"; NAME="S.D. Robinett Building"; GERS="4860904d-2056-4123-89fd-19e4fdd2cb7e"
ANG=0.0; EAVE=7.9; TOTAL=8.7
U0=-14.29; U1=10.98; V0=-4.78; V1=3.19  # footprint bounds rel. anchor (m)
WALL=[0.55,0.28,0.22,1]; ROOF=[0.24,0.24,0.25,1]; ACCENT=[0.14,0.17,0.20,1]; TEXTURE="brick"
ANCHOR=(-99.2924653,37.60531416)
FOOTPRINTS=[
 {'gersId': '4860904d-2056-4123-89fd-19e4fdd2cb7e', 'version': 1, 'outline': [[-99.2923903, 37.6053431], [-99.2926274, 37.6053427], [-99.2926272, 37.6052707], [-99.2923407, 37.6052711], [-99.2923409, 37.6053432], [-99.2923903, 37.6053431]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000ba0ace85b6d258c0fcadf8e17bcd4240773a4668bad258c0a9af9dde7bcd4240e27a6f67bad258c00fdda28279cd42408b72c4b5b5d258c063dbfd8579cd424020329bb6b5d258c0916dcfe27bcd4240ba0ace85b6d258c0fcadf8e17bcd4240",-99.2924653,37.60531416)
T,_th=uv_transform(ANG)
VC=(V0+V1)/2; UC=(U0+U1)/2
Wf=((U0,V1),(U0,V0))   # west front, t southward
Sf=((U0,V0),(U1,V0))   # south long side, t eastward
Ef=((U1,V0),(U1,V1))   # east rear, t northward
Nf=((U1,V1),(U0,V1))   # north party wall, t westward
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing — two-story brick block, flat roof
    # behind parapet, one-story rear vault extension inside east end.
    for i in range(10):  # long walls in bay-length panels (render sorting)
        a=U0+(U1-U0)*i/10; b=U0+(U1-U0)*(i+1)/10
        s.seg((a,V0),(b,V0),0,EAVE); s.seg((b,V1),(a,V1),0,EAVE)
    for i in range(3):
        a=V0+(V1-V0)*i/3; b=V0+(V1-V0)*(i+1)/3
        s.seg((U0,b),(U0,a),0,EAVE); s.seg((U1,a),(U1,b),0,EAVE)
    s.box(U0+0.25,U1-0.25,V0+0.25,V1-0.25,EAVE-0.18,EAVE,mat='roof')
    s.band(U0,U1,V0,V1,EAVE,EAVE+0.62,mat='wall',off=0.03)  # parapet
    # Stage 2: openings/features per Section 7.
    # West front: central glazed door + sidelights, transom, flanking
    # tall narrow storefronts with transoms; 2 pairs 1/1 above.
    s.win(Wf,0.5,1.1,0.15,2.9,'door')
    s.win(Wf,0.34,0.75,0.15,2.9); s.win(Wf,0.66,0.75,0.15,2.9)  # sidelights
    s.win(Wf,0.5,2.6,3.05,3.85)  # entrance transom
    s.win(Wf,0.13,1.15,0.35,3.0); s.win(Wf,0.87,1.15,0.35,3.0)  # storefronts
    s.win(Wf,0.13,1.15,3.1,3.85); s.win(Wf,0.87,1.15,3.1,3.85)  # their transoms
    for t in (0.22,0.38,0.62,0.78):
        s.win(Wf,t,0.85,4.75,6.75)  # two pairs 1/1 double-hung
    # South: storefront west, infilled panel, east-end door; 5 paired groups up.
    s.win(Sf,0.07,2.4,0.35,3.2)
    s.box(U0+4.6,U0+7.4,V0-0.06,V0+0.02,0.4,3.2,mat='accent')  # infilled panel
    s.win(Sf,0.94,1.05,0.15,2.7,'door')
    for i in range(5):
        tc=0.12+i*0.19
        s.win(Sf,tc-0.022,0.65,4.75,6.75); s.win(Sf,tc+0.022,0.65,4.75,6.75)
    # East rear: two 2/2 + multipane fixed above one-story vault extension.
    s.win(Ef,0.28,0.9,4.75,6.6); s.win(Ef,0.52,0.9,4.75,6.6)
    s.win(Ef,0.78,1.3,4.75,6.4)
    s.box(U1-0.1,U1+1.6,V0+1.2,V1-1.2,0,3.1,mat='wall')  # vault extension (protrudes E; footprint may already include it — flagged)
    s.box(U1-0.15,U1+1.65,V0+1.15,V1-1.15,3.1,3.28,mat='roof')
    # North party wall: one glass-block window, second floor.
    s.win(Nf,0.42,0.9,5.0,6.3)
    # Stage 3: materials/refinement — cast-stone cornice (front+south),
    # signboard, crenelated parapet + coping, awning frame, chimneys.
    s.box(U0-0.22,U0+0.05,V0-0.05,V1+0.05,7.45,7.9,mat='trim')  # W cornice
    s.box(U0-0.05,U1+0.05,V0-0.22,V0+0.05,7.45,7.9,mat='trim')  # S cornice
    s.box(U0-0.12,U0+0.02,VC-1.9,VC+1.9,6.85,7.4,mat='trim')  # signboard (lettering not modelled)
    s.band(U0,U1,V0,V1,EAVE+0.62,EAVE+0.74,mat='trim',off=0.09)  # concrete coping
    for i in range(7):  # crenellations, west parapet
        v=V0+0.45+i*1.08
        s.box(U0-0.08,U0+0.28,v-0.3,v+0.3,EAVE+0.62,TOTAL,mat='wall')
    for i in range(20):  # crenellations, south parapet
        u=U0+0.7+i*1.22
        s.box(u-0.32,u+0.32,V0-0.08,V0+0.28,EAVE+0.62,TOTAL,mat='wall')
    # Fabric-awning frame over west storefronts (frame only, per 2008 text)
    s.box(U0-1.15,U0,V0+0.5,V1-0.5,3.92,4.02,mat='accent')
    for v in (V0+0.6,VC,V1-0.6):
        s.column(U0-1.1,v,0,3.92,0.045,mat='accent')
    # Three brick chimneys along north party wall (one Robinett at west end)
    for u in (U0+1.2,UC,U1-2.2):
        s.chimney(u,V1-0.45,EAVE-0.4,TOTAL+0.55,0.75,mat='wall')
    s.band(U0,U1,V0,V1,0,0.45,mat='trim',off=0.05)  # concrete foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.9m/parapet top 8.7m inferred from two-story retail+office form; nomination gives no height, no Overture height.",photo_credit="NRHP nomination Text PDF (Photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
