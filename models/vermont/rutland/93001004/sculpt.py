#!/usr/bin/env python3
"""Wells Village School (93001004), Wells, Rutland County, VT.
Evidence: Wells Village School c.1899: symmetrical wood-frame clapboard 2 stories, 7x2 bays, raised rusticated marble basement, slate hip roof, central projecting pavilion with Syrian-arch recessed entry, Palladian gable window, open bell tower atop pavilion, window banks; 1987 rear addition.
Match: Chosen e69093fe score 63.9, dist 1.1m, area 1059m2, named 'Wells Village School'; evidence ['dist 1.1m', "name-sim 1.00 'Wells Village School'"]. Rejected neighbours: 256e9f43 (18, 292m), d229f7e6 (0, 213m).
Footprint problem: named footprint includes long 1987 rear addition; modelled as main block + rear ell mass
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 89 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Central projecting pavilion built on the front of the c.1899 school block with Syrian-arch recessed entry, Palladian gable window and an open bell tower (corner columns, arch openings, pyramid cap) atop the pavilion, replacing the solid rear tower; the long 1987 rear addition partitioned as a lower secondary mass with its own roof and partition strip, front seven-bay window banks confined to the school block with paired narrow arch sash, and a raised rusticated marble basement band in trim.
"""
import math, sys
from pathlib import Path
REF="93001004"; NAME='Wells Village School'; GERS="e69093fe-0bfa-4857-9896-5c0a132d741d"
ANG=89; EAVE=8.4; TOTAL=12.0; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-73.20664347499999, 43.417848975)
FOOTPRINTS=[{'gersId': 'e69093fe-0bfa-4857-9896-5c0a132d741d', 'version': 1, 'outline': [[-73.2065069, 43.4181745], [-73.2067739, 43.4181891], [-73.2067799, 43.4177514], [-73.2066799, 43.417752], [-73.2066794, 43.4177115], [-73.2066071, 43.4177079], [-73.2066076, 43.4177524], [-73.2065131, 43.417753], [-73.2065069, 43.4181745]]}]
U0,U1,V0,V1=(-37.41, 15.54, -11.2, 10.73)  # footprint bounds in frame (m)
BANDS=[(2.2, 4.6), (5.8, 7.8)]; BAYS_FRONT=7; BAYS_SIDE=4; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000007e79b768374d52c0b5c2f4bd86b54540a68a98c83b4d52c097056e3887b5454017fec2e13b4d52c0da6dbce078b5454065cf543e3a4d52c057ebc4e578b5454071f03b3c3a4d52c0e1d4079277b54540c567fc0c394d52c0f3e3d47377b54540b946150f394d52c0aae91fe978b5454084acb882374d52c0276728ee78b545407e79b768374d52c0b5c2f4bd86b54540",-73.20664347499999,43.417848975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    main_u0=u1-20.0  # c.1899 school block; long 1987 addition west in outline
    s.walls(main_u0,u1,v0,v1,0,EAVE)
    s.roof_hip(main_u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-main_u0,v1-v0)*0.32)
    s.walls(u0,main_u0,v0+1.2,v1-1.2,0,5.4)  # 1987 rear addition, lower
    s.roof_hip(u0,main_u0,v0+1.2,v1-1.2,5.4,7.3,inset=4.2)
    # solid rear tower removed stage-5; open bell tower on pavilion below
    # openings / identity features
    segs={'N':((main_u0,v1),(u1,v1)),'S':((u1,v0),(main_u0,v0)),'E':((u1,v0),(u1,v1)),'W':((main_u0,v1),(main_u0,v0))}  # school block only
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # materials / refinement
    s.band(main_u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(main_u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for h0,h1 in BANDS[1:]: s.band(main_u0,u1,v0,v1,h0-0.55,h0-0.3,mat='trim',off=0.08)  # belt course
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: projecting pavilion, Syrian arch, Palladian window, open bell tower
    um=u1-10.0
    s.walls(um-3.1,um+3.1,v0-1.25,v0+0.45,0,EAVE+1.35)
    s.roof_gable(um-3.4,um+3.4,v0-1.55,v0+1.1,EAVE+1.35,TOTAL+1.15,axis='v')
    seg=((um+3.1,v0-1.25),(um-3.1,v0-1.25))
    s.win(seg,0.5,2.25,0.15,4.35,'arch')  # Syrian-arch recessed entry
    s.win(seg,0.5,1.5,0.15,3.3,'door')
    s.win(seg,0.5,1.2,6.15,8.75,'arch')  # Palladian gable window
    s.win(seg,0.27,0.7,6.4,8.25,'rect'); s.win(seg,0.73,0.7,6.4,8.25,'rect')
    s.steps(segs['S'],(um-u0)/(u1-u0),w=3.2,top=0.8,n=4)
    for du in (-1.05,1.05):  # open bell tower: corner columns + arch openings
        for dv in (-1.05,1.05): s.column(um+du,v0-0.4+dv,TOTAL+0.55,TOTAL+2.75,r=0.16)
    s.win(((um-1.05,v0-1.45),(um+1.05,v0-1.45)),0.5,1.25,TOTAL+0.85,TOTAL+2.6,'arch')
    s.win(((um+1.05,v0-1.45),(um+1.05,v0+0.65)),0.5,1.25,TOTAL+0.85,TOTAL+2.6,'arch')
    s.win(((um-1.05,v0+0.65),(um-1.05,v0-1.45)),0.5,1.25,TOTAL+0.85,TOTAL+2.6,'arch')
    s.pyramid(um,v0-0.4,1.55,1.55,TOTAL+2.75,TOTAL+4.35)
    s.box(main_u0-0.15,main_u0+0.15,v0-0.07,v1+0.07,0,EAVE,mat='trim')  # addition partition
    for i in range(7):  # paired window-bank sash on school front
        uu=main_u0+(u1-main_u0)*(i+0.5)/7
        if abs(uu-um)>3.6:
            s.win(((uu+0.55,v0),(uu-0.55,v0)),0.5,0.62,2.35,4.5,'arch')
    s.band(main_u0,u1,v0,v1,0,1.45,mat='trim',off=0.15)  # raised marble basement
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m/total 12.0m from documented stories/roof form in Section 7; Overture height 11.8 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
