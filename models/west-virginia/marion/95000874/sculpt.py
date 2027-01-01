#!/usr/bin/env python3
""" Jacobs--Hutchinson Block (201--209 Adams St., Fairmont).
Evidence: Section7: Jacobs-Hutchinson Block five-story + basement flat roof, 95ft Adams x 80ft Monroe x 84ft high (OCR 9E/SO), Roman pressed brick Euclid blue stone terra cotta cornice, twelve bays front Adams ten bays Monroe side, rusticated stone piers storefronts first floor, outer rusticated bays vs middle smooth, rectangular stone lintel/keystone windows, Roman arch 4th floor middle, rondele 5th outer, engaged columns 5th. Footprint 495m2; model 5-story flat block storefront.
MATCH: Top candidate score 90.0, dist 0.0m, area 495.1m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: twelve Adams bays per Section 7 (stage-5 correction of inferred 9).
Frame u at -64 deg from east, v 90 deg CCW, Adams front read on +v, Monroe side +u (stage-5 corner reading; orientation inference) (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="95000874"; NAME='Jacobs--Hutchinson Block'; GERS="821a9d92-a0e2-41de-8f63-5d8ba4289f70"
ANG=-64; EAVE=25.6; TOTAL=27.3
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.62, 0.62, 0.60, 1]; ACCENT=[0.36, 0.46, 0.53, 1]; TEXTURE="brick"  # glassier sash stage-6
ANCHOR=(-80.143951425, 39.4848222125)
FOOTPRINTS=[
 {'gersId': '821a9d92-a0e2-41de-8f63-5d8ba4289f70', 'version': 2, 'outline': [[-80.1441227, 39.4848873], [-80.1441351, 39.4848826], [-80.1440135, 39.4846913], [-80.1439567, 39.4847128], [-80.1439415, 39.4847185], [-80.143927, 39.484724], [-80.1438242, 39.4847627], [-80.1438084, 39.4847687], [-80.1437938, 39.4847742], [-80.1437875, 39.4847766], [-80.1438376, 39.4848557], [-80.1438979, 39.4849517], [-80.1439037, 39.4849608], [-80.1440729, 39.4848969], [-80.1440776, 39.4849043], [-80.1441227, 39.4848873]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000001ec76a4e390954c074df7bc910be43402a2d6d82390954c021b30ea210be4340ae2b6684370954c0ef13515d0abe434091a22996360954c0eef9ab110bbe434061c26856360954c012a27c410bbe4340bb809719360954c00ccb9f6f0bbe4340e5d76a6a340954c00b6943b40cbe4340f7b82528340954c0ed4f98e60cbe43408617e9ea330954c0e778bb140dbe4340b6847cd0330954c0db6edd280dbe4340d9fb9ea2340954c0bc6367c00fbe4340a39d899f350954c0dfd1b5e512be43407f51ddb7350954c0c7eb0b3213be43405a6f8a7d380954c045b7031a11be434084054191380954c04a18175811be43401ec76a4e390954c074df7bc910be4340",-80.143951425,39.4848222125)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-11.97,9.76,-10.39,9.58,0,25.6)
    for _rv in range(-101,93,23):  # flat roof: long strips + parapet (stage-6, reads flat not hip)
        s.box(-11.77,9.56,_rv/10,min(_rv/10+2.3,9.38),25.6,26.25,mat='roof')
    s.band(-11.97,9.76,-10.39,9.58,25.6,26.4,mat='wall',off=0.05)
    # --- openings/features ---
    W(((-11.97,9.58),(9.76,9.58)),[0.0417, 0.125, 0.2083, 0.2917, 0.375, 0.4583, 0.5417, 0.625, 0.7083, 0.7917, 0.875, 0.9583],0.95,5.6,9.2)  # Adams front: TWELVE bays
    W(((-11.97,9.58),(9.76,9.58)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,5.6,9.2)  # rear bays
    W(((9.76,9.58),(9.76,-10.39)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,5.6,9.2)  # side bays
    W(((-11.97,-10.39),(-11.97,9.58)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,5.6,9.2)  # side bays
    W(((-11.97,9.58),(9.76,9.58)),[0.0417, 0.125, 0.2083, 0.2917, 0.375, 0.4583, 0.5417, 0.625, 0.7083, 0.7917, 0.875, 0.9583],0.95,10.4,14.0)  # Adams front: TWELVE bays
    W(((-11.97,9.58),(9.76,9.58)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,10.4,14.0)  # rear bays
    W(((9.76,9.58),(9.76,-10.39)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,10.4,14.0)  # side bays
    W(((-11.97,-10.39),(-11.97,9.58)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,10.4,14.0)  # side bays
    W(((-11.97,9.58),(9.76,9.58)),[0.0417, 0.125, 0.2083, 0.7917, 0.875, 0.9583],0.95,15.2,18.8)  # 4th floor outer rect (12-bay rhythm)
    W(((-11.97,9.58),(9.76,9.58)),[0.2917, 0.375, 0.4583, 0.5417, 0.625, 0.7083],0.95,15.2,18.8,'arch')  # Roman-arch 4th-floor middle six
    W(((-11.97,9.58),(9.76,9.58)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,15.2,18.8)  # rear bays
    W(((9.76,9.58),(9.76,-10.39)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,15.2,18.8)  # side bays
    W(((-11.97,-10.39),(-11.97,9.58)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,15.2,18.8)  # side bays
    W(((-11.97,9.58),(9.76,9.58)),[0.2917, 0.375, 0.4583, 0.5417, 0.625, 0.7083],0.95,19.6,22.6)  # 5th floor middle six
    W(((-11.97,9.58),(9.76,9.58)),[0.0417, 0.125, 0.2083, 0.7917, 0.875, 0.9583],0.9,19.6,22.3,'arch')  # Palladian-arch 5th-floor outer bays
    W(((-11.97,9.58),(9.76,9.58)),[0.0417, 0.125, 0.2083, 0.7917, 0.875, 0.9583],0.68,22.85,23.55,'disc')  # rondele windows above outer bays
    W(((-11.97,9.58),(9.76,9.58)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,19.6,22.8)  # rear bays
    W(((9.76,9.58),(9.76,-10.39)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,19.6,22.8)  # side bays
    W(((-11.97,-10.39),(-11.97,9.58)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,19.6,22.8)  # side bays
    W(((-11.97,9.58),(9.76,9.58)),[0.5],2.0,0.25,3.2,'door')  # main entrance
    W(((-11.97,9.58),(9.76,9.58)),[0.0417, 0.125, 0.2083, 0.2917, 0.375, 0.4583, 0.5417, 0.625, 0.7083, 0.7917, 0.875, 0.9583],1.25,0.4,4.4)  # storefronts in twelve bays between rusticated piers
    W(((9.76,9.58),(9.76,-10.39)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.8,0.4,4.4)  # side storefronts
    # --- materials/refinement ---
    s.band(-11.97,9.76,-10.39,9.58,25.18,25.6,mat='trim',off=0.07)  # cornice/eave band
    s.band(-11.97,9.76,-10.39,9.58,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-11.97,9.76,-10.39,9.58,25.6,26.4,mat='trim',off=0.09)  # parapet coping
    s.brackets(((-11.97,-10.51),(9.76,-10.51)),25.55,n=18)  # dentils/brackets
    s.band(-11.97,9.76,-10.39,9.58,9.8,10.08,mat='trim',off=0.05)  # floor band
    # --- stage-5 fix: rustication, engaged columns, terra-cotta cornice, pediment ---
    for _a,_b in [(4.33,9.76),(-11.97,-6.54)]:  # rusticated outer three bays each side
        for _h in [4.9+i*1.22 for i in range(16)]:
            s.box(_a,_b,9.58,9.75,_h,_h+0.16,mat='trim')  # rustication groove/course
    for _i in range(13):  # rusticated storefront + outer piers at bay dividers
        _u=9.76-_i*(21.73/12)
        s.box(_u-0.19,_u+0.19,9.57,9.81,0,4.65,mat='trim')
    for _i in (0,1,2,3,9,10,11,12):
        _u=9.76-_i*(21.73/12)
        s.box(_u-0.16,_u+0.16,9.58,9.77,4.65,23.9,mat='trim')  # outer-bay piers
    for _i in range(4,9):  # engaged columns, 5th-floor middle
        _u=9.76-_i*(21.73/12)
        s.column(_u,9.8,19.35,23.15,r=0.17,mat='trim')
    for _i in range(12):  # stone lintels/keystones, smooth middle + outer
        _u=9.76-(_i+0.5)*(21.73/12)
        for _h in (9.2,14.0):
            s.box(_u-0.62,_u+0.62,9.57,9.72,_h,_h+0.24,mat='trim')
    s.band(-11.97,9.76,-10.39,9.58,24.45,25.6,mat='trim',off=0.2)  # terra-cotta cornice
    s.brackets(((-11.97,9.58),(9.76,9.58)),24.45,n=26)
    s.brackets(((9.76,9.58),(9.76,-10.39)),24.45,n=24)  # Monroe side cornice brackets
    s.roof_gable(-5.6,3.4,8.85,10.25,25.6,27.3,axis='v',over=0.12,gable='trim')  # central pediment
    s.box(-5.6,3.4,10.05,10.25,25.35,25.62,mat='trim')
    # --- stage-6 fix: legible Roman arch / rondele / engaged columns / pediment (Adams +v) ---
    for _i in range(3,9):  # 4th-floor middle six: trim arch piers + stepped arch heads
        _u=9.76-(_i+0.5)*(21.73/12)
        for _du in (-0.62,0.62):
            s.box(_u+_du-0.13,_u+_du+0.13,9.56,9.86,15.2,18.15,mat='trim')
        for _w,_h in [(1.5,18.15),(1.14,18.48),(0.68,18.78)]:
            s.box(_u-_w/2,_u+_w/2,9.56,9.86,_h,_h+0.32,mat='trim')
        s.box(_u-0.11,_u+0.11,9.56,9.92,18.3,19.15,mat='trim')  # keystone
    for _i in (0,1,2,9,10,11):  # 5th outer: rondele trim ring + glass, Palladian piers
        _u=9.76-(_i+0.5)*(21.73/12)
        s.win(((_u-1,9.80),(_u+1,9.80)),0.5,1.02,22.68,23.72,"disc",mat="trim")
        s.win(((_u-1,9.90),(_u+1,9.90)),0.5,0.72,22.83,23.57,"disc")
        for _du in (-0.58,0.58):
            s.box(_u+_du-0.12,_u+_du+0.12,9.56,9.84,19.6,22.35,mat='trim')
    for _i in range(4,9):  # engaged columns enlarged + capitals/bases
        _u=9.76-_i*(21.73/12)
        s.column(_u,9.88,19.35,23.15,r=0.26,mat='trim')
        s.box(_u-0.36,_u+0.36,9.55,10.2,22.8,23.2,mat='trim')
        s.box(_u-0.36,_u+0.36,9.55,10.2,19.3,19.7,mat='trim')
    s.box(-5.85,3.65,9.95,10.32,25.55,25.9,mat='trim')  # pediment base cornice
    s.win(((-2.1,10.30),(-0.1,10.30)),0.5,0.95,26.05,27.0,"disc",mat="trim")  # pediment medallion
    for _u in (-5.6,3.4):  # acroteria
        s.box(_u-0.24,_u+0.24,9.9,10.3,25.85,26.65,mat='trim')
    for _i in range(11):  # Monroe side (+u end) storefront piers + lintels wrap corner
        _v=-10.39+_i*(19.97/10)
        s.box(9.74,10.0,_v-0.18,_v+0.18,0,4.65,mat='trim')
    for _k in range(10):
        _v=-10.39+(_k+0.5)*(19.97/10)
        for _h in (9.2,14.0,18.8,22.8):
            s.box(9.74,9.96,_v-0.68,_v+0.68,_h,_h+0.24,mat='trim')
    s.band(-11.97,9.76,-10.39,9.58,26.25,26.55,mat='trim',off=0.15)  # parapet coping, flat roof
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'84ft = 25.6m per Section7.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
