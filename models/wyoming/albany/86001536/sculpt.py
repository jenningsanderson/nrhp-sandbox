#!/usr/bin/env python3
"""Old Main, University of Wyoming campus, Ninth St and Ivinson Ave,
Laramie (86001536).
Evidence read/seen: NPS nomination Section 7 + continuation sheets +
Photos fetched to shared Wyoming NPS cache 2026-12-30 (west front and
north side looking SE, west facade looking NE, south and north facades,
east rear facade, fire escape). Massive 2-1/2 story (four-story with
high basement) rock-faced buff/reddish sandstone building, 168 ft wide
x 63 ft high, Palladian plan: square central block, rectangular hyphens
attached north and south, rectangular wings attached beyond each hyphen,
bilaterally symmetrical; three-story central pavilion projecting beyond
the main block on the west front with round-arch main entry, keystone
and voussoirs, medallions, large upper window with paired pilasters
(original octagonal tower/spire removed 1916 -- NOT modelled, as the
nomination-era building lacks it); recessed/advanced facade planes,
stepped intersecting arches over the filled-in hyphen secondary
entries, Tudor arches uniting second-story window groups, turquoise
metal casement windows in original openings, continuous dressed-stone
sill/lintel bands, beveled watertable, prominent bracketed metal
cornice, mansard roof (brown asphalt shingles) over main block with
intersecting hips over hyphens and wings, pinnacled gables and dormers
in the half story, chimneys.
Match: top candidate 6b1d12fe v2 named "Old Main" (OSM+Microsoft ML,
839.3 m2, height 13.43 m, score 61.7, polygon-overlap 1.00,
name-sim 1.00); bbox 23.1x48.1 m vs documented 51.2 m width.
footprintProblem: none. Local frame u north along the west front /
v west (front v>0, rear east v<0), symmetry axis u=2.4; origin =
footprint ring vertex-mean, never NRHP point.
Stage 5 (2026-12-30 judge fix round, HELD 3.30): true bell mansard
over the central block, steeper intersecting hips over hyphens/wings,
larger pinnacled front+end gables and half-story dormers both slopes,
central cone finial REMOVED (1916-removed tower/spire still NOT
modelled), stone coursing/watertable/cornice brackets/quoins,
desaturated turquoise casements, Tudor-arch group bands, pavilion
voussoirs/inscribed panel, rear depth extended toward the outline
and a rear fire escape added. Modelled width stays 48.0 m = outline
48.1 m, inset from the documented 51.2 m (recorded, not stretched).
No arguments; writes rounds/stage-1..3.gltf (unchanged) and
candidate.gltf (= rounds/stage-5.gltf, byte-identical copy). No
generic generator, no photo textures, no Mapillary. Pending
re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '6b1d12fe-9c07-46f9-b3f4-450ee8812973', 'version': 2, 'outline': [[-105.584034, 41.3125714], [-105.5840362, 41.3125444], [-105.5840225, 41.3125256], [-105.5840381, 41.3125082], [-105.5840404, 41.3124772], [-105.5840042, 41.3124757], [-105.5840071, 41.3124363], [-105.5840469, 41.3124379], [-105.5840506, 41.3123885], [-105.5840823, 41.3123898], [-105.5840863, 41.3123358], [-105.5840549, 41.3123345], [-105.5840586, 41.3122841], [-105.5840242, 41.3122827], [-105.5840262, 41.3122551], [-105.5840532, 41.3122563], [-105.5840542, 41.3122437], [-105.5840623, 41.3122441], [-105.5840639, 41.3122225], [-105.5840507, 41.3121943], [-105.5840683, 41.3121721], [-105.5840705, 41.312145], [-105.5838856, 41.3121364], [-105.5838827, 41.3121718], [-105.5838655, 41.312171], [-105.583864, 41.3121895], [-105.583885, 41.3121905], [-105.5838834, 41.3122106], [-105.583845, 41.3122088], [-105.5838403, 41.3122651], [-105.583823, 41.3122643], [-105.5838097, 41.3124256], [-105.5838298, 41.3124265], [-105.5838234, 41.3125038], [-105.5838576, 41.3125054], [-105.5838528, 41.3125629], [-105.584034, 41.3125714]]}]
import sys
from pathlib import Path
REF="86001536"; NAME="Old Main"
GERS="6b1d12fe-9c07-46f9-b3f4-450ee8812973"
ANG=90; EAVE=13.5; TOTAL=19.2
WALL=[0.74,0.62,0.47,1]; ROOF=[0.45,0.38,0.32,1]; ACCENT=[0.28,0.48,0.48,1]
TEXTURE="stone"
ANCHOR=(-105.5839718, 41.3123322)
WKB="01030000000100000025000000227024d060655ac01d55f25602a8444087ab5ed960655ac02346747401a844403468e89f60655ac0d694bfd600a844408dc756e160655ac0ad5dc94400a84440bd62fcea60655ac0715fbd40ffa7444081ee265360655ac0b9252834ffa744406fc8505f60655ac0a84aa5e9fda7444022b53f0661655ac0f54311f7fda74440638dc41561655ac0c092ab58fca744400a2bba9a61655ac04f4d9363fca74440aa2281ab61655ac05c2f979efaa7444063a4cd2761655ac0cd74af93faa74440a57c523761655ac0c847e6ecf8a74440a5c409a760655ac0a4cd27e1f8a7444075406daf60655ac02e41a1f9f7a74440f247ac2061655ac0283cb203f8a74440da05de2461655ac0e7f0ff99f7a74440e654d74661655ac03aef5a9df7a744408d518d4d61655ac0a54929e8f6a744402eed2f1661655ac0b23f9afbf5a7444057c8016061655ac0a01c6041f5a74440bc033c6961655ac0124e0b5ef4a74440be26b5615e655ac012f2e615f4a74440d04c8b555e655ac0e2dddb3ef5a74440d0f0660d5e655ac03be12538f5a74440f4531c075e655ac0ca5356d3f5a74440ffe7305f5e655ac09acfb9dbf5a7444059eb7a585e655ac0763b5684f6a74440b83b6bb75d655ac0ffc23c75f6a744408fa5b4a35d655ac05117844df8a74440c4e9245b5d655ac0ab1ace46f8a744409b255c235d655ac07237e38ffda74440895baa775d655ac0aef36f97fda74440ee68d25c5d655ac01870e01f00a84440596144ec5d655ac065694c2d00a84440656b22d85d655ac0b2b8a40f02a84440227024d060655ac01d55f25602a84440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
C=2.4  # symmetry axis in u
# (u0,u1,v0=rear,v1=front) blocks: central, hyphens recessed, wings.
CENT=(C-8,C+8,-11.0,7.0)
HYPH=[(C-14,C-8,-9.0,4.5),(C+8,C+14,-9.0,4.5)]
WING=[(C-24,C-14,-11.5,6.5),(C+14,C+24,-11.5,6.5)]
PAV=(C-3.6,C+3.6,7.0,9.4)

def build(stage=5):
    s5=stage>=5
    # Stage 5 rear depth extended toward the outline (rear outline
    # reaches v=-13.55; front/pavilion unchanged).
    CENT=(C-8,C+8,-12.4 if s5 else -11.0,7.0)
    HYPH=[(C-14,C-8,-10.4 if s5 else -9.0,4.5),
          (C+8,C+14,-10.4 if s5 else -9.0,4.5)]
    WING=[(C-24,C-14,-12.7 if s5 else -11.5,6.5),
          (C+14,C+24,-12.7 if s5 else -11.5,6.5)]
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(C,-1.5)
    # Stage 1 massing: central block + recessed hyphens + advanced wings,
    # projecting central pavilion, mansard/hip roofs, pinnacled gables.
    for idx,(u0,u1,v0,v1) in enumerate([CENT]+HYPH+WING):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
        if s5 and idx==0:
            # True bell mansard over the main block (plan x=-v, y=u).
            s.B.mansard_rect(-v1-0.35,-v0+0.35,u0-0.35,u1+0.35,
                             EAVE,17.7,4.0,mat="roof",bell=True)
        elif s5:
            # Intersecting hips over hyphens/wings at photo pitch.
            s.roof_hip(u0,u1,v0,v1,EAVE,17.1,3.9,over=0.4)
        else:
            s.roof_hip(u0,u1,v0,v1,EAVE,17.4,5.5,over=0.4)
    s.prism([(PAV[0],PAV[2]),(PAV[1],PAV[2]),(PAV[1],PAV[3]),(PAV[0],PAV[3])],
            0,15.2,mat="wall")
    s.roof_gable(PAV[0],PAV[1],PAV[2],PAV[3],15.2,18.3,axis="v",over=0.3)
    for u in (C-19,C+19):  # pinnacled front gables on the wings
        if s5:
            s.box(u-3.0,u+3.0,5.5,6.7,EAVE,16.1,"wall")
            s.roof_gable(u-3.0,u+3.0,5.5,6.7,16.1,18.3,axis="v",over=0.28)
            s.cone(u,6.1,0.45,18.3,19.2,mat="roof",seg=8)
            for du in (-2.85,2.85):
                s.cone(u+du,6.55,0.24,16.1,17.1,mat="trim",seg=8)
        else:
            s.box(u-2.6,u+2.6,5.6,6.6,EAVE,15.6,"wall")
            s.roof_gable(u-2.6,u+2.6,5.6,6.6,15.6,17.8,axis="v",over=0.25)
            s.cone(u,6.1,0.32,17.8,19.2,mat="roof",seg=8)
    if s5:
        # Pinnacled end gables (south/north facade photos); NO central
        # cone -- the tower/spire removed in 1916 stays unmodelled.
        for u_end,sgn in ((C-24,-1),(C+24,1)):
            ua,ub=(u_end-0.1,u_end+1.3) if sgn<0 else (u_end-1.3,u_end+0.1)
            s.box(ua,ub,-5.2,1.8,EAVE,15.9,"wall")
            s.roof_gable(ua,ub,-5.2,1.8,15.9,18.2,axis="u",over=0.28)
            s.cone((ua+ub)/2,-1.7,0.45,18.2,19.2,mat="roof",seg=8)
            for v in (-5.0,1.6):
                s.cone(u_end+sgn*0.05,v,0.24,15.9,16.9,mat="trim",seg=8)
    else:
        s.cone(C,8.2,0.35,18.3,19.2,mat="roof",seg=8)
    if stage<2: return s
    # Stage 2 openings/features. Central pavilion: round-arch entry,
    # medallions, large upper window, steps.
    s.win(((C+1.5,PAV[3]),(C-1.5,PAV[3])),0.5,2.7,0.4,4.6,"arch")
    s.steps(((C+2.2,PAV[3]+0.2),(C-2.2,PAV[3]+0.2)),0.5,w=3.6,top=0.4,n=3)
    for du in (-2.5,2.5):
        s.win(((C+du+0.45,PAV[3]),(C+du-0.45,PAV[3])),0.5,0.85,5.2,6.1,"disc")
    s.win(((C+1.7,PAV[3]),(C-1.7,PAV[3])),0.5,3.1,7.2,12.6,"rect")
    s.win(((C+0.8,PAV[3]),(C-0.8,PAV[3])),0.5,1.4,13.4,14.9,"arch")
    if s5:
        import math as _m
        # Voussoir wedges around the entry arch + keystone + the
        # inscribed panel above it (west-front photos).
        for k in range(9):
            ang=_m.pi*k/8
            uu=C+1.62*_m.cos(ang); hh=3.25+1.62*_m.sin(ang)
            s.box(uu-0.17,uu+0.17,PAV[3]+0.02,PAV[3]+0.24,hh-0.2,hh+0.2,"trim")
        s.box(C-0.28,C+0.28,PAV[3]+0.02,PAV[3]+0.3,4.65,5.45,"trim")
        s.box(C-1.9,C+1.9,PAV[3]-0.02,PAV[3]+0.2,5.75,6.55,"trim")
        s.box(C-1.65,C+1.65,PAV[3]+0.2,PAV[3]+0.28,5.92,6.38,"wall")
    # West front windows: basement, first, second (Tudor-arch groups on
    # central/wings), hyphen filled entries with stepped arches above.
    def front(u,v,w=1.0 if s5 else 1.15):
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,0.9,3.1,"rect")
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,4.6,8.2,"rect")
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,9.2,12.7,"arch")
    for du in (-6.2,-4.6,4.6,6.2):
        front(C+du,CENT[3])
    if s5:
        for sgn in (-1,1):
            s.box(C+sgn*5.4-1.7,C+sgn*5.4+1.7,CENT[3]-0.02,CENT[3]+0.2,
                  12.85,13.2,"trim")
    for (u0,u1,v0,v1) in WING:
        for u in (u0+2.2,(u0+u1)/2,u1-2.2):
            front(u,v1)
        s.win((((u0+u1)/2+0.8,v1),((u0+u1)/2-0.8,v1)),0.5,1.5,14.2,15.4,"arch")
        if s5:
            # Tudor-arch band uniting the second-story group + discs.
            s.box(u0+1.1,u1-1.1,v1-0.02,v1+0.2,12.85,13.2,"trim")
            for u in (u0+3.7,u1-3.7):
                s.win(((u+0.32,v1),(u-0.32,v1)),0.5,0.6,12.95,13.55,"disc")
    for (u0,u1,v0,v1) in HYPH:
        u=(u0+u1)/2
        s.win(((u+1.1,v1),(u-1.1,v1)),0.5,2.0,0.4,4.2,"arch")  # filled entry
        for du in (-1.5,0,1.5):
            s.win(((u+du+0.5,v1),(u+du-0.5,v1)),0.5,0.95,5.4,8.4,"arch")
            s.win(((u+du+0.5,v1),(u+du-0.5,v1)),0.5,0.95,9.4,12.5,"rect")
    # East rear facade: regular tall windows, central rear entry.
    for du in range(-21,22,3):
        u=C+du
        if abs(du)<2: continue
        v=(CENT[2] if abs(du)<8 else WING[0][2]) if s5 else (-11.0 if abs(du)<14 else -11.5)
        if 8<abs(du)<14: v=HYPH[0][2]
        s.win(((u-0.55,v),(u+0.55,v)),0.5,1.05,4.6,8.2,"rect")
        s.win(((u-0.55,v),(u+0.55,v)),0.5,1.05,9.2,12.7,"rect")
    s.win(((C-1.4,CENT[2]),(C+1.4,CENT[2])),0.5,2.5,0.4,4.4,"arch")
    # North/south end facades (wing ends): paired windows each floor,
    # pinnacled gable window.
    for u,sgn in ((C-24,-1),(C+24,1)):
        for v in (-6.5,-1.5,3.0):
            seg=((u,v-0.55),(u,v+0.55)) if sgn<0 else ((u,v+0.55),(u,v-0.55))
            s.win(seg,0.5,1.05,4.6,8.2,"rect")
            s.win(seg,0.5,1.05,9.2,12.7,"arch")
    # Dormers in the half story, west and east slopes; chimneys.
    if s5:
        for du in (-19,-11,11,19):
            s.dormer(C+du,4.9,"W",13.95,w=2.0,h=2.35,depth=3.0)
        for du in (-19,-11,0,11,19):
            s.dormer(C+du,-9.6,"E",13.95,w=2.0,h=2.35,depth=3.0)
        # Rear fire escape (rear photo): platforms, rails, stair
        # flights against the north hyphen/central rear wall.
        for hh in (4.4,8.4,12.2):
            s.box(C+6.5,C+12.5,HYPH[1][2]-1.05,HYPH[1][2]-0.05,hh,hh+0.16,"accent")
            s.rail(((C+6.6,HYPH[1][2]-1.0),(C+12.4,HYPH[1][2]-1.0)),
                   hh+0.16,hh+1.1,n=12)
        for hh in (4.4,8.4):
            for k in range(6):
                uu=C+7.0+k*0.85
                s.box(uu,uu+0.85,HYPH[1][2]-1.0,HYPH[1][2]-0.15,
                      hh+0.16+k*0.66,hh+0.32+k*0.66,"accent")
    else:
        for du in (-19,-11,11,19):
            s.dormer(C+du,4.6,"W",14.3,w=1.6,h=1.9,depth=2.4)
            s.dormer(C+du,-8.6,"E",14.3,w=1.6,h=1.9,depth=2.4)
    for du in (-16,16):
        s.chimney(C+du,-2.5,15.5,18.6,w=1.1,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: watertable and sill/lintel bands,
    # bracketed cornice, pavilion pilasters, quoin strips on wing corners.
    for (u0,u1,v0,v1) in [CENT]+HYPH+WING:
        s.band(u0,u1,v0,v1,3.55,3.95,mat="trim",off=0.12)
        s.band(u0,u1,v0,v1,8.45,8.8,mat="trim",off=0.1)
        s.band(u0,u1,v0,v1,EAVE-0.55,EAVE,mat="trim",off=0.22)
        s.band(u0,u1,v0,v1,0,0.8,mat="trim",off=0.1)
    for du in (-3.1,-2.2,2.2,3.1):
        s.box(C+du-0.28,C+du+0.28,PAV[3]-0.05,PAV[3]+0.3,6.6,13.2,"trim")
    s.brackets(((C+3.6,PAV[3]),(C-3.6,PAV[3])),15.2,n=9)
    for (u0,u1,v0,v1) in WING:
        for u in (u0,u1):
            s.box(u-0.35,u+0.35,v1-0.35,v1+0.35,0,EAVE,"trim")
    if not s5: return s
    # Stage 5 stonework: rock-faced coursing lines, stronger beveled
    # watertable, sill/lintel bands, bracketed cornice on front+rear,
    # alternating wing quoins.
    for (u0,u1,v0,v1) in [CENT]+HYPH+WING:
        for k in range(1,10):
            hh=1.35*k
            if hh<EAVE-0.8:
                s.band(u0,u1,v0,v1,hh,hh+0.09,mat="trim",off=0.045)
        s.band(u0,u1,v0,v1,3.35,4.05,mat="trim",off=0.3)
        s.band(u0,u1,v0,v1,8.35,8.85,mat="trim",off=0.2)
        s.band(u0,u1,v0,v1,EAVE-0.65,EAVE,mat="trim",off=0.38)
        s.brackets(((u1,v1+0.3),(u0,v1+0.3)),EAVE-0.55,n=max(4,int((u1-u0)/1.6)))
        s.brackets(((u0,v0-0.3),(u1,v0-0.3)),EAVE-0.55,n=max(4,int((u1-u0)/1.6)))
    for (u0,u1,v0,v1) in WING:
        for u in (u0,u1):
            for k in range(11):
                hh=0.4+k*1.2; wdt=0.55 if k%2 else 0.38
                s.box(u-wdt,u+wdt,v1-0.3,v1+0.42,hh,hh+0.62,"trim")
                s.box(u-wdt,u+wdt,v0-0.42,v0+0.3,hh,hh+0.62,"trim")
    s.band(PAV[0],PAV[1],PAV[2],PAV[3],14.85,15.2,mat="trim",off=0.3)
    s.brackets(((C+3.6,PAV[3]+0.25),(C-3.6,PAV[3]+0.25)),14.85,n=9)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented 168 ft wide x 63 ft high; eave 13.5 m, hip/mansard top 17.4 m, pinnacles 19.2 m; tower removed 1916 not modelled (see README).")
# Stage-5 palette: buff/reddish sandstone (stone texture carries the
# colour), brown asphalt mansard/hips, desaturated turquoise casements.
SPEC5=ModelSpec(REF,NAME,GERS,[0.77,0.61,0.44,1],[0.41,0.33,0.26,1],
 [0.43,0.56,0.54,1],TEXTURE,EAVE,TOTAL,
 "Stage 5: documented 168 ft wide x 63 ft high, modelled 48.0 m wide to the 48.1 m outline (inset from documented 51.2 m); eave 13.5 m, mansard top 17.7 m, pinnacles 19.2 m; tower removed 1916 not modelled; pending re-judge (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage 5 pending re-judge; tower removed 1916 not modelled"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
