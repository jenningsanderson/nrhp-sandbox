#!/usr/bin/env python3
"""Bradley County Courthouse and Clerk's Office (76000389), Courthouse Sq., Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. 1903 two-storey brick courthouse by Frank W. Gibb, pavilion roof, two brick colours, rusticated first floor, brick quoins/pilasters, cut-stone water table/belt courses, central core projecting slightly flanked by wings/towers. South facade three sections: central white eaves balustrade, one-storey flat-roof portico on Tuscan columns with balustraded roof, recessed entry cut-stone arch/keystone + Tuscan pilasters, first-floor double-hung windows with awnings, three paired second-floor windows with round-arched multi-light transoms/keystones separated by four brick pilasters with stone bases/Doric capitals, sign band. East 2.5-storey tower: single windows first, paired tall slender + small arched second, arched openings on Corinthian columns + denticulated cornice + pavilion roof top. Dominant SW three-stage clock tower: paired arched windows, dentil/modillion cornices, four-faced round clock flanked by coupled Tuscan brick pilasters, cupola arched openings/dentiled cornice/hexagonal roof/finial. Hipped wings east/west entries with 1.5-storey gabled bays. North three sections, three arched centre windows. Clerk's Office 1890 one-storey pavilion-roof brick east of courthouse (separate footprint). Photo viewed.
MATCH: point-in-footprint score 90, margin 63.8; 858.7 m2 complex outline 36.7x29.4 m = core/wings/towers. Separate 100.1 m2 footprint 13.8 m east is consistent with Clerk's Office and was NOT merged/sculpted (one GERS per model; flag for coordinator). Identity high, footprint complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="76000389"; NAME="Bradley County Courthouse and Clerk's Office"; GERS="e736c266-c5e9-4e7e-bbbf-d0549049fcb3"
ANG=0; EAVE=8.5; TOTAL=19.0
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-92.06376317,33.61489695)
FOOTPRINTS=[
 {'gersId': 'e736c266-c5e9-4e7e-bbbf-d0549049fcb3', 'version': 4, 'outline': [[-92.0638704, 33.614979], [-92.0638706, 33.6149198], [-92.0637926, 33.6149196], [-92.0637929, 33.6148337], [-92.0637929, 33.6148114], [-92.0637805, 33.6148114], [-92.0637806, 33.6147725], [-92.0636801, 33.6147723], [-92.0635672, 33.614772], [-92.0635672, 33.6147947], [-92.0635099, 33.6147946], [-92.0635092, 33.6150377], [-92.0638717, 33.6150384], [-92.0638718, 33.615009], [-92.0639054, 33.6150091], [-92.0639054, 33.614994], [-92.0639055, 33.614979], [-92.0638704, 33.614979]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000adcbdf73160457c0075dc2a1b7ce4040428bb674160457c0d95427b1b5ce404084ae8e2d150457c0afd579afb5ce4040e3cdd02e150457c045fde4deb2ce4040e3cdd02e150457c09f1ad423b2ce4040d767cefa140457c09f1ad423b2ce4040a2c739fb140457c076fd82ddb0ce4040fcb9b255130457c04c7ed5dbb0ce40404a46297c110457c08e3f51d9b0ce40404a46297c110457c08720bd97b1ce404039ded38b100457c0f360e696b1ce4040b03fe488100457c04ea72b8eb9ce4040f5a85379160457c060e40a94b9ce4040bf08bf79160457c072df6a9db8ce40406bc2ac06170457c0079f419eb8ce40406bc2ac06170457c03d9e961fb8ce404036221807170457c0075dc2a1b7ce4040adcbdf73160457c0075dc2a1b7ce4040",-92.06376317,33.61489695)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: core, wings, towers massing
    s.walls(0,18,-13.8,15.6,0,8.5); s.roof_hip(0,18,-13.8,15.6,8.5,11.5,7,over=0.4)
    s.walls(-13,0,2,15.6,0,7.5); s.roof_hip(-13,0,2,15.6,7.5,10.0,5,over=0.35)
    s.walls(-1,6,-13.8,-6,0,14.5)
    s.walls(16,23.5,-13.8,-5,0,11.5); s.pyramid(19.7,-9.4,4.0,4.6,11.5,13.2,mat='roof')
    # Stage 2: openings
    S=seg(18,-13.8,0,-13.8); N=seg(-13,15.6,23.5,15.6); E=seg(23.5,-13.8,23.5,15.6); W=seg(-13,15.6,-13,2)
    s.win(S,0.5,1.8,0.3,3.2,'arch')
    for t in (0.18,0.82): s.win(S,t,1.2,1.2,3.6)
    for t in (0.32,0.5,0.68): s.win(S,t,1.9,4.6,7.8,'arch')
    for t in (0.35,0.5,0.65): s.win(N,t,1.9,4.6,7.8,'arch')
    for t in (0.2,0.4,0.6,0.8): s.win(N,t,1.1,1.2,3.6); s.win(E,t,1.1,1.2,3.6); s.win(E,t,1.1,4.6,7.4)
    for t in (0.3,0.7): s.win(W,t,1.1,1.2,3.6); s.win(W,t,1.1,4.4,7.0)
    # tower windows + clocks (discs on S/W of clock tower)
    s.win(seg(6,-13.8,-1,-13.8),0.5,1.4,5.0,8.0,'arch'); s.win(seg(6,-13.8,-1,-13.8),0.5,1.7,11.6,13.6,'disc')
    s.win(seg(-1,-6,-1,-13.8),0.5,1.7,11.6,13.6,'disc')
    s.win(seg(23.5,-13.8,16,-13.8),0.5,1.6,8.6,10.8,'arch')
    # Stage 3: portico, balustrade, bands, sign, cupola/finial
    s.box(5.5,12.5,-16.2,-13.8,3.7,4.0,mat='trim')
    for u in (6.2,8.2,10.2,12.0): s.column(u,-15.8,0.3,3.7,0.22,mat='trim')
    s.rail(seg(5.6,-16.1,12.4,-16.1),4.0,4.8,n=11)
    s.rail(seg(1,-13.6,17,-13.6),8.5,9.3,n=16)
    s.band(0,18,-13.8,15.6,4.1,4.45,mat='trim',off=0.1)
    s.band(0,18,-13.8,15.6,0.7,1.0,mat='trim',off=0.1)
    s.box(5,13,-13.95,-13.75,8.0,8.45,mat='accent')
    s.cyl(2.5,-9.9,2.0,14.5,16.6,mat='wall',seg=8)
    s.cone(2.5,-9.9,2.5,16.6,18.6,mat='roof',seg=6)
    s.column(2.5,-9.9,18.6,19.4,0.07,mat='accent')
    s.steps(S,0.5,w=3.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 19.0m inferred from nomination form, storeys and photo proportion; Overture height 12.086048126220703 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
