#!/usr/bin/env python3
"""1906 rectangular 2-storey red-brick, cut-stone trim, gable roof, 25 ft x 100 ft street-to-alley, west front 2nd St arched COLLEGE INN BAR storefront, paired upper windows, pedimented parapet, projecting signs, plain south alley wall. Photos viewed. REASSIGNED named footprint, MERGED outline 37.1x13.5 m vs stated 7.6x30.5 m; principal southern strip modelled only.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (HELD mean 2.6 merged/too-big): paired upper windows+stone trim, glass-block flanks, recessed door, sign band, shallow pediment, blade signs, south plain, north windows removed."""
FOOTPRINTS=[{'gersId': 'fffbeebc-b6f5-4d4e-9656-96e58b54a328', 'version': 2, 'outline': [[-105.385243, 42.7596618], [-105.3851394, 42.7596613], [-105.3847887, 42.7596598], [-105.3847884, 42.7597081], [-105.3848332, 42.7597083], [-105.3848326, 42.759778], [-105.3849152, 42.7597783], [-105.3849153, 42.7597681], [-105.3851385, 42.7597691], [-105.3851384, 42.7597819], [-105.385242, 42.7597824], [-105.3852426, 42.75971], [-105.385243, 42.7596618]]}]
import math, sys
from pathlib import Path
REF = '79002608'; NAME = 'College Inn Bar'
GERS = 'fffbeebc-b6f5-4d4e-9656-96e58b54a328'
ANG = 0; EAVE = 7.6; TOTAL = 9.3
WALL = [0.46, 0.23, 0.18, 1]; ROOF = [0.33, 0.3, 0.28, 1]
ACCENT = [0.8, 0.74, 0.62, 1]; TEXTURE = 'brick'
ANCHOR = (-105.3850181, 42.7597306)
WKB = '0103000000010000000d000000d48041d2a7585ac0a0820d993c614540abd9b91fa6585ac0b7c4db943c614540b497c860a0585ac0ff8a46883c6145405578865fa0585ac0ce00721d3e614540901a6e1ba1585ac0f87f1f1f3e614540d1dbe918a1585ac0321ccf6740614540eeee5c73a2585ac0f15a536a40614540b94ec873a2585ac0a405c314406145408d7bf31ba6585ac07481261d40614540c31b881ba6585ac0df4b868840614540ecc20fcea7585ac0c709b88c40614540aa0194d0a7585ac0da38622d3e614540d48041d2a7585ac0a0820d993c614540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def new_sculptor():
    return UVSculptor(PTS, T, _th, gable_panel_step=2.4)
def massing(s):
    s.walls(-18.38,12.1,-7.8,-0.2,0,EAVE)
    s.roof_gable(-18.38,12.1,-7.8,-0.2,EAVE,TOTAL,axis="u",over=0.3)

def openings(s):
    west=((-18.38,-0.2),(-18.38,-7.8))
    s.win(west,0.5,4.6,0.3,3.6,"arch")
    s.win(west,0.5,1.3,0.15,2.75,"door")
    for tt in (0.24,0.38,0.62,0.76): s.win(west,tt,0.85,4.85,6.95)
    east=((12.1,-7.8),(12.1,-0.2))
    s.win(east,0.5,1.1,0.15,2.7,"door")

def details(s):
    s.box(-18.72,-18.32,-7.55,-0.45,7.45,7.75,"trim")
    s.box(-18.66,-18.36,-4.45,-3.55,7.95,8.55,"trim")
    s.band(-18.38,12.1,-7.8,-0.2,7.25,7.6,"trim",0.08)
    s.band(-18.38,12.1,-7.8,-0.2,3.85,4.1,"trim",0.06)
    s.band(-18.38,12.1,-7.8,-0.2,0,0.45,"trim",0.05)
    s.box(-18.62,-18.34,-7.35,-5.95,0.25,2.85,"accent")
    s.box(-18.62,-18.34,-2.05,-0.65,0.25,2.85,"accent")
    s.box(-18.66,-18.36,-5.7,-2.3,3.15,3.75,"accent")
    for vc in (-5.98,-4.91,-3.09,-2.02):
        s.box(-18.6,-18.34,vc-0.55,vc+0.55,6.95,7.15,"trim")
        s.box(-18.6,-18.34,vc-0.55,vc+0.55,4.62,4.85,"trim")
        s.box(-18.56,-18.36,vc-0.32,vc+0.32,4.05,4.55,"trim")
    s.box(-19.35,-18.35,-1.15,-1.02,5.35,6.35,"accent")
    s.box(-19.35,-18.35,-1.15,-1.02,4.15,5.05,"accent")
    for v in (-7.72,-0.28):
        for h in (0.6,2.2,3.8,5.4,6.8): s.box(-18.58,-18.3,v-0.22,v+0.22,h,h+0.55,"trim")

def build():
    s = new_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, '2-storey bar, eave 7.6 m, gable/pediment top 9.3 m from photo (Overture ML height 5.54 m below eave, not used).')
EXTRAS = {"stage": 5, "status": "held-pending-rejudge", "heldReason": "HELD stage3 mean 2.6 too-big merged; stage5 fixes in README; match decision + footprintProblem + gaps in README; anchor unverified"}
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3, extras=EXTRAS))
