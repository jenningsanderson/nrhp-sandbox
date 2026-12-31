#!/usr/bin/env python3
"""Ralston Community Clubhouse, 969 Carbon St., Ralston (98000907).
Evidence read/seen: NPS nomination Section 7 + Photos (1992: east front,
front+south side, south side, north side+west rear, outhouse), fetched
to shared Wyoming NPS cache 2026-12-30. 1914 one-room schoolhouse,
clubhouse since 1930: simple one-story hipped-roof wood-frame building,
enclosed entry vestibule on east front facade, gabled 1951 kitchen
addition off west end, small rise NW edge of Ralston, concrete
foundation/no basement, asbestos shingle siding with wood corner
boards, hipped roof with central flat in asphalt shingles, brick
chimney from west roof slope near eaves, enclosed extended eaves with
beadboard. South wall three paired 1/1 double-hung windows + single
toward east front; north wall solid except single matching window;
west end paired windows remainder covered by addition. Vestibule:
centered five-panel door, single-light transom, wood steps/stoop/open
railing, single 1/1 window each side wall, flanked by single windows,
clipped gable roof (belfry removed 1951). Kitchen addition: south entry
six-light door + paired windows, west pair of small 2/2 windows, north
solid. Outhouse north excluded.
MATCH: no candidates in matches file (NRHP point ~1 km north of town);
extract search of overture-wy-00039 around published coordinates
44.719639,-108.86806 found 4b1b49c9 at 3 m, 14.7x10.6 m ML rectangle,
height 3.67 m. Depth is inflated vs ~7.2 m modelled main block
(vestibule/kitchen merged, ML padding); masses modelled inside.
footprintProblem: too-big. Anchor = ring vertex-mean, never NRHP
point. No arguments; writes candidate.gltf (=stage 3) +
rounds/stage-1..3.gltf. No generator, no photo textures, no
Mapillary, no Overpass. PENDING-JUDGE."""
FOOTPRINTS=[{'gersId': '4b1b49c9-dfb8-4998-ae67-b93f16bbaa56', 'version': 4, 'outline': [[-108.8681145, 44.7195985], [-108.8679296, 44.7196019], [-108.8679331, 44.7196972], [-108.868118, 44.7196938], [-108.8681145, 44.7195985]]}]
import sys
from pathlib import Path
REF="98000907"; NAME="Ralston Community Clubhouse"
GERS="4b1b49c9-dfb8-4998-ae67-b93f16bbaa56"
ANG=0; EAVE=3.6; TOTAL=5.8
WALL=[0.82,0.80,0.72,1]; ROOF=[0.38,0.34,0.30,1]; ACCENT=[0.16,0.22,0.28,1]; TEXTURE="clapboard"
ANCHOR=(-108.8680238, 44.71964785)
WKB="01030000000100000005000000bdab1e308f375bc015e0bbcd1b5c4640bece97288c375bc0da5141ea1b5c46406be745378c375bc0ea82b0091f5c464069c4cc3e8f375bc026112bed1e5c4640bdab1e308f375bc015e0bbcd1b5c4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Envelope x[-7.3,7.3] y[-5.3,5.3]; main block E, vestibule east front,
# kitchen addition west. Front faces east, long axis E-W.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing
    s.walls(-2.5,5.8,-3.6,3.6,0,EAVE)                   # main schoolroom block
    s.roof_hip(-2.5,5.8,-3.6,3.6,EAVE,5.6,2.9,over=0.55)  # hip, central flat approx
    s.walls(5.8,7.3,-1.4,1.4,0,4.4)                     # entry vestibule
    s.roof_hip(5.8,7.3,-1.4,1.4,4.4,5.8,0.9,over=0.3)   # clipped gable/hip cap
    s.walls(-7.3,-2.5,-3.0,3.0,0,3.0)                   # 1951 kitchen addition
    s.roof_gable(-7.3,-2.5,-3.0,3.0,3.0,4.6,axis="u",over=0.4)
    s.chimney(-1.9,0,4.2,6.0,w=0.7,mat="wall")           # brick chimney, west slope
    if stage<2: return s
    # Stage 2 openings: south three paired + single toward east front
    south=((-2.5,-3.6),(5.8,-3.6))
    for x in (-1.2,0.9,3.0):
        s.win(south,(x+2.5)/8.3,1.55,1.35,2.95)
    s.win(south,(4.9+2.5)/8.3,0.85,1.35,2.95)
    s.win(((-2.5,3.6),(5.8,3.6)),(4.9+2.5)/8.3,0.85,1.35,2.95)  # north single
    # east front: vestibule door/transom, flanking singles, side windows
    s.win(((7.3,-1.4),(7.3,1.4)),0.5,1.05,0.55,2.75,"door")
    s.steps(((7.45,-1.4),(7.45,1.4)),0.5,w=1.6,top=0.55,n=3)
    for y in (-2.6,2.6):
        s.win(((5.8,-3.6),(5.8,3.6)),(y+3.6)/7.2,0.85,1.35,2.95)
    for y in (-1.4,1.4):
        s.win(((5.8,y),(7.3,y)),0.5,0.8,1.4,2.8)
    # kitchen: south door + paired, west small pair, north solid
    ks=((-7.3,-3.0),(-2.5,-3.0))
    s.win(ks,0.72,0.95,0.45,2.55,"door")
    s.win(ks,0.30,1.45,1.25,2.65)
    s.steps(((-7.3,-3.15),(-2.5,-3.15)),0.72,w=1.4,top=0.45,n=3)
    s.win(((-7.3,3.0),(-7.3,-3.0)),0.5,1.25,1.5,2.6)
    if stage<3: return s
    # Stage 3 materials: foundation, enclosed eave band, corner boards,
    # stoop railings, window head trim
    s.band(-2.5,5.8,-3.6,3.6,0,0.45,mat="trim",off=0.07)
    s.band(-7.3,-2.5,-3.0,3.0,0,0.4,mat="trim",off=0.07)
    s.band(-2.5,5.8,-3.6,3.6,3.3,3.65,mat="trim",off=0.16)
    s.band(-7.3,-2.5,-3.0,3.0,2.75,3.05,mat="trim",off=0.13)
    for (x,y,h) in ((-2.5,-3.6,EAVE),(5.8,-3.6,EAVE),(5.8,3.6,EAVE),
                    (-7.3,-3.0,3.0),(-7.3,3.0,3.0),(7.3,-1.4,4.4),(7.3,1.4,4.4)):
        s.box(x-0.13,x+0.13,y-0.13,y+0.13,0,h,"trim")
    for y in (-0.85,0.85):                               # vestibule stoop rails
        s.box(7.3,8.15,y-0.04,y+0.04,0.55,1.35,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Photo-estimated: main eave 3.6 m (Overture height 3.67 m) hip ridge 5.6 m, vestibule cap 5.8 m, kitchen ridge 4.6 m.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2,3):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            wall_color_from_stage=1,wall_color=[1,1,1,1],
            extras={"stage":st,"status":"pending-judge","footprintProblem":"too-big",
                    "heldReason":"pending-judge; extract-found ML rectangle at published coords, depth inflated, masses modelled inside; anchor unverified"}))
    shutil.copyfile(HERE/"rounds"/"stage-3.gltf",HERE/"candidate.gltf")
