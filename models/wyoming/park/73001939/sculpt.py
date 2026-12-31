#!/usr/bin/env python3
"""T E Ranch Headquarters, 30 mi. SW of Cody on South Fork Rd. (73001939).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30 (front/SE view with screened porch wing and
two roof cupolas, c.1915 view from south of the NE end with Buffalo Bill
between two riders, white picket fence). Low one-story multi-room
white-painted log ranch house, saddle-V-notched log corners, length
paralleling the river SW-NE; central core somewhat more than 60 ft long
by 18-20 ft wide, broad gently sloped gables, ridge only slightly above
one-story walls; ~20 ft wide wing protruding ~15 ft on the SE (front)
side nearer the NE end, similar wing on the NW (back) side nearer the SW
end; two shallow open front porches flanking the front wing, later
extended to the wing protrusion and screened in, vines over them; two
roof cupolas for light/ventilation; lawn, cottonwoods, white picket
fence (site features, not modelled).
Match: named candidate 36542957 'T E Ranch Headquarters' v1 (OSM,
residential/house, 254.6 m2) is 138.2 m from the NRHP point, but its
centroid (-109.49175,44.28139) matches the published NRHP coordinates
44.28139,-109.49167, its SW-NE axis and offset-wing zigzag match the
documented plan, and the nearer candidates are ranch outbuildings south
of the house; the NRHP point is a locale point west of the house. The
outline is oversize against the documented core+wings (bbox 25.4x19.2 m,
includes screened porches and tracing slack), i.e. too-big; the
documented dimensions are sculpted centred inside it. Other ranch
complex members unmodelled. Local frame u NE along the house (28 deg) /
v NW; origin = footprint ring vertex-mean, never the NRHP point. No
arguments; writes candidate.gltf (= rounds/stage-5.gltf, byte-identical
copy) and leaves rounds/stage-1..3.gltf untouched. Stage 5 is the
fix round after the independent judge HELD stage 3 at mean 3.20
(footprintProblem too-big): screened porches rebuilt as pale subdivided
screen panels over white knee walls with posts/rails and gaps so the
core doors/windows read behind them, white-painted log palette raised
to near-white with geometric log courses and larger notched corner
stacks, roof tone softened and overhangs trimmed so the shallow
gables sit lighter, cupolas enlarged with legible window bands and
pyramid caps. No generic generator, no photo textures, no Mapillary,
no Overpass. Pending-rejudge, publishable false."""
FOOTPRINTS=[
 {'gersId': '36542957-9aeb-479e-a8d5-8bc41f5fc194', 'version': 1, 'outline': [[-109.4916167, 44.2814387], [-109.4916647, 44.281477], [-109.4917344, 44.2814324], [-109.4917914, 44.2814779], [-109.4918371, 44.2814486], [-109.4917822, 44.2814047], [-109.4918054, 44.2813899], [-109.4918643, 44.281437], [-109.4919186, 44.2814023], [-109.4917956, 44.2813039], [-109.4917011, 44.2813644], [-109.4916625, 44.2813335], [-109.4915991, 44.2813741], [-109.4916517, 44.2814163], [-109.4916167, 44.2814387]]},
]
import math, sys
from pathlib import Path
REF="73001939"; NAME="T E Ranch Headquarters"
GERS="36542957-9aeb-479e-a8d5-8bc41f5fc194"
ANG=28; EAVE=2.9; TOTAL=5.3
WALL=[0.94,0.92,0.86,1]; ROOF=[0.40,0.38,0.36,1]; ACCENT=[0.32,0.40,0.38,1]; TEXTURE="clapboard"
ANCHOR=(-109.4917446,44.2814072)
WKB="0103000000010000000f000000b72ae4a5765f5bc0152aee2e0624464040c6376f775f5bc0c1c93670072446405d948f93785f5bc0740415fa052446400fdda282795f5bc0fc85c3770724464068dd50427a5f5bc0a340fa810624464051700c5c795f5bc069b8b71105244640c23f5bbd795f5bc05df69095042446407aa466b47a5f5bc03271ab2006244640d3d226987b5f5bc075c295fd0424464045944094795f5bc05e5e25c40124464010fae307785f5bc01c21a8bf03244640db8afd65775f5bc076e272bc022446408e4f125c765f5bc081b80611042446407621b138775f5bc0d987067305244640b72ae4a5765f5bc0152aee2e06244640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Documented plan centred in the too-big outline (u NE, v NW; front SE is
# v<0): core u -10..8 (18 m, >60 ft), v -3.8..2.2 (6 m, ~20 ft); front
# wing near NE u 1..7, v -8.4..-3.8; back wing near SW u -9..-3,
# v 2.2..6.8; screened front porches flanking the front wing.
CU0,CU1,CV0,CV1=-10.0,8.0,-3.8,2.2
FW=(1.0,7.0,-8.4,-3.8); BW=(-9.0,-3.0,2.2,6.8)

def build(stage=5):
    fix=stage>=5          # stage-5 judge-fix round; stages 1-3 unchanged
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-1.0,-0.8)
    # Stage 1 massing: low core, offset front/back wings, screened porches.
    s.prism([(CU0,CV0),(CU1,CV0),(CU1,CV1),(CU0,CV1)],0,EAVE,mat="wall")
    s.roof_gable(CU0,CU1,CV0,CV1,EAVE,4.15,axis="u",over=0.25 if fix else 0.4)
    for (u0,u1,v0,v1) in (FW,BW):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,2.75,mat="wall")
        s.roof_gable(u0,u1,v0,v1,2.75,3.95,axis="v",over=0.22 if fix else 0.35)
    for (u0,u1) in ((CU0,FW[0]),(FW[1],CU1)):              # screened porches
        s.box(u0,u1,-8.4,CV0,0,0.3,"trim")
        s.roof_shed_v(u0,u1,-8.4,CV0,2.35,2.85,over=0.2)
    if stage<2: return s
    # Stage 2 openings/features. Front wing gable front: three multi-pane
    # windows (photo), door at its SW side; core front doors/windows
    # behind the screened porches.
    for u in (2.2,4.0,5.8):
        s.win(((u+0.65,FW[2]),(u-0.65,FW[2])),0.5,1.25,0.9,2.45,"rect")
    s.win(((FW[0],-5.2),(FW[0],-6.4)),0.5,1.05,0.2,2.45,"door")
    for u in (-8.5,-5.5,-2.5,0.0):
        kind="door" if u==-2.5 else "rect"
        s.win(((u+0.55,CV0),(u-0.55,CV0)),0.5,1.05,0.3 if kind=="door" else 1.0,
              2.5,kind)
    # Screened porch fronts. Stage 5: pale screen panels (trim) over a
    # white log knee wall, subdivided by stout posts and mid/top rails,
    # with real gaps between panels so the set-back core doors/windows
    # read behind them instead of a dark curtain wall.
    for (u0,u1) in ((CU0,FW[0]),(FW[1],CU1)):
        if fix:
            s.box(u0,u1,-8.46,-8.34,0.3,0.9,"wall")          # knee wall
            s.box(u0,u1,-8.5,-8.3,0.9,1.0,"trim")            # sill rail
            s.box(u0,u1,-8.5,-8.3,2.18,2.32,"trim")          # head rail
            n=max(3,int((u1-u0)/1.55))
            for i in range(n):
                a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n; m=(a+b)/2
                w=(b-a)*0.62
                s.box(m-w/2,m+w/2,-8.44,-8.36,1.0,2.18,"trim")   # screen
                s.box(m-w/2,m+w/2,-8.47,-8.33,1.54,1.62,"accent") # mid rail
            for i in range(n+1):
                u=u0+(u1-u0)*i/n
                s.box(u-0.1,u+0.1,-8.52,-8.28,0.3,2.38,"wall")   # posts
            continue
        n=max(2,int((u1-u0)/1.8))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.win(((b,-8.4),(a,-8.4)),0.5,(b-a)*0.68,0.45,2.25,"rect")
        for i in range(n+1):
            u=u0+(u1-u0)*i/n
            s.box(u-0.07,u+0.07,-8.48,-8.32,0.3,2.4,"trim")
    # NE and SW gable ends (c.1915 photo: NE end window, log corners).
    s.win(((CU1,-1.4),(CU1,-0.2)),0.5,1.05,1.0,2.45,"rect")
    s.win(((CU1,0.6),(CU1,1.7)),0.5,1.0,0.2,2.45,"door")
    s.win(((CU0,0.4),(CU0,-0.8)),0.5,1.05,1.0,2.45,"rect")
    # Back (NW) core windows, back wing windows/door.
    for u in (-1.5,1.5,4.5,7.0):
        s.win(((u-0.55,CV1),(u+0.55,CV1)),0.5,1.05,1.0,2.45,"rect")
    for u in (-7.5,-4.5):
        s.win(((u-0.6,BW[3]),(u+0.6,BW[3])),0.5,1.15,1.0,2.4,"rect")
    s.win(((BW[1],5.6),(BW[1],4.5)),0.5,1.0,0.2,2.4,"door")
    # Two roof cupolas on the core ridge (photo/text) + small chimneys.
    # Stage 5: enlarged to photo proportion, window bands on all four
    # faces, trim cornice under a wider pyramid cap.
    for u in (-6.0,3.0):
        if fix:
            s.box(u-0.95,u+0.95,-1.7,0.1,3.85,4.95,"wall")
            s.box(u-1.05,u+1.05,-1.8,0.2,4.82,4.98,"trim")
            s.pyramid(u,-0.8,1.18,1.12,4.95,5.6,mat="roof")
            s.win(((u+0.62,-1.7),(u-0.62,-1.7)),0.5,1.2,4.08,4.72,"rect")
            s.win(((u-0.62,0.1),(u+0.62,0.1)),0.5,1.2,4.08,4.72,"rect")
            s.win(((u-0.95,-1.35),(u-0.95,-0.25)),0.5,1.05,4.08,4.72,"rect")
            s.win(((u+0.95,-0.25),(u+0.95,-1.35)),0.5,1.05,4.08,4.72,"rect")
            continue
        s.box(u-0.75,u+0.75,-1.55,0.05,3.9,4.75,"wall")
        s.pyramid(u,-0.75,0.95,1.0,4.75,5.3,mat="roof")
        s.win(((u+0.5,-1.55),(u-0.5,-1.55)),0.5,0.95,4.05,4.6,"rect")
        s.win(((u-0.5,0.05),(u+0.5,0.05)),0.5,0.95,4.05,4.6,"rect")
    s.chimney(-8.6,-0.8,3.6,4.7,w=0.55,mat="accent")
    s.chimney(6.8,-0.8,3.6,4.7,w=0.55,mat="accent")
    if stage<3: return s
    # Stage 3 materials/refinement: white log-end corner stacks, eave
    # trim, foundation, wing gable trim.
    for (u,v) in [(CU0,CV0),(CU1,CV0),(CU1,CV1),(CU0,CV1),
                  (FW[0],FW[2]),(FW[1],FW[2]),(BW[0],BW[3]),(BW[1],BW[3])]:
        for z in (0.45,1.25,2.05):
            s.box(u-0.2,u+0.2,v-0.2,v+0.2,z,z+0.3,"wall")
    s.band(CU0,CU1,CV0,CV1,2.68,2.9,mat="trim",off=0.09)
    s.band(CU0,CU1,CV0,CV1,0,0.45,mat="trim",off=0.06)
    for (u0,u1,v0,v1) in (FW,BW):
        s.band(u0,u1,v0,v1,0,0.45,mat="trim",off=0.06)
    s.box(FW[0]-0.1,FW[1]+0.1,FW[2]-0.14,FW[2],2.55,2.75,"trim")
    if fix:
        # White-painted log courses: thin shadow bands round core and
        # wings, plus taller alternating notched log-end corner stacks.
        for z in (0.75,1.2,1.65,2.1):
            s.band(CU0,CU1,CV0,CV1,z,z+0.07,mat="trim",off=0.035)
            for (u0,u1,v0,v1) in (FW,BW):
                s.band(u0,u1,v0,v1,z,z+0.07,mat="trim",off=0.035)
        for (u,v) in [(CU0,CV0),(CU1,CV0),(CU1,CV1),(CU0,CV1),
                      (FW[0],FW[2]),(FW[1],FW[2]),(BW[0],BW[3]),(BW[1],BW[3])]:
            for k,z in enumerate((0.35,0.85,1.35,1.85,2.35)):
                du,dv=(0.3,0.17) if k%2==0 else (0.17,0.3)
                s.box(u-du,u+du,v-dv,v+dv,z,z+0.26,"wall")
        # Pale eave fascia so the softened roof sits lighter on the walls.
        s.band(CU0,CU1,CV0,CV1,2.78,2.94,mat="trim",off=0.16)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: eave 2.9 m, shallow ridge 4.15 m, cupolas 5.3 m; footprint too-big, documented 60x20 ft core + offset wings centred inside it (see README).")
# Stage-5 palette: white-painted log raised to near-white (texture carries
# the colour), roof softened to warm mid-grey, screens/sash lightened.
SPEC5=ModelSpec(REF,NAME,GERS,[0.99,0.98,0.94,1],[0.46,0.42,0.38,1],
 [0.42,0.55,0.52,1],TEXTURE,EAVE,5.6,
 "Heights photo-estimated: eave 2.9 m, shallow ridge 4.15 m, enlarged cupolas 5.6 m; footprint too-big, documented 60x20 ft core + offset wings centred inside it (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                "footprintProblem":"too-big",
                "heldReason":"pending-rejudge after stage-5 fix (judge mean 3.20 HELD); footprint too-big (porches/tracing slack), documented plan centred inside, anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
