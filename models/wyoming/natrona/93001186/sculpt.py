#!/usr/bin/env python3
"""Consolidated Royalty Building, 137-141 S. Center St., Casper (93001186).
Evidence read/seen: NPS nomination Section 7 + Photos (1989/1993 Collier:
west front with new windows, front+south side, front+north side, south side
light courts), shared Wyoming NPS cache 2026-12-30. 1917-18 Garbutt &
Weidner five-story brick commercial/early-skyscraper, double-H plan with
two recessed light courts each on north and south sides, red brick facade
(west, Center St), lighter brick elsewhere, concrete post-and-beam sides/
back. Ground altered: artificial-stone infill, three non-original entries,
modern metal canopy, secondary terra cotta cornice above. Upper facade
windows three sets of three with a single between triples (11/floor),
anodized replacements 1990, plain brick surrounds, recessed-brick spandrels
below floors 3-5, white/green terra cotta at elaborate projecting cornice
(dentil + egg-and-dart) topped by terra cotta screen; flat roof, HVAC.
North partly obscured by 2-story neighbour; circular metal fire-escape
stairs middle of back (east). FOOTPRINT wrong-shape: named rectangle
39.6x17.5 m is solid, light courts not cut; H-plan modelled inside the
envelope, court depth photo-estimated. Anchor = ring vertex-mean.
Stage 3 HELD (judge mean 3.40, footprint 3.0): stage 5 fix = pierced
terra cotta screen (rails + posts, open gaps, not a solid band),
recessed-brick spandrels (wall material, not near-black accent),
smaller/lighter rooftop HVAC, thinner grey canopy, and lighter
side/back/court brick differentiated from the red west facade (roof
bucket recoloured light brick/gravel tone and overlaid on non-facade
walls). Court evidence: envelope 39.6x17.5 m is footprint-exact; courts
9.0 m long (u) x 6.55 m deep each side, 4.4 m spine, photo-estimated
from the south light-court photo -- no court dimensions in the
nomination summary, so court geometry stays provisional (wrong-shape).
No arguments; candidate = rounds/stage-5. No generator/textures.
PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '19ae4323-ff6c-4fcd-85a4-fcddbf32ce01', 'version': 1, 'outline': [[-106.3245559, 42.8494201], [-106.3250413, 42.8494196], [-106.3250411, 42.8492614], [-106.3245556, 42.8492618], [-106.3245559, 42.8494201]]},
]
REF="93001186"; NAME="Consolidated Royalty Building"
GERS="19ae4323-ff6c-4fcd-85a4-fcddbf32ce01"
ANG=0; EAVE=17.6; TOTAL=18.5
WALL=[0.46,0.27,0.2,1]     # red brick, west facade
ROOF=[0.62,0.46,0.35,1]    # stage 5: lighter side/back brick (also flat-roof gravel tone)
ACCENT=[0.15,0.17,0.2,1]; TEXTURE="brick"
ANCHOR=(-106.324798475,42.849340725)
WKB="01030000000100000005000000530e1c86c5945ac054083fccb96c45405b56067acd945ac06b4a0dc8b96c4540c7962f79cd945ac0aa60f998b46c4540f4eed984c5945ac0fd5e549cb46c4540530e1c86c5945ac054083fccb96c4540"
HELD="stage 3 HELD mean 3.40 footprint 3.0; stage 5 pierced screen + brick spandrels + smaller HVAC + lighter side brick; wrong-shape solid rectangle vs double-H, court geometry photo-estimated provisional; pending-rejudge"
NOTE="Heights photo-estimated: 5 stories, cornice 17.6 m, terra cotta screen 18.5 m."

import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

X0,X1,Y0,Y1=-19.8,19.8,-8.75,8.75  # u east (depth), v north; west facade X0
BARS=[(X0,-13.0),(-4.0,2.0),(11.0,X1)]   # cross bars of double-H
SPINE=2.2                                 # central spine half-width
WEST=((X0,Y1),(X0,Y0)); EAST=((X1,Y0),(X1,Y1))
def t(u,a,b): return (u-a)/(b-a)
FLOORS=[(5.0,7.3),(8.4,10.7),(11.8,14.1),(15.0,17.0)]  # floors 2-5 window bands
def build(stage=5):  # stage 4 was the judge gate (no geometry)
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: double-H (3 cross bars + central spine), flat roof.
    for a,b in BARS: s.walls(a,b,Y0,Y1,0,EAVE)
    s.walls(-13.0,11.0,-SPINE,SPINE,0,EAVE,sides="NS")
    for a,b in BARS: s.box(a+0.3,b-0.3,Y0+0.3,Y1-0.3,EAVE-0.1,EAVE+0.25,"roof")
    s.box(-12.7,10.7,-SPINE+0.3,SPINE-0.3,EAVE-0.1,EAVE+0.25,"roof")
    if stage<2: return s
    # Stage 2 openings. West facade upper: triple-single-triple-single-triple.
    ys=[-6.75,-5.6,-4.45,-2.8,-1.15,0,1.15,2.8,4.45,5.6,6.75]
    for h0,h1 in FLOORS:
        for y in ys: s.win(WEST,t(y,Y1,Y0),0.85,h0,h1,"rect")
    # West ground: 3 entries + storefronts.
    for y in (-5.6,0,5.6): s.win(WEST,t(y,Y1,Y0),1.5,0.1,3.2,"door")
    for y in (-2.8,2.8): s.win(WEST,t(y,Y1,Y0),2.6,0.45,3.2,"rect")
    # North/south bar ends + court walls: original DH rows.
    for side_y,seg_dir in ((Y1,1),(Y0,-1)):
        for a,b in BARS:
            seg=((a,side_y),(b,side_y)) if seg_dir<0 else ((b,side_y),(a,side_y))
            for h0,h1 in FLOORS:
                for f in (0.28,0.5,0.72): s.win(seg,f,0.85,h0,h1,"rect")
    for cx0,cx1 in ((-13.0,-4.0),(2.0,11.0)):       # light-court spine walls
        for sy in (SPINE,-SPINE):
            seg=((cx0,sy),(cx1,sy)) if sy<0 else ((cx1,sy),(cx0,sy))
            for h0,h1 in FLOORS:
                for f in (0.25,0.5,0.75): s.win(seg,f,0.85,h0,h1,"rect")
    for h0,h1 in FLOORS:                            # east back
        for y in (-6.0,-3.0,3.0,6.0): s.win(EAST,t(y,Y0,Y1),0.9,h0,h1,"rect")
    s.win(EAST,0.5,1.1,0.1,2.9,"door")
    # Circular fire-escape stairs, middle of east back: stacked landings.
    if stage>=5:  # open landings + posts/rails, not a solid black tower
        for i in range(5):
            h=2.6+i*3.4
            s.box(X1+0.15,X1+1.7,-0.95,0.95,h,h+0.12,"accent")
            s.box(X1+1.58,X1+1.7,-0.95,0.95,h+0.85,h+0.95,"accent")
            for v in (-0.95,0.0,0.95):
                s.box(X1+1.58,X1+1.7,v-0.05,v+0.05,h,h+0.95,"accent")
        for v in (-0.95,0.95):
            s.box(X1+1.58,X1+1.7,v-0.06,v+0.06,0,16.4,"accent")
    else:
        for i in range(5):
            s.box(X1+0.15,X1+1.9,-1.0,1.0,2.6+i*3.4,2.75+i*3.4,"accent")
        s.box(X1+1.75,X1+1.9,-1.0,1.0,0,16.4,"accent")
    if stage<3: return s
    # Stage 3 materials: canopy, secondary + main cornice, terra cotta screen,
    # spandrels, artificial-stone ground infill, HVAC.
    if stage>=5:  # thinner, shallower, grey metal canopy
        s.box(X0-1.6,X0,Y0+0.4,Y1-0.4,3.58,3.7,"accent")
    else:
        s.box(X0-2.0,X0,Y0+0.4,Y1-0.4,3.55,3.8,"accent")      # modern metal canopy
    s.band(X0,X0+0.1,Y0,Y1,4.15,4.6,mat="trim",off=0.16)      # secondary cornice (west)
    s.seg((X0,Y1),(X0,Y0),4.15,4.6,"trim",off=0.16)
    for a,b in BARS: s.band(a,b,Y0,Y1,16.95,EAVE,mat="trim",off=0.22)  # main cornice
    s.band(-13.0,11.0,-SPINE,SPINE,16.95,EAVE,mat="trim",off=0.15)
    s.brackets(WEST,16.95,n=14)                               # dentil/egg-dart approx
    if stage>=5:
        # Pierced terra cotta screen: bottom/top rails + posts with open
        # gaps around each bar and along the spine court edges.
        def screen_run(p,q):
            L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(2,int(L/1.15))
            s.seg(p,q,EAVE,EAVE+0.18,"trim",off=0.06)
            s.seg(p,q,TOTAL-0.18,TOTAL,"trim",off=0.06)
            for i in range(n+1):
                u=p[0]+(q[0]-p[0])*i/n; v=p[1]+(q[1]-p[1])*i/n
                s.box(u-0.09,u+0.09,v-0.09,v+0.09,EAVE+0.18,TOTAL-0.18,"trim")
        for a,b in BARS:
            screen_run((a,Y1),(b,Y1)); screen_run((b,Y0),(a,Y0))
            screen_run((b,Y0),(b,Y1)); screen_run((a,Y1),(a,Y0))
        screen_run((-13.0,SPINE),(11.0,SPINE)); screen_run((11.0,-SPINE),(-13.0,-SPINE))
        # Lighter brick on sides/back/courts (roof bucket), west facade red.
        for a,b in BARS:
            s.seg((a,Y1),(b,Y1),0,16.95,"roof",off=0.03)      # north ends
            s.seg((b,Y0),(a,Y0),0,16.95,"roof",off=0.03)      # south ends
        s.seg((X1,Y0),(X1,Y1),0,16.95,"roof",off=0.03)        # east back
        for cx0,cx1 in ((-13.0,-4.0),(2.0,11.0)):             # court spine walls
            # shift manually: centroid-based outward() flips on court faces
            s.seg((cx0,SPINE+0.09),(cx1,SPINE+0.09),0,16.95,"roof",off=0)
            s.seg((cx1,-SPINE-0.09),(cx0,-SPINE-0.09),0,16.95,"roof",off=0)
        for u,sgn in ((-13.0,1),(-4.0,-1),(2.0,1),(11.0,-1)): # court bar sides
            for v0,v1 in ((SPINE,Y1),(Y0,-SPINE)):
                uu=u+sgn*0.09  # manual shift, centroid outward() flips here
                seg=((uu,v0),(uu,v1)) if sgn>0 else ((uu,v1),(uu,v0))
                s.seg(seg[0],seg[1],0,16.95,"roof",off=0)
    else:
        for a,b in BARS:                                      # terra cotta screen crest
            s.band(a,b,Y0,Y1,EAVE,TOTAL,mat="trim",off=0.06)
    for y in ys:                                              # spandrels floors 3-5
        for h0,h1 in FLOORS[1:]:
            if stage>=5:  # recessed brick panel, near-flush with facade
                s.box(X0-0.045,X0-0.01,y-0.42,y+0.42,h0-0.85,h0-0.15,"wall")
            else:
                s.box(X0-0.1,X0-0.03,y-0.42,y+0.42,h0-0.85,h0-0.15,"accent")
    s.box(X0-0.09,X0-0.02,Y0+0.5,Y1-0.5,3.25,4.1,"trim")      # artificial stone/clerestory infill
    if stage>=5:  # smaller, lighter (trim/grey) rooftop HVAC
        s.box(-15.5,-12.5,-1.8,1.2,EAVE+0.25,EAVE+0.95,"trim")
        s.box(13,16,-1.5,1.5,EAVE+0.25,EAVE+0.85,"trim")
        s.box(-1.5,1.5,-1.1,1.1,EAVE+0.25,EAVE+0.75,"trim")
    else:
        s.box(-16,-11,-3,2,EAVE+0.25,EAVE+1.5,"accent")       # rooftop HVAC
        s.box(12,17,-2.5,2.5,EAVE+0.25,EAVE+1.3,"accent")
        s.box(-2,3,-1.6,1.6,EAVE+0.25,EAVE+1.1,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"stage":5,"status":"pending-rejudge","held":True,"heldReason":HELD}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
