#!/usr/bin/env python3
"""Lulu McCormick Junior High School (Emerson Building), 2001 Capitol Ave,
Cheyenne (05000699). Evidence read/seen: NPS nomination Section 7
continuation sheets + Photos (west front oblique and straight-on,
entrance detail, east/rear and north side) fetched paced to shared
Wyoming NPS cache 2026-12-31. 1929 Collegiate Gothic, dark red brick,
terra cotta portals/panels/finials, raised basement, three-story
central portion flanked by two-story north/south portions, T plan
with east gym/auditorium stem, three Tudor-arch west portals, formal
north/south entrances, flat concrete/steel roof behind parapet with
balustrade-like terra cotta cornice, tall east chimney. Nomination
dimensions as OCR'd (105x58/88 ft) are irreconcilable with the named
footprint (72.5 m facade, 64 m deep T, 3669 m2) and the block-long
facade in the photos; footprint size governs, discrepancy recorded.
Match: top candidate fccd480f v3 named "Emerson Building" -- the
nomination's other name -- point-in-footprint, score 90.
footprintProblem: none. Frame u NNW along west front (ANG 117),
v WSW (front v>0); origin = footprint ring vertex-mean.
Stage 1 massing, 2 openings/features, 3 materials (brick texture
carries the dark red colour). No arguments; candidate.gltf ==
rounds/stage-5.gltf (stage-3 judged HELD 3.2, footprint none). No generator, no photo textures, no Mapillary.
Stage-5 fix 2026-12-31; pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'fccd480f-160a-4799-9687-74d59070afae', 'version': 3, 'outline': [[-104.8174851, 41.1372528], [-104.8179343, 41.1370842], [-104.8177336, 41.136781], [-104.8177325, 41.1367794], [-104.8175485, 41.1365015], [-104.8171019, 41.1366692], [-104.817203, 41.1368218], [-104.8171245, 41.1368513], [-104.8171448, 41.1368819], [-104.8169879, 41.1369409], [-104.8171279, 41.1371524], [-104.8172826, 41.1370943], [-104.8173034, 41.1371259], [-104.8173817, 41.1370965], [-104.8174191, 41.1371538], [-104.8174851, 41.1372528]]}]
import sys
from pathlib import Path
REF="05000699"; NAME="Lulu McCormick Junior High School"
GERS="fccd480f-160a-4799-9687-74d59070afae"
ANG=117; EAVE=10.0; TOTAL=18.9
WALL=[0.35, 0.155, 0.115, 1]  # deepened dark-red brick
ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.13, 0.15, 0.17, 1]
TEXTURE="brick"
ANCHOR=(-104.8173674, 41.1369458)
WKB="01030000000100000010000000e85d06ad51345ac068a4ef7f91914440b5311b0959345ac02fe69df98b914440c8354fbf55345ac06adb300a829144401618b2ba55345ac01de2c4fc819144403599f1b652345ac06f2d93e178914440f77fc4654b345ac06c2f58607e9144405ccccf0d4d345ac09f30726083914440aa108fc44b345ac021f5e857849144402c06b4194c345ac009f599588591444093ee9d8749345ac00e7e8747879144408cc9d1d24b345ac0b148b8358e914440c0a5ad5b4e345ac0e87b574e8c914440377aebb24e345ac0a0f76b578d914440547655fb4f345ac0b2f2cb608c9144400c68339850345ac0d5c276418e914440e85d06ad51345ac068a4ef7f91914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

C=-2.0  # entrance/symmetry axis in u
WINGS=[(-37.0,-17.0,-6.0,35.6),(15.0,35.0,-6.5,35.4)]  # 2-story S/N
CENT=(-17.0,15.0,-13.6,35.6)   # 3-story central block
STEM=(-14.9,11.2,-28.2,-13.6)  # east gym/auditorium stem

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(C,8.0)
    # Stage 1 massing: T plan, flat roofs behind parapets.
    for (u0,u1,v0,v1) in WINGS:
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,10.0,mat="wall",cap="roof")
    s.prism([(CENT[0],CENT[2]),(CENT[1],CENT[2]),(CENT[1],CENT[3]),(CENT[0],CENT[3])],
            0,13.2,mat="wall",cap="roof")
    s.prism([(STEM[0],STEM[2]),(STEM[1],STEM[2]),(STEM[1],STEM[3]),(STEM[0],STEM[3])],
            0,12.6,mat="wall",cap="roof")
    # Projecting terra-cotta entrance screen, west front.
    s.box(C-5.8,C+5.8,35.6,37.3,0,8.6,"trim")
    s.box(C-6.2,C+6.2,35.6,37.55,8.6,9.25,"trim")  # balustrade parapet
    # Rooftop penthouse (pale block in west-front photo, north wing).
    s.box(20.0,25.5,3.0,10.0,10.0,13.1,"trim")  # checked vs west-front photo
    if stage<2: return s
    # Stage 2 openings. West front: three Tudor-arch portals + steps.
    for du in (-3.4,0,3.4):
        s.win(((C+du+1.15,37.3),(C+du-1.15,37.3)),0.5,2.1,1.9,8.05,"arch")
    s.steps(((C+5.2,37.6),(C-5.2,37.6)),0.5,w=10.2,top=1.9,n=5)
    def front(u,v,levels):
        for (h0,h1) in levels:  # dark triple-light group in a brick bay
            s.win(((u+1.25,v),(u-1.25,v)),0.5,2.5,h0,h1,"rect")
    # Central block west: bays flanking entrance, three levels;
    # three entrance bays above the screen at levels 2-3.
    for du in (-13.4,-11.0,-8.6,-6.2,6.2,8.6,11.0,13.4):  # symmetric flanks
        front(C+du,35.6,[(2.7,5.6),(6.7,9.5),(10.3,12.6)])
    for du in (-3.4,0,3.4):
        front(C+du,35.6,[(7.9,9.5),(10.3,12.6)])
    # Two-story wings west: grouped bays, basement windows.
    for (u0,u1,v0,v1) in WINGS:
        us=[u0+2.4,u0+4.9,u0+7.4,u0+11.2,u0+13.7,u0+16.2] if u0<0 else \
           [u1-16.2,u1-13.7,u1-11.2,u1-7.4,u1-4.9,u1-2.4]
        for u in us:
            front(u,v1,[(2.7,5.6),(6.7,9.5)])
            s.win(((u+0.6,v1),(u-0.6,v1)),0.5,1.1,0.5,1.7,"rect")
        # Windowless end bay with brick rectangle (trim outline panel).
        ue=u0+1.1 if u0<0 else u1-1.1
        s.box(ue-0.95,ue+0.95,v1-0.02,v1+0.24,2.3,9.7,"trim")
        s.box(ue-0.72,ue+0.72,v1+0.24,v1+0.34,2.6,9.4,"wall")
    # North/south sides: formal entrance west of centre + grouped
    # windows along the deep side walls.
    for u,sgn in ((-37.0,-1),(35.0,1)):
        seg_e=((u,25.6),(u,22.4)) if sgn<0 else ((u,22.4),(u,25.6))
        s.win(seg_e,0.5,2.6,1.9,6.2,"arch")
        s.steps(((u+sgn*0.4,26.0),(u+sgn*0.4,22.0)),0.5,w=3.6,top=1.9,n=5)
        for v in (-2.0,2.5,7.0,11.5,16.0,30.5):
            seg=((u,v-0.7),(u,v+0.7)) if sgn<0 else ((u,v+0.7),(u,v-0.7))
            s.win(seg,0.5,1.3,2.7,5.6,"rect")
            s.win(seg,0.5,1.3,6.7,9.5,"rect")
    # East rear gym stem: tall windows, some bricked (wall panels).
    for i,u in enumerate(range(-12,11,4)):
        if i%3==2:
            s.box(u-0.8,u+0.8,-28.35,-28.15,3.0,10.5,"wall")
        else:
            s.win(((u-0.8,-28.2),(u+0.8,-28.2)),0.5,1.5,3.0,10.5,"rect")
    s.chimney(-9.0,-21.0,12.6,17.6,w=1.7,mat="wall")   # tall gym chimney
    s.box(6.5,9.5,-20.5,-17.5,12.6,15.6,"wall")        # rear stair tower
    if stage<3: return s
    # Stage 3 materials: ashlar watertable, string courses, terra-cotta
    # cornice/parapet bands, pilasters with finials, spandrel panels.
    for (u0,u1,v0,v1),top in [(WINGS[0],10.0),(WINGS[1],10.0),(CENT,13.2),(STEM,12.6)]:
        s.band(u0,u1,v0,v1,0,1.4,mat="trim",off=0.1)
        s.band(u0,u1,v0,v1,5.84,6.02,mat="trim",off=0.12)
        s.band(u0,u1,v0,v1,top-0.55,top,mat="trim",off=0.2)
    s.band(CENT[0],CENT[1],CENT[2],CENT[3],9.72,9.92,mat="trim",off=0.12)
    for u in (-35,-29,-23,-17,13,19,25,31):  # symmetric pilasters + finials
        top=13.2 if CENT[0]<u<CENT[1] else 10.0
        s.box(u-0.32,u+0.32,35.45,35.95,1.4,top,"wall")
        s.box(u-0.42,u+0.42,35.4,36.0,top,top+0.85,"trim")
        s.cone(u,35.7,0.26,top+0.85,top+1.35,mat="trim",seg=8)
    for du in (-3.4,0,3.4):  # spandrel panels between entrance levels
        s.box(C+du-1.0,C+du+1.0,35.55,35.85,9.55,10.25,"trim")
        s.box(C+du-0.8,C+du+0.8,37.28,37.48,8.15,8.55,"wall")
    for u in (-14.5,-9.5,5.5,10.5):  # terra-cotta panels under parapet
        s.box(u-0.85,u+0.85,35.55,35.85,12.55,13.15,"trim")
    if stage<5: return s
    # Stage 5 (judge fix): spire/finial pinnacles at screen corners
    # and between arches, recessed twin-leaf doors behind the open
    # Tudor arches, terra-cotta label band over the portal row.
    for du in (-5.8,-1.7,1.7,5.8):
        s.box(C+du-0.42,C+du+0.42,36.85,37.65,8.6,9.9,"trim")
        s.cone(C+du,37.25,0.34,9.9,11.0,mat="trim",seg=8)
    for du in (-3.4,0,3.4):  # recessed dark twin-leaf doors
        s.box(C+du-0.95,C+du+0.95,37.02,37.22,1.9,6.4,"accent")
        s.box(C+du-0.05,C+du+0.05,37.22,37.34,1.9,6.4,"trim")
    s.box(C-5.8,C+5.8,37.28,37.5,8.15,8.55,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Raised basement + 2-story wings (parapet 10.0 m) and 3-story centre (13.2 m) from photos/footprint height 10.04 m; finials to ~14.6 m, gym chimney 17.6 m, total 18.9 m at finial over centre; pending judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 fix pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
