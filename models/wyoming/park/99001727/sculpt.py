#!/usr/bin/env python3
"""Paul Stock House, 1300 Sunset Drive, Cody (99001727). Evidence read/seen:
NPS nomination Section 7 (continuation pp.8-13) + Photos (1999, Richard
Collier: east front facade, west rear patio/curved solarium, south side,
guest house, hilltop setting), fetched to shared Wyoming NPS cache
2026-12-30. 1945-46, architect Leon Goodrich; 6,700 sq ft, 1-1/2-story
Spanish Colonial Revival / Spanish Eclectic ranch, irregular H-shape:
kitchen/dining wing = north leg, private bedroom/bath wing = south leg,
large living room + curved window-walled solarium (west) between them;
documented widest 81 ft long x 52 ft wide. Built into a hilltop: east
facade one story, west side two stories (lower Stampede Room, office,
servants' rooms). Hollow clay tile with swirl-patterned stucco, flat
regularly laid mission-tile roof, prominent vigas, elaborated chimney
tops, arcaded wing wall on the south (office access down flagstone
steps), metal-strapped wood doors on facade, tiled shed roof over the
facade patio giving formal access to both wings, kitchen-hall entrance
on facade, picture windows west/north, casements elsewhere with marble
sills, skylights over pantry/staircases, servants' door on north side.
Property has 4 contributing buildings (main house, two identical guest
houses SE/NE of circular drive, two-car garage/servants' quarters);
the matched named footprint is the main house only, so footprintProblem
is the single value one-of-several. Match: wyoming-matches.json top
candidate 807b26e2 named 'Paul Stock House', 0.4 m from NRHP point,
361.9 m2, height 5.39 m (Overture 2026-12-16.0, OSM+Microsoft ML).
Its bbox is 21.3x27.1 m (70x89 ft) vs documented 52x81 ft: the outline
fills the recessed east patio and the south wing's east projection, so
the model subdivides it into north wing / central living-solarium /
south wing with the patio recessed back inside the outline rather than
sculpting the full polygon as house mass. Local frame u east / v north;
origin = footprint ring vertex-mean, never the NRHP point. Lower floor
z=0, east forecourt/patio grade z=3.0 (east reads one story, west and
south two), eave z=6.6. No arguments; writes candidate.gltf beside
itself (= stage 3, hash-verified) plus rounds/stage-1..3.gltf. No
generic generator, no photo textures, no Mapillary (NPS photos
sufficient; north elevation unseen in photos, modelled from Section 7
text only). Stucco texture carries the cream wall colour directly (no
near-white texture wash). Pending judge (stage 3); stage 5 fix below, pending-rejudge."""
FOOTPRINTS=[
 {'gersId': '807b26e2-8dde-42df-aaf8-9ec2815a673c', 'version': 1, 'outline': [[-109.0810196, 44.5234427], [-109.0811162, 44.523437], [-109.0811135, 44.5234121], [-109.0811728, 44.5234062], [-109.0811701, 44.5233488], [-109.0811993, 44.5233107], [-109.0811779, 44.5232744], [-109.0811325, 44.5232551], [-109.0811269, 44.5231979], [-109.0809311, 44.5232151], [-109.0809501, 44.52328], [-109.0809874,44.5232763], [-109.0810196, 44.5234427]]},
]
import math, sys
from pathlib import Path
REF="99001727"; NAME="Paul Stock House"
GERS="807b26e2-8dde-42df-aaf8-9ec2815a673c"
ANG=0; EAVE=6.6; TOTAL=7.9
WALL=[0.93,0.89,0.80,1]; ROOF=[0.55,0.27,0.16,1]; ACCENT=[0.16,0.14,0.12,1]; TEXTURE="stucco"
ANCHOR=(-109.08109145,44.523321358333334)
WKB="0103000000010000000d0000007115d56c2f455bc03bea9e2b00434640408b000231455bc01842cefbff424640e770adf630455bc054eaed2aff424640c95466ef31455bc006c36ff9fe4246406f3a13e431455bc04f33ee17fd424640517d8c5e32455bc0cd1253d8fb4246401c6aca0432455bc0c16ad1a7fa42464022895e4631455bc08cfbea05fa424640db94e12e31455bc0feea1626f8424640adeea2f92d455bc0fea25fb6f8424640e80654492e455bc05053cbd6fa424640d698c6e52e455bc0cda2c1b7fa4246407115d56c2f455bc03bea9e2b00434640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres (u east, v north): bbox u -8.56..12.73, v -13.65..13.41.
# Hand subdivision of the outline into the documented irregular H:
NORTH_WING=[(-6.46,9.38),(-1.75,10.03),(-1.96,12.78),(5.70,13.41),(6.90,4.60),(-6.24,3.03)]
CENTRAL=[(-6.24,3.03),(4.20,4.60),(4.20,-4.80),(-3.26,-7.32),(-6.86,-5.19),(-8.56,-1.18)]
SOUTH_WING=[(-3.26,-7.32),(8.26,-4.98),(11.22,-4.57),(12.73,-11.75),(-2.81,-13.65)]
GRADE=3.0   # east forecourt / facade patio level; lower floor z=0 exposed W/S/N

def build_legacy(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: three H masses, flat mission-tile roof caps, east
    # forecourt terrace at upper grade, recessed facade patio + shed roof.
    for poly in (NORTH_WING,CENTRAL,SOUTH_WING):
        s.prism(poly,0,EAVE,mat="wall",cap="roof")
    s.box(4.2,10.2,-4.9,14.0,0,GRADE-0.05,"trim")          # paved east forecourt
    s.box(10.2,13.6,-12.2,-4.9,0,GRADE-0.05,"trim")        # grade before south wing east
    s.box(4.2,8.6,-4.8,4.6,GRADE-0.15,GRADE+0.05,"trim")   # facade patio deck
    s.roof_shed_u(4.2,8.3,-4.4,4.2,6.15,5.4,over=0.2)      # tiled patio shed roof
    s.box(10.55,10.95,-15.4,-12.2,0,5.1,"wall")            # arcaded south wing wall
    s.box(10.4,11.1,-15.55,-12.05,5.1,5.32,"roof")         # its tile coping
    if stage<2: return s
    # Stage 2 openings/features. East front, upper level (photo 1):
    NE=((6.90,4.60),(5.70,13.41))                          # north wing east face
    s.win(NE,0.32,1.15,GRADE+0.05,5.55,"door")             # kitchen-hall entrance
    s.win(NE,0.72,2.3,4.35,5.95,"rect")                    # triple casement
    SE=((12.73,-11.75),(11.22,-4.57))                      # south wing east face
    s.win(SE,0.45,1.55,4.25,5.95,"rect")                   # bedroom casement
    PATIO=((4.20,-4.80),(4.20,4.60))                       # patio back wall
    s.win(PATIO,0.5,3.4,GRADE+0.05,5.9,"door")             # living-room French doors
    for t in (0.16,0.84): s.win(PATIO,t,1.4,4.2,5.9,"rect")
    s.win(((6.90,4.60),(-6.24,3.03)),0.10,1.15,GRADE+0.05,5.55,"door")  # to north wing
    s.win(((8.26,-4.98),(-3.26,-7.32)),0.13,1.15,GRADE+0.05,5.55,"door")# to south wing
    for v in (-3.6,0.0,3.6):                               # patio roof posts
        s.column(8.05,v,GRADE+0.05,5.42,r=0.13,mat="accent")
    s.steps(((8.6,-1.6),(8.6,1.6)),0.5,w=3.0,top=GRADE+0.05,n=3)
    # South side, two stories (photo 5): large/small upper casements,
    # lower office/laundry doors + windows.
    SOUTH=((-2.81,-13.65),(12.73,-11.75))
    for t,w in ((0.16,1.7),(0.38,0.85),(0.56,0.85),(0.80,1.7)):
        s.win(SOUTH,t,w,4.35,5.95,"rect")
    for t in (0.24,0.60): s.win(SOUTH,t,1.1,0.1,2.45,"door")
    for t in (0.42,0.78): s.win(SOUTH,t,1.3,1.05,2.55,"rect")
    # West: curved solarium picture windows both levels (photo 3),
    # dining French doors NW, bedroom/office windows SW.
    SOL1=((-6.24,3.03),(-8.56,-1.18)); SOL2=((-8.56,-1.18),(-6.86,-5.19))
    for seg in (SOL1,SOL2):
        s.win(seg,0.5,3.3,4.0,6.1,"rect")                  # solarium/living picture glass
        s.win(seg,0.5,2.9,0.85,2.7,"rect")                 # lower sun-room glass
    s.win(SOL2,0.82,1.5,0.1,2.5,"door")                    # sliding door to barbecue patio
    NW=((-6.46,9.38),(-6.24,3.03))
    s.win(NW,0.35,2.2,3.6,6.0,"door")                      # dining French doors
    s.win(NW,0.75,1.8,4.2,6.0,"rect")                      # dining picture window
    SW=((-3.26,-7.32),(-2.81,-13.65))
    s.win(SW,0.4,1.6,4.3,5.95,"rect"); s.win(SW,0.4,1.4,1.0,2.55,"rect")
    # North side (unseen in photos; Section 7 text): servants' door + casements.
    s.win(((5.70,13.41),(-1.96,12.78)),0.35,1.05,0.1,2.45,"door")
    s.win(((5.70,13.41),(-1.96,12.78)),0.72,1.4,4.35,5.9,"rect")
    s.win(((-1.75,10.03),(-6.46,9.38)),0.5,1.4,4.35,5.9,"rect")
    s.win(((-1.75,10.03),(-6.46,9.38)),0.5,1.1,1.05,2.5,"rect")
    # Arcaded wing wall arch + flagstone steps to office entrance.
    s.win(((10.95,-15.4),(10.95,-12.2)),0.5,1.7,0.15,3.5,"arch")
    s.steps(((11.0,-14.6),(11.0,-13.0)),0.5,w=1.5,top=0.9,n=4)
    # Elaborated chimney stacks: south bedroom, living/solarium
    # back-to-back, dining.
    for u,v in ((2.0,-9.2),(-2.2,-1.2),(-4.2,6.8)):
        s.chimney(u,v,6.2,7.75,w=0.95,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: mission-tile parapet coping strips
    # along every mass edge, vigas under east/south eaves, skylights,
    # chimney caps, marble sills, foundation band on exposed lower walls.
    for poly in (NORTH_WING,CENTRAL,SOUTH_WING):
        for i in range(len(poly)):
            s.seg(poly[i],poly[(i+1)%len(poly)],EAVE-0.05,EAVE+0.22,mat="roof",off=0.10)
    def vigas(a,b,n):
        for i in range(n):
            t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
            s.box(u-0.11,u+0.11,v-0.11,v+0.11,6.12,6.42,"accent")
    vigas((6.95,4.9),(5.85,13.2),9)                        # north wing east
    vigas((12.85,-11.5),(11.4,-4.8),7)                     # south wing east
    vigas((-2.5,-13.8),(12.4,-11.9),15)                    # south side
    vigas((-6.5,9.2),(-6.45,3.3),6)                        # west dining
    for u,v in ((3.2,10.6),(0.5,7.2),(-0.5,-0.5)):         # skylights (pantry/stairs)
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,EAVE+0.02,EAVE+0.3,"accent")
    for u,v in ((2.0,-9.2),(-2.2,-1.2),(-4.2,6.8)):        # chimney tile caps
        s.box(u-0.62,u+0.62,v-0.62,v+0.62,7.75,7.9,"roof")
    for seg,ts,z in ((NE,(0.72,),4.22),(SE,(0.45,),4.12),
                     (SOUTH,(0.16,0.38,0.56,0.80),4.22)):
        for t in ts:                                       # marble sills
            u=seg[0][0]+(seg[1][0]-seg[0][0])*t; v=seg[0][1]+(seg[1][1]-seg[0][1])*t
            s.box(u-0.85,u+0.85,v-0.14,v+0.14,z,z+0.13,"trim")
    s.seg((-2.81,-13.65),(12.73,-11.75),0,0.45,mat="trim",off=0.05)   # foundation S
    s.seg((-6.86,-5.19),(-3.26,-7.32),0,0.45,mat="trim",off=0.05)     # foundation SW
    s.seg((-6.46,9.38),(-6.24,3.03),0,0.45,mat="trim",off=0.05)       # foundation W
    return s

# ---- Stage 5 fix round (2026-12-30, pending-rejudge) ----
# Judge stage 3: 2.90 HELD, footprintProblem one-of-several. Fixes:
# podium killed (thin grade/patio slabs at east patio level only, no
# blank terrace wall), envelope shrunk to documented 81x52 ft
# (24.7 x 15.8 m: u -7.9..7.9, v -12.35..12.35) inside the oversize
# outline, flat roof read as pale deck + thin mission-tile edge coping
# only, stucco whitened, projecting vigas, elaborated chimney tops,
# multi-facet curved solarium glazing both levels, flush skylights,
# legible marble sills, metal-strapped facade doors, arcaded wing wall
# pulled against the SE house line with a true open arch (piers+lintel).
# Guest houses/garage NOT modelled: extract check (overture-wy-00039)
# found only two unnamed small buildings NE/SE at ~60/66 m
# (4463ae60, 76 m2, L-shaped; 1a5a1eac, 55 m2, rectangular) -- not the
# documented identical pair -- and no garage footprint between the SE
# building and the main house, so the complex is not defensible from
# the extract; stays complex-partial, footprintProblem one-of-several.
WALL5=[0.97,0.95,0.90,1]; ROOF5=[0.58,0.30,0.18,1]; ACCENT5=[0.20,0.16,0.13,1]
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Shrunk H masses (documented envelope, see above). Central west
    # wall is a 5-facet arc (curved solarium, photo 3).
    arc=[(-5.9,2.9),(-7.3,1.6),(-7.9,-0.6),(-7.5,-2.9),(-6.4,-4.9),(-4.6,-6.2)]
    north=[(-6.2,8.8),(-1.6,9.4),(-1.8,12.35),(5.2,12.35),(6.4,4.4),(-5.9,2.9)]
    central=[(-5.9,2.9),(2.6,4.4),(2.6,-4.6),(-3.0,-6.8)]+arc[::-1][1:-1]
    south=[(-3.0,-6.8),(7.9,-4.6),(7.9,-12.35),(-2.6,-12.35)]
    for poly in (north,central,south):
        s.prism(poly,0,EAVE,mat="wall",cap="trim")   # pale flat deck, not tile field
        for i in range(len(poly)):                    # thin tile edge coping only
            s.seg(poly[i],poly[(i+1)%len(poly)],EAVE-0.04,EAVE+0.16,mat="roof",off=0.13)
    # Grade at patio level: THIN slabs only (no podium wall).
    s.box(2.6,7.6,-4.6,4.4,GRADE-0.18,GRADE+0.04,"trim")      # facade patio deck
    s.box(7.6,10.4,-12.35,12.35,GRADE-0.30,GRADE-0.02,"trim") # driveway grade plane E
    s.box(5.2,7.6,4.4,12.35,GRADE-0.30,GRADE-0.02,"trim")     # grade before north wing
    s.roof_shed_u(2.6,7.4,-4.3,4.1,6.05,5.38,over=0.15)       # tiled patio shed roof
    for v in (-3.6,0.0,3.6):
        s.column(7.15,v,GRADE+0.04,5.40,r=0.13,mat="accent")
    # Arcaded wing wall against SE house line: piers + lintel, open arch.
    s.box(8.05,8.45,-12.35,-11.7,0,4.6,"wall")
    s.box(8.05,8.45,-10.7,-10.0,0,4.6,"wall")
    s.box(8.05,8.45,-11.7,-10.7,3.95,4.6,"wall")             # lintel over arch
    s.box(7.95,8.55,-12.5,-9.85,4.6,4.78,"roof")               # tile coping
    for i in range(4):                                          # flagstone steps S to office level
        s.box(6.7,7.95,-12.6-i*0.5,-12.1-i*0.5,0,2.4-i*0.6,"trim")
    # East front (photo 1): kitchen-hall door + triple casement N wing,
    # bedroom casement S wing, patio French doors + windows.
    NE=((6.4,4.4),(5.2,12.35)); SE=((7.9,-12.35),(7.9,-4.6))
    PATIO=((2.6,-4.6),(2.6,4.4))
    s.win(NE,0.30,1.15,GRADE+0.04,5.55,"door")
    s.win(NE,0.70,2.3,4.35,5.95,"rect")
    s.win(SE,0.55,1.55,4.25,5.95,"rect")
    s.win(PATIO,0.5,3.2,GRADE+0.04,5.85,"door")
    for t in (0.15,0.85): s.win(PATIO,t,1.35,4.2,5.85,"rect")
    s.B.c=(0.5,8.5)  # outward = south for north-wing patio door
    s.win(((6.4,4.4),(-5.9,2.9)),0.08,1.15,GRADE+0.04,5.55,"door")
    s.B.c=s.T(0,0)
    s.win(((7.9,-4.6),(-3.0,-6.8)),0.10,1.15,GRADE+0.04,5.55,"door")
    # Metal straps across facade doors (legible horizontal bands).
    for u,v in ((6.15,6.75),(3.55,3.85)):
        for z in (3.65,4.55,5.35):
            s.box(u-0.55,u+0.55,v-0.09,v+0.09,z,z+0.11,"trim") if v>5 else \
            s.box(u-0.09,u+0.09,v-0.55,v+0.55,z,z+0.11,"trim")
    # South side two stories (photo 5): large/small/small/large up,
    # office/laundry doors + windows down.
    SOUTH=((-2.6,-12.35),(7.9,-12.35))
    for t,w in ((0.16,1.7),(0.38,0.85),(0.56,0.85),(0.80,1.7)):
        s.win(SOUTH,t,w,4.35,5.95,"rect")
    for t in (0.24,0.60): s.win(SOUTH,t,1.1,0.1,2.45,"door")
    for t in (0.42,0.78): s.win(SOUTH,t,1.3,1.05,2.55,"rect")
    # Curved solarium glazing, both levels, per arc facet (photo 3).
    for i in range(len(arc)-1):
        seg=(arc[i],arc[i+1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        s.win(seg,0.5,L*0.82,4.0,6.1,"rect")
        s.win(seg,0.5,L*0.78,0.85,2.7,"rect")
    NW=((-6.2,8.8),(-5.9,2.9))
    s.win(NW,0.35,2.0,3.6,6.0,"door"); s.win(NW,0.75,1.7,4.2,6.0,"rect")
    SW=((-3.0,-6.8),(-2.6,-12.35))
    s.win(SW,0.4,1.5,4.3,5.95,"rect"); s.win(SW,0.4,1.3,1.0,2.55,"rect")
    # North (text only): servants' door + casements.
    s.win(((5.2,12.35),(-1.8,12.35)),0.35,1.05,0.1,2.45,"door")
    s.win(((5.2,12.35),(-1.8,12.35)),0.72,1.4,4.35,5.9,"rect")
    s.win(((-1.6,9.4),(-6.2,8.8)),0.5,1.4,4.35,5.9,"rect")
    s.win(((-1.6,9.4),(-6.2,8.8)),0.5,1.1,1.05,2.5,"rect")
    # Elaborated chimneys: stack, tile cap slab, smaller top, flue.
    for u,v in ((2.2,-9.4),(-1.8,-1.2),(-3.8,6.6)):
        s.box(u-0.48,u+0.48,v-0.48,v+0.48,6.1,7.35,"wall")
        s.box(u-0.66,u+0.66,v-0.66,v+0.66,7.35,7.52,"roof")
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,7.52,7.82,"wall")
        s.box(u-0.44,u+0.44,v-0.44,v+0.44,7.82,7.9,"roof")
    # Projecting vigas (0.55 m out, 0.19 sq) under eaves E/S/W.
    def vigas_e(u_face,v0,v1,n):
        for i in range(n):
            v=v0+(v1-v0)*(i+0.5)/n
            s.box(u_face-0.10,u_face+0.58,v-0.11,v+0.11,6.05,6.27,"accent")
    def vigas_s(v_face,u0,u1,n):
        for i in range(n):
            u=u0+(u1-u0)*(i+0.5)/n
            s.box(u-0.11,u+0.11,v_face-0.58,v_face+0.10,6.05,6.27,"accent")
    def vigas_w(u_face,v0,v1,n):
        for i in range(n):
            v=v0+(v1-v0)*(i+0.5)/n
            s.box(u_face-0.58,u_face+0.10,v-0.11,v+0.11,6.05,6.27,"accent")
    vigas_e(6.05,5.0,12.0,8); vigas_e(7.9,-11.9,-5.1,7)
    vigas_s(-12.35,-2.2,7.5,11); vigas_w(-6.05,3.4,8.4,6)
    # Flush skylights (pantry/stairs): trim frame + small dark lite.
    for u,v in ((2.6,10.4),(0.2,7.0),(-0.4,-0.6)):
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,EAVE+0.01,EAVE+0.09,"trim")
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,EAVE+0.09,EAVE+0.13,"accent")
    # Marble sills, protruding.
    for u,v,w,along_v in ((5.55,9.97,2.5,True),(8.02,-8.09,1.75,True)):
        s.box(u-0.10,u+0.16,v-w/2,v+w/2,4.18,4.32,"trim")
    for t,w in ((0.16,1.9),(0.38,1.05),(0.56,1.05),(0.80,1.9)):
        u=-2.6+10.5*t; s.box(u-w/2,u+w/2,-12.51,-12.25,4.18,4.32,"trim")
    # Foundation bands on exposed lower walls S/SW/W.
    s.seg((-2.6,-12.35),(7.9,-12.35),0,0.45,mat="trim",off=0.05)
    s.seg((-6.4,-4.9),(-3.0,-6.8),0,0.45,mat="trim",off=0.05)
    s.seg((-6.2,8.8),(-5.9,2.9),0,0.45,mat="trim",off=0.05)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: lower floor z=0, east grade/patio z=3.0, flat-roof eave 6.6 m, chimney caps 7.9 m; Overture height 5.39 m; documented 81x52 ft irregular H, main house only of 4 contributing buildings (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL5,ROOF5,ACCENT5,TEXTURE,EAVE,TOTAL,"Stage 5: documented 81x52 ft envelope inset in oversize outline; east grade/patio z=3.0 thin slabs, flat roof thin tile edge, eave 6.6 m, chimney tops 7.9 m; main house only of 4 contributing buildings (see README).")
def build(stage=5):
    """Stage-parameterized: stages 1-3 legacy (unchanged), stage 5 fix."""
    return build5() if stage>=5 else build_legacy(stage)
if __name__=="__main__":
    # No-arg: writes rounds/stage-5.gltf + candidate.gltf == stage 5.
    # Stages 1-3 files are NOT rewritten (unchanged).
    import hashlib, shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC5,build(5).B.g,HERE/"rounds","stage-5",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"one-of-several",
                "status":"pending-rejudge","heldReason":"pending-rejudge after stage-5 fix; main house only of 4 contributing buildings (guest houses/garage not defensible in extract); envelope shrunk to documented 81x52ft inside oversize outline, podium removed"}))
    shutil.copyfile(HERE/"rounds"/"stage-5.gltf",HERE/"candidate.gltf")
    print("candidate==stage5",
          hashlib.sha256((HERE/"candidate.gltf").read_bytes()).hexdigest() ==
          hashlib.sha256((HERE/"rounds"/"stage-5.gltf").read_bytes()).hexdigest())
