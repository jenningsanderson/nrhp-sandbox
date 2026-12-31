#!/usr/bin/env python3
"""Saratoga Masonic Hall, 1st and Main Sts., Saratoga (78002824).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30. Two-story red brick flat-roofed lodge hall 60 ft 3 in x 25 ft 4 in (18.36x7.72 m). North main face: 3 second-story windows separated by brick pilasters, corbelled arches, two rows brick corbels below cornice, first-story storefront windows in wood framework flanking recessed double-door entry, colored-glass transoms. East face: 4 second-story double-hung windows with segmental brick arches, single door at south end with Masonic emblem above, filled former opening. West face plain brick no openings; south rear stuccoed. Frame fire escape on north/west. Photo: north front; interior second floor.
Match: nearest candidate 1844b3eb 17.1m, 842.7 m2 merged block bbox 53.7x28.4 m vs documented 18.36x7.72 m (142 m2): footprint too-big/merged; hall modelled as documented-size western slice of merged footprint (u -30.3..-22.6, v -2.4..16.2 in anchor frame), north face aligned to footprint north edge; slice position inferred, unverified. footprintProblem: too-big.
Local frame u at 0 deg from east, v 90 deg CCW; origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf (= rounds/stage-5.gltf, byte-identical copy); judged
rounds/stage-1..3.gltf retained untouched (build(1..3) unchanged).
Stage 5 (judge fix, pending re-judge): rectangular upper windows with
shallow segmental brick arch caps (no pointed arches), pilasters/
corbels/bands in brick (cream sills only), photo-scale timber fire
escape across east half of north front on log poles with full stair,
wood storefronts with boarded lower panels + colored-glass transoms,
deeper recessed double door, stucco south rear, thin parapet cap.
Slice position in merged footprint still inferred/unverified.
No generic generator, no photo textures, no Mapillary.
HELD pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '1844b3eb-31f8-463c-ae2a-a06a188ebb57', 'version': 2, 'outline': [[-106.807599, 41.455629], [-106.807597, 41.45546], [-106.807261, 41.455462], [-106.80726, 41.455374], [-106.807169, 41.455375], [-106.807169, 41.455397], [-106.806955, 41.455398], [-106.806956, 41.455481], [-106.807165, 41.455479], [-106.807166, 41.455555], [-106.807268, 41.455555], [-106.807269, 41.455631], [-106.807599, 41.455629]]}]
import sys
from pathlib import Path
REF="78002824"; NAME="Saratoga Masonic Hall"
GERS="1844b3eb-31f8-463c-ae2a-a06a188ebb57"
ANG=0; EAVE=8.2; TOTAL=8.7
WALL=[0.52, 0.27, 0.21, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.17, 0.15, 0.14, 1]
TEXTURE="brick"
ANCHOR=(-106.8072362, 41.455483)
WKB="0103000000010000000d0000001152b7b3afb35ac0fa0d130d52ba444041d653abafb35ac06e5166834cba444085950a2aaab35ac00e492d944cba44409dd7d825aab35ac06fb9fab149ba444015562aa8a8b35ac03f355eba49ba444015562aa8a8b35ac027d9ea724aba4440ff959526a5b35ac0f8544e7b4aba4440e753c72aa5b35ac085798f334dba4440745e6397a8b35ac0e481c8224dba44405c1c959ba8b35ac0bf4351a04fba4440dec66647aab35ac0bf4351a04fba4440c784984baab35ac09a05da1d52ba44401152b7b3afb35ac0fa0d130d52ba4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build(stage=5):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-26.4, 6.9)

    # Stage 1: documented 7.7x18.6 m slice at west end of merged footprint, flat roof
    s.prism([(-30.3,-2.4),(-22.6,-2.4),(-22.6,16.2),(-30.3,16.2)],0,EAVE,mat="wall")
    s.box(-30.55,-22.35,-2.65,16.45,EAVE,8.55,"roof")
    s.box(-30.3,-22.6,-2.4,16.2,8.55,8.7,"roof")
    if stage<2: return s
    # Stage 2: north storefront/entry/3 upper windows; east 4 upper + south door; fire escape
    for u in (-28.7,-26.45,-24.2):
        s.win(((u+0.55,16.2),(u-0.55,16.2)),0.5,1.05,4.7,7.2,"arch")
    for u in (-29.2,-23.7):
        s.win(((u+1.15,16.2),(u-1.15,16.2)),0.5,2.2,0.8,3.6,"rect")
    s.win(((-25.55,16.2),(-27.35,16.2)),0.5,1.7,0.25,3.7,"door")
    s.steps(((-25.3,16.5),(-27.6,16.5)),0.5,w=2.2,top=0.35,n=2)
    for v in (1.5,5.5,9.5,13.5):
        s.win(((-22.6,v-0.55),(-22.6,v+0.55)),0.5,1.05,4.7,7.2,"arch")
    s.win(((-22.6,-1.9),(-22.6,-0.7)),0.5,1.1,0.2,3.0,"door")
    s.win(((-22.6,-1.75),(-22.6,-0.85)),0.5,0.85,3.45,4.3,"disc")
    s.box(-25.6,-21.9,16.2,17.7,4.35,4.55,"trim")
    for u in (-25.4,-22.1): s.column(u,17.5,0,4.35,r=0.11)
    s.rail(((-25.6,17.7),(-21.9,17.7)),4.55,5.55,n=8)
    s.rail(((-21.9,17.7),(-21.9,16.2)),4.55,5.55,n=4)
    for i in range(6): s.box(-22.5+i*0.28,-22.15+i*0.28,15.2-i*0.55,16.1-i*0.55,4.2-i*0.68,4.38-i*0.68,"trim")
    if stage<3: return s
    # Stage 3: pilasters, corbel rows, transom band, parapet/string bands
    for u in (-29.9,-27.6,-25.3,-23.0):
        s.box(u-0.3,u+0.3,16.05,16.45,3.9,EAVE,"trim")
    s.band(-30.3,-22.6,-2.4,16.2,7.55,7.85,mat="trim",off=0.2)
    s.band(-30.3,-22.6,-2.4,16.2,3.85,4.2,mat="trim",off=0.14)
    s.box(-30.2,-22.7,16.15,16.42,3.6,3.9,"accent")
    s.brackets(((-22.8,16.45),(-30.1,16.45)),7.55,n=12)
    return s

def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-26.4,6.9)
    # Same documented-size western slice (position inferred, unverified)
    s.prism([(-30.3,-2.4),(-22.6,-2.4),(-22.6,16.2),(-30.3,16.2)],0,EAVE,mat="wall")
    s.box(-30.48,-22.42,-2.58,16.38,EAVE,8.42,"roof")  # thin parapet cap
    s.box(-30.3,-22.6,-2.4,16.2,8.42,8.52,"roof")
    s.box(-30.3,-22.6,-2.58,-2.4,0,EAVE,"trim")  # stuccoed south rear face
    def seg_cap_n(u,h1):  # shallow segmental brick arch cap, north face
        for w,hh in ((1.45,0.16),(1.2,0.32),(0.85,0.46)):
            s.box(u-w/2,u+w/2,16.18,16.42,h1+hh-0.16,h1+hh,"wall")
        s.box(u-0.68,u+0.68,16.18,16.4,4.48,4.64,"trim")  # cream sill only
    def seg_cap_e(v,h1):  # east face
        for w,hh in ((1.45,0.16),(1.2,0.32),(0.85,0.46)):
            s.box(-22.62,-22.38,v-w/2,v+w/2,h1+hh-0.16,h1+hh,"wall")
        s.box(-22.62,-22.4,v-0.68,v+0.68,4.48,4.64,"trim")
    # North upper: 3 RECTANGULAR windows (no pointed arch) + brick caps
    for u in (-28.7,-26.45,-24.2):
        s.win(((u+0.52,16.2),(u-0.52,16.2)),0.5,1.0,4.7,7.05,"rect"); seg_cap_n(u,7.05)
    for v in (1.5,5.5,9.5,13.5):  # east upper double-hung, segmental caps
        s.win(((-22.6,v-0.52),(-22.6,v+0.52)),0.5,1.0,4.7,7.05,"rect"); seg_cap_e(v,7.05)
    # Storefronts: wood framework, boarded lower panels, colored-glass transoms
    for u in (-29.2,-23.7):
        s.box(u-1.28,u+1.28,16.14,16.36,0.55,3.95,"accent")  # wood frame surround
        s.win(((u+1.05,16.34),(u-1.05,16.34)),0.5,2.0,1.95,3.35,"rect")  # glass
        for k in range(4):  # boarded lower panels, horizontal boards
            s.box(u-1.12,u+1.12,16.3,16.42,0.68+k*0.3,0.92+k*0.3,"roof")
        s.box(u-1.12,u+1.12,16.3,16.42,3.42,3.88,"accent")  # colored-glass transom
        for dx in (-0.72,-0.24,0.24,0.72):
            s.box(u+dx-0.05,u+dx+0.05,16.42,16.5,3.42,3.88,"trim")
    # Deeply recessed double door: jambs project, door plane set back
    s.box(-27.62,-27.32,16.2,16.62,0.25,3.95,"wall")
    s.box(-25.58,-25.28,16.2,16.62,0.25,3.95,"wall")
    s.box(-27.62,-25.28,16.2,16.62,3.72,3.95,"wall")
    s.win(((-25.6,16.24),(-27.3,16.24)),0.5,1.6,0.25,3.68,"door")
    s.steps(((-25.3,16.85),(-27.6,16.85)),0.5,w=2.2,top=0.35,n=2)
    # East door + Masonic emblem + filled former opening (brick panel)
    s.win(((-22.6,-1.9),(-22.6,-0.7)),0.5,1.1,0.2,3.0,"door")
    s.win(((-22.6,-1.75),(-22.6,-0.85)),0.5,0.85,3.45,4.3,"disc")
    s.box(-22.64,-22.5,6.9,8.1,0.7,3.3,"wall")
    # Brick pilasters, corbel rows, bands (mat wall; subtle projection only)
    for u in (-29.95,-27.58,-25.32,-22.95):
        s.box(u-0.3,u+0.3,16.08,16.44,3.95,EAVE,"wall")
    for h0 in (7.42,7.78):  # two corbel rows below cornice, north + east
        for i in range(15):
            u=-30.05+i*0.52; s.box(u,u+0.3,16.16,16.46,h0,h0+0.26,"wall")
        for i in range(34):
            v=-2.1+i*0.53; s.box(-22.64,-22.34,v,v+0.3,h0,h0+0.26,"wall")
    s.band(-30.3,-22.6,-2.4,16.2,7.98,8.2,mat="wall",off=0.24)  # brick cornice
    s.band(-30.3,-22.6,-2.4,16.2,3.92,4.18,mat="wall",off=0.14)  # brick string
    # Photo-scale timber fire escape: platform east half of north front,
    # log poles to ground, rails, full stair descending east with stringers
    s.box(-26.5,-22.35,16.2,18.25,4.42,4.62,"trim")  # timber platform deck
    for u in (-26.25,-24.4,-22.6):
        s.column(u,18.02,0,4.42,r=0.15,mat="trim")  # log poles (light timber)
    s.column(-22.6,16.45,0,4.42,r=0.15,mat="trim")
    for u in (-26.25,-22.6):  # diagonal braces, stepped
        for k in range(4):
            s.box(u-0.09,u+0.09,17.95-k*0.42,18.13-k*0.42,3.15+k*0.32,3.4+k*0.32,"trim")
    s.rail(((-26.5,18.25),(-22.35,18.25)),4.62,5.62,n=10)
    s.rail(((-26.5,18.25),(-26.5,16.2)),4.62,5.62,n=5)
    for i in range(10):  # stair eastward down from platform
        u=-22.3+i*0.42; h=4.42-i*0.44
        s.box(u,u+0.46,16.55,17.95,h-0.12,h,"trim")  # tread
        s.box(u,u+0.46,16.5,16.62,h-0.55,h,"trim")  # stringers
        s.box(u,u+0.46,17.88,18.0,h-0.55,h,"trim")
        s.box(u+0.16,u+0.3,17.9,18.02,h,h+0.95,"trim")  # rail posts
        s.box(u,u+0.46,17.9,18.02,h+0.88,h+1.0,"trim")  # stepped handrail
    s.column(-18.35,17.95,0,1.15,r=0.13,mat="trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.2 m, total 8.7 m estimated from nomination/photos (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,8.2,8.52,
 "Stage 5: eave 8.2 m, total 8.52 m, thin parapet cap per judge (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
