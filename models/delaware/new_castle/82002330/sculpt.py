#!/usr/bin/env python3
"""Old Post Office (Kirkwood and St. Georges Rd., Kirkwood).
Evidence: NPS Text + Photos viewed in cache-NC17. five-bay, two-story, mansard roof, frame, double house built about 1870... boxed cornice... Cut slate... dormers with ornamental panels... full front porch supported by five chamfered wooden posts... two facade doors... two-over-two sash... one-story additions on two sides. Photo 20: facade+side, wraparound porch, shopfront addition.
MATCH: Top candidate, name 'Old Post Office' (NRHP spelling 'Old Post Ofice'), 1.3 m; clean 16.5x9.8 m rectangle = main block; porch/additions project beyond footprint per photo.
Frame u at -9.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Side additions partly outside footprint; rear openings inferred; anchor unverified."""
import math, sys
from pathlib import Path
REF="82002330"; NAME='Old Post Office'; GERS="e2daa00b-3d4e-4b98-8bcb-50dd93407e66"
ANG=-9.5; EAVE=6.0; TOTAL=9.2
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="shingle"
ANCHOR=(-75.69644615, 39.570991)
FOOTPRINTS=[
 {'gersId': 'e2daa00b-3d4e-4b98-8bcb-50dd93407e66', 'version': 2, 'outline': [[-75.696361, 39.5709349], [-75.6963419, 39.5710226], [-75.6965313, 39.5710471], [-75.6965504, 39.5709594], [-75.696361, 39.5709349]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006e4dba2d91ec52c090d2116514c9434068d59ddd90ec52c07123c04417c94340fc8804f893ec52c0e27c451218c943400201214894ec52c0012c973215c943406e4dba2d91ec52c090d2116514c94340",-75.69644615,39.570991)
T,_th=uv_transform(ANG)

def mansard(s):
    # Second Empire mansard (Photo 20): near-vertical cut-slate lower slope
    # (0.6 m inset over 2.35 m rise, ~76 deg) breaking to a shallow upper
    # slope and a flat deck -- not a hip roof.
    rings=[(0.35,6.0),(-0.25,8.35),(-1.75,9.15)]  # (outset from wall, height)
    def ring(out):
        return [(-8.25-out,-4.92-out),(8.25+out,-4.92-out),
                (8.25+out,4.92+out),(-8.25-out,4.92+out)]
    for (o0,h0),(o1,h1) in zip(rings,rings[1:]):
        a,b=ring(o0),ring(o1)
        for k in range(4):
            s.B.g.quad("roof",P(s.T(*a[k]),h0),P(s.T(*a[(k+1)%4]),h0),
                       P(s.T(*b[(k+1)%4]),h1),P(s.T(*b[k]),h1),u=3,v=2)
    s.box(-6.5,6.5,-3.17,3.17,9.02,9.2,mat="roof")  # flat upper deck
    s.band(-8.25,8.25,-4.92,4.92,8.28,8.42,mat="trim",off=-0.18)  # mansard break moulding
def massing(s):
    s.walls(-8.25,8.25,-4.92,4.92,0,6.0)
    mansard(s)
def openings(s):
    for t in (0.10,0.30,0.50,0.70,0.90):  # five-bay facade v+
        s.win(((-8.25,4.92),(8.25,4.92)),t,0.9,3.8,5.7)
    for t in (0.10,0.50,0.90):
        s.win(((-8.25,4.92),(8.25,4.92)),t,0.95,0.9,3.0)
    for t in (0.30,0.70):  # two facade doors (double house)
        s.win(((-8.25,4.92),(8.25,4.92)),t,1.1,0.1,2.9,"door")
    for t in (0.15,0.38,0.62,0.85):
        s.win(((8.25,-4.92),(-8.25,-4.92)),t,0.9,3.8,5.7); s.win(((8.25,-4.92),(-8.25,-4.92)),t,0.9,0.9,3.0)
    for seg in (((8.25,4.92),(8.25,-4.92)),((-8.25,-4.92),(-8.25,4.92))):
        s.win(seg,0.3,0.85,3.8,5.7); s.win(seg,0.7,0.85,3.8,5.7); s.win(seg,0.5,0.9,0.9,3.0)
def refine(s):
    # tall ornamental dormers breaking the near-vertical mansard slope
    # (Photo 20): 1.25 m wide, 2.15 m tall from the cornice, bracketed
    # entablature cap + applied ornamental panel below the sash
    for u in (-5.0,0.0,5.0):
        s.dormer(u,5.05,"N",6.05,w=1.25,h=2.15,depth=1.0)
        s.box(u-0.75,u+0.75,4.9,5.22,8.2,8.4,mat="trim")
        s.box(u-0.45,u+0.45,5.0,5.12,6.08,6.28,mat="trim")
    for u in (-5.0,0.0,5.0):
        s.dormer(u,-5.05,"S",6.05,w=1.25,h=2.15,depth=1.0)
        s.box(u-0.75,u+0.75,-5.22,-4.9,8.2,8.4,mat="trim")
        s.box(u-0.45,u+0.45,-5.12,-5.0,6.08,6.28,mat="trim")
    for sgn,face in ((1,"E"),(-1,"W")):
        s.dormer(sgn*8.38,0.0,face,6.05,w=1.25,h=2.15,depth=1.0)
        s.box(min(sgn*8.22,sgn*8.55),max(sgn*8.22,sgn*8.55),-0.75,0.75,8.2,8.4,mat="trim")
        s.box(min(sgn*8.33,sgn*8.45),max(sgn*8.33,sgn*8.45),-0.45,0.45,6.08,6.28,mat="trim")
    s.chimney(-3.5,0,8.6,9.6,0.8,mat="accent"); s.chimney(3.5,0,8.6,9.6,0.8,mat="accent")
    s.band(-8.25,8.25,-4.92,4.92,5.7,6.05,mat="trim",off=0.12)  # boxed cornice
    # full front porch, five posts, wrapping west end (Photo 20)
    s.box(-8.25,8.25,4.92,6.75,0,0.3,mat="trim"); s.box(-10.05,-8.25,-4.92,6.75,0,0.3,mat="trim")
    s.roof_shed_v(-8.4,8.4,4.85,6.85,3.55,3.15,over=0.1)
    s.roof_shed_u(-10.15,-8.15,-5.0,6.85,3.15,3.55,over=0.1)
    for u in (-7.8,-3.9,0.0,3.9,7.8): s.column(u,6.55,0.3,3.2,0.11)
    for v in (-4.4,-1.5,1.5,4.4): s.column(-9.85,v,0.3,3.2,0.11)
    # one-story shopfront addition on facade east portion (Photo 20)
    s.box(3.2,8.25,4.92,6.1,0,3.0,mat="wall"); s.box(3.1,8.35,4.85,6.2,3.0,3.2,mat="trim")
    for t in (0.2,0.5,0.8): s.win(((3.2,6.1),(8.25,6.1)),t,1.2,0.7,2.7)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/cornice 6.0 m, mansard top 9.2 m, chimneys 9.6 m from Photo 20 proportions (two story + mansard); Overture height 4.41 m not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
