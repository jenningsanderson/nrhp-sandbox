#!/usr/bin/env python3
"""Somerset Place State Historic Site (70000481), Creswell -- Collins Mansion only.
Evidence: NPS Text/Photos PDFs not digitized (placeholder). Substitute text:
SAH Archipedia + historic-structures.com nomination extract: 1837-39, 2.5-story
heart-cypress Greek Revival mansion, T-plan, main block 53x31 ft, rear wing
22x29 ft, five-bay east facade, full-length double porches east and both sides
of rear wing, slender superimposed Doric columns, 6/6 windows, cream-yellow
walls, light-ocher porch, cypress-shake roof, five brick chimneys above roof.
Other six contributing dependencies not modelled (complex flagged).
MATCH: candidate named 'Collins Mansion', score 22.6, dist 17.4 m, area 365.1 m2,
margin 7.8 over Dairy; name+size convergence despite score<34, identity held.
Frame: u NE along east facade, v NW to rear wing; front (east) at negative v.
ANG=60.9 derived from footprint polygon edges (60.8-61.0 / 151.1 deg; 16.82 m
facade edge = documented 53 ft). Stage-5 fix (judge J3): frame rotated from
90 to 60.9 deg and centred in polygon (v offset -4.30: porch front v=-11.9,
wing end v=9.25 vs polygon v-12.90..10.29, u span +-8.38), rear wing lengthened
to 29 ft (8.8 m), double-deck porches flanking rear wing, brick-toned chimneys."""
import sys
from pathlib import Path
REF="70000481"; NAME="Somerset Place State Historic Site"; GERS="0cf0aaca-c288-4ff2-8772-cd4ea34796b1"
ANG=60.9; DV=-4.30; EAVE=8.4; TOTAL=11.0; W=16.2; D=9.5
WALL=[0.93,0.88,0.72,1]; ROOF=[0.45,0.38,0.30,1]; ACCENT=[0.16,0.20,0.18,1]; TEXTURE="wood"
ANCHOR=(-76.40492586,35.78756724)
FOOTPRINTS=[{'gersId':GERS,'version':2,'outline':[[-76.4049879, 35.787667], [-76.4050622, 35.7875585], [-76.4049799, 35.7875214], [-76.404989, 35.787508], [-76.4048469, 35.7874439], [-76.4047559, 35.7875767], [-76.4048888, 35.7876367], [-76.4048963, 35.7876257], [-76.4049879, 35.787667]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a5715e52eb1953c0b891b245d2e441402276018aec1953c0ea9788b7cee441406482d030eb1953c038f35080cde44140588ffb56eb1953c050abe80fcde44140c4d8f802e91953c0a4f732f6cae441403c574a85e71953c0bacb3450cfe4414011a1b6b2e91953c08fd08547d1e441405fb12bd2e91953c09b7e3febd0e44140a5715e52eb1953c0b891b245d2e44140",*ANCHOR)
_T,_th=uv_transform(ANG)
T=lambda u,v:_T(u,v+DV)  # root local frame in footprint polygon
# main block u -8.1..8.1, v -4.75..4.75; rear wing west v 4.75..13.0 narrower
F=((-8.1,-4.75),(8.1,-4.75)); Bk=((8.1,4.75),(-8.1,4.75))
Lf=((-8.1,4.75),(-8.1,-4.75)); Rt=((8.1,-4.75),(8.1,4.75))
def massing(s):
    s.walls(-8.1,8.1,-4.75,4.75,0,EAVE)
    s.roof_gable(-8.1,8.1,-4.75,4.75,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-3.4,3.4,4.75,13.55,0,7.6)                     # rear wing, 29 ft
    s.roof_gable(-3.4,3.4,4.75,13.55,7.6,9.8,axis='v',over=0.35)
def openings(s):
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,1.0,1.1,3.2); s.win(F,t,1.0,4.6,6.7)
    s.win(F,0.5,1.6,0.25,3.1,'door'); s.win(F,0.5,1.0,4.6,6.7)
    for seg in (Lf,Rt):
        for t in (0.3,0.7):
            s.win(seg,t,1.0,1.1,3.2); s.win(seg,t,1.0,4.6,6.7)
    for u in (-3.4,3.4):                                   # rear-wing side doors/windows
        seg=((u,13.55),(u,4.75)) if u<0 else ((u,4.75),(u,13.55))
        s.win(seg,0.45,1.2,0.25,2.8,'door'); s.win(seg,0.75,1.0,4.4,6.4)
    s.win(((-3.4,13.55),(3.4,13.55)),0.5,1.0,1.1,3.2)
def refine(s):
    # double-deck east porch: decks, superimposed Doric columns, rails
    for z0,z1 in ((0.35,0.55),(4.15,4.35)):
        s.box(-8.1,8.1,-7.6,-4.75,z0,z1,mat='trim')
    s.box(-8.1,8.1,-7.7,-4.65,7.95,8.2,mat='roof')
    for i in range(7):
        u=-7.6+i*2.53
        s.column(u,-7.25,0.55,4.15,0.14); s.column(u,-7.25,4.35,7.95,0.13)
    s.rail(((-8.1,-7.45),(8.1,-7.45)),4.35,5.2,n=17)
    s.rail(((-8.1,-7.45),(-1.6,-7.45)),0.55,1.4,n=8)   # lower porch rail
    s.rail(((1.6,-7.45),(8.1,-7.45)),0.55,1.4,n=8)
    # Double-deck porches flanking the rear wing, as documented: two decks,
    # superimposed columns, upper rail, porch roof under the wing eave.
    for u0,u1 in ((-5.6,-3.4),(3.4,5.6)):
        for z0,z1 in ((0.35,0.55),(4.15,4.35)):
            s.box(u0,u1,4.75,13.55,z0,z1,mat='trim')
        s.box(u0-0.1,u1+0.1,4.65,13.65,7.3,7.5,mat='roof')
        cu=(u0+u1)/2+(-0.9 if u0<0 else 0.9)
        for v in (5.6,8.6,11.7,13.1):
            s.column(cu,v,0.55,4.15,0.12); s.column(cu,v,4.35,7.3,0.11)
        s.rail(((cu,4.9),(cu,13.4)),4.35,5.2,n=13)
    s.band(-8.1,8.1,-4.75,4.75,8.05,8.4,mat='trim',off=0.08)
    # Five brick chimneys on the ridges (roof mat = brown, nearest brick in
    # the fixed palette; accent rendered near-black)
    for u,v,h in ((-6,0,11.3),(0,0,11.3),(6,0,11.3),(0,7.5,10.3),(0,11.5,10.3)):
        s.chimney(u,v,8.6,h,0.8,mat='roof')
    s.steps(((-8.1,-7.6),(8.1,-7.6)),0.5,w=2.6,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.4m/total 11.0m inferred from 2.5 stories; Overture height 6.65m not used.",
 photo_credit="NPS PDFs not digitized; SAH Archipedia text")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
