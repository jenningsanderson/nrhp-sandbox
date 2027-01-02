#!/usr/bin/env python3
"""Hotel Troy (06000720), NW corner of N. Main and Smitherman Sts., Troy.
Evidence: NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; substitute NC HPO nomination MG0054 Section 7 read via web extract, no photos viewed. 1908-09 three-story seven-bay (N.Main, east) by eight-bay (Smitherman, south) pressed-brick Classical Revival block over full basement on sloping site; east facade angled to Main St curve; three Mesker cast-iron storefronts, arched lobby entrance centre front with cream brick voussoirs, single/paired 1/1 sash stone sills/lintels upper, bricked windows west(6)/north(4), molded metal dentil cornice parapet with urns, composition roof, south basement storefront/steps, former south balconies removed.
MATCH: score 28.5 (<34) but nearest 11.5m <=25m at named NW corner Main/Smitherman, margin 22.1 over next (6.4/33.6m/972m2 rejected too large/north), area 555.3m2 fits 7x8-bay block; identity_held assumptive road/corner match, no name/address in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 29.6m at 9.1deg, v depth 21.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000720"; NAME='Hotel Troy'; GERS="2221dd40-07aa-4ad4-a602-50e83d68539a"
ANG=9.1; EAVE=11.2; TOTAL=11.7; W=29.6; D=21.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-79.89507606, 35.362437240000006)
FOOTPRINTS=[{'gersId': '2221dd40-07aa-4ad4-a602-50e83d68539a', 'version': 2, 'outline': [[-79.894988, 35.3624718], [-79.8950014, 35.3625394], [-79.8952628, 35.362505], [-79.8952249, 35.3623138], [-79.8949032, 35.3623562], [-79.894988, 35.3624718]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000ff93bf7b47f953c0735cd77965ae4140f3b7f3b347f953c07841e9b067ae4140d3d457fc4bf953c078d1579066ae41402704615d4bf953c0dbf1704c60ae41407d45121846f953c05d401eb061ae4140ff93bf7b47f953c0735cd77965ae4140",-79.89507606,35.362437240000006)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2+0.3,W2-0.3,-D2+0.3,D2-0.3,EAVE,TOTAL,5.0,over=0.05)
def openings(s):
    E=((W2,-D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    for i in range(7):
        t=(i+0.5)/7; s.win(E,t,1.5,4.6,7.4); s.win(E,t,1.5,8.2,10.6)
    for i in range(8):
        t=(i+0.5)/8; s.win(S,t,1.5,4.6,7.4); s.win(S,t,1.5,8.2,10.6); s.win(S,t,1.4,0.7,3.2)
    for seg,n in ((N,4),(Wd,6)):
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t,1.3,4.6,7.4); s.win(seg,t,1.3,8.2,10.6)
    for t in (0.22,0.5,0.78): s.win(E,t,3.4,0.4,3.8)
    s.win(E,0.5,2.0,0.2,3.9,'arch')
def refine(s):
    s.band(-W2,W2,-D2,D2,10.75,11.2,mat='trim',off=0.14); s.band(-W2,W2,-D2,D2,3.95,4.25,mat='trim',off=0.08); s.band(-W2,W2,-D2,D2,0,0.7,mat='trim',off=0.06); s.box(W2-0.2,W2+0.5,-3,3,3.8,4.1,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 11.2m total 11.7m inferred 3 stories over basement; Overture height 8.33m understates documented massing, not used.',photo_credit="NRHP nomination substitute text (NC HPO/web; NPS PDF placeholder, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
