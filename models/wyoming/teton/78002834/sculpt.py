#!/usr/bin/env python3
"""St. John's Episcopal Church and Rectory, 132 N. Glenwood, Jackson (78002834), 2 contributing.
Evidence read/seen: NPS nomination Section 7 + Photos fetched cache-first paced to shared Wyoming NPS cache 2026-12-31 (church looking W/S/N/E, rectory looking W/N; Bldg 3 frame rectory photo is noncontributing, not modelled). Church (1916): one-story log, sanctuary approx 60x24 ft, log gable ends, sharply pitched composition-shingle roof, south log sacristy 14x14 ft capped by bell tower with cross 35 ft above ground, entrance moved west to east face 1935, three stained-glass windows, other windows diamond panes. Rectory (1911): L-shaped two-story log, approx 60x25 ft proper + 26x24 ft leg, log gable ends, steeply pitched asphalt/cedar shingle roof, large covered east porch, smaller west porch, 12-light double-hung sashes, distinctive second-story dormer series.
Match: candidates 9792a9f7 v2 (point-in-footprint, 647.0 m2, height 6.70 m) + 7049021d v2 (14.6 m, 512.9 m2, height 7.05 m) modelled together at documented sizes in their west/north portions; both outlines are far larger than the historic buildings and merge the east parish hall / south frame rectory (noncontributing per nomination continuation). footprintProblem merged-with-noncontributing (single value). Anchor = mean of all ring vertices of both footprints, never NRHP point. No generator, no photo textures, no Mapillary, no Overpass. Stage 5 fix (judge mean 2.80, held merged/too-big): bell tower rebuilt as tall tapered shingle spire over sacristy with open belfry + cross to documented 35 ft; church stained/diamond windows placed on outward faces both long elevations (stage-3 south windows offset inward, hidden); rectory eaves lowered with tall dormers breaking eave line, larger east porch, paler sash glass. Placement verified: nave south wall to rectory north wall 7.2 m = 23.6 ft, approx documented 25 ft separation (sacristy protrudes south of nave). candidate == stage-5, pending re-judge."""
FOOTPRINTS=[{'gersId': '9792a9f7-9e03-4531-a0a9-d2083cbf78ab', 'version': 2, 'outline': [[-110.7649427, 43.4817473], [-110.7649438, 43.4816239], [-110.7646703, 43.4816297], [-110.764654, 43.4815423], [-110.7644614, 43.481545], [-110.7644626, 43.4817501], [-110.7646493, 43.4817499], [-110.764648, 43.4817038], [-110.764734, 43.4817038], [-110.764734, 43.4817497], [-110.7649427, 43.4817473]]}, {'gersId': '7049021d-bfdc-4537-b6c4-f09758a73815', 'version': 2, 'outline': [[-110.7647049, 43.4816186], [-110.7649298, 43.4816169], [-110.7649292, 43.4815712], [-110.764967, 43.4815709], [-110.7649662, 43.4815084], [-110.7649231, 43.4815087], [-110.7649229, 43.4814893], [-110.7649609, 43.481489], [-110.7649601, 43.4814305], [-110.7648058, 43.4814317], [-110.7648053, 43.4813975], [-110.7646588, 43.4813986], [-110.7646611, 43.4815661], [-110.7647042, 43.4815658], [-110.7647049, 43.4816186]]}]
REF="78002834"; NAME="St. John's Episcopal Church and Rectory"
GERS="9792a9f7-9e03-4531-a0a9-d2083cbf78ab"
WALL=[0.46, 0.34, 0.23, 1]; ROOF=[0.34, 0.30, 0.26, 1]; ACCENT=[0.38, 0.52, 0.54, 1]
TEXTURE="clapboard"
ANCHOR=(-110.7647833, 43.4815795)
WKB="0103000000010000000b00000018f439d2f4b05bc0d93741e5a9bd4540ca11d7d6f4b05bc06abc19daa5bd45403eaeb25bf0b05bc02224c10aa6bd45405bb05417f0b05bc00012972da3bd45407b0382efecb05bc0b2463d44a3bd4540f8808af4ecb05bc0202cbefca9bd4540321a9e03f0b05bc0f6ac10fba9bd4540ea3c2afeefb05bc0f1ad5978a8bd4540ea08e066f1b05bc0f1ad5978a8bd4540ea08e066f1b05bc0cd2d63f9a9bd454018f439d2f4b05bc0d93741e5a9bd4540"
ANG=0; EAVE=4.9; TOTAL=11.0
NOTE='Two log buildings modelled together at documented sizes inside merged footprints; church tower cross 35 ft documented (11.0 m modelled), rectory ridge 8.7 m estimated from photos; pending judge (see README).'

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
def win(s,u,v,w,h0,h1,kind="rect",face="S",mat="accent"):
    if face=="S": seg=((u+w/2,v),(u-w/2,v))
    elif face=="N": seg=((u-w/2,v),(u+w/2,v))
    elif face=="E": seg=((u,v+w/2),(u,v-w/2))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def cross(s,u,v,h0,h1,mat="trim"):
    s.box(u-0.07,u+0.07,v-0.07,v+0.07,h0,h1,mat)
    s.box(u-0.42,u+0.42,v-0.07,v+0.07,h1-0.55,h1-0.38,mat)

# Plan coords x=east,y=north (ANG=0). Church nave north, sacristy/tower
# south-west; rectory main N-S with west leg at south, east porch.
NAVE=(-12.5,5.8,10.5,17.8); SAC=(-12.5,-8.2,6.2,10.5)
RECT=(-7.0,0.6,-15.0,3.3); LEG=(-14.5,-7.0,-15.0,-7.7)
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-4,2)
    # Stage 1 massing: log church + sacristy + bell tower; L rectory.
    s.prism([(NAVE[0],NAVE[2]),(NAVE[1],NAVE[2]),(NAVE[1],NAVE[3]),(NAVE[0],NAVE[3])],0,3.6,mat="wall")
    s.roof_gable(*NAVE,3.6,7.3,axis="u",over=0.45)
    s.prism([(SAC[0],SAC[2]),(SAC[1],SAC[2]),(SAC[1],SAC[3]),(SAC[0],SAC[3])],0,3.4,mat="wall")
    # Tall tapered shingle-clad bell tower over the 14x14 ft sacristy
    s.B.mansard_rect(-12.45,-8.25,6.25,10.45,3.3,8.55,1.18,mat="roof")
    s.box(-11.2,-9.5,7.5,9.2,8.55,9.5,"accent")  # open belfry dark core
    for u in (-11.25,-9.45):
        for v in (7.45,9.25): s.box(u-0.11,u+0.11,v-0.11,v+0.11,8.55,9.55,"wall")
    s.box(-11.35,-9.35,7.35,9.35,9.5,9.62,"wall")  # belfry plate
    s.pyramid(-10.35,8.35,1.25,1.25,9.62,10.35,mat="roof")
    for r in (RECT,LEG):
        s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],0,4.9,mat="wall")
    s.roof_gable(*RECT,4.9,8.4,axis="v",over=0.45)
    s.roof_gable(*LEG,4.9,8.0,axis="u",over=0.45)
    # Rectory covered east porch + smaller west porch (Section 7).
    s.box(0.6,3.1,-12.5,0.5,0,0.35,"trim")
    for v in (-12.2,-9.0,-5.8,-2.6,0.2): s.column(2.85,v,0.35,3.15,r=0.15,mat="trim")
    s.roof_shed_u(0.4,3.3,-12.7,0.7,3.7,3.05,over=0.15)
    s.box(-8.6,-7.0,0.5,3.3,0,0.35,"trim")
    for v in (0.8,3.0): s.column(-8.35,v,0.35,3.0,r=0.12,mat="trim")
    s.roof_shed_u(-8.8,-6.8,0.3,3.5,2.95,3.5,over=0.15)
    s.chimney(-3.2,-2.0,7.0,9.0,w=0.75,mat="trim")
    # Stage 2 openings/features: diamond/stained church windows, east
    # entrance (moved 1935), tower cross; rectory 12-light windows,
    # tall gabled dormer series both slopes, doors.
    cross(s,-10.35,8.35,10.3,11.0)
    s.B.c=s.T(-10.35,8.35)  # belfry openings on outward faces
    win(s,-10.35,7.5,0.95,8.7,9.45,"arch",face="S")
    win(s,-10.35,9.2,0.95,8.7,9.45,"arch",face="N")
    win(s,-11.2,8.35,0.95,8.7,9.45,"arch",face="W")
    win(s,-9.5,8.35,0.95,8.7,9.45,"arch",face="E")
    s.B.c=s.T(-3.3,14.15)  # church centre: windows offset outward
    win(s,5.8,14.15,1.5,0.15,2.9,"door",face="E")
    s.steps(((5.95,16.0),(5.95,12.3)),0.5,w=3.2,top=0.35,n=3)
    for u in (-5.5,-1.0,3.5):
        win(s,u,17.8,1.3,1.15,3.25,"rect",face="N")   # north diamond panes
        win(s,u,10.5,1.3,1.15,3.25,"arch",face="S")   # south stained glass (3 documented)
    win(s,-12.5,14.15,1.4,1.2,3.3,"arch",face="W")
    win(s,-10.35,6.2,1.1,0.15,2.6,"door",face="S")
    win(s,-12.5,8.35,0.9,1.2,2.5,"rect",face="W")   # sacristy window
    win(s,-8.2,8.35,0.9,1.2,2.5,"rect",face="E")
    s.B.c=s.T(-3.2,-6.0)  # rectory centre: windows offset outward
    for v in (-13.5,-10.5,-4.5,-1.5,1.8):
        win(s,0.6,v,1.15,0.95,2.75,"rect",face="E")
        win(s,0.6,v,1.15,3.15,4.55,"rect",face="E")
    win(s,0.6,-7.5,1.15,0.35,2.75,"door",face="E")
    for v in (-13.5,-10.5,-4.5,1.8):
        win(s,-7.0,v,1.05,0.95,2.7,"rect",face="W")
    for u in (-12.6,-10.7,-8.8):
        win(s,u,-15.0,1.1,0.95,2.75,"rect",face="S")
        win(s,u,-15.0,1.1,3.15,4.55,"rect",face="S")
    win(s,-3.2,3.3,1.25,3.15,4.6,"rect",face="N"); win(s,-3.2,3.3,1.25,0.95,2.8,"rect",face="N")
    win(s,-3.2,-15.0,1.25,5.6,7.0,"rect",face="S")
    for v in (-12.0,-8.0,-4.0,0.0):
        s.dormer(0.35,v,"E",4.3,w=1.7,h=2.0,depth=2.6)
        s.dormer(-6.75,v,"W",4.3,w=1.7,h=2.0,depth=2.6)
    # Stage 3 materials: horizontal log courses with pale chinking,
    # white window/porch trim bands, stone base bands.
    for r,eave in ((NAVE,3.6),(SAC,3.4),(RECT,4.9),(LEG,4.9)):
        h=0.55
        while h<eave-0.2:
            s.band(r[0],r[1],r[2],r[3],h,h+0.07,mat="trim",off=0.045); h+=0.55
        s.band(r[0],r[1],r[2],r[3],0,0.45,mat="trim",off=0.09)
        s.band(r[0],r[1],r[2],r[3],eave-0.28,eave,mat="trim",off=0.13)
    s.band(-12.45,-8.25,6.25,10.45,3.3,3.55,mat="trim",off=0.1)  # tower base flashing
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprintProblem merged-with-noncontributing/too-big, placement estimated in merged outlines"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
