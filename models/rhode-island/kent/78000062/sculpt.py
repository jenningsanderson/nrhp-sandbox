#!/usr/bin/env python3
"""Crompton Free Library (78000062), West Warwick, Kent County, RI.
Evidence: 1876 balloon-framed one-storey (steep picturesque gable gives 1.5-storey appearance), granite foundation, clapboard + vertical boarding at ends above window level, barn red with white trim; slender brick chimney at south end (photo 1).
Evidence: Originally oblong 35x22ft long axis north-south; 1952 one-storey gabled extension at north-west/rear corner giving L shape.
Evidence: Street (east) elevation: entrance near south end under peaked projecting Gothic hood above eaves, two well-spaced windows under bracketed roof projection; north end jerkin-head over large high triple window, south end steep hip hood over two low windows.
Match: REASSIGNED to candidate 1 (d64ecad4) name-sim 1.00 'Crompton Free Library' dist 149.8m from NPS point, area 142.1m2, L-plan 12m street frontage x 7.8m main width + NW extension converging with 35x22ft + 1952 L extension and 1679 Main St published location (41.68639,-71.523306 approx). Rejected candidate 0 (8023e63a, score 38.7 dist 1.3m) 24x19m/455m2 rectangle: far too large for documented 35x22ft library, wrong identity despite point proximity.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -16 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="78000062"; NAME="Crompton Free Library"; GERS="d64ecad4-9588-411f-9017-dcd055486013"
ANG=-16; EAVE=3.6; TOTAL=7.6
# stage-5 accent=brick; granite/fieldstone foundation uses roof-grey
WALL=[0.48, 0.16, 0.13]; ROOF=[0.28, 0.26, 0.25]; ACCENT=[0.5, 0.27, 0.2]; TEXTURE="clapboard"
ANCHOR=(-71.5232226, 41.686400983333336)
FOOTPRINTS=[
 {'gersId': 'd64ecad4-9588-411f-9017-dcd055486013', 'version': 2, 'outline': [[-71.5232446, 41.6863552], [-71.5231554, 41.6863362], [-71.5231156, 41.6864398], [-71.5232817, 41.6864753], [-71.5233076, 41.6864079], [-71.5232307, 41.6863915], [-71.5232446, 41.6863552]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000c033ebd67ce151c043b8b87cdad74440736ec9607be151c0cc8756ddd9d74440c181dab97ae151c01ed66542ddd74440190687727de151c08281316cded74440e3ef28df7de151c0a71bcd36dcd74440d8309e9c7ce151c04e603aaddbd74440c033ebd67ce151c043b8b87cdad74440",-71.5232226,41.686400983333336)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-0.4,7.4,-5.4,6.6,0,3.6)
    # stage-5 jerkin-head north + steep hip-hood south (custom roof, um=3.5)
    for sgn in (-1,1):
        ue=3.5+sgn*4.2; uc=3.5+sgn*1.9
        # pentagonal slope: eave -> jerkin clip -> ridge -> hip-hood ridge end
        pts=[(ue,-5.7,3.6),(ue,6.9,3.6),(uc,6.9,5.9),(3.5,4.6,7.6),(3.5,-3.2,7.6)]
        if sgn>0: pts=pts[::-1]
        for i in (1,2,3):
            s.B.g.triangle("roof",P(s.T(pts[0][0],pts[0][1]),pts[0][2]),P(s.T(pts[i][0],pts[i][1]),pts[i][2]),P(s.T(pts[i+1][0],pts[i+1][1]),pts[i+1][2]))
    s.B.g.triangle("roof",P(s.T(-0.7,-5.7),3.6),P(s.T(7.7,-5.7),3.6),P(s.T(3.5,-3.2),7.6))  # south hip hood
    s.B.roof_quad("roof",(s.T(1.6,6.9),5.9),(s.T(5.4,6.9),5.9),(s.T(3.5,4.6),7.6),(s.T(3.5,4.6),7.6))  # jerkin clip
    s.B.g.triangle("wall",P(s.T(-0.4,6.6),3.6),P(s.T(1.6,6.6),5.9),P(s.T(5.4,6.6),5.9))
    s.B.g.triangle("wall",P(s.T(-0.4,6.6),3.6),P(s.T(5.4,6.6),5.9),P(s.T(7.4,6.6),3.6))
    s.walls(-7.0,-0.4,-1.2,6.5,0,3.1); s.roof_gable(-7.0,-0.4,-1.2,6.5,3.1,5.6,axis="u")
    s.chimney(3.5,-4.6,5.0,8.65,w=0.55,mat="accent")  # stage-5 slim tall brick
    # stage-2 identity/openings
    s.win(((7.4,-5.2),(7.4,-3.2)),0.5,1.15,0.35,2.7,"door")
    for v in (-0.8,2.4): s.win(((7.4,v-1),(7.4,v+1)),0.5,1.05,1.25,3.05)
    for u in (2.2,3.5,4.8): s.win(((u-0.55,6.6),(u+0.55,6.6)),0.5,0.95,2.5,5.4 if u==3.5 else 4.5)
    for u in (2.3,4.7): s.win(((u-0.6,-5.4),(u+0.6,-5.4)),0.5,1.0,0.9,2.5)
    for v in (1.0,4.0): s.win(((-7.0,v-1),(-7.0,v+1)),0.5,1.0,1.1,2.7)
    s.win(((-4.7,-1.2),(-2.7,-1.2)),0.5,1.0,1.1,2.7)
    s.roof_gable(6.9,8.55,-5.15,-3.25,3.15,4.55,axis="u",over=0.12)
    s.steps(((7.4,-5.2),(7.4,-3.2)),0.5,w=1.7,top=0.5,n=3)
    # stage-3 materials/refinement
    s.band(-0.4,7.4,-5.4,6.6,0,0.65,mat="roof",off=0.08); s.band(-7.0,-0.4,-1.2,6.5,0,0.6,mat="roof",off=0.08)
    s.band(-0.4,7.4,-5.4,6.6,3.35,3.62,mat="trim",off=0.1)
    for v in (-3.0,-0.5,2.0,4.5): s.brackets(((7.55,v-0.7),(7.55,v+0.7)),3.35,n=3)
    for u,v in ((7.4,-5.4),(7.4,6.6),(-0.4,6.6)): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.6,3.6,mat="trim")
    # stage-5 vertical-boarding strips at ends above windows; Gothic hood posts
    for u in (0.3,1.15,5.85,6.7): s.box(u,u+0.12,6.6,6.72,3.6,5.2,mat="trim")
    for u in (0.3,1.15,3.44,5.85,6.7): s.box(u,u+0.12,-5.52,-5.4,2.6,4.6,mat="trim")
    for v in (-4.95,-3.45): s.box(8.25,8.45,v,v+0.2,0.5,3.2,mat="trim")
    s.win(((-4.7,6.5),(-2.7,6.5)),0.5,1.0,1.1,2.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 7.6m from documented storeys/form and nomination photos; Overture height 4.903378963470459.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
