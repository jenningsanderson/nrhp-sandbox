#!/usr/bin/env python3
"""Willis House, 621 Winchell Ave, Encampment (01000300).
Evidence read/seen: NPS nomination Section 7 + Photos (fetched to shared
Wyoming NPS cache 2026-12-30; front NW + NE side, front, house+barn,
rear SE, SW side+SE rear from 6th St, log barn). Two-storey modified
American Foursquare, only two-storey masonry residence in Encampment,
formed/molded concrete block (ashlar + brick-like rows, concrete quoins,
egg-and-dart frieze), approx. 36 x 50 ft on concrete-block foundation
with water table; asphalt-shingle roof with large clipped gables front
(NW) and rear (SE), projecting clipped gable NE side, gable-on-hip over
three-sided two-storey bay SW side; flared wide eaves, wainscoted
soffit; NW primary entrance up seven concrete steps to hipped-roof open
porch on three molded concrete posts on a molded balustrade, bay under
porch (large single-light window flanked by double-hung), three-paneled
single-light door; SE rear entry formerly open porch, enclosed c.1930s
pressed tin, door with transom; c.1930s pressed-tin wash shed NE side.
Second contributing building: pre-house log barn NE near alley,
21.5 x 46 ft, hay loft -- NOT modelled (no candidate footprint for it
in the match set), so footprintProblem: one-of-several.
Match scrutinized: unnamed c2a1e199 13.5 m from NRHP point (11.2x9.4 m)
rejected -- too narrow for the documented plan and not the stone house;
named c54787a7 'Willis House' 109.5 m NE (17.1x11.9 m, 204 m2, OSM+ML)
accepted: width 11.9 m vs documented ~36 ft, depth 17.1 m vs 50 ft +
porch, and Mapillary street imagery (creator toebee, CC BY-SA 4.0,
2017) shows the concrete-block clipped-gable house with SW bay at that
footprint on the NE side of the street; the NRHP point is simply offset
SW. Local frame u NE along Winchell frontage, v NW (front v>0);
origin = footprint ring vertex-mean, never NRHP point.
Stages 1-3 judged HELD 3.40 (one-of-several); stage 5 judge fix
pending re-judge: true clipped (jerkinhead) gables front/rear/NE with
flared eaves, faceted three-sided SW bay with gable-on-hip, readable
hipped porch roof, flush quoins, pressed-tin rear porch/wash shed
distinguished in dark tin material. candidate.gltf = rounds/stage-5.gltf
byte-identical; judged stage-1..3 retained untouched. No generic
generator, no photo textures. HELD pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'c54787a7-ecc3-4ed1-b4ea-fe4833f07091', 'version': 2, 'outline': [[-106.7944155, 41.2081914], [-106.7945954, 41.2082638], [-106.7946627, 41.2081691], [-106.7944828, 41.2080967], [-106.7944155, 41.2081914]]}]
import sys
from pathlib import Path
REF="01000300"; NAME="Willis House"
GERS="c54787a7-ecc3-4ed1-b4ea-fe4833f07091"
ANG=62; EAVE=6.4; TOTAL=9.6
WALL=[0.62,0.56,0.48,1]; ROOF=[0.36,0.33,0.30,1]; ACCENT=[0.16,0.18,0.20,1]
TEXTURE="ashlar"
ANCHOR=(-106.7945391, 41.2081802)
WKB="01030000000100000005000000dffb1bb4d7b25ac07b270b04a69a44405523aaa6dab25ac068f86063a89a444078f6f0c0dbb25ac0d544fa48a59a444002cf62ced8b25ac0e873a4e9a29a4440dffb1bb4d7b25ac07b270b04a69a4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Main block inside the 11.9 (u) x 17.1 (v) outline: porch takes the
# NW strip, SW bay projects at the u-negative end.
MAIN=(-5.5,5.5,-8.0,6.2)      # u0,u1,v0 rear SE,v1 front NW
BAY=(-6.35,-5.5,-2.1,2.1)     # three-sided two-storey SW bay (boxed)
PORCH=(-5.5,5.5,6.2,8.5)

def build(stage=5):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.B.c=s.T(0,-0.9)
    # Stage 1 massing: main block, SW bay, clipped-gable (hip-capped)
    # main roof ridge NW-SE, NE projecting gable, porch mass + hip roof,
    # NE wash-shed lean-to.
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],0,EAVE,mat="wall")
    s.prism([(BAY[0],BAY[2]),(BAY[1],BAY[2]),(BAY[1],BAY[3]),(BAY[0],BAY[3])],0,EAVE-0.3,mat="wall")
    s.roof_hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE,TOTAL,2.6,over=0.55)
    s.roof_hip(BAY[0],BAY[1]+0.4,BAY[2],BAY[3],EAVE-0.3,EAVE+1.5,1.4,over=0.35)
    # NE projecting clipped gable (cross gable on u-positive side)
    s.box(4.6,6.1,-1.6,2.4,EAVE-1.6,EAVE+0.9,"wall")
    s.roof_gable(4.6,6.1,-1.6,2.4,EAVE+0.9,TOTAL-0.5,axis="u",over=0.3)
    # Porch: deck, balustrade base, hip roof on posts (posts stage 2)
    s.box(PORCH[0],PORCH[1],PORCH[2],PORCH[3],0,0.85,"trim")
    s.roof_hip(PORCH[0]-0.2,PORCH[1]+0.2,PORCH[2]-0.3,PORCH[3]+0.25,3.55,4.35,1.5,over=0.3)
    # c.1930s wash shed, NE side rear (pressed tin, shed roof)
    s.prism([(5.5,-7.6),(7.3,-7.6),(7.3,-4.4),(5.5,-4.4)],0,2.7,mat="wall")
    s.roof_shed_u(5.5,7.3,-7.6,-4.4,3.15,2.7,over=0.2)
    if stage<2: return s
    # Stage 2 openings/features. Front (NW, v=6.2) under porch: bay
    # window centre-left flanked by double-hung, entry door right.
    s.win(((-0.4,MAIN[3]),(-3.4,MAIN[3])),0.5,2.4,1.15,3.15,"rect")
    for u in (-4.55,0.75):
        s.win(((u+0.45,MAIN[3]),(u-0.45,MAIN[3])),0.5,0.9,1.3,3.05,"rect")
    s.win(((4.35,MAIN[3]),(3.05,MAIN[3])),0.5,1.15,0.85,3.2,"door")
    # Front second storey: three windows in the clipped gable field.
    for u in (-3.3,0.0,3.3):
        s.win(((u+0.5,MAIN[3]),(u-0.5,MAIN[3])),0.5,1.0,4.15,6.0,"rect")
    # Porch posts (three molded concrete) + balustrade rails + steps.
    for u in (-5.15,0.0,5.15):
        s.column(u,8.15,0.85,3.55,r=0.24,mat="trim")
        s.box(u-0.34,u+0.34,7.81,8.49,0.85,1.5,"trim")
    s.rail(((-5.15,8.15),( -0.9,8.15)),0.85,1.65,n=10)
    s.rail(((0.9,8.15),(5.15,8.15)),0.85,1.65,n=10)
    s.steps(((4.9,8.6),(2.5,8.6)),0.5,w=2.2,top=0.85,n=5)
    # SW bay windows both storeys (large centre, smaller flankers).
    for h0,h1 in ((1.25,3.1),(4.2,6.0)):
        s.win(((BAY[0],-1.15),(BAY[0],1.15)),0.5,1.9,h0,h1,"rect")
        s.win(((BAY[0],-2.05),(BAY[0],-1.25)),0.5,0.65,h0+0.15,h1-0.15,"rect")
        s.win(((BAY[0],1.25),(BAY[0],2.05)),0.5,0.65,h0+0.15,h1-0.15,"rect")
    # SW side (u=-5.5) flanking the bay; NE side (u=5.5) windows+door.
    for v in (-5.6,4.3):
        s.win(((MAIN[0],v-0.45),(MAIN[0],v+0.45)),0.5,0.9,1.35,3.05,"rect")
        s.win(((MAIN[0],v-0.45),(MAIN[0],v+0.45)),0.5,0.9,4.2,6.0,"rect")
    for v in (4.3,-3.2):
        s.win(((MAIN[1],v+0.45),(MAIN[1],v-0.45)),0.5,0.9,1.35,3.05,"rect")
        s.win(((MAIN[1],v+0.45),(MAIN[1],v-0.45)),0.5,0.9,4.2,6.0,"rect")
    s.win(((MAIN[1],0.85),(MAIN[1],-0.05)),0.5,0.8,5.6,7.3,"rect")  # NE gable
    # Rear (SE, v=-8.0): enclosed porch door with transom right,
    # windows left/centre both storeys (rear photo).
    s.win(((2.6,MAIN[2]),(3.9,MAIN[2])),0.5,1.1,0.55,2.95,"door")
    for u in (-3.6,-0.6):
        s.win(((u-0.5,MAIN[2]),(u+0.5,MAIN[2])),0.5,1.0,1.35,3.05,"rect")
    for u in (-3.6,0.4,3.6):
        s.win(((u-0.5,MAIN[2]),(u+0.5,MAIN[2])),0.5,1.0,4.2,6.0,"rect")
    # Basement hopper windows (boarded) low on NE/SW sides.
    for v in (-5.5,0.5,4.8):
        s.win(((MAIN[1],v+0.4),(MAIN[1],v-0.4)),0.5,0.8,0.25,0.75,"rect")
    s.chimney(1.8,-4.6,8.2,10.15,w=0.75,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: water table, frieze band under the
    # flared eaves, corner quoins, porch entablature, foundation band.
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0.75,1.05,mat="trim",off=0.14)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE-0.62,EAVE-0.12,mat="trim",off=0.2)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0,0.75,mat="trim",off=0.08)
    s.band(BAY[0],BAY[1],BAY[2],BAY[3],0.75,1.05,mat="trim",off=0.12)
    s.band(BAY[0],BAY[1],BAY[2],BAY[3],3.35,3.62,mat="trim",off=0.12)
    for u in (MAIN[0],MAIN[1]):
        for v in (MAIN[2],MAIN[3]):
            for k in range(6):
                hh=1.1+k*0.88; wdt=0.42 if k%2 else 0.3
                s.box(u-wdt,u+wdt,v-0.3,v+0.3,hh,hh+0.5,"trim")
    s.box(PORCH[0]-0.25,PORCH[1]+0.25,PORCH[3]-0.15,PORCH[3]+0.3,3.25,3.58,"trim")
    s.brackets(((5.3,8.55),(-5.3,8.55)),3.25,n=12)
    return s

def build5():
    # Stage 5 judge fix (HELD 3.40): clipped gables, faceted bay,
    # hipped porch, flush quoins, pressed tin distinguished.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.B.c=s.T(0,-0.9)
    def Q(mat,pts):
        s.B.g.quad(mat,*[P(s.T(u,v),h) for u,v,h in pts],u=3,v=2)
    def TRI(mat,pts):
        s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    def FAN(mat,pts):
        for i in range(1,len(pts)-1): TRI(mat,[pts[0],pts[i],pts[i+1]])
    # Main block + faceted three-sided SW bay (judge fix 1)
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],0,EAVE,mat="wall")
    bay=[(-5.5,-2.45),(-6.25,-1.35),(-6.25,1.35),(-5.5,2.45)]
    s.prism(bay,0,EAVE-0.3,mat="wall")
    # True clipped gables front (NW) and rear (SE): vertical gable
    # fields (trapezoids) at v=6.2 / v=-8.0, shoulders at u=+-2.6,
    # h=8.16 on the side-slope plane, clip planes up to ridge ends
    # (0,4.2,9.6) / (0,-5.8,9.6); side slopes with flared eave tier
    # (break at u=+-5.55,h=6.55 flaring to u=+-6.2,h=6.12).
    for v,sgn in ((MAIN[3]+0.04,1),(MAIN[2]-0.04,-1)):
        # gable field down to flare tips (2nd-storey windows sit in it)
        FAN("wall",[(5.5,v,5.85),(-5.5,v,5.85),(-2.6,v,8.16),(2.6,v,8.16)] if sgn>0
            else [(-5.5,v,5.85),(5.5,v,5.85),(2.6,v,8.16),(-2.6,v,8.16)])
        for s2 in (1,-1):  # barge trim along gable diagonals
            Q("trim",[(s2*2.62,v,8.18),(s2*5.55,v,5.82),(s2*5.32,v,5.82),(s2*2.42,v,8.18)] if sgn>0 else [(s2*5.55,v,5.82),(s2*2.62,v,8.18),(s2*2.42,v,8.18),(s2*5.32,v,5.82)])
        rv=4.2 if sgn>0 else -5.8
        TRI("roof",[(2.6,v,8.16),(-2.6,v,8.16),(0,rv,TOTAL)] if sgn>0
            else [(-2.6,v,8.16),(2.6,v,8.16),(0,rv,TOTAL)])
    for sgn in (1,-1):  # NE / SW side slopes, flared eaves
        e=[(sgn*6.2,-8.35,6.12),(sgn*6.2,6.55,6.12)]
        b=[(sgn*5.55,-8.0,6.55),(sgn*5.55,6.2,6.55)]
        upper=[b[0],b[1],(sgn*2.6,6.2,8.16),(0,4.2,TOTAL),(0,-5.8,TOTAL),(sgn*2.6,-8.0,8.16)]
        FAN("roof",upper if sgn>0 else upper[::-1])
        Q("roof",[e[0],e[1],b[1],b[0]] if sgn>0 else [e[1],e[0],b[0],b[1]])
        # eave fascia trim under the flare
        s.seg((sgn*6.2,-8.3),(sgn*6.2,6.5),5.92,6.12,"trim",off=0.02)
    # NE projecting clipped gable: box + trapezoid gable field at
    # u=6.1, clip plane to ridge end (5.15,0.4,9.0), flared slopes.
    s.box(4.6,6.1,-1.6,2.4,EAVE-1.6,7.3,"wall")
    FAN("wall",[(6.1,-1.6,7.3),(6.1,2.4,7.3),(6.1,1.25,8.32),(6.1,-0.45,8.32)])
    TRI("roof",[(6.1,-0.45,8.32),(6.1,1.25,8.32),(5.15,0.4,9.0)])
    for sgn,ve,vb in ((1,2.75,2.55),(-1,-1.95,-1.75)):
        pts=[(4.35,ve,7.12),(6.45,ve,7.12),(6.1,vb,7.42),(6.1,0.4+sgn*0.85,8.32),(5.15,0.4,9.0),(4.35,0.4,9.0)]
        FAN("roof",pts if sgn>0 else pts[::-1])
    # Gable-on-hip over faceted SW bay: clipped gable field on the
    # SW facet, hip/slope planes back to ridge (-5.2,0,7.55)-(-4.3,0,7.55)
    FAN("wall",[(-6.25,1.35,6.1),(-6.25,-1.35,6.1),(-6.25,-0.5,6.95),(-6.25,0.5,6.95)])
    TRI("roof",[(-6.25,0.5,6.95),(-6.25,-0.5,6.95),(-5.2,0,7.55)])
    for sgn in (1,-1):
        pts=[(-5.35,sgn*2.75,5.95),(-6.55,sgn*1.6,5.95),(-6.25,sgn*0.5,6.95),(-5.2,0,7.55),(-4.3,0,7.55)]
        FAN("roof",pts if sgn>0 else pts[::-1])
    # Porch: deck + readable hipped roof (steeper, shorter ridge,
    # judge fix 2) on three molded posts (stage-5 openings below)
    s.box(PORCH[0],PORCH[1],PORCH[2],PORCH[3],0,0.85,"trim")
    s.roof_hip(PORCH[0]-0.25,PORCH[1]+0.25,PORCH[2]-0.35,PORCH[3]+0.3,3.5,4.85,2.6,over=0.3)
    # Pressed-tin rear-porch enclosure (SE) + NE wash shed, dark tin
    # material with vertical ribs (judge fix 3); log barn NOT modelled
    s.prism([(1.8,-8.95),(4.7,-8.95),(4.7,-8.0),(1.8,-8.0)],0,2.95,mat="accent")
    s.roof_shed_v(1.8,4.7,-8.95,-8.0,2.95,3.35,over=0.18)
    for u in (2.15,2.65,3.15,3.65,4.15):
        s.box(u-0.035,u+0.035,-9.02,-8.93,0.1,2.9,"trim")
    s.prism([(5.5,-7.6),(7.3,-7.6),(7.3,-4.4),(5.5,-4.4)],0,2.7,mat="accent")
    s.roof_shed_u(5.5,7.3,-7.6,-4.4,3.15,2.7,over=0.2)
    for v in (-7.15,-6.55,-5.95,-5.35,-4.75):
        s.box(7.28,7.37,v-0.035,v+0.035,0.1,2.65,"trim")
    # Openings: front under porch as judged; front second storey
    # tall pair flanking small wide centre window (front photo)
    s.win(((-0.4,MAIN[3]),(-3.4,MAIN[3])),0.5,2.4,1.15,3.15,"rect")
    for u in (-4.55,0.75):
        s.win(((u+0.45,MAIN[3]),(u-0.45,MAIN[3])),0.5,0.9,1.3,3.05,"rect")
    s.win(((4.35,MAIN[3]),(3.05,MAIN[3])),0.5,1.15,0.85,3.2,"door")
    for u in (-3.3,3.3):
        s.win(((u+0.5,MAIN[3]),(u-0.5,MAIN[3])),0.5,1.0,4.15,6.05,"rect")
    s.win(((0.65,MAIN[3]),(-0.65,MAIN[3])),0.5,1.25,5.05,5.95,"rect")
    for u in (-5.15,0.0,5.15):  # three molded posts, smaller pedestals
        s.column(u,8.15,0.85,3.5,r=0.22,mat="trim")
        s.box(u-0.27,u+0.27,7.88,8.42,0.85,1.42,"trim")
    s.rail(((-5.15,8.15),(-0.9,8.15)),0.85,1.65,n=10)
    s.rail(((0.9,8.15),(5.15,8.15)),0.85,1.65,n=10)
    s.steps(((4.9,8.6),(2.5,8.6)),0.5,w=2.2,top=0.85,n=5)
    # Faceted SW bay windows both storeys: large centre facet,
    # smaller windows on the two angled facets
    for h0,h1 in ((1.25,3.1),(4.2,6.0)):
        s.win(((-6.25,-1.0),(-6.25,1.0)),0.5,1.7,h0,h1,"rect")
        s.win(((-5.72,-2.12),(-6.03,-1.68)),0.5,0.55,h0+0.15,h1-0.15,"rect")
        s.win(((-6.03,1.68),(-5.72,2.12)),0.5,0.55,h0+0.15,h1-0.15,"rect")
    for v in (-5.6,4.3):
        s.win(((MAIN[0],v-0.45),(MAIN[0],v+0.45)),0.5,0.9,1.35,3.05,"rect")
        s.win(((MAIN[0],v-0.45),(MAIN[0],v+0.45)),0.5,0.9,4.2,6.0,"rect")
    for v in (4.3,-3.2):
        s.win(((MAIN[1],v+0.45),(MAIN[1],v-0.45)),0.5,0.9,1.35,3.05,"rect")
        s.win(((MAIN[1],v+0.45),(MAIN[1],v-0.45)),0.5,0.9,4.2,6.0,"rect")
    s.win(((6.1,0.82),(6.1,-0.02)),0.5,0.78,5.7,7.25,"rect")  # NE gable
    # Rear: tin-enclosure door with transom, windows as judged
    s.win(((2.65,-8.95),(3.85,-8.95)),0.5,1.05,0.35,2.55,"door")
    for u in (-3.6,-0.6):
        s.win(((u-0.5,MAIN[2]),(u+0.5,MAIN[2])),0.5,1.0,1.35,3.05,"rect")
    for u in (-3.6,0.4,3.6):
        s.win(((u-0.5,MAIN[2]),(u+0.5,MAIN[2])),0.5,1.0,4.2,6.0,"rect")
    for v in (-5.5,0.5,4.8):
        s.win(((MAIN[1],v+0.4),(MAIN[1],v-0.4)),0.5,0.8,0.25,0.75,"rect")
    s.chimney(1.8,-4.6,8.2,10.15,w=0.75,mat="wall")
    # Materials/refinement: water table, frieze, foundation, bay
    # bands, FLUSH molded quoins (judge fix 2), porch entablature
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0.75,1.05,mat="trim",off=0.12)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE-0.55,EAVE-0.1,mat="trim",off=0.16)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0,0.75,mat="trim",off=0.07)
    for i in range(4):
        a,b=bay[i],bay[(i+1)%4]
        s.seg(a,b,0.75,1.05,"trim",off=0.1); s.seg(a,b,3.35,3.6,"trim",off=0.1)
    for u in (MAIN[0],MAIN[1]):
        for v in (MAIN[2],MAIN[3]):
            for k in range(6):
                hh=1.12+k*0.87; wdt=0.3 if k%2 else 0.21
                s.box(u-wdt,u+wdt,v-0.2,v+0.2,hh,hh+0.46,"trim")
    s.box(PORCH[0]-0.25,PORCH[1]+0.25,PORCH[3]-0.12,PORCH[3]+0.32,3.22,3.52,"trim")
    s.brackets(((5.3,8.55),(-5.3,8.55)),3.22,n=12)
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-storey concrete-block Foursquare; eave 6.4 m, clipped-gable ridge 9.6 m estimated from photos (footprint height 4.70 m is ML eave-biased, not used); log barn unmodelled, one-of-several (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage 5 judge fix: true clipped gables front/rear/NE, faceted SW bay, hipped porch; eave 6.4 m ridge 9.6 m; log barn unmodelled, one-of-several (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
