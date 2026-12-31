#!/usr/bin/env python3
"""Hydeville School (78000242), Castleton, Rutland County, VT.
Evidence: 1898 Hydeville School: wood-frame clapboard 2-story, hipped roof, 64x32 ft 5x3 bays, central projecting tower two levels above roofline: round-arch entrance, sign, slate-clad third level, open belfry with balustrade, bellcast pyramidal slate roof + finial; 6/6 windows, fluted corner pilasters.
Match: Chosen ffa57e7f score 33.5, dist 6.5m, area 263m2; evidence ['dist 6.5m']. Rejected neighbours: d12d2519 (9, 31m), 303c26f0 (0, 293m).
Footprint problem: assumptive nearest (6.5m); tower projection inside footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 20 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Central tower moved from the rear to the front (it was modelled on the back elevation, sign band included) and rebuilt in its documented levels: round-arch entrance and sign band at the base, slate-clad third level, open belfry with arched openings and balustrade, bellcast pyramidal slate roof with finial; regular 5x3 fenestration restored on front and sides with fluted corner pilasters, white clapboard against slate."""
import math, sys
from pathlib import Path
REF="78000242"; NAME='Hydeville School'; GERS="ffa57e7f-7123-4f9c-8401-0f7451202c79"
ANG=20; EAVE=7.2; TOTAL=10.5; FRONT="S"
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-73.22982111627907, 43.60538999534884)
FOOTPRINTS=[{'gersId': 'ffa57e7f-7123-4f9c-8401-0f7451202c79', 'version': 1, 'outline': [[-73.2297684, 43.6054158], [-73.2297689, 43.6054168], [-73.2297711, 43.6054211], [-73.229783, 43.6054441], [-73.2297844, 43.6054468], [-73.2298149, 43.6054389], [-73.2298211, 43.6054372], [-73.2298221, 43.605437], [-73.2298286, 43.6054353], [-73.2298304, 43.6054348], [-73.2298285, 43.6054311], [-73.2298261, 43.6054262], [-73.2298209, 43.6054158], [-73.2298153, 43.6054046], [-73.2298133, 43.6054006], [-73.2298114, 43.6053968], [-73.2298206, 43.6053944], [-73.2298227, 43.6053938], [-73.2298354, 43.6053904], [-73.2298434, 43.6053883], [-73.2298577, 43.6053844], [-73.229864, 43.6053827], [-73.2298799, 43.6053785], [-73.2298955, 43.6053743], [-73.2299084, 43.6053708], [-73.2299032, 43.6053609], [-73.2299019, 43.6053584], [-73.2298977, 43.6053501], [-73.2298943, 43.6053436], [-73.2298894, 43.605334], [-73.2298867, 43.6053288], [-73.229881, 43.6053178], [-73.2298791, 43.6053141], [-73.2298755, 43.605307], [-73.2298726, 43.6053015], [-73.2298594, 43.6052758], [-73.2296134, 43.6053428], [-73.2296654, 43.6054438], [-73.2296948, 43.6054358], [-73.2297234, 43.6054281], [-73.2297318, 43.6054258], [-73.2297484, 43.6054213], [-73.229754, 43.6054197], [-73.2297684, 43.6054158]]}]
U0,U1,V0,V1=(-7.34, 13.95, -10.81, 4.91)  # footprint bounds in frame (m)
BANDS=[(1.2, 3.4), (4.6, 6.6)]; BAYS_FRONT=5; BAYS_SIDE=3; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002c000000dfe98486b44e52c0a8bdd2437ecd4540d3c89d88b44e52c07839364c7ecd45403804d891b44e52c0786748707ecd4540508bc1c3b44e52c0308738317fcd454062c8a0c9b44e52c0e3bbde477fcd45408be88d49b54e52c0f59c99057fcd4540911b8f63b54e52c012e456f77ecd45407ad9c067b54e52c0e964a9f57ecd4540df2b0483b54e52c007ac66e77ecd45401ae8908ab54e52c01eee34e37ecd454014cc9882b54e52c09b3d2bc47ecd45401ad18778b54e52c01e92109b7ecd4540fd5bb862b54e52c0a8bdd2437ecd4540b5673b4bb54e52c08aecdee57dcd4540e5ebd742b54e52c049fd50c47dcd4540dfcfdf3ab54e52c0318d70a47dcd45409d3c7661b54e52c03d974e907dcd45403818456ab54e52c0c019468b7dcd4540a39d899fb54e52c0fba7c06e7dcd4540e48c17c1b54e52c0c6f0225d7dcd4540f60e12fdb54e52c019c16b3c7dcd4540c7a17e17b64e52c03708292e7dcd45407f202f5ab64e52c0cc99ed0a7dcd4540d87f9d9bb64e52c0612bb2e77ccd4540d8c4b8d1b64e52c008fa55ca7ccd4540ba4fe9bbb64e52c079e349777ccd4540737275b6b64e52c0f02d51627ccd45403dbbd7a4b64e52c0af10b11c7ccd45405b029596b64e52c0e46b2ae67bcd45409dac0782b64e52c01494a2957bcd45404392b476b64e52c0d9a9036a7bcd4540323ecc5eb64e52c0e557bd0d7bcd45402c22d456b64e52c062a7b3ee7acd4540b5a9ba47b64e52c01b8524b37acd4540c6cf903bb64e52c0215c01857acd4540676b3304b64e52c0b6076bad79cd45404cee66fcb14e52c03e6f74df7bcd4540758181d6b24e52c07248b42e7fcd4540ec83d151b34e52c0ef6998eb7ecd45400f88c6c9b34e52c02aca00ab7ecd45407af601edb34e52c0cb93b5977ecd4540bc13a232b44e52c0a2e6f5717ecd454003081f4ab44e52c054ed89647ecd4540dfe98486b44e52c0a8bdd2437ecd4540",-73.22982111627907,43.60538999534884)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-u0,v1-v0)*0.32)
    # tower massing (stage 1) + belfry openings (stage 2 in final)
    tu,tv=u0+(u1-u0)*0.5,v0+(v1-v0)*0.14  # stage-5: tower on front (S), was rear
    s.walls(tu-1.7,tu+1.7,tv-1.7,tv+1.7,0,11.8)
    s.band(tu-1.7,tu+1.7,tv-1.7,tv+1.7,11.3,11.8,mat='trim',off=0.1)
    s.pyramid(tu,tv,2.05,2.05,11.8,15.4)
    s.win(((tu-1.7,tv+1.7),(tu+1.7,tv+1.7)),0.5,1.1,9.200000000000001,11.100000000000001,'arch')
    s.win(((tu+1.7,tv-1.7),(tu+1.7,tv+1.7)),0.5,1.1,9.200000000000001,11.100000000000001,'arch')


    # ---- stage 2: identity / openings / features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door (no twin doors on even-bay fronts)
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    s.box(uc-1.3,uc+1.3,v0-0.18,v0,3.15,3.65,mat='trim')  # school sign band, front (lettering not modelled)
    # ---- stage 3: materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: front tower levels, open belfry/balustrade, bellcast roof, 5x3 bays
    tu,tv=uc,v0+(v1-v0)*0.14
    s.win(((tu-1.7,tv-1.78),(tu+1.7,tv-1.78)),0.5,1.65,0.2,3.25,'arch')  # round-arch entrance
    s.box(tu-1.45,tu+1.45,tv-1.92,tv-1.72,3.45,4.0,mat='trim')  # sign band (lettering not modelled)
    s.win(((tu-1.7,tv-1.78),(tu+1.7,tv-1.78)),0.5,1.0,4.55,6.55,'rect')
    s.box(tu-1.78,tu+1.78,tv-1.78,tv+1.78,7.35,9.35,mat='roof')  # slate-clad third level
    s.win(((tu-1.7,tv-1.86),(tu+1.7,tv-1.86)),0.5,0.95,7.7,9.05,'arch')
    for sg in (((tu-1.78,tv+1.86),(tu+1.78,tv+1.86)),((tu-1.78,tv-1.86),(tu+1.78,tv-1.86)),
               ((tu+1.86,tv-1.78),(tu+1.86,tv+1.78)),((tu-1.86,tv-1.78),(tu-1.86,tv+1.78))):
        s.win(sg,0.5,1.35,9.6,11.45,'arch')  # open belfry
    s.rail(((tu-1.95,tv-1.95),(tu+1.95,tv-1.95)),9.35,10.05,n=9)  # balustrade
    s.rail(((tu-1.95,tv+1.95),(tu+1.95,tv+1.95)),9.35,10.05,n=9)
    s.box(tu-2.25,tu+2.25,tv-2.25,tv+2.25,11.72,12.02,mat='roof')  # bellcast eave flare
    s.pyramid(tu,tv,2.15,2.15,11.95,15.35)
    s.cone(tu,tv,0.2,15.3,16.15,seg=8)  # finial
    for i in range(5):
        t=(i+0.5)/5
        for h0,h1 in BANDS:
            if i!=2: s.win(fseg,t,0.92,h0,h1,'rect')
    for sg in (((u1+0.08,v0),(u1+0.08,v1)),((u0-0.08,v0),(u0-0.08,v1))):
        for i in range(3):
            for h0,h1 in BANDS: s.win(sg,(i+0.5)/3,0.9,h0,h1,'rect')
    for cx in (u0+0.16,u1-0.16):  # fluted corner pilasters
        s.box(cx-0.17,cx+0.17,v0-0.13,v0+0.04,0,EAVE,mat='trim')
        s.box(cx-0.05,cx+0.05,v0-0.17,v0-0.1,0,EAVE,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 10.5m from documented stories/roof form in Section 7; Overture height 12.7 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
