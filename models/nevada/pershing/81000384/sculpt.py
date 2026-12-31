#!/usr/bin/env python3
"""Marzen House / Big Meadow Ranch House (1875), S of Lovelock (25 Marzen Ln).
Evidence: NPS Text Section 7 + Photos pp.1-5 viewed. Two-story symmetrical
Italianate house, low-pitched hipped roof, ornate jigsaw window moldings and
cornerboards, shiplap originally white, stilted segmental-arch moldings over
1/1 double-hung windows, Victorian double doors + transom, five-bay facade
covered full first-floor length by screened porch (square columns, brackets,
fretwork cornice), one-story rear addition 20x30 ft shiplap hipped roof,
house 30x40 ft, central hall plan. Moved 1.5 mi to museum site.
MATCH FLAG (oversize named footprint): chosen 82fa3191 'Marzen House Museum'
(344.7 m2, 14.8 m, score 44.5, name-sim 0.77) by name/address convergence;
polygon far larger than 30x40 ft house + 20x30 ft addition + porch
(~190 m2) — merged/oversize, model rooted in its axes at documented size.
Rejected c59b7cff ML square (184.1 m2, 1.7 m) west of point as unnamed
neighbour despite size fit. Anchor unverified.
Frame u=NE along facade, v=NW; porch front +v, addition -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000384"; NAME="Marzen House"; GERS="82fa3191-1429-4f20-8da5-5e78fa630c49"
ANG=44; EAVE=6.9; TOTAL=8.35
WALL=[0.93, 0.9, 0.82, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-118.4823597, 40.170448225)
FOOTPRINTS=[
 {'gersId': '82fa3191-1429-4f20-8da5-5e78fa630c49', 'version': 1, 'outline': [[-118.4824283, 40.1704228], [-118.4824529, 40.1704063], [-118.4823451, 40.1703086], [-118.4821771, 40.1704322], [-118.4822865, 40.1705169], [-118.4823281, 40.1704922], [-118.482379, 40.1705393], [-118.4824806, 40.1704675], [-118.4824283, 40.1704228]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008dcaf21ae09e5dc0123f106ad015444010d72082e09e5dc025c4a6dfcf154440b278fbbdde9e5dc0209d15accc15444054d856fddb9e5dc0b997eab8d0154440593332c8dd9e5dc029756e7fd315444047dcad76de9e5dc08e9c3bb0d2154440bd512b4cdf9e5dc06417563bd4154440167d4ff6e09e5dc0f4c308e1d11544408dcaf21ae09e5dc0123f106ad0154440",-118.4823597,40.170448225)
T,_th=uv_transform(ANG)
_T0=T
def T(u,v): return _T0(u+1.2,v+1.4)  # stage 5: documented-size model rooted in northern house lobe of oversize merged polygon; NOT scaled to fill it (too-big flag retained)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.3,6.3,-4.7,4.7,0,0.6,mat='trim')  # foundation
    s.walls(-6.1,6.1,-4.5,4.5,0.6,6.9)  # 30x40 ft house (9.1x12.2 m)
    s.roof_hip(-6.1,6.1,-4.5,4.5,6.9,8.35,3.2,over=0.45)  # low-pitched hip, lowered to photo
    s.walls(-4.5,4.5,-10.2,-4.5,0.4,3.5)  # rear 20x30 ft addition
    s.roof_hip(-4.5,4.5,-10.2,-4.5,3.5,4.7,2.2,over=0.4)
    s.walls(-6.1,6.1,4.5,6.8,0.6,3.3,sides='EW')  # screened porch sides
    s.box(-6.4,6.4,4.4,7.0,3.3,3.55,mat='roof')  # porch roof
    s.box(-6.1,6.1,6.72,6.86,0.6,1.15,mat='trim')  # pale porch knee panel (stage 5: screening lightened)
    W((-6.1,6.8),(6.1,6.8),[0.12,0.32,0.68,0.88],1.55,1.2,3.1)  # screened porch panels between posts
    for _u in [x*0.61-5.5 for x in range(19)]: s.box(_u-0.11,_u+0.11,6.7,6.88,3.08,3.3,mat='trim')  # fretwork cornice row
    W((-6.1,6.8),(6.1,6.8),[0.5],1.5,0.6,3.0,'door')
    W((-6.1,4.5),(6.1,4.5),[0.1,0.3,0.7,0.9],1.05,4.35,6.25,'arch')  # five-bay facade upper, segmental-arch moldings
    W((-6.1,4.5),(6.1,4.5),[0.5],0.7,5.0,5.9)  # centre upper small window: verified in Photos 1-2, kept/resized
    W((-6.1,-4.5),(-6.1,4.5),[0.3,0.7],1.05,1.3,3.1,'arch'); W((-6.1,-4.5),(-6.1,4.5),[0.3,0.7],1.05,4.35,6.25,'arch')
    W((6.1,4.5),(6.1,-4.5),[0.3,0.7],1.05,1.3,3.1,'arch'); W((6.1,4.5),(6.1,-4.5),[0.3,0.7],1.05,4.35,6.25,'arch')
    W((6.1,-4.5),(-6.1,-4.5),[0.28,0.72],1.05,4.35,6.25,'arch')  # rear upper windows (were blank; above addition roof)
    W((-4.5,-10.2),(4.5,-10.2),[0.3,0.7],0.95,1.2,2.7); W((4.5,-10.2),(4.5,-4.5),[0.5],0.95,1.2,2.7)  # addition windows
    for u in (-6.1,-3.05,0,3.05,6.1):
        s.column(u,6.8,0.6,3.3,0.11)  # porch square columns
        s.box(u-0.3,u+0.3,6.68,6.9,2.85,3.08,mat='trim')  # porch column brackets
    s.band(-6.1,6.1,-4.5,4.5,6.55,6.9,mat='trim',off=0.14)  # bracketed cornice band
    s.brackets(((-6.1,4.85),(6.1,4.85)),6.55,n=12); s.brackets(((-6.1,-4.85),(6.1,-4.85)),6.55,n=12); s.brackets(((6.45,-4.5),(6.45,4.5)),6.55,n=8); s.brackets(((-6.45,4.5),(-6.45,-4.5)),6.55,n=8)  # eave brackets all sides
    for u,v in ((-6.1,4.5),(6.1,4.5),(-6.1,-4.5),(6.1,-4.5)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.6,6.9,mat='accent')  # jigsaw cornerboards, strengthened
    s.steps(((-6.1,6.8),(6.1,6.8)),0.5,w=2.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9/hip ridge 8.35 m (stage 5) two-story Italianate from Photos 1-2 proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
