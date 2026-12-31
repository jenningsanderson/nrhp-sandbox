#!/usr/bin/env python3
"""Stone Wall Ranch main house, Savery (86002329).
Evidence: NPS Section 7 + continuation + Photos in shared Wyoming
cache 2026-12-30 (ranch house front facade looking SW, east side
facade, cabin/ice house, barn, corrals/stonewall). Listing has 5
contributing buildings + 1 structure; modelled building is the 1916
main ranch house only: two-story square-plan ornamented concrete
block (rock-face first story, watertable), shingled second story in
prominent gable roof, four hipped dormers east/west, enclosed front
and rear porches on concrete-block pilasters, curved bow face with
two sash windows in front gable, double-hung sash, sandstone/cement
foundation, two gable-end chimneys. Cabin, ice house, log outbuilding,
barn and corrals are unmodelled complex members.
Match scrutinized: top candidate 43097d45 v4 unnamed, 153.9 m from
NRHP point but polygon-overlap 1.00 (only candidate inside the NRHP
polygon), 113.1 m2, 8.9x12.6 m in frame = square house + front/rear
porches; eastern candidates (629.7/305.7 m2) are barn-scale across
the drainage, northern pair outside polygon. Identity defensible as
main house, not certain. footprintProblem: one-of-several.
Frame u east-ish / v north-ish (front v>0); origin footprint ring
vertex-mean, never NRHP point. No args; candidate = stage 5
(stage-3 judge fix round), rounds/stage-1..3 retained, stage-5 copy
written. No generic generator, no photo textures, no Mapillary.
Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '43097d45-0021-4812-ba71-68d25df0913a', 'version': 4, 'outline': [[-107.420359, 41.0208097], [-107.4204647, 41.0208], [-107.4204465, 41.0206872], [-107.4203407, 41.020697], [-107.420359, 41.0208097]]}]
REF="86002329"
GERS="43097d45-0021-4812-ba71-68d25df0913a"
ANCHOR=(-107.4204027, 41.0207485)
WKB="0103000000010000000500000013656f29e7da5ac044786ae4a9824440d6e7c5e4e8da5ac0dfe00b93a9824440eecd6f98e8da5ac010b9cfe0a582444060ebaddce6da5ac00a100533a682444013656f29e7da5ac044786ae4a9824440"
NAME="Stone Wall Ranch"; ANG=7; EAVE=3.5; TOTAL=8.0
WALL=[0.70,0.65,0.56,1]; ROOF=[0.32,0.30,0.29,1]; ACCENT=[0.18,0.22,0.26,1]; TEXTURE="stone"

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    fix=stage>=5  # stage-5 judge fix; stages 1-3 code paths retained
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # 1 massing: square main block, steep gable (ridge N-S), porches N/S.
    # Stage 5 split palette (judge fix 1): stone texture = rock-face
    # block first story only; pale trim = light shingled upper gable
    # ends + white-sided enclosed porches.
    s.prism([(-4.45,-4.5),(4.45,-4.5),(4.45,4.5),(-4.45,4.5)],0,EAVE,mat="wall")
    s.roof_gable(-4.45,4.45,-4.5,4.5,EAVE,7.7,axis="v",over=0.35,
                 gable="trim" if fix else "wall")
    for v0,v1 in ((4.5,6.28),(-6.28,-4.5)):
        s.prism([(-4.2,v0),(4.2,v0),(4.2,v1),(-4.2,v1)],0,2.85,
                mat="trim" if fix else "wall")
        s.roof_shed_v(-4.2,4.2,min(v0,v1),max(v0,v1),3.35 if v0>0 else 2.9,2.9 if v0>0 else 3.35,over=0.25)
    if fix:
        # Faceted curved bow face on front (north) gable (judge fix 2):
        # five light-shingle facets bowing 0.45 m proud of the gable
        # plane, stepping in above the sash; no false trim board.
        bow=[(-1.95,4.48),(-1.25,4.80),(-0.45,4.95),(0.45,4.95),
             (1.25,4.80),(1.95,4.48)]
        s.prism(bow,3.5,6.25,mat="trim")
        s.prism([(-0.85,4.48),(-0.45,4.78),(0.45,4.78),(0.85,4.48)],
                6.25,7.15,mat="trim")
    if stage<2: return s
    # 2 openings: porch window rows + doors, bow gable windows, sash
    # east/west, four dormers, chimneys. Stage 5 porch glazing is
    # smaller separated sash with solid white siding below (fix 3).
    for v,sgn in ((6.28,1),(-6.28,-1)):
        if fix:
            for u in (-3.3,-1.65,1.65,3.3):
                s.win(((u-0.48,v),(u+0.48,v)),0.5,0.92,1.18,2.52,"rect")
        else:
            for u in (-3.2,-1.6,1.6,3.2):
                s.win(((u-0.65,v),(u+0.65,v)),0.5,1.25,1.0,2.55,"rect")
        s.win(((-0.55,v),(0.55,v)),0.5,1.05,0.25,2.45,"door")
    if fix:
        # two sash on the angled bow facets, recessed vent centred above
        s.win(((-1.25,4.82),(-0.45,4.97)),0.5,0.68,4.35,6.05,"rect")
        s.win(((0.45,4.97),(1.25,4.82)),0.5,0.68,4.35,6.05,"rect")
        s.win(((-0.32,4.80),(0.32,4.80)),0.5,0.58,6.42,7.02,"rect")
    else:
        for u in (-1.05,1.05):
            s.win(((u-0.45,4.55),(u+0.45,4.55)),0.5,0.85,4.35,6.15,"rect")
        s.win(((-0.35,4.55),(0.35,4.55)),0.5,0.65,6.35,7.05,"rect")
    # east/west first-story sash: three per side, as east-side photo
    for u in (-4.45,4.45):
        for v in (-2.6,0,2.6):
            s.win(((u,v-0.5),(u,v+0.5)),0.5,0.95,1.35,2.95,"rect")
    if fix:
        # Four hipped dormers at photo scale (judge fix 2), hand-built:
        # light cheeks/front, hipped cap, sash on the outer face.
        for sgn in (1,-1):
            for v in (-2.3,2.3):
                u_out,u_in=sgn*3.95,sgn*2.15
                s.prism([(u_in,v-0.78),(u_out,v-0.78),(u_out,v+0.78),
                         (u_in,v+0.78)],4.30,5.85,mat="trim")
                s.roof_hip(min(u_in,u_out),max(u_in,u_out),v-0.78,v+0.78,
                           5.85,6.55,0.72,over=0.14)
                s.win(((u_out,v-0.42),(u_out,v+0.42)),0.5,0.78,4.62,5.68,"rect")
    else:
        for v in (-2.3,2.3):
            s.dormer(3.55,v,"E",4.35,w=1.25,h=1.45,depth=1.7)
            s.dormer(-3.55,v,"W",4.35,w=1.25,h=1.45,depth=1.7)
    for v in (-4.15,4.15):
        s.chimney(0,v,6.9,8.0,w=0.75,mat="wall")
    if stage<3: return s
    # 3 materials: foundation + watertable bands, porch pilasters,
    # porch steps. Stage 5: sandstone foundation in stone texture
    # (distinct from white porches), thin pale watertable, rock-face
    # block pilasters; false horizontal gable trim boards dropped.
    s.band(-4.45,4.45,-4.5,4.5,0,0.85,mat="wall" if fix else "trim",off=0.12 if fix else 0.1)
    if fix:
        s.band(-4.45,4.45,-4.5,4.5,3.28,3.5,mat="trim",off=0.12)
    else:
        s.band(-4.45,4.45,-4.5,4.5,3.15,3.5,mat="trim",off=0.12)
    for v in (6.28,-6.28):
        for u in (-4.2,-1.4,1.4,4.2):
            s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,2.9,"wall" if fix else "trim")
        s.steps(((-0.9,v),(0.9,v)),0.5,w=2.0,top=0.3,n=2)
    if not fix:
        for v in (4.52,-4.52):
            s.box(-2.0,2.0,v-0.08,v+0.08,3.5,4.15,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-story house; first-story eave/porch 3.5 m, gable ridge 7.7 m, chimneys 8.0 m from photos (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # stages 1-3 retained as judged; candidate = stage-5 fix round
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprint one-of-several, identity uncertain"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
