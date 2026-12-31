#!/usr/bin/env python3
"""Lincoln Hospital (02000741), 112 N. Brown Ave., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Lincoln Hospital: cast-concrete (Fricke) bungalow-referencing facility, 3000-4000sqft, cross-gabled metal panel roof with jerkin-head gables, smaller projecting entry wing forming small gable to street, 1/3 steel awning windows. Photo: pale concrete walls, light metal cross-gable roof, projecting front gable wing with grouped windows. No chimney documented - none modelled.
MATCH: score 22.8, dist 17.2m, area 429.4m2 (4618sqft, somewhat over stated range, likely additions); nearest by 14.1 margin. Complex polygon decomposed north block + south/east wing. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.1deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000741"; NAME="Lincoln Hospital"; GERS="974b35fb-e75c-48da-aef5-759624ce6f77"
ANG=-0.1; EAVE=3.8; TOTAL=6.2
WALL=[0.78, 0.76, 0.7]; ROOF=[0.62, 0.66, 0.64]; ACCENT=[0.14, 0.18, 0.2]; TEXTURE="ashlar"
ANCHOR=(-111.74462973,32.87418838)
FOOTPRINTS=[{'gersId': '974b35fb-e75c-48da-aef5-759624ce6f77', 'version': 1, 'outline': [[-111.7445722, 32.8743282], [-111.7446915, 32.8743284], [-111.7446919, 32.8741756], [-111.744728, 32.8741757], [-111.7447281, 32.8741222], [-111.7446852, 32.8741222], [-111.7446853, 32.8740976], [-111.7444715, 32.8740973], [-111.7444712, 32.8742182], [-111.7445724, 32.8742184], [-111.7445722, 32.8743282]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b0202812a7ef5bc03b7c88fce96f4040fd868906a9ef5bc065fb35fee96f404027063708a9ef5bc0087b6efce46f4040971aa19fa9ef5bc09d3a45fde46f4040627a0ca0a9ef5bc092da7a3ce36f40402df41ceca8ef5bc092da7a3ce36f4040f75388eca8ef5bc08cc11e6ee26f40407653ca6ba5ef5bc0ce829a6be26f40401734886aa5ef5bc0b448c961e66f404045e0fe12a7ef5bc0ddc77663e66f4040b0202812a7ef5bc03b7c88fce96f4040",-111.74462973,32.87418838)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    # Shrunk inside oversize merged footprint to documented 3000-4000 sq ft:
    # L of two linear wings (~269 m2) + small projecting entry wing (~46 m2)
    # = ~315 m2 / 3390 sq ft. South strip and east excess not modelled.
    rect(-5.8,5.4,3.3,13.5,3.8)          # north linear wing
    rect(-9.2,5.4,-7.3,3.3,3.8)          # street linear wing
    rect(5.4,11.5,-5.5,2.0,3.55)         # small projecting entry wing
    s.roof_hip(-5.8,5.4,3.3,13.5,3.8,6.2,3.0,over=0.35)   # jerkin-head clipped gables
    s.roof_hip(-9.2,5.4,-7.3,3.3,3.8,6.0,3.4,over=0.35)
    s.roof_hip(5.4,11.5,-5.5,2.0,3.55,5.5,2.2,over=0.3)   # entry wing jerkin gable to street
#STAGE2
    E=((11.5,-5.5),(11.5,2.0)); Sf=((5.4,-7.3),(-9.2,-7.3)); Nf=((-5.8,13.5),(5.4,13.5)); Wf=((-9.2,3.3),(-9.2,-7.3))
    ES=((11.5,-5.5),(5.4,-5.5)); EN=((5.4,2.0),(11.5,2.0))
    def awning(seg_,t):  # 1/3 steel window, bottom awning sash read by horizontal rail
        s.win(seg_,t,0.95,1.05,2.6)
        s.B.poly(s.T(*seg_[0]),s.T(*seg_[1]),t,0.98,[(-0.5,1.62),(0.5,1.62),(0.5,1.74),(-0.5,1.74)],'trim',0.1)
    s.win(ES,0.16,1.1,0.2,2.5,'door')  # single entry door at porch corner of entry wing
    for t in (0.3,0.52,0.74): s.win(E,t,1.05,1.0,2.6)  # grouped 6/6 steel windows, entry wing
    for t in (0.55,0.82): s.win(ES,t,1.05,1.0,2.6)
    s.win(EN,0.5,1.7,0.2,2.5,'door')  # documented double door, north side of street-facing wing
    for t in (0.16,0.4,0.64,0.88): awning(Sf,t)
    for t in (0.3,0.7): awning(Nf,t)
    for t in (0.35,0.7): awning(Wf,t)
#STAGE3
    s.band(-9.2,5.4,-7.3,3.3,3.55,3.8,mat='trim',off=0.07)  # cast-concrete coursing band
    # Documented corner entry porch: knee wall + two thin metal posts, open corner
    s.box(8.3,11.7,-7.7,-7.45,0,0.9,mat='wall')       # knee wall, south
    s.box(11.45,11.7,-7.7,-5.5,0,0.9,mat='wall')      # knee wall return, east
    s.roof_shed_v(8.3,11.7,-7.8,-5.4,2.75,3.3,over=0.12,mat='roof')
    for u,v in ((8.55,-7.55),(11.5,-7.55)): s.column(u,v,0.9,2.8,0.055,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
