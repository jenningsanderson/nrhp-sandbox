#!/usr/bin/env python3
"""Ake, F. P., Building (82000337), 106-72 Main St., Mountain Home, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1916 Tourtellotte & Hummel stone storefront row: Ake is 50 ft frontage (double storefront left, single right, doors 3rd-5th of row), rough uncoursed stone with finely dressed stone-block facade, smooth pilasters with narrow capitals at mezzanine-light level, long narrow lateral coffer rectangles above (long over double, shorter over single), transomed doors, mezzanine bands, flat cornice. Photo viewed from southwest: low flat-parapet row, canopy, plate glass.
MATCH: Nearest candidate 12.8 m (score 27.2), 183.7 m2 13.8x13.5 m, frontage close to documented 15.2 m - assumptive match flagged; adjacent strip footprints 318ccbfb/b444b71a overlap the row and were rejected as neighbouring storefront slices, 635daa33 is a separate block NE. Row segmentation in Overture is ambiguous, hence assumptive.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000337"; NAME='Ake, F. P., Building'; GERS="577bb865-bbce-443f-957b-3f1619a1fe0b"
ANG=29; EAVE=4.7; TOTAL=5.15; W=15.2; D=10.6
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="stone"
ANCHOR=(-115.6938577,43.1309138)
FOOTPRINTS=[
 {'gersId': '577bb865-bbce-443f-957b-3f1619a1fe0b', 'version': 2, 'outline': [[-115.6938325, 43.1309802], [-115.6939785, 43.1309202], [-115.6938955, 43.1308142], [-115.6937495, 43.1308742], [-115.6938325, 43.1309802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b9196ec067ec5cc037b68df5c39045402368cc246aec5cc061b13cfec1904540dcd5abc868ec5cc01c6d0b85be90454072874d6466ec5cc0f1715c7cc0904540b9196ec067ec5cc037b68df5c3904540",-115.6938577,43.1309138)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    # Orientation: front (50 ft double+single storefront) = -v face, photo from
    # southwest; depth is the row slice behind it. Stage-5 fix: documented
    # 15.2 m frontage (not near-square slab), roof recessed behind parapet,
    # later canopy shrunk/seated so it no longer hides the facade.
    s=UVSculptor(PTS,T,_th)
    def dark(seg,t,w,h0,h1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w+0.16,[(-.5,h0-.05),(.5,h0-.05),(.5,h1+.05),(-.5,h1+.05)],'trim',0.055)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'roof',0.08)
    s.walls(-W2,W2,-D2,D2,0,EAVE)                      # rough stone sides/rear
    s.box(-W2,W2,-D2-0.02,-D2+0.12,0,EAVE,mat='accent') # dressed stone facade plane
    s.box(-W2+0.5,W2-0.5,-D2+0.5,D2-0.5,EAVE-0.28,EAVE-0.12,mat='roof')  # recessed flat roof
    for u0,u1,v0,v1 in ((-W2,W2,-D2-0.12,-D2+0.14),(-W2,W2,D2-0.14,D2),
                        (-W2,-W2+0.26,-D2,D2),(W2-0.26,W2,-D2,D2)):
        s.box(u0,u1,v0,v1,EAVE,TOTAL-0.12,mat='wall')   # parapet, not roof slab
    s.box(-W2-0.08,W2+0.08,-D2-0.20,-D2+0.20,TOTAL-0.12,TOTAL,mat='accent') # coping
    F=((-W2,-D2),(W2,-D2))
    # double storefront left (u -7.6..2.5), single right (2.5..7.6)
    for u,w in ((-6.55,1.05),(-0.75,1.05),(5.05,1.05)):  # transomed doors
        dark(F,(u+W2)/W,w,0.12,2.55); dark(F,(u+W2)/W,w,2.68,3.05)
    for u,w in ((-4.55,2.5),(-2.55,1.1),(3.55,1.15),(6.55,1.15)):  # plate glass
        dark(F,(u+W2)/W,w,0.55,2.95)
        s.box(u-w/2,u+w/2,-D2-0.20,-D2+0.02,0.18,0.52,mat='trim')  # marble base
    for u,w in ((-4.9,5.6),(5.05,4.4)):                  # mezzanine bands
        dark(F,(u+W2)/W,w,3.22,3.78)
        for du in (-w/4,0,w/4): s.box(u+du-0.05,u+du+0.05,-D2-0.22,-D2,3.22,3.78,mat='accent')
    s.box(-W2,W2,-D2-0.20,-D2+0.02,3.05,3.20,mat='accent')  # outset strip
    for u in (-W2+0.25,2.5,W2-0.25):                    # smooth pilasters + capitals
        s.box(u-0.30,u+0.30,-D2-0.28,-D2+0.02,0,3.78,mat='accent')
        s.box(u-0.42,u+0.42,-D2-0.34,-D2+0.02,3.78,4.02,mat='trim')
        s.box(u-0.34,u+0.34,-D2-0.26,-D2+0.10,TOTAL,TOTAL+0.34,mat='accent') # parapet crest blocks
    for u,w in ((-2.55,6.8),(5.05,3.4)):                 # coffer rectangles (outset frames)
        for du,dv,h0,h1 in ((0,0,4.48,4.60),(0,0,4.08,4.20)):
            s.box(u-w/2,u+w/2,-D2-0.24,-D2+0.02,h0,h1,mat='trim')
        for du in (-w/2,w/2): s.box(u+du-0.07,u+du+0.07,-D2-0.24,-D2+0.02,4.08,4.60,mat='trim')
    s.box(-W2-0.06,W2+0.06,-D2-0.30,-D2+0.04,4.62,4.80,mat='accent')  # flat cornice
    # later canopy: thin, shallow, only over single front, seated on brackets
    s.box(2.9,7.3,-D2-1.05,-D2-0.05,2.92,3.04,mat='roof')
    for u in (3.2,5.1,7.0): s.box(u-0.07,u+0.07,-D2-0.95,-D2-0.10,2.55,2.92,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 5.15m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
