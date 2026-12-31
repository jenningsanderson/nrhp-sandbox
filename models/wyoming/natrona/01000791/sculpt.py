#!/usr/bin/env python3
"""Ohio Oil Company Building, 159 N. Wolcott St., Casper (01000791).
Evidence read/seen: NPS nomination Section 7 + Photos (NW corner view:
north side on E. A St. left, west facade on Wolcott right), fetched to
shared Wyoming NPS cache 2026-12-30. Four-story light tan brick Art Deco
office block, flat roof, U-shaped plan open to the east (recessed light
court/parking between north 1948-49 and south 1955-56 wings), documented
178 ft N-S x 141 ft E-W. West facade ten major sections, north side eight,
delineated by uninterrupted brick pilasters from wide granite/limestone
skirting (~4 ft) to capped parapet; each section a pair of five-light steel
casement windows per floor separated by a narrower minor pilaster (2nd
story up); continuous Indiana limestone 2nd-story sill with dentils,
geometric limestone block below it, limestone accent panels between 2nd
and 3rd stories; major/minor pilasters limestone-capped, no straight
parapet line. Two west entrances three sections in from each corner,
Diamond Pink Granite (charcoal) trim to 2nd-story sills, projecting granite
dentil band, recessed twin-leaf glass doors + transom; north entrance
incised 'THE OHIO OIL COMPANY' (lettering not modelled). South/east plain
brick: south facade component 50x20.5 ft, five windows/story in 2-1-2
grouping floors 2-4, no 1st-story south openings; east wing 88.5x47.75 ft
window rows, recessed rear entrance, 4th-floor door to vanished fire
escape; court faces regular casement rows, protruding boiler vent shaft.
Rectangular flat-roofed elevator/air penthouses on roof. Named footprint
matches documented plan (see README). Local frame u east / v north; origin
= footprint ring vertex-mean, never the NRHP point. No arguments; writes
candidate.gltf + rounds/stage-N beside itself. No generic generator, no
photo textures, no Mapillary. Pending-judge."""
FOOTPRINTS=[
 {'gersId': '923b7501-fd0f-4cec-85e5-8cd853023342', 'version': 2, 'outline': [[-106.3231118, 42.8512214], [-106.3231127, 42.8513369], [-106.323618, 42.851335], [-106.3236145, 42.8508432], [-106.3234257, 42.8508439], [-106.3234262, 42.8509072], [-106.3230925, 42.8509085], [-106.3230935, 42.8510442], [-106.3234413, 42.8510429], [-106.3234426, 42.8512201], [-106.3231118, 42.8512214]]},
]
import math, sys
from pathlib import Path
REF="01000791"; NAME="Ohio Oil Company Building"
GERS="923b7501-fd0f-4cec-85e5-8cd853023342"
ANG=0; EAVE=14.8; TOTAL=15.6
WALL=[0.78,0.68,0.52,1]; ROOF=[0.35,0.33,0.31,1]; ACCENT=[0.13,0.15,0.17,1]; TEXTURE="brick"
ANCHOR=(-106.3233379,42.8510703)
WKB="0103000000010000000b000000e97c1dddad945ac0e253a5d2f46c454006dbe3e0ad945ac063b0879bf86c454067994528b6945ac05778978bf86c4540bb809719b6945ac01203136ee86c4540e60bb501b3945ac02440f273e86c4540daeacd03b3945ac029f7f186ea6c45404e452a8cad945ac0b8b1d991ea6c454036035c90ad945ac0a9392f04ef6c45403f6b2343b3945ac01b7f47f9ee6c454087489748b3945ac05399bdc7f46c4540e97c1dddad945ac0e253a5d2f46c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres (U open east): west spine x -23.0..-8.6, north wing
# y 16.7..29.6 to x 18.6, south wing y -18.0..-2.95 to x 20.15, SW facade
# component protruding south to y -25.3 between x -23.0..-7.25.
OUT=[(18.61,16.82),(18.53,29.67),(-23.05,29.46),(-22.77,-25.28),(-7.23,-25.21),
     (-7.27,-18.16),(20.19,-18.01),(20.11,-2.91),(-8.51,-3.05),(-8.62,16.67)]
XW=-22.9; YN=29.55; YS=-25.25
FLOORS=[(1.5,3.6),(5.0,7.4),(8.6,11.0),(12.2,14.3)]  # window bands, 4 stories

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: U-plan prism to parapet, flat roof slabs, penthouses.
    s.prism(OUT,0,EAVE,mat="wall")
    s.box(-22.7,-8.8,-25.0,29.3,EAVE,15.05,"roof")        # west spine roof
    s.box(-8.8,18.3,17.0,29.3,EAVE,15.05,"roof")          # north wing roof
    s.box(-8.8,19.9,-17.8,-3.2,EAVE,15.05,"roof")         # south wing roof
    s.box(-19.5,-13.5,8.0,14.0,15.05,17.0,"wall")         # elevator penthouse
    s.box(-19.5,-14.5,-14.0,-8.5,15.05,16.6,"wall")       # air-shaft penthouse
    if stage<2: return s
    # Stage 2 openings. West facade: ten sections, paired casements/floor.
    west=((XW,YS),(XW,YN)); sec=(YN-YS)/10
    for i in range(10):
        vc=YS+sec*(i+0.5)
        for fi,(z0,z1) in enumerate(FLOORS):
            if fi==0 and i in (2,7):                       # windows flanking granite entry
                for dv in (-2.05,2.05):
                    s.win(west,(vc+dv-YS)/(YN-YS),1.0,z0,z1,"rect")
                continue
            for dv in (-1.25,1.25):
                t=(vc+dv-YS)/(YN-YS)
                s.win(west,t,1.35,z0,z1,"rect")
    # Two granite entrances, three sections in from each corner.
    for i in (2,7):
        vc=YS+sec*(i+0.5); t=(vc-YS)/(YN-YS)
        s.win(west,t,2.2,0.15,3.3,"door")
        s.win(west,t,2.2,3.3,3.85,"rect")                 # transom
    # North side: eight sections, paired casements, no entrances.
    north=((18.55,YN),(XW,YN)); nsec=(18.55-XW)/8
    for i in range(8):
        uc=XW+nsec*(i+0.5)
        for z0,z1 in FLOORS:
            for du in (-1.2,1.2):
                t=(18.55-(uc+du))/(18.55-XW)
                s.win(north,t,1.3,z0,z1,"rect")
    # South facade component: five windows/story floors 2-4, 2-1-2 grouping.
    south=((-22.77,YS),(-7.23,YS))
    for z0,z1 in FLOORS[1:]:
        for u in (-20.6,-18.4,-15.0,-11.6,-9.4):
            s.win(south,(u+22.77)/15.54,1.3,z0,z1,"rect")
    # East ends of wings + court faces: regular casement rows.
    for seg,n in [(((18.57,16.82),(18.53,29.67)),4),      # north wing east end
                  (((20.15,-18.01),(20.11,-2.91)),5),     # south wing east end
                  (((-8.62,16.67),(-8.51,-3.05)),7),      # court west (recess) face
                  (((-8.51,-3.05),(20.11,-2.91)),9),      # south wing north face
                  (((18.61,16.82),(-8.62,16.67)),9),      # north wing south face
                  (((-7.23,-25.21),(-7.27,-18.16)),2)]:   # SW component east face
        for k in range(n):
            t=(k+0.5)/n
            for z0,z1 in FLOORS:
                s.win(seg,t,1.25,z0,z1,"rect")
    # Rear recessed entrance (south wing east) + 4th-floor fire-escape door.
    s.win(((20.15,-18.01),(20.11,-2.91)),0.5,1.9,0.15,3.2,"door")
    s.win(((20.15,-18.01),(20.11,-2.91)),0.5,1.05,12.2,14.3,"door")
    # Protruding boiler vent shaft on court face.
    s.box(-8.6,-7.5,4.5,6.5,0,EAVE,"wall")
    if stage<3: return s
    # Stage 3 materials/refinement: pilasters, limestone bands/panels, granite.
    for i in range(11):                                    # west major pilasters
        v=YS+sec*i
        s.box(XW-0.42,XW+0.05,v-0.42,v+0.42,0,15.6,"wall")
        s.box(XW-0.48,XW+0.05,v-0.48,v+0.48,15.6,15.85,"trim")  # limestone caps
    for i in range(9):                                     # north major pilasters
        u=XW+nsec*i
        s.box(u-0.42,u+0.42,YN-0.05,YN+0.42,0,15.6,"wall")
        s.box(u-0.48,u+0.48,YN-0.05,YN+0.48,15.6,15.85,"trim")
    for i in range(10):                                    # west minor pilasters + panels
        vc=YS+sec*(i+0.5)
        s.box(XW-0.3,XW+0.05,vc-0.3,vc+0.3,5.0,15.35,"wall")
        s.box(XW-0.14,XW+0.02,vc-1.9,vc+1.9,7.55,8.45,"trim")   # limestone accent panel
        s.box(XW-0.14,XW+0.02,vc-0.55,vc+0.55,3.95,4.7,"trim")  # geometric block
    for i in range(8):                                     # north minor pilasters + panels
        uc=XW+nsec*(i+0.5)
        s.box(uc-0.3,uc+0.3,YN-0.05,YN+0.3,5.0,15.35,"wall")
        s.box(uc-1.85,uc+1.85,YN-0.02,YN+0.14,7.55,8.45,"trim")
        s.box(uc-0.55,uc+0.55,YN-0.02,YN+0.14,3.95,4.7,"trim")
    # Limestone skirting (~4 ft) + continuous 2nd-story dentil sill, W and N.
    s.box(XW-0.18,XW+0.02,YS,YN,0,1.25,"trim")
    s.box(XW,18.55,YN-0.02,YN+0.18,0,1.25,"trim")
    s.box(XW-0.22,XW+0.02,YS,YN,4.72,5.02,"trim")
    s.box(XW,18.55,YN-0.02,YN+0.22,4.72,5.02,"trim")
    s.brackets(((XW-0.1,YS),(XW-0.1,YN)),4.72,n=44)        # dentil ticks W
    s.brackets(((18.55,YN+0.1),(XW,YN+0.1)),4.72,n=34)     # dentil ticks N
    # Granite entrance surrounds + projecting dentil bands (charcoal accent).
    for i in (2,7):
        vc=YS+sec*(i+0.5)
        s.box(XW-0.34,XW+0.02,vc-1.85,vc-1.25,0,5.0,"accent")
        s.box(XW-0.34,XW+0.02,vc+1.25,vc+1.85,0,5.0,"accent")
        s.box(XW-0.44,XW+0.02,vc-1.95,vc+1.95,4.35,4.95,"accent")
    # Parapet coping strips on plain south/east/court edges.
    s.prism(OUT,EAVE,15.25,mat="trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: parapet 15.6 m (pilaster caps 15.85 m), penthouses to 17.0 m; Overture height 11.18 m reads low for four stories; documented plan 178x141 ft.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            texture_from_stage=3,wall_color_from_stage=3,
            extras={"held":True,"heldReason":"named footprint matches documented 178x141ft U-plan; pending-judge"}))
    import shutil
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"named footprint matches documented 178x141ft U-plan; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
