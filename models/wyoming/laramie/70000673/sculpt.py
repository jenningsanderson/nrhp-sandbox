#!/usr/bin/env python3
"""St. Mark's Episcopal Church, 1908 Central Ave., Cheyenne (70000673).
Evidence: NPS nomination Section 7 + Photos fetched to shared Wyoming
NPS cache 2026-12-31 (view from the southeast; west front + south side
with tower). 1886-88 Old English church of red lava stone from Castle
Rock, Colorado: pointed arches, massive buttresses, high-pitched
shingled roof, large stained-glass nave windows, clerestory windows,
1912 parish house matching in style/material, 1925 square crenellated
bell tower, 1968 passageway + new west entry.
Match: top candidate 0012483f v2 named 'Saint Marks' (point-in-
footprint, 1104.6 m2, height 7.05 m) is the whole merged complex
(church + parish house + passageway). Only the church (nave, chancel,
tower, west porch) is modelled, in the southern part of the outline;
the parish house occupying the northern outline is unmodelled.
footprintProblem: one-of-several. Stage 5 fix (judge HELD 2.7,
one-of-several): 1912 parish house modelled in the northern outline
(u -23..6, v 9..24) with 1968 passageway linking it to the nave north
side, matching stone/steep roof per Section 7 (parish elevations are
not in the nomination photos, so its openings follow the church
rhythm and are labelled inferred); tower slimmed/raised with taller
narrower belfry arches and finer crenellation; buttresses deepened
in three steps; stone string courses added. Anchor/footprint
unchanged. Pending re-judge.
Local frame u NE along the nave (west front u<0, chancel u>0), v NW
(south side v<0); origin = footprint ring vertex-mean, never NRHP pt.
Stages 1-3 only; candidate.gltf == rounds/stage-3.gltf. No generic
generator, no photo textures. Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': '0012483f-db52-4e7a-aa66-8d8bfb2d1dc1', 'version': 2, 'outline': [[-104.8163561, 41.1361689], [-104.8166876, 41.1360425], [-104.8165194, 41.1357719], [-104.8162772, 41.1358638], [-104.8162464, 41.1358355], [-104.8161713, 41.1358597], [-104.8161874, 41.1359062], [-104.8161659, 41.1359385], [-104.8161847, 41.135983], [-104.8162464, 41.1359991], [-104.8163561, 41.1361689]]}]
import sys
from pathlib import Path
REF="70000673"; NAME="St. Mark's Episcopal Church"
GERS="0012483f-db52-4e7a-aa66-8d8bfb2d1dc1"
ANG=25; EAVE=7.2; TOTAL=20.1
WALL=[0.59,0.39,0.31,1]; ROOF=[0.30,0.27,0.26,1]; ACCENT=[0.24,0.20,0.38,1]
TEXTURE="stone"
ANCHOR=(-104.8163042, 41.1359369)
WKB="0103000000010000000b000000f7d8a72d3f345ac0bc1d86fb6d9144401e43119c44345ac0dc2e34d7699144402ce395da41345ac09f1b3ff9609144401c9eb9e23d345ac0ebda28fc63914440935e8a613d345ac06211c30e63914440c35b8c263c345ac0142cc4d963914440119a136a3c345ac06d29d65f659144401127e60f3c345ac037e2c96e66914440b77fc05e3c345ac0efe714e467914440935e8a613d345ac08964236b68914440f7d8a72d3f345ac0bc1d86fb6d914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.6])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Nave u -23..2, v -8..6; chancel u 2..10.5, v -4.5..3.5;
# 1925 tower u 2..9, v -12.2..-5 (SE of the nave/chancel junction,
# matching the outline's southern protrusion); west porch u -25..-23.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6)
    s.B.c=s.T(-6,-1)
    # Stage 1 massing: steep nave roof, lower chancel, square tower
    # with crenellated parapet, west entry porch, buttresses.
    s.prism([(-23,-8),(2,-8),(2,6),(-23,6)],0,EAVE,mat="wall")
    s.roof_gable(-23,2,-8,6,EAVE,13.4,axis="u",over=0.4)
    s.prism([(2,-4.5),(10.5,-4.5),(10.5,3.5),(2,3.5)],0,6.4,mat="wall")
    s.roof_gable(2,10.5,-4.5,3.5,6.4,11.2,axis="u",over=0.4)
    # Stage-5 tower: slimmed 7.0x7.2 -> 6.2x6.4 m, raised to 20.1 m.
    s.prism([(2.4,-11.8),(8.6,-11.8),(8.6,-5.4),(2.4,-5.4)],0,18.9,mat="wall")
    s.box(2.2,8.8,-12.0,-5.2,18.9,19.4,"wall")            # parapet
    for u in (2.9,4.25,5.6,6.95,8.1):                     # fine crenellation
        s.box(u-0.34,u+0.34,-12.05,-11.65,19.4,20.1,"wall")
        s.box(u-0.34,u+0.34,-5.55,-5.15,19.4,20.1,"wall")
    for v in (-10.9,-9.6,-8.3,-7.0,-5.9):
        s.box(2.15,2.55,v-0.34,v+0.34,19.4,20.1,"wall")
        s.box(8.45,8.85,v-0.34,v+0.34,19.4,20.1,"wall")
    s.prism([(-25,-4),(-23,-4),(-23,2),(-25,2)],0,4.6,mat="wall")
    s.roof_gable(-25,-23,-4,2,4.6,6.6,axis="u",over=0.3)
    for u in (-20,-14,-8,-2):                             # S buttresses, 3 steps
        s.box(u-0.85,u+0.85,-9.35,-7.9,0,2.6,"wall")
        s.box(u-0.72,u+0.72,-9.05,-7.9,2.6,5.2,"wall")
        s.box(u-0.55,u+0.55,-8.7,-7.9,5.2,7.0,"wall")
    for u in (-20,-14,-8,-2):                             # N buttresses
        s.box(u-0.85,u+0.85,5.9,7.35,0,2.6,"wall")
        s.box(u-0.72,u+0.72,5.9,7.05,2.6,5.2,"wall")
        s.box(u-0.55,u+0.55,5.9,6.7,5.2,7.0,"wall")
    for u,v in ((2.4,-11.8),(8.6,-11.8),(2.4,-5.4),(8.6,-5.4)):  # tower corners
        s.box(u-0.65,u+0.65,v-0.65,v+0.65,0,13.2,"wall")
    # Stage-5 complex completion: 1912 parish house in the northern
    # outline (matching stone, steep shingled gable, buttressed) and
    # the 1968 passageway linking its south side to the nave.
    s.prism([(-23,9),(6,9),(6,24),(-23,24)],0,6.8,mat="wall")
    s.roof_gable(-23,6,9,24,6.8,11.6,axis="u",over=0.4)
    s.prism([(-9,6),(1,6),(1,9.2),(-9,9.2)],0,4.4,mat="wall")
    s.roof_gable(-9,1,6,9.2,4.4,6.1,axis="u",over=0.3)
    for u in (-20,-14,-8,-2,4):                           # parish N buttresses
        s.box(u-0.7,u+0.7,23.9,25.0,0,4.6,"wall")
        s.box(u-0.52,u+0.52,23.9,24.65,4.6,6.4,"wall")
    s.chimney(-18,16.5,10.2,13.0,w=1.1,mat="wall")
    if stage<2: return s
    # Stage 2 openings/features. South nave: tall stained-glass
    # pointed windows between buttresses + clerestory slits above.
    for u in (-21.5,-17,-11,-5):
        s.win(((u-0.95,-8.0),(u+0.95,-8.0)),0.5,1.8,1.6,6.4,"gothic")
        s.win(((u-0.4,-8.0),(u+0.4,-8.0)),0.5,0.75,6.6,7.15,"gothic")
    for u in (-21.5,-17,-11,-5):                          # north nave
        s.win(((u+0.95,6.0),(u-0.95,6.0)),0.5,1.8,1.6,6.4,"gothic")
    # West front: great pointed window over the porch, entry arch.
    s.win(((-23,-2.6),(-23,0.6)),0.5,3.0,5.2,10.6,"gothic")
    s.win(((-25,-2.0),(-25,0.0)),0.5,1.8,0.3,3.6,"gothic")
    s.steps(((-25,-2.6),(-25,0.6)),0.5,w=2.6,top=0.35,n=2)
    # Chancel south + east altar windows.
    s.win(((5.2,-4.5),(7.4,-4.5)),0.5,2.0,1.7,5.9,"gothic")
    s.win(((10.5,-2.6),(10.5,0.6)),0.5,3.0,1.7,7.6,"gothic")
    # Tower: paired belfry arches each face, slit windows, S door arch.
    for u in (4.35,6.65):                                 # taller, narrower belfry
        s.win(((u-0.42,-11.8),(u+0.42,-11.8)),0.5,0.82,14.2,18.2,"gothic")
        s.win(((u+0.42,-5.4),(u-0.42,-5.4)),0.5,0.82,14.2,18.2,"gothic")
    for v in (-9.9,-7.3):
        s.win(((8.6,v-0.42),(8.6,v+0.42)),0.5,0.82,14.2,18.2,"gothic")
        s.win(((2.4,v+0.42),(2.4,v-0.42)),0.5,0.82,14.2,18.2,"gothic")
    s.win(((5.2,-11.8),(5.8,-11.8)),0.5,0.55,8.8,10.8,"gothic")
    s.win(((8.6,-8.9),(8.6,-8.3)),0.5,0.55,8.8,10.8,"gothic")
    s.win(((4.5,-11.8),(6.5,-11.8)),0.5,1.85,0.3,4.4,"gothic")
    # Parish house openings (inferred rhythm, matching style): tall
    # pointed hall windows north, smaller windows south/west/east,
    # north entrance; passageway windows + west foyer entry.
    for u in (-17,-11,1):
        s.win(((u+0.85,24),(u-0.85,24)),0.5,1.6,1.5,5.9,"gothic")
    for u in (-20,-14,3.5):
        s.win(((u-0.7,9),(u+0.7,9)),0.5,1.3,1.6,5.2,"gothic")
    for v in (13,16.5,20):
        s.win(((-23,v+0.7),(-23,v-0.7)),0.5,1.3,1.6,5.2,"gothic")
        s.win(((6,v-0.7),(6,v+0.7)),0.5,1.3,1.6,5.2,"gothic")
    s.win(((-5.2,24),(-3.8,24)),0.5,1.3,0.3,3.6,"gothic")
    s.steps(((-3.2,24),(-5.8,24)),0.5,w=2.2,top=0.35,n=2)
    for u in (-7,-4,-1):
        s.win(((u-0.55,6),(u+0.55,6)),0.5,1.0,1.2,3.7,"gothic")
    s.win(((-9,6.9),(-9,8.4)),0.5,1.4,0.3,3.4,"gothic")
    for u in (-17,-5):                                    # parish N dormers
        s.box(u-0.8,u+0.8,20.6,22.4,8.2,9.9,"wall")
        s.roof_gable(u-0.8,u+0.8,20.6,22.4,9.9,10.8,axis="v",over=0.15)
        s.win(((u+0.45,22.4),(u-0.45,22.4)),0.5,0.85,8.5,9.7,"rect")
    # Nave roof dormers (south slope, per SE photo).
    for u in (-16,-7):
        s.box(u-0.8,u+0.8,-6.4,-4.6,8.6,10.3,"wall")
        s.roof_gable(u-0.8,u+0.8,-6.4,-4.6,10.3,11.2,axis="v",over=0.15)
        s.win(((u-0.45,-6.4),(u+0.45,-6.4)),0.5,0.85,8.9,10.1,"rect")
    s.cone(-23,-1,0.16,12.9,14.1,mat="accent",seg=6)      # W gable cross finial
    s.cone(10.5,-0.5,0.16,10.7,11.8,mat="accent",seg=6)
    if stage<3: return s
    # Stage 3 materials/refinement: stone watertable, string courses,
    # tower stage bands, buttress caps, porch arch surround.
    s.band(-23,2,-8,6,0,0.9,mat="trim",off=0.16)
    s.band(2,10.5,-4.5,3.5,0,0.9,mat="trim",off=0.16)
    s.band(2.4,8.6,-11.8,-5.4,0,1.1,mat="trim",off=0.18)
    s.band(2.4,8.6,-11.8,-5.4,7.6,8.05,mat="trim",off=0.14)
    s.band(2.4,8.6,-11.8,-5.4,13.5,14.0,mat="trim",off=0.16)
    # Stone coursing/string courses (stage-5 contrast) + parish bands.
    for h in (3.5,5.7):  # tower coursing only; nave/parish bands
        # would cross the tall windows, so their contrast is the
        # watertable/eave bands and buttress caps below.
        s.band(2.4,8.6,-11.8,-5.4,h,h+0.28,mat="trim",off=0.1)
    s.band(-23,6,9,24,0,0.9,mat="trim",off=0.16)
    s.band(-23,6,9,24,6.35,6.8,mat="trim",off=0.18)
    s.band(-9,1,6,9.2,0,0.8,mat="trim",off=0.14)
    s.band(-23,2,-8,6,EAVE-0.45,EAVE,mat="trim",off=0.18)
    for u in (-20,-14,-8,-2):
        s.box(u-0.95,u+0.95,-9.45,-7.85,2.45,2.78,"trim")
        s.box(u-0.82,u+0.82,-9.15,-7.85,5.05,5.38,"trim")
        s.box(u-0.95,u+0.95,5.85,7.45,2.45,2.78,"trim")
        s.box(u-0.82,u+0.82,5.85,7.15,5.05,5.38,"trim")
    for u in (-20,-14,-8,-2,4):
        s.box(u-0.82,u+0.82,23.85,25.1,4.45,4.78,"trim")
    s.box(-25.15,-24.85,-2.5,0.5,3.5,4.15,"trim")
    if stage<5: return s
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage-5: nave eave 7.2 m, ridge 13.4 m, slimmed tower 20.1 m; 1912 parish house + 1968 passageway modelled in northern outline (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
