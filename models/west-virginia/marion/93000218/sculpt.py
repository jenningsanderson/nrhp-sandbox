#!/usr/bin/env python3
""" Masonic Temple (320 Jefferson St., Fairmont).
Evidence: Section7: Masonic Temple large five-story mixed use + partial sixth + basement, three bays front eight sides, flat roof, Beaux Arts beige face brick terra cotta, Roman arch windows keystones, four brick pilasters 4th-5th, brown brick upper, storefront, sides/back reddish common brick. Footprint 538m2 33x16m, Overture h14.96; model 5-story flat block, front 3 wide bays.
MATCH: Top candidate score 37.2, dist 2.8m, area 538.0m2, name None, evidence ['dist 2.8m']; flag: height from Overture/stories.
Frame u at -64 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="93000218"; NAME='Masonic Temple'; GERS="cb66aa5e-5cbb-4c06-82ce-e5111e825f4a"
ANG=-64; EAVE=18.0; TOTAL=20.5
WALL=[0.58, 0.37, 0.29, 1]; ROOF=[0.62, 0.62, 0.60, 1]; ACCENT=[0.36, 0.46, 0.53, 1]; TEXTURE="brick"  # stage-6 brick sides
ANCHOR=(-80.14281958000001, 39.48551894)
FOOTPRINTS=[
 {'gersId': 'cb66aa5e-5cbb-4c06-82ce-e5111e825f4a', 'version': 4, 'outline': [[-80.1429928, 39.485519], [-80.1429105, 39.4853872], [-80.1425601, 39.4855199], [-80.1426417, 39.4856496], [-80.1429928, 39.485519]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000010e445cb260954c0164b917c25be434052f01472250954c0d1f2f22a21be4340bacd65b41f0954c052071e8425be4340ef22a70a210954c062a81ec429be434010e445cb260954c0164b917c25be4340",-80.14281958000001,39.48551894)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-6.04,9.19,-11.73,18.41,0,18.0)
    for _rv in range(-115,182,23):  # flat roof: long strips + parapet (stage-6, reads flat not hip)
        s.box(-5.84,8.99,_rv/10,min(_rv/10+2.3,18.21),18.0,19.05,mat='roof')
    s.band(-6.04,9.19,-11.73,18.41,18.0,19.2,mat='wall',off=0.05)
    # --- openings/features ---
    W(((9.19,-11.73),(-6.04,-11.73)),[0.784, 0.882, 0.451, 0.549, 0.118, 0.216],0.95,4.8,7.4)  # paired sash in three wide front bays
    W(((-6.04,18.41),(9.19,18.41)),[0.25, 0.75],1.4,4.8,7.4)  # rear bays
    W(((9.19,18.41),(9.19,-11.73)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,4.8,7.4)  # eight side bays
    W(((-6.04,-11.73),(-6.04,18.41)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,4.8,7.4)  # eight side bays
    W(((9.19,-11.73),(-6.04,-11.73)),[0.784, 0.882, 0.451, 0.549, 0.118, 0.216],0.95,8.2,10.8)  # paired sash in three wide front bays
    W(((-6.04,18.41),(9.19,18.41)),[0.25, 0.75],1.4,8.2,10.8)  # rear bays
    W(((9.19,18.41),(9.19,-11.73)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,8.2,10.8)  # eight side bays
    W(((-6.04,-11.73),(-6.04,18.41)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,8.2,10.8)  # eight side bays
    W(((9.19,-11.73),(-6.04,-11.73)),[0.833, 0.5, 0.167],2.65,11.6,14.6,'arch')  # three Roman-arch windows w/ keystones
    W(((-6.04,18.41),(9.19,18.41)),[0.25, 0.75],1.4,11.6,14.2)  # rear bays
    W(((9.19,18.41),(9.19,-11.73)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,11.6,14.2)  # eight side bays
    W(((-6.04,-11.73),(-6.04,18.41)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,11.6,14.2)  # eight side bays
    W(((9.19,-11.73),(-6.04,-11.73)),[0.784, 0.882, 0.451, 0.549, 0.118, 0.216],0.95,15.4,17.4)  # paired sash, top floor
    W(((-6.04,18.41),(9.19,18.41)),[0.25, 0.75],1.4,15.4,17.4)  # rear bays
    W(((9.19,18.41),(9.19,-11.73)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,15.4,17.4)  # eight side bays
    W(((-6.04,-11.73),(-6.04,18.41)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.15,15.4,17.4)  # eight side bays
    W(((9.19,-11.73),(-6.04,-11.73)),[0.5],2.0,0.25,3.2,'door')  # main entrance
    W(((9.19,-11.73),(-6.04,-11.73)),[0.167, 0.5, 0.833],2.0,0.4,4.4)  # storefronts between piers
    W(((9.19,18.41),(9.19,-11.73)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.8,0.4,4.4)  # side storefronts
    # --- materials/refinement ---
    s.band(-6.04,9.19,-11.73,18.41,17.58,18.0,mat='trim',off=0.07)  # cornice/eave band
    s.band(-6.04,9.19,-11.73,18.41,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-6.04,9.19,-11.73,18.41,18.0,19.2,mat='trim',off=0.09)  # parapet coping
    s.band(-6.04,9.19,-11.73,18.41,8.1,8.38,mat='trim',off=0.05)  # floor band
    # --- stage-5 fix: pilasters, terra-cotta, brown storefront, nameplate, partial 6th ---
    for _u in (-5.65,-1.02,4.12,8.8):  # four brick pilasters, 4th-5th floors
        s.box(_u-0.36,_u+0.36,-11.98,-11.72,11.15,17.75,mat='wall')
        s.box(_u-0.48,_u+0.48,-12.02,-11.7,17.75,18.02,mat='trim')  # capital
        s.box(_u-0.48,_u+0.48,-12.02,-11.7,11.15,11.42,mat='trim')  # base
    for _h0,_h1 in [(11.15,11.55),(14.85,15.25),(17.7,18.15)]:
        s.band(-6.04,9.19,-11.73,18.41,_h0,_h1,mat='trim',off=0.13)  # terra-cotta banding/cornice
    s.brackets(((9.19,-11.73),(-6.04,-11.73)),17.7,n=16)  # cornice brackets/dentils
    s.seg((9.19,-11.86),(-6.04,-11.86),0,4.45,mat='wall')  # brown brick storefront plane
    W(((9.19,-11.92),(-6.04,-11.92)),[0.167,0.5,0.833],3.1,0.35,3.85)  # storefront glass
    s.box(-6.2,9.35,-12.0,-11.7,4.45,4.78,mat='trim')  # storefront sign band
    s.box(-1.7,4.85,-12.15,-11.7,18.15,19.15,mat='trim')  # square nameplate pediment (lettering not modelled)
    W(((9.19,-12.15),(-6.04,-12.15)),[0.09,0.91],0.95,18.25,19.2,'disc')  # cornice medallions
    s.walls(-3.0,6.0,-5.0,11.0,18.0,20.15,mat='wall')  # partial sixth floor, set back
    for _rv in range(-52,112,23): s.box(-3.25,6.25,_rv/10,min(_rv/10+2.3,11.25),20.15,20.45,mat='roof')  # flat strips
    W(((6.0,-5.0),(-3.0,-5.0)),[0.25,0.5,0.75],1.15,18.55,19.85)
    # --- stage-6 fix: beige Beaux Arts front overlay, arch/pilaster legibility, brick sides ---
    s.seg((9.19,-11.86),(-6.04,-11.86),4.45,18.0,mat='trim')  # beige face-brick front plane (sides stay reddish wall)
    for _u in (-5.65,-1.02,4.12,8.8):  # pilasters re-asserted over overlay (brown brick)
        s.box(_u-0.38,_u+0.38,-12.06,-11.80,11.15,17.75,mat='wall')
        s.box(_u-0.52,_u+0.52,-12.10,-11.78,17.75,18.05,mat='trim')
    for _c in (-3.5,1.575,6.65):  # three Roman arches: piers, stepped heads, keystones
        for _du in (-1.45,1.45):
            s.box(_c+_du-0.16,_c+_du+0.16,-12.08,-11.82,11.6,13.9,mat='trim')
        for _w,_h in [(3.2,13.9),(2.5,14.25),(1.6,14.58)]:
            s.box(_c-_w/2,_c+_w/2,-12.08,-11.82,_h,_h+0.34,mat='trim')
        s.box(_c-0.15,_c+0.15,-12.14,-11.80,14.1,15.05,mat='trim')
        for _h0,_h1 in [(4.8,7.4),(8.2,10.8),(15.4,17.4)]:  # paired-sash meeting rails + centre mullion
            s.box(_c-0.10,_c+0.10,-12.02,-11.84,_h0,_h1,mat='trim')
            s.box(_c-1.35,_c+1.35,-12.02,-11.84,(_h0+_h1)/2,(_h0+_h1)/2+0.16,mat='trim')
            s.box(_c-1.45,_c+1.45,-12.04,-11.82,_h1,_h1+0.22,mat='trim')  # lintel
            s.box(_c-1.45,_c+1.45,-12.04,-11.82,_h0-0.22,_h0,mat='trim')  # sill
    s.box(-1.35,4.5,-12.22,-11.98,18.32,18.98,mat='wall')  # nameplate inset (lettering not modelled)
    s.box(-1.85,5.0,-12.18,-11.95,19.02,19.28,mat='trim')  # nameplate pediment cap
    for _u in (-6.04,9.19):  # brick-side stone sills/lintels, eight bays
        for _k in range(8):
            _v=-11.73+(_k+0.5)*(30.14/8)
            for _h in (4.58,7.4,8.0,10.8,11.4,14.2,15.2,17.4):
                s.box(_u-0.13,_u+0.13,_v-0.72,_v+0.72,_h,_h+0.2,mat='trim')
    s.band(-3.0,6.0,-5.0,11.0,19.85,20.15,mat='trim',off=0.12)  # partial-6th cornice
    W(((6.0,11.0),(-3.0,11.0)),[0.25,0.5,0.75],1.15,18.55,19.85)  # partial-6th rear sash
    s.band(-6.04,9.19,-11.73,18.41,19.05,19.32,mat='trim',off=0.15)  # parapet coping, flat roof
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'5 stories + partial 6th; Overture 14.96m is lower bound.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
