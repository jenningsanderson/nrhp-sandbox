#!/usr/bin/env python3
"""Riverton Railroad Depot, 1st and Main Sts., Riverton (78002827) -- stage-5.
Evidence read/seen: NPS nomination Section 7 + Photos (1976, Mark Junge;
SW, north/west, SE views + interior), fetched to shared Wyoming NPS cache
2026-12-30, contact sheet viewed. 1906-07 one-story frame depot, drop siding,
documented 140 ft x 22'4", steeply gabled asphalt roof, four corbelled brick
ridge chimneys, cross gable midway on west (track) face over rectangular
clerk's-office projection, two shed-roofed bathroom projections on east face,
open wooden porch on south face returning along east, large bracketed
overhangs, 2/2 double-hung windows, four-panel doors with transoms, brick
platform 10 ft wide along west face.
Match: Overture 2026-12-16.0 named 'The Depot' footprint, 44.3 x 14.8 m in
local frame vs documented 42.7 x 6.8 m walls: footprint is too-big, evidently
taking in platform/porch/roof overhangs; walls modelled at documented width
rooted inside it. Local u SW->NE along length (53.3 deg), v NW (west face
positive); origin = footprint ring vertex-mean, never NRHP point.
No arguments; writes candidate.gltf beside itself. No generic generator, no
photo textures, no Mapillary. Stage-3 judge HELD 3.0. Stage 5: eave brackets rebuilt as large pale
TRIANGULAR prisms (both eaves + gable ends, Photo 1/3 profile); four
chimneys taller (to 9.0 m) with two corbel steps + cap; doors split
leaf (to 2.55 m) + legible transom above; pale window casings added;
west platform in wall-brown brick reading distinct from dark base;
RIVERTON sign given placeholder letter strokes; wall inset recorded
explicitly (walls u -19.2..23.5 = 42.7 m, v -3.4..3.4 = 6.8 m inside
outline u -20.0..24.3, v -7.4..7.4; platform to v=6.5 i.e. 3.1 m/10 ft,
east porch to v=-6.8) -- placement still UNVERIFIED, footprint too-big.
East bathroom sheds (2x5 m) and porch-return length are ESTIMATES,
undimensioned in Section 7. Status HELD, stage-5 PENDING-REJUDGE."""
FOOTPRINTS=[{'gersId': '3ed89127-b141-479e-b25c-d345e19e2370', 'version': 1, 'outline': [[-108.3909674, 43.0240502], [-108.3908539, 43.0239889], [-108.3908348, 43.0240078], [-108.3908226, 43.0240012], [-108.3905645, 43.0242564], [-108.3905934, 43.024272], [-108.3905466, 43.0243183], [-108.3906444, 43.0243712], [-108.3908067, 43.0242108], [-108.3908269, 43.0242217], [-108.3908942, 43.0241552], [-108.3908729, 43.0241437], [-108.3909674, 43.0240502]]}]
import math, sys
from pathlib import Path
REF="78002827"; NAME="Riverton Railroad Depot"
GERS="3ed89127-b141-479e-b25c-d345e19e2370"
ANG=53.3; EAVE=3.6; TOTAL=7.4
WALL=[0.32,0.26,0.22,1]; ROOF=[0.25,0.24,0.23,1]; ACCENT=[0.14,0.17,0.20,1]; TEXTURE="clapboard"
ANCHOR=(-108.390769, 43.0241664)
WKB='0103000000010000000d0000005633219c05195bc02b3bb31314834540e68013c003195bc0c77b7a1112834540e008f76f03195bc0a9ec05b0128345406a62cb3c03195bc04a88a87812834540a19e3e02ff185bc0fe5b6ed51a83454024c2757bff185bc0b11a4b581b83454018a42ab7fe185bc0df98afdc1c83454065975e5100195bc06d7b71981e834540b1e31afa02195bc0e11ae956198345406979d44e03195bc040ad58b2198345408d4c1b6904195bc0a1038184178345402299c40f04195bc0c5f30824178345405633219c05195bc02b3bb31314834540'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint uv bbox u -20.0..24.3, v -7.4..7.4; documented walls 42.7x6.8 m
U0,U1,V0,V1=-19.2,23.5,-3.4,3.4  # 42.7x6.8 m documented; inset above   # south..north ends, east..west faces

def tri_bracket(s,u,v_wall,sgn):
    """Large pale triangular eave bracket: vertical leg on wall, top leg
    under the 1.5 m overhang, diagonal hypotenuse (Photos 1/3)."""
    pts=[(v_wall,2.35),(v_wall,3.58),(v_wall+sgn*1.42,3.58)]
    for du in (-0.10,0.10):
        tri=[P(s.T(u+du,v),h) for v,h in pts]
        s.B.g.triangle("trim",*tri)
    for i in range(3):
        v1,h1=pts[i]; v2,h2=pts[(i+1)%3]
        s.B.g.quad("trim",P(s.T(u-0.10,v1),h1),P(s.T(u+0.10,v1),h1),
                   P(s.T(u+0.10,v2),h2),P(s.T(u-0.10,v2),h2))

def gable_bracket(s,v,u_end,sgn):
    """Triangular bracket under a gable-end overhang (u-h plane)."""
    pts=[(u_end,2.55),(u_end,3.58),(u_end+sgn*1.25,3.58)]
    for dv in (-0.10,0.10):
        s.B.g.triangle("trim",*[P(s.T(u,v+dv),h) for u,h in pts])
    for i in range(3):
        u1,h1=pts[i]; u2,h2=pts[(i+1)%3]
        s.B.g.quad("trim",P(s.T(u1,v-0.10),h1),P(s.T(u1,v+0.10),h1),
                   P(s.T(u2,v+0.10),h2),P(s.T(u2,v-0.10),h2))


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Massing: main block, steep gable, cross-gable clerk projection,
    # east shed projections, south/east porch, west brick platform.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=1.5)
    s.walls(-6.0,1.5,V1,5.6,0,3.4,sides="NEW")          # clerk projection, west
    s.roof_gable(-6.0,1.5,V1-0.4,5.6,3.5,5.7,axis="v",over=0.8)
    for a,b in [(-14.5,-9.5),(8.0,13.0)]:               # east bathroom sheds
        s.walls(a,b,-5.6,V0,0,2.7,sides="NES")
        s.roof_shed_u(a,b,-5.6,V0,2.55,3.25,over=0.35)
    s.box(U0-1.3,U0,V0,V1,0,0.35,"trim")                # south porch deck
    s.box(U0-1.3,-8.0,-6.8,V0,0,0.35,"trim")            # east porch return deck
    s.roof_shed_u(U0-1.3,-8.0,-6.8,V0+0.2,2.75,3.55,over=0.3)   # east porch roof
    s.roof_shed_v(U0-1.5,U0+0.2,V0-0.2,V1+0.2,2.75,3.55,over=0.3)  # south porch roof
    s.box(U0,U1,V1,6.5,0,0.32,"wall")                   # west brick platform (10 ft)
    # Openings/features: 2/2 windows, transom doors, chimneys, columns.
    west=((U0,V1),(U1,V1)); east=((U1,V0),(U0,V0))
    for u in (-16.5,-13.0,-9.5,4.5,8.0,11.5,15.0,18.5):
        s.win(west,(u-U0)/(U1-U0),1.05,0.95,3.05,"rect")
    s.win(west,(21.6-U0)/(U1-U0),1.1,0.25,2.55,"door")  # leaf+transom  # north-end west door
    s.win(((-6.0,5.6),(1.5,5.6)),0.5,1.6,0.95,3.05,"rect")  # clerk bay window
    s.win(((-6.0,5.6),(-6.0,V1)),0.5,1.0,0.95,2.9,"rect")
    s.win(((1.5,V1),(1.5,5.6)),0.5,1.0,0.95,2.9,"rect")
    for u in (-5.5,0.0,5.5,16.5,20.0):
        s.win(east,(U1-u)/(U1-U0),1.05,0.95,3.05,"rect")
    s.win(east,(U1-(-11.5))/(U1-U0),1.1,0.25,2.55,"door")  # leaf+transom    # east door to porch
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.25,2.55,"door")  # leaf+transom      # south door
    s.win(((U0,V1),(U0,V0)),0.82,1.0,0.95,3.0,"rect")
    s.win(((U0,V1),(U0,V0)),0.5,0.85,4.6,6.1,"rect")        # south gable window
    s.win(((U1,V0),(U1,V1)),0.5,0.85,4.6,6.1,"rect")        # north gable window
    s.win(((U1,V0),(U1,V1)),0.5,1.05,0.95,3.0,"rect")
    for u in (-14.0,-4.0,6.0,16.0):  # 4 tall corbelled brick ridge chimneys
        s.box(u-0.42,u+0.42,-0.42,0.42,6.2,8.45,"accent")     # stack
        s.box(u-0.55,u+0.55,-0.55,0.55,8.45,8.68,"accent")    # corbel step 1
        s.box(u-0.66,u+0.66,-0.66,0.66,8.68,8.88,"trim")      # corbel step 2/cap
        s.box(u-0.34,u+0.34,-0.34,0.34,8.88,9.05,"accent")    # pot
    for u in (-20.2,-17.0,-14.0,-11.0,-8.4):                 # east porch columns
        s.column(u,-6.55,0.35,2.8,r=0.09)
    for v in (-3.2,-1.1,1.1,3.2):                            # south porch columns
        s.column(U0-1.15,v,0.35,2.8,r=0.09)
    # Large pale TRIANGULAR eave brackets both eaves + gable ends.
    for u in [U0+1.6+i*3.55 for i in range(12)]:
        tri_bracket(s,u,V1,+1); tri_bracket(s,u,V0,-1)
    for v in (-2.4,0.0,2.4):
        gable_bracket(s,v,U0,-1); gable_bracket(s,v,U1,+1)
    # Pale window casings: vertical trim strips flanking west/east windows.
    for u in (-16.5,-13.0,-9.5,4.5,8.0,11.5,15.0,18.5):
        for du in (-0.62,0.55):
            s.box(u+du,u+du+0.07,V1,V1+0.09,0.88,3.12,"trim")
    for u in (-5.5,0.0,5.5,16.5,20.0):
        for du in (-0.62,0.55):
            s.box(u+du,u+du+0.07,V0-0.09,V0,0.88,3.12,"trim")
    s.band(U0,U1,V0,V1,3.32,3.58,mat="trim",off=0.08)            # eave trim
    s.band(U0,U1,V0,V1,0.0,0.42,mat="accent",off=0.06)           # dark base
    s.box(-5.2,0.7,5.62,5.78,3.05,3.55,"trim")                   # RIVERTON sign board
    for i in range(8):  # placeholder letter strokes R-I-V-E-R-T-O-N
        u=-4.85+i*0.68
        s.box(u,u+0.34,5.78,5.84,3.16,3.44,"accent")
    s.box(U0-0.12,U0+0.02,-0.7,0.7,3.75,4.15,"trim")             # south gable trim
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave/ridge photo-estimated from 1976 nomination photos against documented 140x22'4\" plan; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,
        extras={"held":True,"heldReason":"too-big footprint, wall inset recorded but placement unverified; stage-5 pending-rejudge"}))
