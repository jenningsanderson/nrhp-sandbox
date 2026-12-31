#!/usr/bin/env python3
"""Hynds Lodge, Curt Gowdy State Park, Cheyenne (84003685).
Evidence read/seen: NPS nomination Section 7 + Photos in shared Wyoming
NPS cache (fetched 2026-12-31; front+gabled end, rear/side in snow,
interior not modelled). 1922 lodge of native rough-cut stone laid in
courses, 1-1/2 story side gable, rectangular shape, built into a
hillside among granite formations (site not modelled); clay tile roof
and ridge pole, massive stone chimney at back center, shingled porch
roof end. The roof extends over the full front porch with massive stone
supports; front facade has four large double-hung 8-over-1 windows with
flat stone sills and two modern wooden doors regularly spaced with plain
surrounds; four bays on the first-floor gable ends and one window in the
half story; porch foundation above grade, roofline at ground level in
back; metal fire stairs on the north end. Nomination includes only the
lodge.
Match: top candidate 326a4160 v2 named "Hynds Lodge"
(OSM+Microsoft ML, 260.5 m2, height 3.52 m, name-sim 1.00, score 25.0);
the NRHP locator point sits 49.8 m from the named footprint, but name
plus the 17.6x14.8 m rectangle (porch included) make identity firm.
footprintProblem: none (point offset recorded). Local frame ANG=77:
u NNE along the long front, v NW to the rear; porch front v=-7.4,
front wall v=-4.2, rear v=7.2, gable ends u=+/-8.8.
Stages 1 massing/roof/porch, 2 openings/features, 3 stone coursing.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '326a4160-6c91-4e8e-a576-f029ab921cfc', 'version': 2, 'outline': [[-105.2560803, 41.196535], [-105.2560321, 41.1966894], [-105.2562038, 41.1967198], [-105.2562521, 41.1965654], [-105.2560803, 41.196535]]}]
REF="84003685"; NAME="Hynds Lodge"
GERS="326a4160-6c91-4e8e-a576-f029ab921cfc"
WALL=[0.62,0.58,0.50,1]; ROOF=[0.55,0.32,0.24,1]; ACCENT=[0.30,0.22,0.16,1]
TEXTURE="stone"; ANG=77; EAVE=3.4; TOTAL=7.6
ANCHOR=(-105.2561421, 41.1966274)
WKB="010300000001000000050000009769a09e63505ac07ac2120f289944407a0e76d462505ac0243c461e2d99444019879fa465505ac0e2bc491d2e9944400142356f66505ac03843160e299944409769a09e63505ac07ac2120f28994440"
NOTE="1-1/2 story rough-cut stone, clay tile side-gable roof over full front porch; porch eave 3.4 m (Overture height 3.52 m), ridge 7.6 m estimated from photos; pending judge (see README)."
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
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    seg=((u-w/2,v),(u+w/2,v)) if face in "SN" else ((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
MAIN=(-8.8,8.8,-4.2,7.2)
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0.0,0.0)
    # Stage 1 massing: stone rectangle, one clay-tile side-gable roof
    # carried over the full front porch, massive stone porch supports.
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],0,3.4,mat="wall")
    s.box(-8.8,8.8,-4.38,-4.02,3.4,5.3,"wall")       # front wall up to roof slope
    s.roof_gable(-8.8,8.8,-7.6,7.6,3.4,7.6,axis="u",over=0.4)
    s.box(-8.9,8.9,-7.5,-4.0,0,0.45,"trim")          # porch deck/foundation
    for u in (-8.2,-4.1,0.0,4.1,8.2):                # massive stone supports
        s.box(u-0.38,u+0.38,-7.35,-6.6,0.45,3.45,"wall")
    s.box(-0.85,0.85,6.9,8.15,0,8.5,"wall")          # massive rear stone chimney
    if stage<2: return s
    # Stage 2 openings: four large 8-over-1 front windows and two wooden
    # doors regularly spaced; gable-end bays + half-story window; rear.
    for u in (-6.6,-2.2,2.2,6.6): win(s,u,-4.2,1.25,1.0,3.25)
    for u in (-4.4,4.4): win(s,u,-4.2,1.15,0.45,2.95,kind="door")
    for u,face in ((-8.8,"W"),(8.8,"E")):
        for v in (-2.2,1.2,4.6): win(s,u,v,1.05,1.0,3.1,face=face)
        win(s,u,0.2,0.85,4.7,6.1,face=face)
    for u in (-6.0,-2.5,2.5,6.0): win(s,u,7.2,0.95,1.2,2.9,face="N")
    # Porch rails between supports and entry steps.
    for u0,u1 in ((-7.8,-4.5),(-3.7,-0.4),(0.4,3.7),(4.5,7.8)):
        s.rail(((u0,-7.0),(u1,-7.0)),0.45,1.45,n=7)
    s.steps(((-1.1,-7.7),(1.1,-7.7)),0.5,w=2.0,top=0.45,n=3)
    # Metal fire stairs on the north end, simplified.
    for k in range(6):
        s.box(8.95,9.75,-3.6+k*0.62,-3.0+k*0.62,0.4+k*0.5,0.55+k*0.5,"accent")
    s.rail(((9.7,-3.6),(9.7,0.2)),3.4,4.3,n=6)
    if stage<3: return s
    # Stage 3 materials: stone coursing lines, flat stone sills, ridge
    # pole, chimney cap, porch support caps.
    for h in (0.9,1.8,2.7):
        s.band(*MAIN,h,h+0.12,mat="trim",off=0.05)
    for u in (-6.6,-2.2,2.2,6.6):
        s.box(u-0.78,u+0.78,-4.42,-4.08,0.82,1.0,"trim")
    s.box(-9.15,9.15,-0.16,0.16,7.55,7.82,"trim")    # clay ridge pole
    s.box(-1.0,1.0,6.78,8.28,8.28,8.55,"trim")
    for u in (-8.2,-4.1,0.0,4.1,8.2):
        s.box(u-0.46,u+0.46,-7.42,-6.52,3.2,3.45,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
