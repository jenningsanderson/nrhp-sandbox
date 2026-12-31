#!/usr/bin/env python3
"""First United Methodist Church, NE corner 18th St and Central Ave,
Cheyenne (75001902). Evidence read/seen: NPS nomination Section 7 +
continuation sheet and Photos (SW view looking NE at main entrance,
1974; south/east ends with later additions, 1979) fetched to shared
Wyoming NPS cache 2026-12-31. Two-story semi-Gothic Wyoming red
sandstone church begun 1890, completed 1894, original about 91 x 55 ft,
rear extended 1928 to 126 ft total length, east extension 1950 to
60.4 ft total width; steeply pitched roof, three-story tower with
pyramidal roof, decorative finial and four small corner turrets (stone
caps replaced by metal), twenty-seven stained-glass windows installed
about 1900 including the rose window fronting 18th Street, entrance
indentation in the plan. The 1967 educational complex east of the
church is a separate later complex, not modelled.
Match: top candidate ba92d95c v2 named "First United Methodist Church"
(point-in-footprint, name-sim 1.00, 2619.9 m2, height 6.11 m); uv
outline about 80 x 41 m. footprintProblem: merged footprint -- the
outline merges the church (SW portion, south stepped front and tower
projection tracking the outline) with the 1967 educational complex to
the east/north, so the church is modelled in the SW portion at its
documented 126 x 60.4 ft size and its north wall is inferred inside
the merged outline; the complex remainder is left unmodelled.
Local frame u NE along 18th St (ANG 26.0), v NW; south front at low v,
tower at u about -20.8; origin = footprint ring vertex-mean, never
NRHP point. Stages 1-3, candidate == stage 3. No generic generator,
no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': 'ba92d95c-b614-4165-8f68-4f2240971572', 'version': 2, 'outline': [[-104.8150255, 41.1355651], [-104.8154845, 41.1354025], [-104.8153692, 41.1352218], [-104.8153189, 41.1352391], [-104.8152833, 41.1351862], [-104.8151534, 41.1352289], [-104.8151303, 41.1351926], [-104.8150549, 41.1352225], [-104.8150926, 41.1352873], [-104.8148809, 41.1353646], [-104.8148076, 41.135251], [-104.8144241, 41.1354009], [-104.8144953, 41.135494], [-104.8145205, 41.1354893], [-104.8145771, 41.1355714], [-104.8145456, 41.135584], [-104.8146378, 41.1357213], [-104.8150339, 41.1355777], [-104.8150255, 41.1355651]]}]
import math, sys
from pathlib import Path
REF="75001902"
NAME='First United Methodist Church'
GERS="ba92d95c-b614-4165-8f68-4f2240971572"
ANG=26.0; EAVE=7.6; TOTAL=21.0
WALL=[0.69, 0.46, 0.35, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.43, 0.39, 0.53, 1]; TEXTURE="stone"
ANCHOR=(-104.8149353, 41.1353889)
WKB="01030000000100000013000000fdf9b66029345ac04f7d7b325a9144404679e6e530345ac0f8a57ede549144409b0a4c022f345ac0665aacf24e914440e2d3522f2e345ac0fbd1cb834f914440669e019a2d345ac06def09c84d914440498e2a792b345ac0ae7c3b2e4f914440a31e47182b345ac0a3d4b9fd4d91444074fc06dc29345ac078978bf84e9144408b0d277a2a345ac03688201851914440a5e8370227345ac0a00491a05391444010a2c6ce25345ac02ae09ee74f914440c0a442861f345ac0abac12d154914440ba0fe5b020345ac0f1660dde57914440fb5a971a21345ac09e3aa0b6579144408324fd0722345ac0f0a254675a9144407246de8321345ac031ee06d15a9144407745950623345ac0706fc8505f9144406868f28329345ac090c82d9c5a914440fdf9b66029345ac04f7d7b325a914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def winS(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind,mat)
def winN(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind,mat)
def winW(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind,mat)
def winE(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind,mat)
def block(s,u0,u1,v0,v1,h,mat="wall"): s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,h,mat=mat)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Documented 126 ft total length x 60.4 ft total width after 1928/1950 extensions, two-story with three-story tower; eave 7.6 m, tower finial 21.0 m estimated from photos (see README).')

MAIN=(-40.0,2.0,-4.0,10.0); WESTG=(-39.5,-25.0,-7.6,7.0)
EASTG=(-14.0,2.0,-4.6,10.0); TOWER=(-24.8,-16.8,-12.0,-4.0)
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.B.c=s.T(-19.0,0.0)
    # Stage 1: main block, two south gable wings (west lancet gable and
    # east rose-window gable per the SW photo), corner tower.
    block(s,*MAIN,7.6); s.roof_gable(*MAIN,7.6,12.6,axis="u",over=0.4)
    block(s,*WESTG,7.6); s.roof_gable(*WESTG,7.6,13.6,axis="v",over=0.4)
    block(s,*EASTG,7.6); s.roof_gable(*EASTG,7.6,14.9 if stage>=5 else 13.9,axis="v",over=0.4)
    block(s,*TOWER,15.0); s.pyramid(-20.8,-8.0,4.4,4.4,15.0,19.6,mat="roof")
    for u in (-24.3,-17.3):
        for v in (-11.5,-4.5):
            s.cyl(u,v,0.58,13.8,16.4,mat="wall",seg=10)
            s.cone(u,v,0.72,16.4,17.9,mat="roof",seg=10)
    s.cone(-20.8,-8.0,0.42,19.6,TOTAL,mat="trim",seg=8)
    for u in (-32.0,-6.0): s.cone(u,-7.4 if u<-20 else -4.4,0.3,13.6,14.9,mat="trim",seg=8)
    s.chimney(-2.0,4.0,11.0,14.6,w=1.1,mat="wall")
    if stage<2: return s
    # Stage 2: rose window, lancets, tower belfry, entrance porch.
    if stage>=5:
        # Enlarged rose with stone ring and tracery spokes (1974
        # photo), taller flanking lancets.
        s.win(((-10.2,-4.6),(-1.8,-4.6)),0.5,4.4,7.9,12.3,"disc")
        for ang in (0,45,90,135):
            a=math.radians(ang); du,dv=2.05*math.cos(a),2.05*math.sin(a)
            pts=[(-6.0-du,-5.08,10.1-dv),(-6.0+du,-5.08,10.1+dv)]
            s.B.g.quad("trim",*[[s.T(u,v)[0],h+0.11,-s.T(u,v)[1]] for u,v,h in pts],
                      *[[s.T(u,v)[0],h-0.11,-s.T(u,v)[1]] for u,v,h in pts[::-1]])
        for u in (-11.8,-0.2): winS(s,u,-4.6,1.05,7.7,11.2,"gothic")
    else:
        s.win(((-9.7,-4.6),(-2.3,-4.6)),0.5,3.5,8.1,11.6,"disc")
        for u in (-11.6,-0.4): winS(s,u,-4.6,1.0,7.9,10.6,"gothic")
    for u in (-12.4,-9.6,-6.0,-2.4,0.6): winS(s,u,-4.6,1.05,1.6,5.6,"rect")
    for u in (-36.2,-33.4,-30.6): winS(s,u,-7.6,1.25,1.9,9.3,"gothic")
    winS(s,-27.2,-7.6,1.0,1.9,7.6,"gothic")
    winS(s,-12.6,-4.6,1.15,2.0,6.8,"gothic"); winS(s,-9.8,-4.6,1.15,2.0,6.8,"gothic")
    # Tower openings and gabled entrance porch on the south face.
    for du in (-1.5,1.5):
        winS(s,-20.8+du,-12.0,1.25,5.2,9.6,"gothic")
        winW(s,-24.8,-8.0+du,1.25,5.2,9.6,"gothic")
    if stage>=5:  # paired belfry lancets, regularised
        for du in (-1.15,1.15):
            winS(s,-20.8+du,-12.0,1.05,10.9,14.3,"gothic","roof")
            winW(s,-24.8,-8.0+du,1.05,10.9,14.3,"gothic","roof")
            winE(s,-16.8,-8.0+du,1.05,10.9,14.3,"gothic","roof")
    else:
        winS(s,-20.8,-12.0,1.7,10.8,14.4,"gothic","roof")
        winW(s,-24.8,-8.0,1.7,10.8,14.4,"gothic","roof")
        winE(s,-16.8,-8.0,1.7,10.8,14.4,"gothic","roof")
    s.box(-22.6,-19.0,-13.1,-12.0,0,4.6,"wall")
    s.roof_gable(-22.6,-19.0,-13.1,-12.0,4.6,6.3,axis="v",over=0.22)
    if stage>=5:
        # Arched doorway (dark, not a lancet window) in trim surround.
        s.box(-22.05,-19.55,-13.28,-13.08,0.5,4.55,"trim")
        winS(s,-20.8,-13.1,1.9,0.7,4.3,"gothic","roof")
    else:
        winS(s,-20.8,-13.1,1.9,0.8,4.3,"gothic")
    s.steps(((-23.6,-13.3),(-18.0,-13.3)),0.5,w=4.6,top=0.8,n=4)
    # West, east and north elevations (east/north partly inferred
    # inside the merged outline; 1979 photo shows south/east ends).
    for v in (-3.0,1.5,6.0): winW(s,-39.5,v,1.15,2.0,7.8,"gothic")
    for v in (-1.0,3.0,7.0): winE(s,2.0,v,1.15,2.0,7.8,"gothic")
    for u in range(-36,1,6): winN(s,u,10.0,1.15,2.0,7.4,"gothic")
    if stage<3: return s
    # Stage 3: buttresses, string course, eave band, tower stages.
    for (u,v) in ((-39.3,-7.4),(-25.2,-7.4),(-13.8,-4.4),(1.8,-4.4),
                  (-24.6,-11.8),(-17.0,-11.8)):
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,7.6,"wall")
        s.box(u-0.68,u+0.68,v-0.68,v+0.68,4.9,5.35,"trim")
    for (u0,u1,v0,v1) in (MAIN,WESTG,EASTG):
        s.band(u0,u1,v0,v1,0,0.85,mat="trim",off=0.14)
        # Stage 5: string course removed where it cut through the
        # tall lancets/rose; base + eave bands remain.
        if stage<5: s.band(u0,u1,v0,v1,5.9,6.25,mat="trim",off=0.11)
        if stage<5 or (u0,u1,v0,v1)==MAIN:
            s.band(u0,u1,v0,v1,7.15,7.6,mat="trim",off=0.26)
    if stage>=5:
        # Segmented eave trim between (never across) gable lancets.
        for a,b in ((-39.5,-37.2),(-35.2,-34.4),(-32.4,-31.6),(-29.6,-28.2),(-26.2,-25.0)):
            s.box(a,b,-7.85,-7.55,7.15,7.6,"trim")
        for a,b in ((-14.0,-12.5),(-11.0,-9.0),(-3.0,-1.0),(0.5,2.0)):
            s.box(a,b,-4.85,-4.55,7.15,7.6,"trim")
    for h in (4.7,10.2,14.45): s.band(*TOWER,h,h+0.42,mat="trim",off=0.24)
    return s

if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Stage-5 fix candidate only; judged rounds/stage-1..3 not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
    print("candidate.gltf == rounds/stage-5.gltf")
