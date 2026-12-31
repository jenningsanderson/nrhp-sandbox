#!/usr/bin/env python3
"""Pine Bluffs High School, 7th and Elm Sts. (603 Elm St.), Pine Bluffs
(96000228).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; west front, north/south sides, east rear, entrance
detail, domed gym interior). Classical Revival school (1929-30, Eugene
G. Groves): multicolored brick with cast-stone trim, symmetrical
two-story flat-roofed front (west) section with parapet, slightly
projecting higher central bay capped in wood shingles (orig. red tile)
with cast-stone entry portal incised HIGH SCHOOL, large steel-glazed
window panels on all facades; rear oval-domed gymnasium-auditorium
(concrete/glass dome with skylights) flanked by single-story
classrooms, stage-house at east end, identical north/south elevations
with exit doors in slightly projected bays; 1947/1949 single-story
additions beyond/around the stage loft (similar brick, no stone trim
or parapets, residential-scale windows); tall brick chimney at rear.
Match: top candidate aa8f980d v1 (1897.6 m2, approx 58.2x41.4 m
envelope, dist 9.6 m, OSM) -- single footprint merging the 1929
original with the 1947/49 additions. footprintProblem
merged-with-noncontributing.
Anchor is the footprint ring vertex-mean, never NRHP point.
ANG=0: u east, v north; west front at low u.
No generator, no photo textures, no Mapillary. Stage 3 judged HELD
(mean 3.1, footprint fit 2.5); stage 5 fix below, pending re-judge.
Stage 5: central bay flush with the footprint west edge with the side
bays recessed behind it, taller with a tile/shingle-toned cap and full
cast-stone portal; lower oval-plan auditorium dome (no vertical end
caps) with flush central skylight strip; NE/SE/east additions clipped
to the footprint outline's actual steps, lowered, with residential
windows and no stone trim; warmer brick, brick-toned checker band.
Stages 1-3 reproduce the judged model unchanged."""
FOOTPRINTS=[{'gersId': 'aa8f980d-425f-4f19-9509-c2f23e6ea834', 'version': 1, 'outline': [[-104.0663125, 41.178385], [-104.0665823, 41.1783849], [-104.0665821, 41.1781053], [-104.0663204, 41.1781054], [-104.0663204, 41.1780912], [-104.0661296, 41.1780913], [-104.0661295, 41.1780576], [-104.0660325, 41.1780576], [-104.0660325, 41.1780905], [-104.0658872, 41.1780905], [-104.0658874, 41.1783448], [-104.0660366, 41.1783447], [-104.0660367, 41.1784317], [-104.0661236, 41.1784317], [-104.0661236, 41.1783952], [-104.0663125, 41.1783951], [-104.0663125, 41.178385]]}]
REF="96000228"; NAME='Pine Bluffs High School'
GERS="aa8f980d-425f-4f19-9509-c2f23e6ea834"
WALL=[0.5, 0.31, 0.24, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.24, 0.32, 0.38, 1]
TEXTURE="brick"
ANCHOR=(-104.0661781, 41.1782377)
WKB="0103000000010000001100000039b4c8763e045ac0698cd651d5964440843f68e242045ac0d4ccff50d5964440f07f91e142045ac0445f8b27cc964440b043eb973e045ac0d91e6228cc964440b043eb973e045ac04ada43b1cb9644400b53a5773b045ac0df991ab2cb96444041f339773b045ac0f2666897ca96444048fe60e039045ac0f2666897ca96444048fe60e039045ac0399d64abcb964440674ef27e37045ac0399d64abcb964440fb0dc97f37045ac0b1b49d00d4964440b35593f139045ac01cf5c6ffd39644407db5fef139045ac0eb0896d9d69644409adf7a5e3b045ac0eb0896d9d69644409adf7a5e3b045ac0b6e166a7d596444039b4c8763e045ac0222290a6d596444039b4c8763e045ac0698cd651d5964440"
ANG=0
NOTE='Two-story front eave 8.6 m, central bay 9.9 m + cap, oval auditorium dome top 10.1 m (stage 5), chimney 18.0 m, estimated from photos; stage 3 held 3.1, stage 5 pending re-judge (see README).'

import sys, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Frame offset: build coords were laid out from the closing-vertex-inclusive
# mean; shift so geometry roots on the ring-vertex-mean ANCHOR above.
_T=T; T=lambda u,v,_T=_T: _T(u+-0.66,v+0.96)
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)


EAVE=8.6; TOTAL=18.0
FRONT=(-33.2,-15.0,-15.6,15.3); CENTER=(-34.0,-32.6,-4.2,4.2)
AUD=(-15.0,14.0,-11.0,11.0); NFLANK=(-15.0,5.2,11.0,15.3)
SFLANK=(-15.0,25.0,-17.2,-11.0); NEADD=(5.2,12.5,10.9,20.5)
SEADD=(4.7,12.9,-20.9,-17.2); EAST=(14.0,25.0,-11.0,10.9)
STAGE=(14.0,20.0,-8.0,8.0)
# Stage-5 rects, read off the footprint outline steps in build coords:
# west edge u=-33.21 (central bay face), north flank step v=16.44 to
# u=5.23, NE step (5.23..12.51, ..20.49), east north edge v=10.88,
# SE step (4.73..12.86, -20.87..), south edge v=-17.15/-17.24.
FRONT5=(-32.45,-15.0,-15.6,15.3); CENTER5=(-33.25,-32.4,-4.7,4.7)
NFLANK5=(-15.0,5.23,11.0,16.44); NEADD5=(5.23,12.51,10.88,20.49)
SEADD5=(4.73,12.86,-20.87,-17.24); EAST5=(14.0,25.02,-11.0,10.88)
WALL5=[0.67,0.43,0.31,1]  # warmer multicolored-brick range, stage 5
def prism(s,rect,h,cap="roof"):
    s.prism([(rect[0],rect[2]),(rect[1],rect[2]),(rect[1],rect[3]),(rect[0],rect[3])],0,h,mat="wall",cap=cap)
def dome_h5(u,v):
    # Stage-5 oval-plan dome: elliptical in both axes, springing at
    # 6.5 m on the auditorium walls, top 10.1 m, ends sloping down
    # (no vertical end-cap fan) as in the exterior photos.
    # Paraboloid profile: gentle springing slope like the foam-covered
    # exterior roof in the photos, not the ellipse's vertical tangent.
    return 6.5+3.6*max(0.0,1-(v/11.0)**2)**0.65*max(
        0.0,1-((u+0.5)/14.5)**2)**0.65
def build(stage=5):
    fix=stage>=5
    front,center=(FRONT5,CENTER5) if fix else (FRONT,CENTER)
    nflank,neadd,seadd,east=((NFLANK5,NEADD5,SEADD5,EAST5) if fix
                             else (NFLANK,NEADD,SEADD,EAST))
    s=sculptor(-24.0,0.0)
    # Stage 1 massing: two-story front + central bay, auditorium block
    # with oval dome, single-story flanks, stage loft, additions.
    # Stage 5: side bays recessed behind a taller central bay whose
    # face is flush with the footprint west edge, tile/shingle cap.
    prism(s,front,EAVE); prism(s,center,9.9 if fix else 9.4)
    if fix:
        s.pyramid(-32.85,0.0,1.05,4.95,9.9,10.95,mat="wall")
    else:
        s.pyramid(-33.3,0.0,1.15,4.65,9.4,10.25,mat="roof")
    s.B.c=s.T(0.0,0.0)
    prism(s,AUD,6.5,cap=None)
    if fix:
        # Oval-plan dome on a u/v grid, both windings.
        nu,nv=16,14
        for i in range(nu):
            u0=-14.6+28.2*i/nu; u1=-14.6+28.2*(i+1)/nu
            for j in range(nv):
                v0=-11.0+22.0*j/nv; v1=-11.0+22.0*(j+1)/nv
                s.B.roof_quad("roof",(s.T(u0,v0),dome_h5(u0,v0)),
                              (s.T(u1,v0),dome_h5(u1,v0)),
                              (s.T(u1,v1),dome_h5(u1,v1)),
                              (s.T(u0,v1),dome_h5(u0,v1)))
                s.B.roof_quad("roof",(s.T(u1,v0),dome_h5(u1,v0)),
                              (s.T(u0,v0),dome_h5(u0,v0)),
                              (s.T(u0,v1),dome_h5(u0,v1)),
                              (s.T(u1,v1),dome_h5(u1,v1)))
        # Skirt closing the dome ends down to the auditorium wall
        # top (sloped edge, not the old vertical fan cap).
        for uu in (-14.6,13.6):
            for j in range(nv):
                v0=-11.0+22.0*j/nv; v1=-11.0+22.0*(j+1)/nv
                s.B.roof_quad("wall",(s.T(uu,v0),6.5),(s.T(uu,v1),6.5),
                              (s.T(uu,v1),dome_h5(uu,v1)),
                              (s.T(uu,v0),dome_h5(uu,v0)))
                s.B.roof_quad("wall",(s.T(uu,v1),6.5),(s.T(uu,v0),6.5),
                              (s.T(uu,v0),dome_h5(uu,v0)),
                              (s.T(uu,v1),dome_h5(uu,v1)))
    else:
        # Oval dome: elliptical barrel vault along u, segmented across v.
        n=14
        for i in range(n):
            v0=-11.0+22.0*i/n; v1=-11.0+22.0*(i+1)/n
            h0=6.5+4.8*math.sqrt(max(0.0,1-(v0/11.0)**2))
            h1=6.5+4.8*math.sqrt(max(0.0,1-(v1/11.0)**2))
            s.B.roof_quad("roof",(s.T(-14.6,v0),h0),(s.T(13.6,v0),h0),
                          (s.T(13.6,v1),h1),(s.T(-14.6,v1),h1))
            s.B.roof_quad("roof",(s.T(13.6,v0),h0),(s.T(-14.6,v0),h0),
                          (s.T(-14.6,v1),h1),(s.T(13.6,v1),h1))
        for uu in (-14.6,13.6):  # dome end caps
            for i in range(n):
                v0=-11.0+22.0*i/n; v1=-11.0+22.0*(i+1)/n
                h0=6.5+4.8*math.sqrt(max(0.0,1-(v0/11.0)**2))
                h1=6.5+4.8*math.sqrt(max(0.0,1-(v1/11.0)**2))
                s.B.g.triangle("wall",P(s.T(uu,0.0),6.5),P(s.T(uu,v0),h0),P(s.T(uu,v1),h1))
                s.B.g.triangle("wall",P(s.T(uu,0.0),6.5),P(s.T(uu,v1),h1),P(s.T(uu,v0),h0))
    # Stage 5 additions sit lower than the 1929 flanks (4.2/4.4 vs
    # 4.8 m) so noncontributing fabric reads apart; stage loft stays.
    for rect,h in ((nflank,4.8),(SFLANK,4.8),
                   (neadd,4.2 if fix else 4.8),(seadd,4.2 if fix else 4.8),
                   (east,4.4 if fix else 6.0),(STAGE,8.0)):
        prism(s,rect,h)
    s.chimney(19.0,6.0,5.0,18.0,w=1.7,mat="wall")
    if stage<2: return s
    # Stage 2 openings. West front: large steel panels, central entry.
    s.B.c=s.T(-24.0,0.0)
    for v in (-11.5,-7.6,7.6,11.5):
        for h0,h1 in ((1.0,3.7),(4.7,7.5)):
            win(s,front[0],v,2.9,h0,h1,face="W")
    for v in (-2.6,2.6) if fix else (-2.3,2.3):
        win(s,center[0],v,1.9 if fix else 1.7,4.7,7.5,face="W")
        win(s,center[0],v,1.5 if fix else 1.4,1.2,3.5,face="W")
    win(s,center[0],0.0,1.9,0.25,3.4,"door",face="W")
    su=center[0]-0.2
    s.steps(((su,-1.6),(su,1.6)),0.5,w=2.2,top=0.25,n=2)
    # North/south sides of front section + projected exit bays.
    for v,face in ((15.3,"N"),(-15.6,"S")):
        for u in (-29.5,-24.5,-19.5):
            for h0,h1 in ((1.0,3.7),(4.7,7.5)):
                win(s,u,v,3.0,h0,h1,face=face)
        vv=v+0.45 if face=="N" else v-0.45
        s.box(-17.6,-15.4,min(v,vv),max(v,vv),0,5.2,"wall")
        win(s,-16.5,vv,1.25,0.1,3.0,"door",face=face)
    # Single-story flanks and additions: classroom windows, east doors.
    s.B.c=s.T(0.0,0.0)
    for u in (-12.0,-8.0,-4.0,0.0,3.6):
        win(s,u,nflank[3],2.5,1.2,3.9,face="N")
    if fix:
        # 1929 south flank keeps large steel panels; the east
        # addition stretch of the south wall gets residential units.
        for u in (-12.0,-8.0,-4.0,0.0,8.0):
            win(s,u,-17.2,2.2,1.2,3.7,face="S")
        for u in (16.0,20.0,23.5):
            win(s,u,-17.24,1.15,1.5,3.0,face="S")
    else:
        for u in (-12.0,-8.0,-4.0,0.0,8.0,16.0,20.0,23.5):
            win(s,u,-17.2,2.2,1.2,3.7,face="S")
    for u in (7.0,10.5):
        if fix:  # residential-scale addition windows, no stone trim
            win(s,u,neadd[3],1.15,1.5,3.0,face="N")
            win(s,u,seadd[2],1.15,1.5,3.0,face="S")
        else:
            win(s,u,20.5,2.0,1.2,3.5,face="N")
            win(s,u,-20.9,2.0,1.2,3.5,face="S")
    for v in (-7.0,-2.5,2.5,7.0):
        if fix:
            win(s,east[1],v,1.2,1.5,3.0,face="E")
        else:
            win(s,25.0,v,2.2,1.2,3.9,face="E")
    win(s,east[1] if fix else 25.0,0.0,1.4,0.1,3.0,"door",face="E")
    for v in (-5.0,0.0,5.0):
        win(s,20.0,v,1.6,5.2,7.3,face="E")
    if stage<3: return s
    # Stage 3 materials: cast-stone bands/portal on the 1929 front
    # (absent on additions), checker band, dome skylight strip.
    s.B.c=s.T(-24.0,0.0)
    s.band(*front,0,0.7,mat="trim",off=0.13)
    s.band(*front,8.15,8.6,mat="trim",off=0.17)
    s.band(*front,4.15,4.55,mat="trim",off=0.1)
    if fix:
        # Brick-toned checker band under the central cap, with
        # alternating cast-stone checker squares on the west face.
        s.band(*center,8.9,9.35,mat="wall",off=0.12)
        s.band(*center,9.45,9.9,mat="trim",off=0.14)
        for i in range(11):
            if i%2==0:
                v=-4.4+0.8*i
                s.box(center[0]-0.16,center[0],v,v+0.8,8.9,9.35,"trim")
        # Full cast-stone portal surround at photo proportions:
        # wide pilasters, deep lintel (HIGH SCHOOL, no lettering).
        s.box(-33.62,-33.2,-1.85,-1.2,0.15,4.35,"trim")
        s.box(-33.62,-33.2,1.2,1.85,0.15,4.35,"trim")
        s.box(-33.68,-33.2,-2.05,2.05,3.95,4.65,"trim")
        s.box(-33.55,-33.2,-1.85,1.85,0.0,0.22,"trim")
    else:
        s.band(*CENTER,7.75,8.15,mat="accent",off=0.1)  # checker brick, abstracted
        s.box(-34.35,-33.95,-1.55,-1.15,0.2,3.9,"trim")
        s.box(-34.35,-33.95,1.15,1.55,0.2,3.9,"trim")
        s.box(-34.35,-33.95,-1.7,1.7,3.9,4.45,"trim")  # HIGH SCHOOL lintel, no lettering
    s.B.c=s.T(0.0,0.0)
    if fix:
        # Skylights flush in one central strip, following the dome.
        for u in range(-11,12,3):
            h=dome_h5(u+1.1,0.0)
            s.box(float(u),float(u)+2.2,-1.4,1.4,h-0.04,h+0.05,"accent")
    else:
        for u in range(-10,12,3):
            s.box(float(u),float(u)+2.2,-1.7,1.7,11.18,11.42,"accent")  # skylights
    s.band(*AUD,6.15,6.5,mat="trim",off=0.12)
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    # Stage 3 written under its original "candidate" slug (mesh name)
    # so rounds/stage-3.gltf stays byte-identical to the judged file.
    print(write_model(SPEC,build(3).B.g,HERE/"rounds","candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.move(HERE/"rounds"/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
                      wall_color_from_stage=5,wall_color=WALL5,
                      extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
