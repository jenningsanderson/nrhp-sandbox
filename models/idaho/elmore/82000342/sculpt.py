#!/usr/bin/env python3
"""O'Neill Brothers Building (82000342), Idaho St., Glenns Ferry, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1914 O'Neill Brothers Building: modest one-story brick block 19 ft 10 in by 80 ft, facade largely filled by storefront with coffered window bases, plate glass and mezzanine lights, outset stretcher-brick string course a few feet above mezzanine with centered double-cross vent, door replaced, display windows half-boarded in 1980 photo. Photo viewed from south-southeast: narrow brick front, parapet, vertical sign.
MATCH: Top candidate point-in-footprint score 90 but 1267 m2/51.9x25.7 m is a merged block; historic 6.05x24.4 m store modelled at documented scale inset within it (footprint_problem: merged), offset toward NRHP point side, additions demoted. Rejected 91.9 m2 fragment north (wrong plan proportions).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 17deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000342"; NAME="O'Neill Brothers Building"; GERS="0013aa0a-5ca7-46d8-91ff-d57e7bf522fb"
ANG=17; EAVE=4.6; TOTAL=5.05; W=6.05; D=24.4
WALL=[0.54, 0.33, 0.25, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.8, 0.74, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-115.2994401,42.9538979)
FOOTPRINTS=[
 {'gersId': '0013aa0a-5ca7-46d8-91ff-d57e7bf522fb', 'version': 2, 'outline': [[-115.2991418, 42.9538347], [-115.2992258, 42.9540316], [-115.2994845, 42.9539725], [-115.2994952, 42.9539976], [-115.2998433, 42.9539181], [-115.2997486, 42.953696], [-115.2991418, 42.9538347]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000076f7a52325d35cc01e256541177a4540a547f88326d35cc0dfac1cb51d7a45402c4a09c12ad35cc0456458c51b7a4540c653eaed2ad35cc0333be6971c7a45402fdbf3a130d35cc0ff4701fd197a45406581c0142fd35cc0bb29e5b5127a454076f7a52325d35cc01e256541177a4540",-115.2994401,42.9538979)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    # Orientation: narrow front = -v face (photo from south-southeast), beveled
    # entry at right of that face; long 80 ft body extends +v. Stage-5: clean
    # non-overlapping storefront, parapet peak/corbel table, recessed roof,
    # sign seated on facade, historic store inset in merged block (low plain
    # demoted fabric behind/left, caption in README).
    s=UVSculptor(PTS,T,_th); CX=7.0
    def dark(seg,t,w,h0,h1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w+0.16,[(-.5,h0-.05),(.5,h0-.05),(.5,h1+.05),(-.5,h1+.05)],'trim',0.055)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'roof',0.08)
    s.walls(CX-13,CX-W2-0.6,-D2+3,D2,0,3.4)             # demoted merged fabric
    s.box(CX-13,CX-W2-0.6,-D2+3,D2,3.4,3.56,mat='roof')
    s.walls(CX-W2,CX+W2,-D2,D2,0,EAVE)
    s.box(CX-W2+0.45,CX+W2-0.45,-D2+0.45,D2-0.45,EAVE-0.30,EAVE-0.14,mat='roof')
    for u0,u1,v0,v1 in ((CX-W2,CX+W2,-D2-0.10,-D2+0.16),(CX-W2,CX-W2+0.24,-D2,D2),
                        (CX+W2-0.24,CX+W2,-D2,D2)):
        s.box(u0,u1,v0,v1,EAVE,TOTAL-0.10,mat='wall')   # parapet walls
    F=((CX-W2,-D2),(CX+W2,-D2))
    dark(F,0.34,2.85,0.72,2.72)                         # plate-glass display
    for du in (-0.95,0,0.95):                            # coffered window bases
        s.box(CX-0.97+du-0.36,CX-0.97+du+0.36,-D2-0.18,-D2+0.02,0.20,0.66,mat='accent')
    B=((CX+1.55,-D2),(CX+W2,-D2+1.15))                   # beveled right entry
    dark(B,0.52,1.05,0.10,2.72)
    s.box(CX+1.45,CX+1.62,-D2-0.14,-D2+0.30,0,2.95,mat='accent')
    for t in (0.20,0.42,0.64,0.86): dark(F,t,1.05,2.92,3.52)  # mezzanine lights
    s.box(CX-W2,CX+W2,-D2-0.18,-D2+0.02,2.78,2.92,mat='accent')
    s.box(CX-W2,CX+W2,-D2-0.22,-D2+0.02,3.82,4.00,mat='accent')  # string course
    s.box(CX-0.34,CX+0.34,-D2-0.28,-D2+0.02,4.02,4.52,mat='trim') # double-cross vent panel
    for du in (-0.17,0.17):
        s.box(CX+du-0.045,CX+du+0.045,-D2-0.34,-D2-0.20,4.08,4.46,mat='roof')
        s.box(CX+du-0.13,CX+du+0.13,-D2-0.34,-D2-0.20,4.22,4.32,mat='roof')
    for i,(h0,h1,off) in enumerate(((4.52,4.66,0.14),(4.66,4.80,0.22),(4.80,4.94,0.30))):
        s.box(CX-W2-0.05,CX+W2+0.05,-D2-off,-D2+0.02,h0,h1,mat='wall')  # corbel table steps
    for du in (-2.2,-1.1,0,1.1,2.2):                     # dropped ornaments
        s.box(CX+du-0.14,CX+du+0.14,-D2-0.26,-D2+0.02,4.18,4.52,mat='accent')
    s.B.poly(s.T(CX-W2,-D2),s.T(CX+W2,-D2),0.5,3.4,[(-.5,TOTAL-0.10),(.5,TOTAL-0.10),(0,TOTAL+0.42)],'wall',0.12)  # low parapet peak
    s.box(CX-1.85,CX+1.85,-D2-0.18,-D2+0.06,TOTAL-0.16,TOTAL-0.04,mat='trim') # coping at peak base
    s.box(CX+0.62,CX+0.98,-D2-0.72,-D2-0.34,2.55,4.35,mat='accent')  # vertical sign
    s.box(CX+0.74,CX+0.86,-D2-0.40,-D2+0.02,4.18,4.32,mat='trim')    # sign bracket to facade
    s.box(CX+0.74,CX+0.86,-D2-0.40,-D2+0.02,2.70,2.84,mat='trim')
    s.chimney(CX-1.7,5.0,EAVE-0.2,5.85,0.52)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.05m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
