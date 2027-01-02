#!/usr/bin/env python3
"""Montgomery County Courthouse (79001737), E. Main St. between S. Main and S. Pearl Sts., Troy.
Evidence: NPS cache-shared Text/Photos identical 22151-byte placeholders; substitute web/NARA-indexed summaries + NC Architects + courthouse history read, no nomination photos viewed. 1921 Benton & Benton three-story rectangular tan/buff brick Classical Revival courthouse, faces north to E.Main, pedimented tetrastyle Doric portico full height with clock in tympanum, recessed entrance with small pediment, cast stone trim, flat roof line, courtroom second story. Footprint T-shape includes south rear projection modelled as lower rear block (inference).
MATCH: score 61.7 dist 3.3m area 827.7m2 named exactly 'Montgomery County Courthouse' name-sim 1.00, margin 44.4 over next; identity strong. Overture floors=3 height 10.60m corroborates. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.5m at -2.6deg, v depth 18.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001737"; NAME='Montgomery County Courthouse'; GERS="40a06d5f-fe8b-4d6f-9b59-de9b4b39ffeb"
ANG=-2.6; EAVE=11.4; TOTAL=13.4; W=32.5; D=18.0
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.2, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-79.89323229166666, 35.358171675)
FOOTPRINTS=[{'gersId': '40a06d5f-fe8b-4d6f-9b59-de9b4b39ffeb', 'version': 2, 'outline': [[-79.8933286, 35.3582678], [-79.8934084, 35.3582708], [-79.8934173, 35.3581137], [-79.8933385, 35.3581108], [-79.8933444, 35.3580065], [-79.8931183, 35.3579979], [-79.893112, 35.3581086], [-79.8930613, 35.3581067], [-79.8930527, 35.3582582], [-79.8931395, 35.3582615], [-79.8931387, 35.3582752], [-79.8933278, 35.3582824], [-79.8933286, 35.3582678]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000003765b84b2cf953c0dd1a22b8dbad414030fe6c9a2df953c04e8e4cd1dbad41408f4bc1bf2df953c0f1df72abd6ad41407e703e752cf953c0152c1f93d6ad41402584fd8d2cf953c0b2a03028d3ad4140627da8d928f953c0b2440ce0d2ad414092ea3bbf28f953c04bb5aa80d6ad4140b03495ea27f953c03f7dba70d6ad4140b00683c627f953c00d439a67dbad414003d1933229f953c03cf54883dbad4140afd2382f29f953c0e37b35f6dbad4140e3665d482cf953c0bf5d9b32dcad41403765b84b2cf953c0dd1a22b8dbad4140",-79.89323229166666,35.358171675)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    s.walls(-W2,W2,-6,12,0,EAVE); s.walls(-10.2,10.2,-18,-6,0,9.6); s.roof_hip(-W2+0.3,W2-0.3,-5.7,11.7,EAVE,12.0,6.0,over=0.05); s.box(-10.2,10.2,-18,-6,9.6,9.85,mat='roof')
def openings(s):
    N=((-W2,12),(W2,12)); S=((10.2,-18),(-10.2,-18)); E=((W2,-6),(W2,12)); Wd=((-W2,12),(-W2,-6))
    for i in range(9):
        t=(i+0.5)/9
        if i not in (3,4,5): s.win(N,t,1.5,1.4,4.2); s.win(N,t,1.5,5.4,8.6); s.win(N,t,1.4,9.2,10.9)
    for seg in (E,Wd):
        for i in range(5):
            t=(i+0.5)/5; s.win(seg,t,1.5,1.4,4.2); s.win(seg,t,1.5,5.4,8.6); s.win(seg,t,1.4,9.2,10.9)
    for i in range(6):
        t=(i+0.5)/6; s.win(S,t,1.4,1.4,4.0); s.win(S,t,1.4,5.2,8.2)
    s.win(N,0.5,2.4,0.3,4.4,'door')
def refine(s):
    for u in (-6.3,-2.1,2.1,6.3): s.column(u,13.6,0.7,10.9,0.42)
    s.box(-8,8,12.6,14.3,10.9,11.5,mat='trim'); s.box(-8,8,12.2,14.0,0,0.7,mat='trim')
    # Triangular pediment (documented, clock in tympanum): solid prism the
    # depth of the entablature, front tympanum flush with its front face
    # (v=14.3), apex at total height 13.4 m. Replaces the degenerate flat
    # prism + vertical spine + floating clock disc.
    g=s.B.g; vf,vb,hb,ha=14.3,12.6,11.5,TOTAL
    g.triangle('trim',P(T(-8,vf),hb),P(T(8,vf),hb),P(T(0,vf),ha))   # tympanum
    g.triangle('trim',P(T(8,vb),hb),P(T(-8,vb),hb),P(T(0,vb),ha))   # back
    g.quad('trim',P(T(-8,vf),hb),P(T(0,vf),ha),P(T(0,vb),ha),P(T(-8,vb),hb))  # W slope
    g.quad('trim',P(T(0,vf),ha),P(T(8,vf),hb),P(T(8,vb),hb),P(T(0,vb),ha))    # E slope
    s.win(((-8,vf),(8,vf)),0.5,1.2,11.75,12.95,'disc')  # clock in tympanum
    s.band(-W2,W2,-6,12,10.95,11.4,mat='trim',off=0.13); s.band(-W2,W2,-6,12,0,1.0,mat='trim',off=0.07)
    s.steps(((-4,14.3),(4,14.3)),0.5,w=5.0,top=0.7,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.4m pediment total 13.4m inferred 3 stories + portico pediment; Overture height 10.60m close to eave, portico exceeds it.',photo_credit="NRHP nomination substitute text (NC HPO/web; NPS PDF placeholder, no photos viewed)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
