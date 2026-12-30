# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bd20f3f3-27b2-4cd5-8c2d-6cb47f566d38','version':4,
  'outline':[[-117.8651035,45.2130572],[-117.8651042,45.2130346],[-117.8648299,45.2130299],[-117.8648266,45.2131243],[-117.8647016,45.2131221],[-117.8646987,45.2132063],[-117.8647165,45.2132066],[-117.8647153,45.2132406],[-117.8648289,45.2132425],[-117.8648319,45.2131546],[-117.8650678,45.2131586],[-117.8650671,45.2131794],[-117.865117,45.2131803],[-117.8651151,45.2132369],[-117.865233,45.213239],[-117.8652343,45.2132031],[-117.8653093,45.2132044],[-117.8653133,45.2130883],[-117.8652222,45.2130867],[-117.8652231,45.2130593],[-117.8651035,45.2130572]]},
]
footprints.use(FOOTPRINTS, name='Methodist Episcopal Church of Union')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as th
from _oregon_finish import finish
REF="100012335"; AZ=230
# SUBSTITUTE SOURCE (NPS cache .bad/not digitized): Oregon SHPO signed
# nomination SG100012335 PDF read incl. Photographs 1-8 viewed; OPRD newsroom
# summary. 1905 Methodist Episcopal Church of Union, 2.5-story vernacular Late
# Gothic Revival, Greek-cross plan (square center + 4 short gabled wings, W/N
# taller/longer), intersecting steep cross-gabled composition-shingle roof,
# stone foundation, red brick common bond, wood-framed imbricated-shingle gable
# ends + belfry, thick wood cornice/trough gutter, NW-corner belltower w/
# primary double-door entrance, paired lancets 2nd story, slat-infilled belfry
# opening, imbricated gable + finials, steep pyramidal roof; stained-glass
# lancet windows brick hood molding + stone lug sills (W gable 3 + large
# equilateral-arched above; N gable same; S gable largest + 2 smaller);
# 1955 Fellowship Hall E addition: 1-story long low side-gabled, brick/wood lap
# siding, metal roof, peak ~ church eaves, row of windows N/S.
# Footprint 48.2x23.5m area711 includes church+hall; ML outline stepped,
# rooted as-is. W front edge16 x~-23, hall east x to 25.
# Independent review iter3 (substitute SHPO photos 1-8): church roof is
# brown composition shingle, stained glass pale, hall N siding upper band.
b=B(REF, wall=(0.55,0.33,0.27), roof=(0.50,0.34,0.25), trim=(0.90,0.87,0.80),
    accent=(0.35,0.55,0.55))
b.colors.update({"brick":(0.56,0.34,0.28),"shingle":(0.82,0.78,0.70),
  "stone":(0.58,0.56,0.52),"siding":(0.85,0.82,0.74),"stained":(0.52,0.63,0.62),
  "amber":(0.62,0.70,0.68),"metal":(0.46,0.43,0.40)})
b.walls(0.85, mat="stone")                     # stone foundation
b.walls(5.55, 0.8, mat="brick")                # footprint-rooted brick walls
band(b,3.1,3.32,"brick",0.10)                  # projecting stretcher course
# hall (east) lighter siding upper + low side-gable roof, peak ~ church eave
t=T(b,0,0,0)
t.walls(5.5,-6.0,20.4,15.1,5.65,0.8,"siding")   # hall west part, proud of brick
t.walls(19.85,-1.35,11.7,24.7,5.65,0.8,"siding") # hall east part
t.gable(11.0,-3.4,29.0,19.6,4.60,6.45,axis="u",over=0.45,gable_mat="siding",mat="metal")
# hall north facade: white lap-siding upper band over brick (photo 7)
b.box("siding",7.0,1.62,2.05,4.55,14.0,0.20)
b.box("siding",19.85,10.78,2.05,4.55,11.7,0.20)
# church cross gables: main E-W + cross N-S, steep, shingled gable ends
t.gable(-13.6,-0.3,19.6,13.6,5.55,10.15,axis="u",over=0.5,gable_mat="shingle")
t.gable(-12.35,-0.3,9.6,20.6,5.55,10.15,axis="v",over=0.5,gable_mat="shingle")
# thick wood cornice at church eaves (W/N/S edges approx)
for (cx,cy,sx,sy) in [(-23.25,-0.3,0.35,13.8),(-12.35,10.05,9.8,0.35),(-12.35,-10.65,9.8,0.35)]:
    b.box("trim",cx,cy,5.35,5.72,sx,sy)
# belltower NW corner: brick shaft, paired lancets, shingled belfry, pyramid+finials
b.box("brick",-20.7,2.6,0,8.55,5.1,5.1)
b.box("trim",-20.7,2.6,8.55,8.9,5.55,5.55)
b.box("shingle",-20.7,2.6,8.9,11.35,4.7,4.7)
for (x,y,yaw) in [(-23.12,2.6,math.pi/2),(-20.7,5.02,0)]:
    b.box("accent",x,y,9.35,10.95,1.55,0.18,yaw=yaw)   # slat-infilled belfry opening
    b.box("trim",x,y,10.95,11.30,1.9,0.20,yaw=yaw)
th.cone(b,-20.7,2.6,3.85,11.35,14.75,mat="roof",n=4,phase=math.pi/4)
for dx in (-2.35,2.35):
    for dy in (-2.35,2.35):
        th.prism(b,-20.7+dx,2.6+dy,0.13,11.2,12.35,mat="trim",n=6)
        th.cone(b,-20.7+dx,2.6+dy,0.30,12.35,12.95,mat="trim",n=6)
th.prism(b,-20.7,2.6,0.14,14.6,15.45,mat="trim",n=6)   # apex finial
# tower entrance W double doors + transom; paired lancets above (W and N)
b.box("door",-23.32,2.6,0.05,3.15,2.05,0.22)
b.box("stained",-23.32,2.6,3.3,4.05,1.85,0.20)
for dy in (-0.62,0.62):
    b.box("stained",-23.32,2.6+dy,4.75,7.55,0.20,0.85)
    b.box("trim",-23.36,2.6+dy,7.55,7.95,0.18,0.55)
for dx in (-0.62,0.62):
    b.box("stained",-20.7+dx,5.22,4.75,7.55,0.85,0.20)
b.box("stained",-20.7,5.22,1.6,4.1,0.95,0.20)
# gable lancets: W wing (south of tower) 3 + large arched above; N gable; S gable
for y in (-5.6,-3.9,-2.2):
    b.box("stained",-23.32,y,1.55,4.65,0.20,0.95)
    b.box("trim",-23.36,y,4.65,5.05,0.18,0.62)
b.box("amber",-23.05,-3.9,6.15,8.05,0.20,1.35)
for x in (-15.2,-12.35,-9.5):
    b.box("stained",x,10.12,1.55,4.65,0.95,0.20)
b.box("amber",-12.35,9.85,6.15,7.95,1.35,0.20)
b.box("stained",-12.35,-10.72,1.45,5.0,1.55,0.20)     # largest S window
for x in (-15.3,-9.4):
    b.box("stained",x,-10.72,1.55,4.65,0.95,0.20)
# office door W face north wing + side lancets
b.box("door",-17.12,7.2,0.05,3.0,0.20,1.05)
for (x,y,sx,sy) in [(-19.5,-7.0,0.95,0.2),(-8.5,-7.0,0.95,0.2),(-5.5,3.0,0.2,0.95)]:
    b.box("stained",x,y,1.55,4.65,sx,sy)
# hall windows: row N (7 fixed + doors) and S, rectangular
for k in range(7):
    x=2.5+3.1*k
    b.box("glass",x,-13.28,1.7,3.9,1.55,0.18)
for k in range(4):  # hall north windows only where hall wall exists
    b.box("glass",0.5+3.4*k,1.28,1.7,3.9,1.55,0.18)
    b.box("glass",16.8+2.6*k,10.68,1.7,3.9,1.45,0.18)
b.box("door",23.2,10.68,0.05,3.1,1.15,0.20)
b.box("door",23.2,-13.18,0.05,3.1,1.15,0.20)
b.box("brick",20.5,-8.0,4.4,7.3,0.85,0.85)             # hall chimney (S roof)
MATS=[{"kind":"substituteNominationTextPhotos","source":"Oregon SHPO signed nomination SG100012335 (NPS cache .bad/not digitized)",
       "url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100012335.pdf"},
      {"kind":"substituteSummary","source":"Oregon Parks and Recreation Department newsroom",
       "url":"https://apps.oregon.gov/oregon-newsroom/OR/OPRD/Posts/Post/National-Park-Service-Lists-Catherine-Creek-Community-Center-Union-County-the-National-Register-of-Historic-Places"},
      {"kind":"nrhpAsset","url":record(REF)["nrhpUrl"]}]
finish(b,5.55,15.45,
 ["SUBSTITUTE SOURCE labelled: NPS nomination cache .bad/not digitized; Oregon SHPO signed nomination SG100012335 read (Section 7) + Photographs 1-8 viewed, OPRD summary",
  "Text/photos: 1905 2.5-story Late Gothic Revival, Greek-cross plan, steep intersecting cross-gables, stone foundation, red brick, imbricated-shingle gable ends/belfry, NW belltower w/ double-door entrance, paired lancets, slatted belfry, pyramidal roof + finials, stained-glass lancets w/ hood molding/lug sills; 1955 Fellowship Hall E 1-story side-gabled brick/siding, peak ~church eaves"],
 ["Nomination photos are substitute SHPO copies, not NPS photo PDF - labelled in materials; never claimed NPS-photo-reviewed",
  "ML footprint stepped/oversize (711m2 vs ~590m2 floor area): rooted as-is; hall/church junction and E wing partly covered by hall, simplified",
  "Stained-glass tracery/imbrication pattern simplified to colour/shingle masses",
  "Render1 viewed: hall read as tall red brick (siding hidden inside footprint walls), hall N windows floated over notch, amber gable windows oversize - hall siding rects proud of brick, windows only on real walls, amber reduced, brick/roof softened for render2"],
 materials=MATS, mismatch="ML footprint 48.2x23.5m/711m2 stepped outline vs ~6350sqft building; shape matches church+1955 hall plan",
 az=AZ, height_note="Overture heightM 5.03 approx hall/eave; church eave 5.55, cross-gable ridge 10.15, tower finial 15.45 from text/photos (2.5 story + belltower)")
