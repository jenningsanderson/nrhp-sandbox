#!/usr/bin/env python3
"""Natrona County High School, 930 S. Elm St., Casper (93001491).
Collegiate Gothic, Garbutt/Weidner/Sweeney, completed 1927; pool 1929 and
gymnasium 1931 additions (Leon Goodrich), band room 1957, gym/cafeteria
1977, major renovation/addition 2014-2018. Evidence: NPS nomination
Section 7 + Photos (shared Wyoming NPS cache; photos 1 east side, 3 pool/
gymnasium, 5 rear gym/cafeteria, 17 tower, 19 south facade viewed).
Documented approx 321x260 ft, essentially rectangular with open centre
courtyard, three-to-four stories on facade, two-to-two-and-a-half on sides/
rear, red brick with cream terra cotta. South facade five parts: west
classroom block (quadruple windows), diaper-pattern stage wall with small
gable parapet, auditorium (seven bays, five tall Gothic windows, balustrade
with finials, truncated buttresses, cartouches/plaques), four-story entry
tower (hexagonal corner turrets, quoins, two-story five-window bay, triple
ogee-arched entry, crenelated parapet with finials), east classroom block
(three quadruple groups). East/west sides ten bays, entry pavilions,
grouped windows, belt course, castellated parapet. Stadium/field house/
vocational building are separate campus resources, not modelled.
Match: match-file candidates were tiny (191.7 m2 max). Scanning local
Overture extract overture-wy-00039.json (release 2026-12-16.0) found
eae01de5 (v4, OSM+Microsoft ML, height 12.07 m), an 89x170 m complex
footprint whose southern block (82x91 m ~= documented 260x321 ft) is the
historic school -- published school coordinates 42.84167,-106.32972 fall
inside it -- merged northward with pool/gym/cafeteria/vocational additions.
Its WKB has courtyard holes; FOOTPRINTS carries the outer ring and the
model builds perimeter wings around an open courtyard. Modelled: historic
perimeter block + tower at south, lower rear additions filling the north
outline. footprintProblem (single, for index): too-big. Anchor = outer
ring vertex-mean, never NRHP polygon centroid. No arguments; writes
candidate.gltf == rounds/stage-5.gltf. Manual, no generator, no Overpass,
no photo textures.
Stage 5 (judge fix, 2.50 HELD): north addition slabs REMOVED entirely
(pool/gym east, gym/cafeteria, far-north strip -- extents/heights
unverified and partly demolished 2014-2018 per SAH note in README;
recorded as unmodelled, not shipped as approximate mass). Model is now
the documented historic perimeter block + tower only, dominant in every
view. Also: tower crenellation all four sides, narrower turret caps,
side elevations ten bays of quintuple windows with advanced entry
pavilions, south quadruple groups split into units, diaper stage wall
in two brick tones (not near-black), buff-brick courtyard lining with
sparse openings, auditorium cartouches, incised name-frieze ticks.
Anchor remains merged outer-ring vertex-mean (convention), unverified,
north of the historic block; source outline still too-big."""
FOOTPRINTS=[
 {'gersId': 'eae01de5-acca-4d94-8418-1d9d29ad4b06', 'version': 4, 'outline': [[-106.3295411, 42.8417389], [-106.3295579, 42.8424438], [-106.3298264, 42.8424438], [-106.3298288, 42.8423032], [-106.3299247, 42.8423032], [-106.3299223, 42.8422452], [-106.3305648, 42.8422434], [-106.3305576, 42.8417512], [-106.3306055, 42.8417442], [-106.330548, 42.8416493], [-106.330548, 42.8415737], [-106.3305696, 42.8415772], [-106.3305576, 42.8409127], [-106.3298072, 42.8409092], [-106.3298044, 42.8410267], [-106.3295555, 42.8410235], [-106.3295555, 42.8415719], [-106.3295866, 42.8415719], [-106.3295914, 42.8416387], [-106.3295411, 42.8417389]]},
]
import math, sys, shutil
from pathlib import Path
REF="93001491"; NAME="Natrona County High School"
GERS="eae01de5-acca-4d94-8418-1d9d29ad4b06"
ANG=0; EAVE=12.1; TOTAL=16.8
WALL=[0.46,0.20,0.15,1]; ROOF=[0.28,0.26,0.24,1]; ACCENT=[0.15,0.17,0.19,1]; TEXTURE="brick"
ANCHOR=(-106.3300238,42.8417196)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
# Local pts from outer ring about anchor (WKB holes = courtyards, not a ring
# footprint_from_wkb can carry; outline above is the record).
_kx=111320*math.cos(math.radians(ANCHOR[1]))
PTS=[[(lon-ANCHOR[0])*_kx,(lat-ANCHOR[1])*110540] for lon,lat in FOOTPRINTS[0]['outline'][:-1]]
T,_th=uv_transform(ANG)
# Historic block (south): x -43.6..38.2 (81.8 m), y -89.2..2.0 (91.2 m).
HX0,HX1,HY0,HY1=-43.6,38.2,-89.2,2.0
# South facade parts west->east (photo 19 proportions):
# west classroom -43.6..-30, stage wall -30..-19, auditorium -19..11,
# tower 11..24, east classroom 24..38.2.
def wing(s,x0,x1,y0,y1,h,mat="wall"):
    s.walls(x0,x1,y0,y1,0,h,mat=mat)
    s.box(x0,x1,y0,y1,h,h+0.22,"roof")

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: perimeter wings around open courtyard; auditorium
    # lower; tower taller; rear additions lower, filling north outline.
    wing(s,HX0,-30,HY0,HY1,11.6)                    # west wing
    wing(s,24,HX1,HY0,HY1,11.6)                     # east wing
    wing(s,-30,-19,HY0,-74,11.6)                    # stage block (south)
    wing(s,-19,11,HY0,-74,9.2)                      # auditorium (two tall stories)
    wing(s,11,24,HY0,-72,TOTAL-1.2)                 # entry tower
    wing(s,-30,24,-12,HY1,10.4)                     # north wing of historic block
    if not fix:  # stage<=3 only; removed stage 5 (unverified/partly demolished)
        wing(s,18,38.2,2,58,7.4)                    # pool/gym east rear (1929/1931)
        wing(s,-44.2,18,2,58,9.6)                   # gym/cafeteria rear (1977, blank)
        wing(s,-44.2,38,58,80,8.2)                  # far-north additions (vocational/2014)
    if stage<2: return s
    # Stage 2 openings/features.
    south=((HX0,HY0),(HX1,HY0))
    def st(x): return (x-HX0)/(HX1-HX0)
    for cx in (-39.5,-33.5):                        # west classroom quadruple groups
        for h0,h1 in ((1.0,3.4),(4.6,7.2),(8.2,10.8)):
            if fix:
                for k in range(4): s.win(south,st(cx-1.65+k*1.1),0.92,h0,h1,"rect")
            else: s.win(south,st(cx),4.4,h0,h1,"rect")
    s.win(south,st(-24.5),2.0,0.12,3.0,"door")      # stage entrance
    for cx in (-15.5,-9.5,-3.5,2.5,8.0):            # five Gothic auditorium windows
        s.win(south,st(cx),2.3,2.2,7.6,"gothic")
    for cx in (27.5,32.0,36.0):                     # east classroom quadruple groups
        for h0,h1 in ((4.6,7.2),(8.2,10.8)):
            if fix:
                for k in range(4): s.win(south,st(cx-1.35+k*0.9),0.74,h0,h1,"rect")
            else: s.win(south,st(cx),3.4,h0,h1,"rect")
    if fix:
        for k in range(4): s.win(south,st(29.85+k*1.1),0.92,1.0,3.4,"rect")
    else: s.win(south,st(31.5),4.6,1.0,3.4,"rect")
    # Tower: triple ogee entry, two-story five-window bay, 4th-floor windows.
    for cx in (14.6,17.5,20.4): s.win(south,st(cx),1.9,0.12,3.6,"gothic")
    for h0,h1 in ((5.0,8.0),(8.6,11.6)):
        for cx in (14.3,15.9,17.5,19.1,20.7):
            s.win(south,st(cx),1.25,h0,h1,"rect")
    for cx in (15.2,17.5,19.8): s.win(south,st(cx),1.3,12.6,14.6,"rect")
    s.steps(south,st(17.5),w=8.5,top=0.55,n=3)      # terrace steps
    # Hexagonal corner turrets + entry turrets (photo 17).
    for cx,cy in ((11.2,HY0+0.4),(23.8,HY0+0.4),(11.2,-72.4),(23.8,-72.4),(12.6,HY0-0.2),(22.4,HY0-0.2)):
        s.cyl(cx,cy,1.15,0,TOTAL-0.4,mat="wall",seg=6)
        s.cyl(cx,cy,1.22 if fix else 1.32,TOTAL-0.4,TOTAL+(0.05 if fix else 0.15),mat="trim",seg=6)
    # East/west sides: ten bays, quintuple groups, entry pavilions (Section 7, photo 21).
    for segx in (((HX1,HY0),(HX1,HY1)),((HX0,HY1),(HX0,HY0))):
        nb=10 if fix else 8
        for i in range(nb):
            t=(i+0.5)/nb
            for h0,h1 in ((1.0,3.4),(4.6,7.2),(8.2,10.8)):
                if fix:
                    # quintuple units across the bay (bay pitch 9.12 m along side)
                    for k in range(5):
                        s.win(segx,t+(k-2)*0.95/(HY1-HY0),0.78,h0,h1,"rect")
                else: s.win(segx,t,5.2,h0,h1,"rect")
        for t in (0.30,0.72):                       # entry pavilions
            if fix:
                # advanced pavilion mass proud of side wall + door/tall window
                if segx[0][0]==HX1:
                    cy=HY0+t*(HY1-HY0)
                    s.walls(HX1,HX1+0.95,cy-2.3,cy+2.3,0,7.6,mat="wall",sides="NES")
                    s.box(HX1-0.05,HX1+1.05,cy-2.45,cy+2.45,7.6,7.95,"trim")
                    face=((HX1+0.95,cy-2.3),(HX1+0.95,cy+2.3))
                else:
                    cy=HY1-t*(HY1-HY0)
                    s.walls(HX0-0.95,HX0,cy-2.3,cy+2.3,0,7.6,mat="wall",sides="NWS")
                    s.box(HX0-1.05,HX0+0.05,cy-2.45,cy+2.45,7.6,7.95,"trim")
                    face=((HX0-0.95,cy+2.3),(HX0-0.95,cy-2.3))
                s.win(face,0.5,1.9,0.12,3.4,"gothic")
                s.win(face,0.5,1.5,4.4,7.0,"rect")
            else: s.win(segx,t,2.0,0.12,3.4,"gothic")
    if not fix:
        pool=((38.2,2),(38.2,58))
        for t in (0.18,0.42,0.66,0.88):
            s.win(pool,t,7.5,3.6,6.6,"rect")
            s.win(pool,t,5.5,0.9,2.7,"rect")
        rear=((-44.2,80),(38,80))
        for t in (0.2,0.4,0.6,0.8): s.win(rear,t,2.4,3.2,5.6,"rect")
        s.win(rear,0.5,2.2,0.12,3.0,"door")
        s.chimney(30,20,7.4,11.2,w=1.1,mat="wall")
    s.chimney(-8,-20,10.4,13.6,w=1.0,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: cream terra cotta (trim) belt courses,
    # castellated parapets + finials, auditorium balustrade, stage gable,
    # diaper panels, quoins, foundation.
    s.band(HX0,HX1,HY0,HY1,3.85,4.15,mat="trim",off=0.07)      # belt course
    s.band(HX0,HX1,HY0,-72,11.6,11.95,mat="trim",off=0.10)     # parapet coping (S wings approx)
    for x in range(-42,39,4):                                   # castellations, south
        if -19<x<11 or 11<=x<=24: continue
        s.box(x,x+1.8,HY0-0.12,HY0+0.35,11.95,12.55,"wall")
        s.box(x-0.08,x+1.88,HY0-0.16,HY0+0.38,12.55,12.72,"trim")
    for x in range(-17,11,4):                                   # auditorium balustrade + finials
        s.box(x,x+2.6,HY0-0.10,HY0+0.30,9.2,9.95,"trim")
        s.cone(x+3.1,HY0+0.1,0.34,9.95,10.75,mat="trim",seg=8)
    for cx in (-12.5,-6.5,-0.5,5.5):                            # truncated buttresses
        s.box(cx-0.55,cx+0.55,HY0-0.65,HY0,0,8.6,"wall")
        s.box(cx-0.68,cx+0.68,HY0-0.72,HY0,8.6,8.95,"trim")
    if fix:
        # Diaper pattern: checker of red wall brick / dark brick tone (roof mat).
        for ix in range(10):
            for iz in range(6):
                x0=-29.6+ix*1.08; h0=4.5+iz*1.08
                s.box(x0,x0+1.02,HY0-0.12,HY0,h0,h0+1.02,
                      "wall" if (ix+iz)%2==0 else "roof")
    else:
        for cx in (-27.5,-24.5,-21.5):
            s.box(cx-1.25,cx+1.25,HY0-0.10,HY0,4.4,10.9,"accent")
    s.pyramid(-24.5,HY0+0.1,3.2,0.45,11.6,13.3,mat="wall")      # small gable parapet
    s.box(10.7,24.3,HY0-0.25,HY0+0.45,TOTAL-1.2,TOTAL-0.85,"trim") # tower crenelated parapet band
    for x in range(11,24,2):
        s.box(x,x+1.1,HY0-0.28,HY0+0.25,TOTAL-0.85,TOTAL-0.15,"wall")
    s.cone(17.5,HY0+0.1,0.5,TOTAL-0.15,TOTAL+0.85,mat="trim",seg=8)  # centre finial
    for cx in (11.0,24.0):                                      # tower quoins
        for h in (1.2,3.2,5.2,7.2,9.2,11.2,13.2):
            s.box(cx-0.32,cx+0.32,HY0-0.16,HY0+0.1,h,h+0.85,"trim")
    s.seg((11,HY0-0.06),(24,HY0-0.06),3.75,4.25,"trim",off=0.08)  # name frieze (unlettered)
    s.band(HX0,HX1,HY0,HY1,0,0.45,mat="accent",off=0.05)
    if stage<5: return s
    # Stage 5: tower crenellation on all four sides (Section 7).
    for x in range(11,24,2):  # north edge
        s.box(x,x+1.1,-72.45,-71.95,TOTAL-0.85,TOTAL-0.15,"wall")
    for y in range(-88,-73,2):  # east + west edges
        s.box(23.75,24.25,y,y+1.1,TOTAL-0.85,TOTAL-0.15,"wall")
        s.box(10.75,11.25,y,y+1.1,TOTAL-0.85,TOTAL-0.15,"wall")
    s.box(10.7,24.3,-72.55,-71.85,TOTAL-1.2,TOTAL-0.85,"trim")   # north parapet band
    s.box(23.65,24.35,HY0,-71.85,TOTAL-1.2,TOTAL-0.85,"trim")
    s.box(10.65,11.35,HY0,-71.85,TOTAL-1.2,TOTAL-0.85,"trim")
    for cx,cy in ((11.2,-72.4),(23.8,-72.4)):  # rear turret finials
        s.cone(cx,cy,0.32,TOTAL+0.05,TOTAL+0.75,mat="trim",seg=8)
    # Auditorium cartouche/plaque blocks on end bays.
    for cx in (-17.6,9.6):
        s.box(cx-0.55,cx+0.55,HY0-0.18,HY0,7.9,8.85,"trim")
        s.box(cx-0.32,cx+0.32,HY0-0.24,HY0-0.18,8.12,8.62,"accent")
    # Incised (unlettered) name-frieze ticks.
    x=12.2
    while x<23.2:
        s.box(x,x+0.16,HY0-0.16,HY0-0.08,3.86,4.14,"accent"); x+=0.55
    # Buff-brick courtyard lining (trim) + sparse courtyard openings (accent boxes).
    s.box(-30,-29.82,-74,-12,0,10.4,"trim")          # west wing court face
    s.box(23.82,24,-72,-12,0,10.4,"trim")            # east wing court face
    s.box(-30,24,-12.18,-12,0,10.4,"trim")           # north wing court face
    s.box(-30,11,-74.18,-74,0,9.2,"trim")            # stage/auditorium court face
    for cy in range(-68,-16,10):
        for h0 in (1.2,4.8,8.0):
            s.box(-29.84,-29.70,cy,cy+1.1,h0,h0+2.0,"accent")
            s.box(23.70,23.84,cy,cy+1.1,h0,h0+2.0,"accent")
    for cx in range(-24,20,9):
        for h0 in (1.2,4.8,8.0):
            s.box(cx,cx+1.1,-12.32,-12.18,h0,h0+2.0,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Overture complex height 12.07 m; tower/facade heights estimated from photos; documented plan approx 321x260 ft.")
if __name__=="__main__":
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"stage":5,"status":"held-stage5-fix","footprintProblem":"too-big",
                "heldReason":"merged outline too-big; north additions removed stage 5 as unverified/partly demolished, historic block only; anchor ring vertex-mean unverified"}))
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
