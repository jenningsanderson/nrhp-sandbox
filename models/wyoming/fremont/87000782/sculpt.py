#!/usr/bin/env python3
"""US Post Office and Courthouse--Lander Main, 177 N. Third St. (87000782).
Stage-5 fix round (pending-rejudge) after independent judge mean 3.3 HELD.
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(87000782*, photos 1/3/5 viewed). Identity point-in-footprint named
'Old post office'; footprintProblem for index: wrong-shape -- skewed
outline vs rigidly symmetrical documented plan. Fixes: south windows on
the outline's actual stepped south segments (not the chord that buried
them), south bays + projecting 1961 stair tower made visible, pale
recessed marble panels with grilles up in the frieze, horizontal
first-floor rustication + salient rusticated quoins (flush tone blocks,
not shelves), material separation (granite basement / pale limestone
belts+cornice / terra-cotta modillions / buff brick), deeper cornice.
Local frame u east / v north; origin = footprint ring vertex-mean.
No arguments; writes candidate.gltf == rounds/stage-5.gltf. Manual,
no generic generator, no photo textures, no Overpass."""
FOOTPRINTS=[
 {'gersId': '191239fd-ab70-422d-8770-11887f5ce2ea', 'version': 2, 'outline': [[-108.7310672, 42.8341087], [-108.731271, 42.834154], [-108.7313792, 42.8339021], [-108.7312718, 42.8338772], [-108.7312801, 42.8338587], [-108.7312147, 42.8338438], [-108.7312066, 42.8338633], [-108.7311695, 42.833855], [-108.7311456, 42.8339135], [-108.7311328, 42.8339109], [-108.731106, 42.8339781], [-108.7310763, 42.8340534], [-108.7310893, 42.8340558], [-108.7310672, 42.8341087]]},
]
import math, sys, json, shutil
from pathlib import Path
REF="87000782"; NAME="US Post Office and Courthouse--Lander Main"
GERS="191239fd-ab70-422d-8770-11887f5ce2ea"
ANG=0; EAVE=12.8; TOTAL=14.0
WALL=[0.78,0.66,0.50,1]; ROOF=[0.38,0.36,0.34,1]; ACCENT=[0.30,0.22,0.18,1]; TEXTURE="brick"
ANCHOR=(-108.7311854,42.8339519)
WKB="0103000000010000000e00000069cb14cec92e5bc090e7e912c46a4540d960e124cd2e5bc0eee9ea8ec56a4540613eb4eace2e5bc06ac8d34dbd6a45402c5f3c28cd2e5bc0a670f37cbc6a4540cd6d0c4bcd2e5bc017fec2e1bb6a4540afb6bd38cc2e5bc0767cc564bb6a4540a367c416cc2e5bc0d56a5908bc6a45404a95287bcb2e5bc0944db9c2bb6a45405127ea16cb2e5bc0b11875adbd6a45401b423ae1ca2e5bc093a3a597bd6a454033fad170ca2e5bc0458a5ccbbf6a45405dd83ff4c92e5bc00e0f0643c26a4540277dc62aca2e5bc002052857c26a454069cb14cec92e5bc090e7e912c46a4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
OUT=[(9.65,17.33),(-6.99,22.34),(-15.82,-5.5),(-7.05,-8.26),(-7.73,-10.3),(-2.39,-11.95),
     (-1.73,-9.79),(1.3,-10.71),(3.25,-4.24),(4.29,-4.53),(6.48,2.9),(8.91,11.22),(7.84,11.49)]
FRONT=((4.9,-3.2),(8.75,10.6))            # salient face (on outline edge)
SWING=((1.3,-10.71),(3.25,-4.24)); NWING=((7.84,11.49),(9.65,17.33))
NORTH=((9.65,17.33),(-6.99,22.34)); REAR=((-15.82,-5.5),(-6.99,22.34))
# Actual stepped south segments (stage-3 chord buried the south windows):
S_WEST=((-15.82,-5.5),(-7.05,-8.26))      # south-west bay wall
S_TOWER=((-7.73,-10.3),(-2.39,-11.95))    # 1961 stair-tower south face
S_EAST=((-1.73,-9.79),(1.3,-10.71))       # south-east bay wall
SOUTH_SEGS=[S_WEST,S_TOWER,S_EAST]

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Massing: footprint prism to cornice, parapet, flat roof inset
    s.prism(OUT,0,EAVE,mat="wall",cap="roof")
    s.prism(OUT,EAVE,TOTAL-0.25,mat="wall")
    # Stair tower made legible: flush overlay mass on stepped south step,
    # capped below cornice, distinct vertical striping (see quoins below)
    tower=[(-7.85,-10.05),(-2.30,-11.80),(-1.70,-9.75),(-7.10,-8.20)]
    s.prism(tower,0,12.15,mat="wall",cap="trim")
    # Openings: salient tall arches, pale marble panels, first-floor bays
    for t in (0.18,0.5,0.82):
        s.win(FRONT,t,1.9,6.1,10.9,"arch")
        s.win(FRONT,t,1.7,10.98,11.58,"rect",mat="trim")  # pale marble panel
    for t in (0.18,0.82): s.win(FRONT,t,1.9,1.9,5.1,"arch")
    s.win(FRONT,0.5,1.9,1.15,4.15,"door")
    s.win(FRONT,0.5,1.9,4.2,5.1,"arch")                   # segmental transom
    s.steps(FRONT,0.5,w=4.2,top=1.15,n=6)
    # entry buttresses + rails flanking steps
    for du in (-2.45,2.45):
        u=FRONT[0][0]+(FRONT[1][0]-FRONT[0][0])*0.5+1.15
        v=FRONT[0][1]+(FRONT[1][1]-FRONT[0][1])*0.5+du*0.96
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,1.55,"trim")
        s.box(u-0.40,u+0.40,v-0.40,v+0.40,1.55,1.72,"trim")
    for seg in (SWING,NWING):
        s.win(seg,0.5,1.6,1.9,5.1,"arch"); s.win(seg,0.5,1.6,6.4,9.6,"rect")
        s.win(seg,0.5,1.4,10.0,11.9,"rect")
    for t in (0.22,0.5,0.78):
        s.win(NORTH,t,1.6,6.4,9.6,"rect"); s.win(NORTH,t,1.4,10.0,11.9,"rect")
    s.win(NORTH,0.22,1.7,1.9,5.1,"arch"); s.win(NORTH,0.5,1.7,1.9,5.1,"arch")
    s.win(NORTH,0.82,1.8,1.15,4.4,"door"); s.steps(NORTH,0.82,w=2.6,top=1.15,n=5)
    # SOUTH elevation on actual stepped segments: west bay, tower, east bay
    for seg in (S_WEST,S_EAST):
        s.win(seg,0.5,1.6,1.9,5.1,"arch"); s.win(seg,0.5,1.6,6.4,9.6,"rect")
        s.win(seg,0.5,1.4,10.0,11.9,"rect")
    for h0,h1 in ((1.9,4.6),(6.4,9.6),(10.0,11.9)):       # tower narrow lights
        s.win(S_TOWER,0.5,0.95,h0,h1,"rect")
    s.steps(S_TOWER,0.5,w=2.0,top=0.7,n=4)
    for t in (0.18,0.5,0.82):                              # rear bays
        s.win(REAR,t,1.8,1.9,5.0,"rect")
        for dt in (-0.055,0.055):
            s.win(REAR,t+dt,1.15,6.4,9.6,"rect"); s.win(REAR,t+dt,1.05,10.0,11.7,"rect")
    s.box(-18.6,-15.4,-4.5,5.5,0.0,3.4,"wall")             # rear loading platform
    s.box(-19.0,-15.2,-4.9,5.9,3.4,3.75,"roof")
    s.chimney(-6.0,14.0,13.6,15.0,w=0.9,mat="wall")
    # Materials separation: granite basement (roof tone), limestone belts
    def edge_bands(h0,h1,mat,off):
        for i in range(len(OUT)):
            s.seg(OUT[i],OUT[(i+1)%len(OUT)],h0,h1,mat,off=off)
    edge_bands(0,1.15,"roof",0.05)        # granite-faced basement
    edge_bands(1.15,1.45,"trim",0.09)     # limestone belt
    edge_bands(5.35,5.75,"trim",0.10)     # belt 1st/2nd
    edge_bands(11.82,12.08,"trim",0.10)   # frieze lower belt
    edge_bands(12.32,12.85,"trim",0.38)   # deep projecting limestone cornice
    # horizontal first-floor rustication: thin flush coursing strips
    for seg in [FRONT,SWING,NWING,NORTH,REAR]+SOUTH_SEGS:
        for k in range(6):
            h=1.75+k*0.62
            s.seg(seg[0],seg[1],h,h+0.10,"trim",off=0.085)
    # rusticated salient quoins: flush alternating pale blocks at corners
    for (cu,cv) in ((4.55,-4.35),(8.80,11.05),(-7.75,-10.15),(-2.45,-11.80)):
        for k in range(12):
            h=1.55+k*0.86; w=0.62 if k%2==0 else 0.44
            s.box(cu-w/2,cu+w/2,cv-w/2,cv+w/2,h,h+0.62,"trim")
    # terra-cotta block modillions (accent) + frieze grilles + balustrade
    for seg in [FRONT,NORTH,SWING,NWING]+SOUTH_SEGS:
        a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(4,int(L/0.95))
        for i in range(n):
            t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
            s.box(u-0.15,u+0.15,v-0.15,v+0.15,11.98,12.34,"accent")
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.15,12.10,12.32,"rect")   # wrought-iron grille in frieze
        s.rail(seg,13.52,14.02,n=max(8,int(L/0.8)))
    for t in (0.34,0.66):                  # lamp standards, smaller globes
        u=FRONT[0][0]+(FRONT[1][0]-FRONT[0][0])*t+1.6
        v=FRONT[0][1]+(FRONT[1][1]-FRONT[0][1])*t
        s.column(u,v,0.0,2.6,r=0.08,mat="accent")
        s.win(((u-0.19,v),(u+0.19,v)),0.5,0.38,2.62,3.0,"disc",mat="trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: raised basement + 3 stories, cornice 12.8 m, parapet 14.0 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; point-in-footprint named Old post office, footprint wrong-shape (skewed outline vs symmetrical plan)"}))
    # trim = pale limestone/marble, distinct from buff brick wall
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=[0.92,0.88,0.78,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
