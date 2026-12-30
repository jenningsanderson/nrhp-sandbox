#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Montana Aeronautics Commission Operations Historic District (100001392), 2630 Airport Rd..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/100001392.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Montana Aeronautics operations building only (garage/storage separate, omitted-flagged): 1-story Modernist deep-red brick, flat roofs deep eaves, lower L office wing front, taller rear hangar element, V screen wall + pentagon canopy west on 3 posts, bank of 8 windows, hangar doors south/north/east. Photos embedded Text PDF pp.56-71 viewed; Photos PDF placeholder.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -111.99315398333333, lat 46.602483299999996; GERS 21366810-88e0-4bf4-91d7-600c119d70d4;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="100001392"; NAME='Montana Aeronautics Commission Operations Historic District'; GERS="21366810-88e0-4bf4-91d7-600c119d70d4"
ANCHOR_LON=-111.99315398333333; ANCHOR_LAT=46.602483299999996
PHI=0; OFF=(0, 0)
FOOTPRINT=[[-8.82, 8.43], [-10.6, 8.39], [-11.91, 8.36], [-11.8, 4.3], [-16.06, 4.19], [-17.11, 2.8], [-16.98, 0.06], [-12.39, -1.25], [-12.32, -4.06], [-4.11, -3.84], [-3.93, -10.26], [-2.43, -10.22], [-2.4, -11.4], [7.72, -11.14], [7.69, -10.2], [9.12, -10.17], [8.97, -4.01], [37.36, -3.33], [37.11, 7.05], [18.0, 6.59], [17.97, 7.43], [4.52, 7.1], [-8.78, 6.75]]
WALL=[0.55, 0.22, 0.16, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.14, 0.2, 0.24, 1]; TEXTURE="brick"
EAVE=3.5; TOTAL=6.5
HEIGHT_NOTE='Office eave 3.5, conference parapet 3.9, lower hangar 4.7, taller hangar 6.5 (photo proportion; index area-default replaced).'

def massing(s):

    s.block(-12.4,9.1,-11.4,-3.8,3.5,("flat",))                 # office/conference south wing
    s.block(-16.9,-4.0,-1.3,8.43,3.5,("flat",))                 # office north-west element
    s.block(-4.0,18.0,3.8,7.43,6.5,("flat",))                   # taller hangar element rear
    s.block(18.0,37.36,-3.33,7.05,4.7,("flat",))                # lower hangars east
    s.block(9.1,18.0,-4.0,3.8,4.7,("flat",))                    # middle hangar south
    # V-shaped screen wall + pentagon canopy west of footprint (photographed)
    s.poly_block([(-19.6,3.4),(-18.2,1.2),(-19.6,-1.2),(-18.9,-1.2),(-17.8,1.2),(-18.9,3.4)],2.9,roof_top=2.9,mat="trim")
    s.poly_block([(-20.2,4.2),(-16.9,3.2),(-16.9,-1.0),(-20.2,-1.8),(-21.0,1.2)],3.35,roof_top=3.35,mat="roof")

def openings(s):

    s.wins(fS(-12.4,9.1,-11.4),[0.08,0.19,0.3,0.41,0.52,0.63,0.74,0.85],1.5,1.0,2.9)  # bank of eight
    s.door(fW(-16.9,-1.3,8.43),0.35,1.2,0.1,2.7)                # main entry west
    s.opening(fW(-16.9,-1.3,8.43),0.52,1.4,0.4,2.7)             # sidelight
    s.door(fS(-12.4,9.1,-11.4),0.96,1.1,0.1,2.6)                # conference secondary entry
    for t in (0.25,0.55,0.85):                                  # south sliding/folding hangar doors
        s.opening(fS(9.1,37.36,-3.6),t,4.6,0.1,3.9,mat="trim")
    s.opening(fE(37.36,-3.33,7.05),0.5,3.4,0.8,3.6)             # east steel window
    s.opening(fN(9.1,37.36,7.2),0.2,4.2,0.1,4.4,mat="trim")     # north corrugated doors
    s.opening(fN(9.1,37.36,7.2),0.75,4.2,0.1,3.6,mat="trim")
    s.wins(fN(-16.9,-4.0,8.43),[0.3,0.55,0.8],1.4,1.0,2.9)

def refinement(s):

    for (cu,cv) in [(-19.9,3.6),(-20.4,1.2),(-19.9,-1.2)]:      # three round metal posts
        x,y=T(cu,cv); s.B.column(x,y,0,3.35,r=0.09,mat="accent")
    s.opening(fW(-16.9,-1.3,8.43),0.68,0.7,1.5,2.2,kind="disc",mat="trim")  # brass emblem (plain)
    s.band(fS(-12.4,9.1,-11.4),3.15,3.5,mat="trim")             # deep eave/fascia band
    s.band(fS(9.1,37.36,-3.6),4.35,4.7,mat="trim")
    s.box(2.0,5.0,4.6,6.4,6.82,7.5,"trim")                      # roof unit (photo approx)
    s.box(24.0,26.5,1.0,3.0,5.02,5.6,"trim")


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    for cu in (16.2,24.6,33.1): s.box(cu-2.3,cu+2.3,-3.78,-3.58,0.1,3.9,"accent")  # hangar doors, was invisible trim
    s.band(fS(-12.4,9.1,-11.4),3.15,3.52,mat="accent",off=0.09)  # deep eave fascia
    s.band(fS(9.1,37.36,-3.6),4.32,4.72,mat="accent",off=0.09)
    s.quad("accent",[(-19.65,3.45,0),(-18.15,1.2,0),(-18.15,1.2,2.95),(-19.65,3.45,2.95)])  # V screen wall panels
    s.quad("accent",[(-18.15,1.2,0),(-19.65,-1.25,0),(-19.65,-1.25,2.95),(-18.15,1.2,2.95)])
    s.poly_block([(-20.3,4.3),(-16.85,3.25),(-16.85,-1.05),(-20.3,-1.9),(-21.1,1.2)],3.58,roof_top=3.58,mat="trim")  # pentagon canopy rim

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): verdict return = district incomplete.
    Add contributing 1965 garage documented 70 ft (21.3 m) south of the
    operations building, 35x85 ft (10.7x25.9 m); exact east-west alignment
    is labelled inference (text gives offset+dims, no surveyed tie).
    Noncontributing storage building still omitted (no dims/offset in
    evidence) rather than fabricated. Also deep-eave rafter tails."""
    s.block(0.0,25.9,-43.4,-32.7,3.6,("flat",))                 # contributing garage, 70 ft south
    s.band(fS(0.0,25.9,-43.4),3.25,3.62,mat="accent",off=0.09) # garage fascia
    s.band(fN(0.0,25.9,-32.7),3.25,3.62,mat="accent",off=0.09)
    for cu in (4.3,10.8,17.3,22.5):                             # garage doors S+N
        s.box(cu-2.2,cu+2.2,-43.62,-43.42,0.1,2.9,"accent")
        s.box(cu-2.2,cu+2.2,-32.92,-32.72,0.1,2.9,"accent")
        s.box(cu-0.06,cu+0.06,-43.66,-43.44,0.1,2.9,"trim")
    for cu in [x*1.4-11.9 for x in range(16)]:                  # exposed rafter tails, office eave
        s.box(cu-0.09,cu+0.09,-11.95,-11.35,3.02,3.22,"accent")
    s.box(-12.7,9.4,-11.95,-11.35,3.35,3.62,"trim")             # deep eave overhang slab S
    s.box(8.8,37.65,-4.15,-3.55,4.52,4.78,"trim")               # hangar eave overhang S

def sculptor_stage6(s):
    """Round 6 (sculptor, not judge): rejudge = canopy/V-screen/bank-of-8
    barely legible, storage omitted. Nomination text (cached PDF) DOES give
    storage: 40x40 ft, ~25 ft east of garage, metal-clad gable, facade north,
    two bay doors offset east; garage is side-gable (not flat), facade north
    with 4 overhead doors, 5 bubble skylights on south slope. Alignment of
    storage/garage east-west labelled inference as in round 5."""
    # storage building (noncontributing), 12.2x12.2 m, 7.6 m east of garage
    s.block(33.5,45.7,-43.4,-31.2,3.8,("gable_v",5.6),mat="roof")
    for cu in (38.5,42.5):  # two bay doors, north facade, offset east
        s.box(cu-1.9,cu+1.9,-31.05,-30.85,0.1,3.2,"accent")
        for du in (-1.2,0,1.2): s.box(cu+du-0.06,cu+du+0.06,-31.0,-30.8,0.1,3.2,"trim")
        s.box(cu-1.9,cu+1.9,-31.0,-30.8,2.55,2.85,"trim")  # fixed lights band
    s.door(fN(33.5,45.7,-31.2),0.12,1.0,0.1,2.4)
    # garage: side-gable roof over round-5 flat, skylights, north doors legible, south doors covered
    s.roof(0.0,25.9,-43.4,-32.7,3.6,("gable_u",5.4),over=0.45)
    for cu in (4.0,8.5,13.0,17.5,22.0): s.box(cu-0.55,cu+0.55,-41.6,-40.5,4.55,4.95,"trim")  # bubble skylights S slope
    for cu in (4.3,10.8,17.3,22.5):
        s.box(cu-2.25,cu+2.25,-32.85,-32.55,0.1,3.0,"accent")   # north overhead doors
        for h in (0.9,1.7,2.5): s.box(cu-2.25,cu+2.25,-32.82,-32.5,h,h+0.12,"trim")
        s.box(cu-2.3,cu+2.3,-43.75,-43.35,0.0,3.1,"wall")       # cover round-5 south doors (facade is north)
    # bank of eight: larger framed windows, brick sills
    s.wins(fS(-12.4,9.1,-11.4),[0.08,0.19,0.3,0.41,0.52,0.63,0.74,0.85],1.7,0.85,3.05)
    for cu in [x*2.365-10.68 for x in range(8)]: s.box(cu-0.95,cu+0.95,-11.75,-11.35,0.68,0.88,"trim")
    # V screen wall + pentagon canopy, enlarged/thickened
    s.quad("accent",[(-19.85,3.65,0),(-18.0,1.2,0),(-18.0,1.2,3.25),(-19.85,3.65,3.25)])
    s.quad("accent",[(-18.0,1.2,0),(-19.85,-1.45,0),(-19.85,-1.45,3.25),(-18.0,1.2,3.25)])
    for (cu,cv) in [(-19.5,3.2),(-18.9,2.2),(-18.9,0.2),(-19.5,-1.0)]:
        s.box(cu-0.09,cu+0.09,cv-0.09,cv+0.09,0,3.3,"trim")      # screen battens
    s.poly_block([(-20.6,4.6),(-16.7,3.4),(-16.7,-1.2),(-20.6,-2.2),(-21.5,1.2)],3.85,roof_top=3.85,mat="trim")
    s.poly_block([(-20.35,4.35),(-16.85,3.3),(-16.85,-1.05),(-20.35,-1.95),(-21.25,1.2)],4.02,roof_top=4.02,mat="roof")
    for (cu,cv) in [(-19.9,3.6),(-20.4,1.2),(-19.9,-1.2)]:
        x,y=T(cu,cv); s.B.column(x,y,0,3.9,r=0.17,mat="accent")
    s.opening(fW(-16.9,-1.3,8.43),0.68,1.1,1.35,2.45,kind="disc",mat="trim")  # emblem, larger
    s.door(fW(-16.9,-1.3,8.43),0.35,1.35,0.1,2.8)
    # hangar doors segmented + tracks
    for cu in (16.2,24.6,33.1):
        for du in (-1.7,-0.85,0,0.85,1.7): s.box(cu+du-0.07,cu+du+0.07,-3.95,-3.7,0.1,3.95,"trim")
        s.box(cu-2.4,cu+2.4,-3.95,-3.7,3.8,4.05,"accent")

def sculptor_stage7(s):
    """Round 7 (sculptor, not judge): judge = flat roofs read as faceted
    pitched slabs, pentagon canopy/V-screen small, bank-of-eight small,
    north operations wall blank red slab. Overlay panelized flat roof
    decks + parapet fascia over every ops block, concrete (trim) V screen,
    flat pentagon canopy deck, larger bank-of-eight, north fenestration.
    District: ops footprint only; garage/storage at documented offsets
    (alignment inference); no nearby anchor candidate in local registry."""
    # Panelized flat roof decks (strips) + trim parapet fascia, ops blocks
    for (u0,u1,v0,v1,h) in [(-12.4,9.1,-11.4,-3.8,3.5),(-16.9,-4.0,-1.3,8.43,3.5),
                            (-4.0,18.0,3.8,7.43,6.5),(18.0,37.36,-3.33,7.05,4.7),
                            (9.1,18.0,-4.0,3.8,4.7)]:
        n=max(2,int((u1-u0)//4))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.box(a+0.04,b-0.04,v0-0.18,v1+0.18,h+0.30,h+0.46,"roof")
        s.box(u0-0.28,u1+0.28,v0-0.42,v0-0.10,h-0.05,h+0.50,"trim")  # fascia S
        s.box(u0-0.28,u1+0.28,v1+0.10,v1+0.42,h-0.05,h+0.50,"trim")  # fascia N
        s.box(u0-0.42,u0-0.10,v0-0.28,v1+0.28,h-0.05,h+0.50,"trim")
        s.box(u1+0.10,u1+0.42,v0-0.28,v1+0.28,h-0.05,h+0.50,"trim")
    # North operations wall: hangar doors + office windows + pilasters
    for cu in (14.0,23.0,32.0):
        s.box(cu-2.4,cu+2.4,7.02,7.34,0.1,4.15,"accent")
        for du in (-1.6,-0.8,0,0.8,1.6): s.box(cu+du-0.07,cu+du+0.07,7.30,7.42,0.1,4.15,"trim")
        s.box(cu-2.4,cu+2.4,7.30,7.42,3.55,3.85,"trim")
    s.wins(fN(-16.9,-4.0,8.43),[0.16,0.38,0.62,0.86],1.65,0.95,3.05)
    s.wins(fN(-4.0,18.0,7.43),[0.14,0.32,0.50,0.68,0.86],1.5,4.85,6.15)
    for cu in (-12.4,-4.0,4.0,9.1,18.0,27.0,37.2):
        s.box(cu-0.22,cu+0.22,6.95,7.40,0,4.7,"wall")
    # Bank of eight, larger, with continuous sill/header + deep eave slab
    s.wins(fS(-12.4,9.1,-11.4),[0.08,0.19,0.3,0.41,0.52,0.63,0.74,0.85],1.85,0.80,3.10)
    s.box(-12.7,9.4,-11.85,-11.30,0.58,0.82,"trim")
    s.box(-12.7,9.4,-11.85,-11.30,3.08,3.34,"trim")
    s.box(-12.85,9.55,-12.25,-11.25,3.38,3.72,"trim")            # deep eave overhang
    for cu in [x*1.4-11.9 for x in range(16)]:                   # rafter tails
        s.box(cu-0.10,cu+0.10,-12.25,-11.35,3.10,3.38,"accent")
    # V screen wall in concrete (trim) with accent battens, taller
    s.quad("trim",[(-20.05,3.85,0),(-17.85,1.2,0),(-17.85,1.2,3.45),(-20.05,3.85,3.45)])
    s.quad("trim",[(-17.85,1.2,0),(-20.05,-1.65,0),(-20.05,-1.65,3.45),(-17.85,1.2,3.45)])
    for (cu,cv) in [(-19.7,3.4),(-18.9,2.2),(-18.9,0.2),(-19.7,-1.2)]:
        s.box(cu-0.11,cu+0.11,cv-0.11,cv+0.11,0,3.5,"accent")
    # Pentagon canopy: flat deck (boxes, no centroid-facet cap) + trim rim
    s.box(-20.7,-16.6,-0.6,3.0,3.95,4.22,"roof")
    s.box(-21.35,-20.7,0.1,2.3,3.95,4.22,"roof")
    s.box(-20.85,-16.45,-0.85,3.25,3.78,3.98,"trim")
    s.box(-21.55,-20.85,-0.05,2.45,3.78,3.98,"trim")
    for (cu,cv) in [(-19.9,3.6),(-20.9,1.2),(-19.9,-1.2)]:
        x,y=T(cu,cv); s.B.column(x,y,0,4.0,r=0.20,mat="accent")
    s.opening(fW(-16.9,-1.3,8.43),0.68,1.25,1.30,2.55,kind="disc",mat="trim")
    s.door(fW(-16.9,-1.3,8.43),0.35,1.50,0.1,2.90)
    # Garage/storage roofs panelized + north doors framed
    for i in range(6):
        a=i*25.9/6; b=(i+1)*25.9/6
        s.roof(a,b,-43.4,-32.7,3.62,("gable_u",5.42),over=0.10)
    for cu in (4.3,10.8,17.3,22.5):
        s.box(cu-2.35,cu+2.35,-32.90,-32.48,0.05,3.10,"trim")
        s.box(cu-2.20,cu+2.20,-32.86,-32.44,0.10,3.02,"accent")
    for i in range(3):
        a=33.5+i*12.2/3; b=33.5+(i+1)*12.2/3
        s.roof(a,b,-43.4,-31.2,3.82,("gable_v",5.62),over=0.10)
    s.wins(fS(0.0,25.9,-43.4),[0.2,0.5,0.8],1.4,1.1,2.7)
    s.wins(fW(33.5,-43.4,-31.2),[0.3,0.7],1.3,1.1,2.7)

def sculptor_stage8(s):
    """Round 8 (sculptor, not judge): judge r7 = flat roofs read as faceted
    pitched slabs (garage/storage especially), pentagon canopy/V-screen/
    bank-of-eight small/fragmentary, long north ops wall blank red.
    Flat decks re-clad as pale panel grid with accent joints + parapet cap
    (no diagonal facet read); garage/storage gable slopes panelled with
    ridge/eave trim and storage walls in metal trim; canopy/V/bank-of-8
    enlarged solid; north wall fenestrated with doors/windows/pilasters."""
    for (u0,u1,v0,v1,h) in [(-12.4,9.1,-11.4,-3.8,3.5),(-16.9,-4.0,-1.3,8.43,3.5),
                            (-4.0,18.0,3.8,7.43,6.5),(18.0,37.36,-3.33,7.05,4.7),
                            (9.1,18.0,-4.0,3.8,4.7)]:
        n=max(2,int((u1-u0)//3.5)); m=max(1,int((v1-v0)//3.5))
        for i in range(n):                                            # pale flat deck, panel grid
            for j in range(m):
                a=u0-0.30+(u1-u0+0.60)*i/n; b=u0-0.30+(u1-u0+0.60)*(i+1)/n
                c=v0-0.30+(v1-v0+0.60)*j/m; d=v0-0.30+(v1-v0+0.60)*(j+1)/m
                s.box(a+0.03,b-0.03,c+0.03,d-0.03,h+0.44,h+0.60,"trim")
        for i in range(1,n):                                          # panel joints
            a=u0+(u1-u0)*i/n; s.box(a-0.06,a+0.06,v0-0.30,v1+0.30,h+0.60,h+0.68,"accent")
        for j in range(1,m):
            b=v0+(v1-v0)*j/m; s.box(u0-0.30,u1+0.30,b-0.06,b+0.06,h+0.60,h+0.68,"accent")
        s.box(u0-0.38,u1+0.38,v0-0.48,v0-0.26,h+0.30,h+0.78,"accent")  # parapet cap S/N
        s.box(u0-0.38,u1+0.38,v1+0.26,v1+0.48,h+0.30,h+0.78,"accent")
    # north ops wall: solid glass/door panels + brick pilasters + courses
    for cu in (-14.5,-10.5,-6.5,-1.0,4.0,9.0):
        s.box(cu-0.85,cu+0.85,8.40,8.62,0.95,3.05,"accent")
        s.box(cu-0.06,cu+0.06,8.60,8.70,0.95,3.05,"trim")
        s.box(cu-0.85,cu+0.85,8.60,8.70,1.95,2.07,"trim")
    for cu in (14.0,23.0,32.0):
        s.box(cu-2.55,cu+2.55,7.28,7.52,0.05,4.30,"trim")
        s.box(cu-2.40,cu+2.40,7.46,7.62,0.10,4.20,"accent")
        for h in (1.05,2.05,3.05): s.box(cu-2.40,cu+2.40,7.60,7.70,h,h+0.14,"trim")
    for cu in (-16.9,-12.4,-4.0,4.0,9.1,18.0,27.0,37.2):
        s.box(cu-0.26,cu+0.26,7.30,7.72,0,4.7,"wall")
    s.band(fN(-16.9,18.0,7.60),3.18,3.42,mat="trim",off=0.10)
    # bank of eight: solid dark glass panels, trim mullions, continuous sill
    for i in range(8):
        cu=-10.68+i*2.365
        s.box(cu-0.92,cu+0.92,-11.72,-11.46,0.82,3.12,"accent")
        s.box(cu-0.07,cu+0.07,-11.80,-11.66,0.82,3.12,"trim")
        s.box(cu-0.92,cu+0.92,-11.80,-11.66,1.92,2.06,"trim")
    s.box(-12.85,9.55,-12.35,-11.20,3.36,3.80,"trim")            # deep eave, bolder
    # V screen + pentagon canopy, solid and larger, emblem on screen
    s.quad("trim",[(-20.30,4.05,0),(-17.65,1.2,0),(-17.65,1.2,3.65),(-20.30,4.05,3.65)])
    s.quad("trim",[(-17.65,1.2,0),(-20.30,-1.85,0),(-20.30,-1.85,3.65),(-17.65,1.2,3.65)])
    for (cu,cv) in [(-19.9,3.55),(-18.95,2.25),(-18.95,0.15),(-19.9,-1.35)]:
        s.box(cu-0.14,cu+0.14,cv-0.14,cv+0.14,0,3.72,"accent")
    s.box(-20.95,-16.35,-0.95,3.35,4.10,4.42,"trim")             # canopy deck, flat pale
    s.box(-21.75,-20.95,-0.25,2.65,4.10,4.42,"trim")
    s.box(-21.05,-16.25,-1.10,3.50,3.92,4.14,"accent")           # canopy rim
    for (cu,cv) in [(-20.2,3.7),(-21.3,1.2),(-20.2,-1.3)]:
        x,y=T(cu,cv); s.B.column(x,y,0,4.15,r=0.24,mat="accent")
    # garage gable: panelled slopes, ridge/eave trim, skylights, N doors
    for i in range(8):
        a=i*25.9/8; b=(i+1)*25.9/8
        s.roof(a+0.05,b-0.05,-43.55,-32.55,3.66,("gable_u",5.50),over=0.12)
    s.box(-0.25,26.15,-38.22,-37.88,5.42,5.66,"trim")            # ridge cap
    s.box(-0.25,26.15,-43.75,-43.45,3.55,3.90,"trim")
    s.box(-0.25,26.15,-32.65,-32.35,3.55,3.90,"trim")
    for cu in (4.0,8.5,13.0,17.5,22.0):
        s.box(cu-0.62,cu+0.62,-41.75,-40.35,4.62,5.05,"trim")    # skylights, bolder
    for cu in (4.3,10.8,17.3,22.5):
        s.box(cu-2.30,cu+2.30,-32.78,-32.40,0.08,3.08,"accent")
        for h in (0.95,1.85,2.65): s.box(cu-2.30,cu+2.30,-32.48,-32.36,h,h+0.15,"trim")
    # storage: metal-clad walls (trim panels), panelled gable, ridge, doors
    s.box(33.35,45.85,-43.55,-43.30,0,3.85,"trim")
    s.box(33.35,45.85,-31.35,-31.05,0,3.85,"trim")
    s.box(33.30,33.58,-43.55,-31.05,0,3.85,"trim")
    s.box(45.62,45.90,-43.55,-31.05,0,3.85,"trim")
    for i in range(4):
        a=33.5+i*12.2/4; b=33.5+(i+1)*12.2/4
        s.roof(a+0.05,b-0.05,-43.55,-31.05,3.86,("gable_v",5.70),over=0.12)
    s.box(39.42,39.78,-43.70,-30.90,5.60,5.84,"trim")
    for cu in (38.5,42.5):
        s.box(cu-2.0,cu+2.0,-31.22,-30.92,0.08,3.28,"accent")
        s.box(cu-2.0,cu+2.0,-31.00,-30.88,2.55,2.90,"trim")


WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'21366810-88e0-4bf4-91d7-600c119d70d4','version':1,
  'outline':[[-111.9932693,46.6025596],[-111.9932926,46.6025592],[-111.9933097,46.6025589],[-111.9933083,46.6025222],[-111.993364,46.6025212],[-111.9933777,46.6025086],[-111.993376,46.6024838],[-111.993316,46.602472],[-111.993315,46.6024466],[-111.9932077,46.6024486],[-111.9932054,46.6023905],[-111.9931857,46.6023908],[-111.9931853,46.6023802],[-111.9930531,46.6023825],[-111.9930534,46.602391],[-111.9930347,46.6023913],[-111.9930367,46.602447],[-111.9926655,46.6024532],[-111.9926688,46.6025471],[-111.9929187,46.6025429],[-111.992919,46.6025505],[-111.9930949,46.6025475],[-111.9932688,46.6025444],[-111.9932693,46.6025596]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

# faces: (a_uv, b_uv, outward_uv)
fE, fW, fN, fS = face_e, face_w, face_n, face_s
T, P3 = face_transform(PHI, OFF)


def build(stage):
    s=FaceSculptor(stage, FOOTPRINT, PHI, OFF)
    massing(s)
    if stage>=2: openings(s)
    if stage>=3: refinement(s)
    if stage>=4: judge_stage4(s)
    if stage>=5: sculptor_stage5(s)
    if stage>=6: sculptor_stage6(s)
    if stage>=7: sculptor_stage7(s)
    if stage>=8: sculptor_stage8(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, HERE, choices=[1,2,3,4,5,6,7,8], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=WALL4, compact=False, catch_value_error=True, final_stage=8)
if __name__=="__main__": main()
