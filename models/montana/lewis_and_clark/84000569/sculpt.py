#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Young Women's Christian Association (Independent) (84000569), 501 N. Park St..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/84000569.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
YWCA: 2.5-story earth-tone brick, daylight basement east, inset collonaded south loggia/terrace balcony above, west rectilinear portico brick columns balcony+sign, east porch/balcony, quoining, soldier/belt courses, 4/1 sash, gentle hip modillions, large shed dormers. Photos west/east+south/loggia viewed. North inferred.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.03974592941177, lat 46.592187476470585; GERS 37076085-eeb6-4f11-8d90-5eb3a19aa74d;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="84000569"; NAME="Young Women's Christian Association (Independent)"; GERS="37076085-eeb6-4f11-8d90-5eb3a19aa74d"
ANCHOR_LON=-112.03974592941177; ANCHOR_LAT=46.592187476470585
PHI=0; OFF=(0, 0)
FOOTPRINT=[[11.9, 3.74], [11.85, 6.4], [2.82, 6.24], [2.78, 8.15], [-14.17, 7.84], [-14.13, 5.75], [-23.12, 5.6], [-22.87, -8.12], [-11.94, -7.92], [-11.96, -6.61], [1.17, -6.38], [1.2, -7.79], [11.92, -7.59], [11.85, -3.46], [15.46, -3.39], [15.33, 3.81]]
WALL=[0.58, 0.4, 0.3, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.16, 0.22, 0.28, 1]; TEXTURE="brick"
EAVE=9.0; TOTAL=12.1
HEIGHT_NOTE='Basement 0-2.7, floors to eave 9.0, hip ridge 12.1; Overture 8.2 read as eave from west grade.'

def massing(s):

    s.block(-23.12,11.92,-7.92,7.84,9.0,("hip",12.1,5.2))       # main block (16-gon approx rect)
    s.block(11.92,15.46,-3.46,3.81,4.2,("flat",))               # east porch/balcony mass
    s.box(-14.2,1.2,-8.6,-6.4,2.7,3.05,"trim")                  # south loggia terrace slab (inset approx)
    s.porch(-25.6,-23.12,-2.6,2.6,0.4,4.4,"W",[(-25.35,-2.2),(-25.35,0.0),(-25.35,2.2)],mat="wall")  # west portico
    s.dormer(-16.0,-5.6,(0,-1),7.0,9.5,11.3,depth=2.2,kind="shed")  # wide south shed dormer
    s.dormer(-21.2,0.0,(-1,0),4.2,9.4,11.1,depth=2.4,kind="shed")   # west dormer 3 windows

def openings(s):

    s.door(fW(-23.12,-2.6,2.6),0.5,1.5,0.4,3.2,double=True)
    for row,(h0,h1) in enumerate([(0.7,2.4),(3.4,5.6),(6.5,8.6)]):
        s.wins(fS(-23.12,11.92,-7.92),[0.06,0.16,0.26,0.62,0.72,0.82,0.92],0.95,h0,h1)
        s.wins(fN(-23.12,11.92,7.84),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],0.95,h0,h1)  # north inferred regular
    s.wins(fW(-23.12,-7.92,7.84),[0.15,0.85],0.95,3.4,5.6)
    s.wins(fW(-23.12,-7.92,7.84),[0.15,0.5,0.85],0.95,6.5,8.6)
    s.wins(fE(15.46,-3.46,3.81),[0.3,0.7],0.95,0.7,3.4)
    s.wins(fS(-14.2,1.2,-6.4),[0.2,0.4,0.6,0.8],1.1,3.2,5.7)    # loggia French doors

def refinement(s):

    s.band(fS(-23.12,11.92,-7.92),2.55,2.85); s.band(fN(-23.12,11.92,7.84),2.55,2.85)  # soldier course
    s.band(fS(-23.12,11.92,-7.92),6.3,6.55); s.band(fN(-23.12,11.92,7.84),6.3,6.55)   # belt course
    s.band(fS(-23.12,11.92,-7.92),8.65,9.0); s.band(fN(-23.12,11.92,7.84),8.65,9.0)   # modillion cornice band
    for (cu,cv) in [(-23.12,-7.92),(-23.12,7.84),(11.92,-7.92),(11.92,7.84)]:         # quoining approx
        s.box(cu-0.28,cu+0.28,cv-0.28,cv+0.28,0,9.0,"trim")
    s.box(-25.65,-25.5,-1.8,1.8,4.55,5.15,"accent")             # YWCA sign band (no lettering)
    s.box(-25.6,-23.12,-2.6,2.6,4.4,4.62,"trim")                # portico balcony slab
    s.chimney(-20.5,4.5,11.0,13.2,0.9)
    s.steps(fW(-25.6,-2.6,2.6),0.5,2.2,0.4,3)


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    for cu in (-13.0,-10.0,-7.0,-4.0,-1.0,0.8):  # south loggia colonnade + balcony
        x,y=T(cu,-8.25); s.B.column(x,y,3.05,6.3,r=0.16,mat="trim")
    s.box(-14.2,1.2,-8.62,-8.42,3.05,3.95,"trim")  # loggia terrace balustrade
    for cv in (-2.2,0.0,2.2):
        x,y=T(-25.35,cv); s.B.column(x,y,0.4,4.4,r=0.2,mat="wall")  # brick portico columns W
    s.band(fS(-23.12,11.92,-7.92),2.55,2.87,mat="accent",off=0.09)  # soldier course
    s.band(fS(-23.12,11.92,-7.92),6.28,6.57,mat="accent",off=0.09)  # belt course

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): verdict return = loggia inset /
    portico / dormer massing separation (slab read)."""
    s.box(-14.2,1.2,-6.55,-6.30,2.7,6.35,"accent")              # recessed loggia back wall (dark)
    for cu in (-13.0,-10.0,-7.0,-4.0,-1.0,0.8):                 # loggia columns, thicker
        x,y=T(cu,-8.25); s.B.column(x,y,3.05,6.3,r=0.24,mat="trim")
    s.box(-14.45,1.45,-8.38,-6.25,6.3,6.58,"trim")              # loggia entablature / balcony above
    for cu in [x*1.15-13.8 for x in range(14)]:                 # terrace balusters
        s.box(cu-0.06,cu+0.06,-8.58,-8.46,3.05,3.95,"trim")
    for cu in (-14.45,1.2): s.box(cu-0.22,cu+0.22,-8.7,-6.3,2.7,6.72,"wall")  # loggia end piers
    s.box(-25.85,-22.95,-2.85,2.85,4.55,5.0,"trim")             # portico entablature
    s.tri("wall",[(-25.85,-2.85,5.0),(-25.85,2.85,5.0),(-25.85,0.0,6.15)])  # portico pediment
    for cv in (-2.2,0.0,2.2): s.box(-25.62,-25.08,cv-0.27,cv+0.27,0.4,4.55,"wall")  # brick portico piers
    s.box(-19.7,-12.3,-7.05,-6.8,9.45,11.35,"accent")           # south shed dormer glazing grid
    for cu in (-18.2,-16.0,-13.8): s.box(cu-0.09,cu+0.09,-7.12,-6.86,9.45,11.35,"trim")
    s.box(-19.85,-12.15,-7.2,-6.65,11.25,11.55,"trim")          # dormer cap
    s.box(-23.38,-23.18,-2.2,2.2,9.35,11.15,"accent")            # west dormer glazing
    for cv in (-1.1,0.0,1.1): s.box(-23.44,-23.24,cv-0.09,cv+0.09,9.35,11.15,"trim")
    for cv in (-2.6,2.6):
        x,y=T(15.3,cv); s.B.column(x,y,0.4,4.2,r=0.18,mat="trim")  # east porch columns
    s.box(11.8,15.65,-3.65,4.0,4.05,4.42,"trim")                # east balcony slab/rail cap

def sculptor_stage6(s):
    """Round 6 (sculptor, not judge): rejudge = one long slab under overscaled
    hip, loggia/portico/dormers fragmentary. Break the slab into bays with
    pilasters/quoins, project loggia/portico/east porch, add second south
    dormer + modillion row + eave shelf separating wall from hip."""
    # eave shelf + modillions under hip, S/E/W/N
    s.box(-23.55,12.35,-8.35,-7.75,8.82,9.18,"trim"); s.box(-23.55,12.35,7.68,8.28,8.82,9.18,"trim")
    s.box(-23.55,-22.95,-8.35,8.28,8.82,9.18,"trim"); s.box(11.75,12.35,-8.35,8.28,8.82,9.18,"trim")
    for cu in [x*1.45-22.4 for x in range(24)]:
        s.box(cu-0.16,cu+0.16,-8.42,-7.95,8.38,8.86,"accent")
        s.box(cu-0.16,cu+0.16,7.92,8.35,8.38,8.86,"accent")
    # bay pilasters south + east + west (slab -> bays), quoin blocks at corners
    for cu in (-20.5,-17.5,-14.45,1.2,4.5,7.5,10.5):
        s.box(cu-0.34,cu+0.34,-8.28,-7.82,0.0,8.85,"wall")
        s.box(cu-0.40,cu+0.40,-8.34,-7.88,6.22,6.62,"trim")
    for cv in (-5.5,-2.6,2.6,5.5):
        s.box(11.82,12.28,cv-0.34,cv+0.34,0.0,8.85,"wall")
        s.box(-23.48,-23.02,cv-0.34,cv+0.34,0.0,8.85,"wall")
    for (cu,cv) in [(-23.12,-7.92),(11.92,-7.92),(-23.12,7.84),(11.92,7.84)]:
        for i,h in enumerate([x*1.1 for x in range(8)]):
            d=0.42 if i%2==0 else 0.32; s.box(cu-d,cu+d,cv-d,cv+d,h,h+0.6,"trim")
    # soldier/belt courses all faces, thicker
    for f in (fS(-23.12,11.92,-7.92),fN(-23.12,11.92,7.84),fE(11.92,-7.92,7.84),fW(-23.12,-7.92,7.84)):
        s.band(f,2.5,2.92,mat="accent",off=0.13); s.band(f,6.22,6.64,mat="accent",off=0.13)
    # south loggia projected: arched colonnade, terrace, balustrade, French doors
    s.box(-14.65,1.65,-8.95,-6.2,2.55,2.95,"trim")
    for cu in (-13.0,-10.0,-7.0,-4.0,-1.0,0.8):
        x,y=T(cu,-8.55); s.B.column(x,y,2.95,6.45,r=0.30,mat="trim")
    for cu in (-11.5,-8.5,-5.5,-2.5,-0.1):  # arch spandrels between columns
        s.box(cu-1.35,cu+1.35,-8.82,-8.35,5.85,6.5,"wall")
    s.box(-14.65,1.65,-8.95,-8.25,6.42,6.85,"trim")
    for cu in [x*1.05-13.9 for x in range(15)]: s.box(cu-0.07,cu+0.07,-8.92,-8.72,2.95,4.0,"accent")
    s.box(-14.65,1.65,-8.98,-8.68,3.92,4.18,"trim")
    s.wins(fS(-14.2,1.2,-6.4),[0.2,0.4,0.6,0.8],1.35,3.15,5.85)
    # west portico projected + pediment outline + sign band
    for cv in (-2.2,0.0,2.2): s.box(-26.05,-25.35,cv-0.36,cv+0.36,0.4,4.7,"wall")
    s.box(-26.25,-22.9,-3.05,3.05,4.62,5.08,"trim")
    s.tri("trim",[(-26.25,-3.05,5.08),(-26.25,3.05,5.08),(-26.25,0.0,6.45)])
    s.tri("wall",[(-26.32,-2.55,5.12),(-26.32,2.55,5.12),(-26.32,0.0,6.15)])
    s.box(-26.35,-26.15,-1.9,1.9,4.78,5.35,"accent")
    s.door(fW(-23.12,-2.6,2.6),0.5,1.8,0.4,3.4,double=True)
    # dormers: south pair + west, projecting glazing/caps/cheeks
    for cu in (-16.0,5.5):
        s.box(cu-3.9,cu+3.9,-7.35,-6.55,9.3,11.45,"accent")
        for du in (-2.6,-1.3,0,1.3,2.6): s.box(cu+du-0.10,cu+du+0.10,-7.45,-6.65,9.3,11.45,"trim")
        s.box(cu-4.15,cu+4.15,-7.6,-6.3,11.35,11.72,"trim")
        s.box(cu-4.15,cu-3.8,-7.6,-5.6,9.0,11.5,"wall"); s.box(cu+3.8,cu+4.15,-7.6,-5.6,9.0,11.5,"wall")
    s.box(-23.75,-23.35,-2.5,2.5,9.25,11.3,"accent")
    s.box(-23.95,-23.15,-2.75,2.75,11.2,11.55,"trim")
    # east porch/balcony projected with balustrade
    for cv in (-2.9,0.0,2.9):
        x,y=T(15.55,cv); s.B.column(x,y,0.4,4.35,r=0.24,mat="trim")
    s.box(11.7,15.95,-3.85,4.15,4.25,4.68,"trim")
    for cv in [x*0.85-3.4 for x in range(9)]: s.box(15.62,15.84,cv-0.07,cv+0.07,4.68,5.55,"accent")
    s.box(15.58,15.9,-3.85,4.15,5.48,5.72,"trim")
    s.wins(fE(15.46,-3.46,3.81),[0.3,0.7],1.15,0.7,3.5)
    # south windows re-framed in bays outside loggia
    for row,(h0,h1) in enumerate([(0.7,2.4),(3.4,5.6),(6.5,8.6)]):
        s.wins(fS(-23.12,11.92,-7.92),[0.06,0.16,0.26,0.72,0.82,0.92],1.1,h0,h1)

def sculptor_stage7(s):
    """Round 7 (sculptor, not judge): round-6 judge = one long slab under
    overscaled near-flat hip, dormers boxy dark slabs, fenestration clustered
    leaving long blank walls both azimuths, daylight-basement/grade weak."""
    # hip roof coursing + ridge cap: break the single dark slab into courses
    for i,h in enumerate([9.45,10.05,10.65,11.25,11.8]):
        v=7.92-(h-9.0)*(7.92/3.1)*0.92
        s.box(-23.3+i*1.15,12.1-i*1.15,-v-0.12,-v+0.12,h,h+0.13,"accent")
        s.box(-23.3+i*1.15,12.1-i*1.15,v-0.2,v+0.04,h,h+0.13,"accent")
    s.box(-18.2,6.9,-0.18,0.18,12.02,12.22,"trim")              # ridge cap
    # dormers: brick face panel + real windows + sloped shed cap, not dark slab
    for cu in (-16.0,5.5):
        s.box(cu-3.85,cu+3.85,-7.52,-7.30,9.28,11.42,"wall")
        for du in (-2.7,-0.9,0.9,2.7):
            s.opening(fS(cu-3.85,cu+3.85,-7.52),(du+3.85)/7.7,1.15,9.65,11.15)
        s.quad("roof",[(cu-4.2,-7.75,11.42),(cu+4.2,-7.75,11.42),
                        (cu+4.2,-5.9,11.95),(cu-4.2,-5.9,11.95)])
        s.box(cu-4.2,cu+4.2,-7.82,-7.62,11.34,11.52,"trim")
    s.box(-23.92,-23.70,-2.45,2.45,9.28,11.28,"wall")           # west dormer face
    for cv in (-1.5,0.0,1.5): s.opening(fW(-23.92,-2.45,2.45),(cv+2.45)/4.9,1.0,9.6,11.0)
    # fenestration spread: north bays proud w/ lintels, south loggia-zone and
    # east/west upper windows, so no long blank wall on either azimuth
    for row,(h0,h1) in enumerate([(3.4,5.6),(6.5,8.6)]):
        s.wins(fN(-23.12,11.92,8.02),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],1.05,h0,h1)
        s.wins(fE(12.1,-7.92,7.84),[0.18,0.5,0.82],1.05,h0,h1)
        s.wins(fW(-23.3,-7.92,7.84),[0.15,0.5,0.85],1.05,h0,h1)
    for cu in (-20.5,-17.5,4.5,7.5,10.5):                       # north pilasters
        s.box(cu-0.34,cu+0.34,7.82,8.26,0.0,8.85,"wall")
    # daylight basement: stone band, larger basement windows, east grade steps
    for f in (fS(-23.12,11.92,-7.92),fN(-23.12,11.92,7.84),fE(11.92,-7.92,7.84)):
        s.band(f,0.0,0.62,mat="trim",off=0.14)
    s.wins(fS(-23.12,11.92,-8.06),[0.06,0.16,0.26,0.72,0.82,0.92],1.15,0.75,2.45)
    s.wins(fN(-23.12,11.92,7.98),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],1.15,0.75,2.45)
    s.wins(fE(12.06,-7.92,7.84),[0.18,0.82],1.15,0.75,2.45)
    s.steps(fE(15.46,-3.46,3.81),0.5,2.4,0.55,3)

def sculptor_stage8(s):
    """Round 8 (sculptor, not judge): judge r7 = one long brick slab under
    overscaled near-flat hip, loggia/dormer zone cluttered, daylight
    basement/grade weak, windows X-irregular. Hip re-clad lighter (main
    roof colour) with hip-ridge caps + deeper eave shelf; slab broken by
    floor string courses and solid sash panels with trim crosses; loggia
    simplified to panelled balustrade + entablature; dormers cleaned to
    brick face + sash; stone daylight basement + east grade/retaining."""
    # hip separation: deep eave shelf, hip ridge caps, slope courses
    s.box(-23.75,12.55,-8.55,-7.65,8.95,9.32,"trim")
    s.box(-23.75,12.55,7.55,8.45,8.95,9.32,"trim")
    s.box(-23.75,-22.95,-8.55,8.45,8.95,9.32,"trim")
    s.box(11.75,12.55,-8.55,8.45,8.95,9.32,"trim")
    for (u0,v0,u1) in ((-23.12,-7.92,-18.2),(11.92,-7.92,6.9),
                       (-23.12,7.84,-18.2),(11.92,7.84,6.9)):
        s.quad("trim",[(u0,v0,9.15),(u0,v0,9.42),(u1,0,12.18),(u1,0,11.92)])
    for i,h in enumerate([9.65,10.25,10.85,11.45]):
        v=7.92-(h-9.0)*2.35
        s.box(-23.1+i*1.45,11.9-i*1.45,-v-0.10,-v+0.14,h,h+0.15,"trim")
        s.box(-23.1+i*1.45,11.9-i*1.45,v-0.14,v+0.10,h,h+0.15,"trim")
    s.box(-18.35,7.05,-0.22,0.22,12.05,12.30,"trim")
    # slab -> bays/floors: string courses + solid sash panels S/N/E/W
    for f in (fS(-23.12,11.92,-7.98),fN(-23.12,11.92,7.90),
              fE(11.98,-7.92,7.84),fW(-23.18,-7.92,7.84)):
        for h in (2.92,6.10,8.62):
            s.band(f,h,h+0.22,mat="trim",off=0.12)
    def sash_s(cu,h0,h1,v=-8.10):
        s.box(cu-0.58,cu+0.58,v,v+0.22,h0,h1,"accent")
        s.box(cu-0.06,cu+0.06,v-0.06,v+0.10,h0,h1,"trim")
        s.box(cu-0.58,cu+0.58,v-0.06,v+0.10,(h0+h1)/2-0.06,(h0+h1)/2+0.06,"trim")
        s.box(cu-0.70,cu+0.70,v-0.04,v+0.16,h1,h1+0.18,"trim")
    for cu in (-21.0,-17.6,-14.2,3.4,6.8,10.2):
        for h0,h1 in [(0.75,2.45),(3.45,5.65),(6.55,8.55)]: sash_s(cu,h0,h1)
    for cu in (-20.4,-16.2,-12.0,-7.8,-3.6,0.6,4.8,9.0):
        for h0,h1 in [(0.75,2.45),(3.45,5.65),(6.55,8.55)]: sash_s(cu,h0,h1,v=7.88)
    # loggia simplified: panelled balustrade, entablature, French doors
    s.box(-14.70,1.70,-9.05,-8.55,2.90,4.05,"wall")
    s.box(-14.80,1.80,-9.15,-8.45,4.05,4.30,"trim")
    for cu in (-12.5,-9.5,-6.5,-3.5,-0.5):
        s.box(cu-0.10,cu+0.10,-9.12,-8.88,2.95,4.05,"trim")
    s.box(-14.80,1.80,-9.10,-8.20,6.35,6.85,"trim")
    for cu in (-11.5,-8.5,-5.5,-2.5):
        s.box(cu-0.95,cu+0.95,-6.62,-6.38,3.15,5.90,"accent")
        s.box(cu-0.06,cu+0.06,-6.70,-6.52,3.15,5.90,"trim")
    # dormers cleaned: brick face, sash panels, trim cap/cheeks
    for cu in (-16.0,5.5):
        s.box(cu-3.95,cu+3.95,-7.68,-7.42,9.22,11.48,"wall")
        for du in (-2.7,-0.9,0.9,2.7): sash_s(cu+du,9.65,11.18,v=-7.82)
        s.box(cu-4.30,cu+4.30,-7.95,-6.15,11.42,11.68,"trim")
        s.box(cu-4.30,cu-3.95,-7.95,-5.70,9.05,11.55,"trim")
        s.box(cu+3.95,cu+4.30,-7.95,-5.70,9.05,11.55,"trim")
    # daylight basement + grade: stone base all round, east retaining/steps
    s.box(-23.35,12.15,-8.18,-7.86,0.0,0.78,"trim")
    s.box(-23.35,12.15,7.80,8.12,0.0,0.78,"trim")
    s.box(11.86,12.18,-8.18,8.12,0.0,2.70,"trim")               # east daylight basement stone
    for cv in (-5.5,-2.0,2.0,5.5):
        s.box(12.10,12.34,cv-0.58,cv+0.58,0.85,2.45,"accent")
        s.box(12.28,12.40,cv-0.06,cv+0.06,0.85,2.45,"trim")
    s.box(15.85,17.35,-4.20,4.55,0.0,0.85,"trim")               # east retaining/grade terrace
    s.box(15.85,17.35,-4.20,4.55,0.85,1.05,"accent")
    s.steps(fE(17.35,-3.46,3.81),0.5,2.6,0.85,4)
    s.box(-14.80,1.80,-9.35,-8.95,0.0,2.55,"wall")              # south loggia base/grade wall

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'37076085-eeb6-4f11-8d90-5eb3a19aa74d','version':2,
  'outline':[[-112.0395904,46.5922213],[-112.039591,46.5922454],[-112.0397091,46.5922439],[-112.0397096,46.5922612],[-112.0399311,46.5922584],[-112.0399306,46.5922395],[-112.0400481,46.5922381],[-112.0400449,46.592114],[-112.039902,46.5921158],[-112.0399023,46.5921277],[-112.0397306,46.5921298],[-112.0397303,46.592117],[-112.0395901,46.5921188],[-112.039591,46.5921562],[-112.0395438,46.5921568],[-112.0395455,46.5922219],[-112.0395904,46.5922213]]},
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
    # stage 8: lighter weathered hip roof (judge: overscaled near-flat hip)
    spec = ModelSpec(REF, NAME, GERS, WALL, [0.54,0.48,0.42,1], ACCENT,
                     TEXTURE, EAVE, TOTAL, HEIGHT_NOTE,
                     photo_credit='NRHP nomination Photos PDF') if "--stage" in sys.argv and "8" in sys.argv else SPEC
    cli_main(spec, build, HERE, choices=[1,2,3,4,5,6,7,8], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=WALL4, compact=False, catch_value_error=True, final_stage=8)
if __name__=="__main__": main()
