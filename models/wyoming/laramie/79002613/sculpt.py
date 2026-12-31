#!/usr/bin/env python3
"""Keefe Row, E. 22nd St. and Evans Ave, Cheyenne (79002613).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; photos viewed).
Nine 1890s brick cottages (414, 413/419 E. 22nd; 2103/2109, 2115-2121
Evans), L configuration on Block 236 plus mirror house across 22nd.
Each essentially rectangular, twice as long as wide, 1.5 stories, steep
gable roofs ridge over 30 ft, small frame porches, one veranda/loggia,
chimneys, frame gable dormers and full-height gable wall dormers with
masonry bays; red brick + rusticated sandstone (battered foundations,
sills, keystone basket-handle/semicircular arches, fan-cut lintels),
three-course watertable, 9-ft first story, relief stringcourse, attic
story, corbelled chimneys, painted softwood gingerbread, leaded stained
glass transoms/Diocletian flanks. Group A 414: Diocletian window +
veranda; B 413/419: basket-handle attic windows, no fireplaces;
C 2103/2109: Diocletian; D 2115-2121: wood-faced gable ends, rectilinear
windows, dormer walls, no dormers.
Match PARTIAL/defensible: the three large candidate footprints
07759b04/fcc4dca5/13b9a2f6 v3, each 91.1 m2, polygon-overlap 1.00,
approx 12.4x7.5 m in a row along Evans Ave, modelled as three cottages
with group variations (rectilinear/wood gable, Diocletian, basket-arch)
without assigning street addresses; the other six cottages and the two
small 38.6 m2 candidates (likely outbuildings) are NOT modelled.
footprintProblem one-of-several. ANG=25: u NE (depth from Evans front
at low u), v NW along the row.
Anchor is the footprint ring vertex-mean, never NRHP point.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '07759b04-fcc5-45bc-849e-7064121e90fa', 'version': 3, 'outline': [[-104.8138539, 41.1393842], [-104.8137208, 41.1394329], [-104.8137591, 41.1394923], [-104.8138923, 41.1394436], [-104.8138539, 41.1393842]]}, {'gersId': 'fcc4dca5-d0df-4f17-8d1c-370ace6d5d6f', 'version': 3, 'outline': [[-104.8139089, 41.1394668], [-104.8137757, 41.1395155], [-104.8138141, 41.1395749], [-104.8139472, 41.1395262], [-104.8139089, 41.1394668]]}, {'gersId': '13b9a2f6-cec3-4402-873a-b16fc5e35894', 'version': 3, 'outline': [[-104.8139611, 41.139547], [-104.8138279, 41.1395957], [-104.8138662, 41.1396551], [-104.8139994, 41.1396064], [-104.8139611, 41.139547]]}]
REF="79002613"; NAME='Keefe Row'
GERS="07759b04-fcc5-45bc-849e-7064121e90fa"
WALL=[0.55, 0.3, 0.23, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.2, 0.24, 0.3, 1]
TEXTURE="brick"
ANCHOR=(-104.8138606, 41.1395201)
WKB="01030000000100000005000000360eab2e16345ac0214a6a57d7914440cc04680014345ac044bef0efd8914440a2540ca114345ac09c4539e2da914440d7bdbacf16345ac079d1b249d9914440360eab2e16345ac0214a6a57d7914440"
ANG=25
NOTE='Stage-5 fix on PARTIAL 3 of 9 cottages (no invented footprints for other six): gabled pedimented porches, pale wood gable, dormer-wall/Diocletian/basket lights, sandstone arches/sills/stringcourse, corbelled chimneys; held pending re-judge.'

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
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def rect(s,r,h0,h1,mat="wall",cap=None):
    s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],h0,h1,mat=mat,cap=cap)

EAVE=5.0; TOTAL=9.2
CENTERS=[-10.1,0.1,10.0]  # three Evans cottages, S to N along v
def build(stage=3):
    s=sculptor(0,0)
    # Stage 1 massing: three 1.5-story brick cottages, steep gables
    # (ridge along u), front porches, side dormer walls, chimneys.
    for c in CENTERS:
        r=(-6.2,6.2,c-3.7,c+3.7); rect(s,r,0,EAVE)
        s.roof_gable(*r,EAVE,TOTAL,axis="u")
        s.box(-8.0,-6.2,c-2.6,c+0.6,0,0.45,"trim")    # porch deck
        if stage>=5:  # frame gabled/pedimented porch, gable to street
            s.roof_gable(-8.05,-6.0,c-2.65,c+0.65,3.1,4.2,axis="u",over=0.12)
        else:
            s.roof_hip(-8.0,-6.0,c-2.6,c+0.6,3.1,3.9,0.9)
        s.box(-1.2,1.8,c+3.7,c+4.15,0,6.4,"wall")     # dormer wall bay
        s.roof_gable(-1.2,1.8,c+3.6,c+4.25,6.4,7.6,axis="v",over=0.1)
        s.chimney(3.4,c+1.6,7.4,9.9,w=0.8)
    if stage<2: return s
    # Stage 2 openings: front door/window + group attic windows
    # (rectilinear, Diocletian arch, basket arch), side windows,
    # porch columns, dormer-wall windows.
    kinds=["rect","arch","arch"]
    for c,kind in zip(CENTERS,kinds):
        win(s,-6.2,c-1.0,1.1,0.45,2.9,"door",face="W")
        win(s,-6.2,c+1.7,1.15,1.1,3.3,face="W")
        win(s,-6.2,c+0.3,1.5 if kind=="arch" else 1.0,5.7,7.6,kind,face="W")
        for u in (-4.2,-1.5,3.8):
            win(s,u,c-3.7,1.0,1.15,3.3,face="S")
            win(s,u,c+3.7,1.0,1.15,3.3,face="N") if u!= -1.5 else None
        win(s,0.3,c+4.15,1.0,1.2,3.4,face="N"); win(s,0.3,c+4.15,0.9,4.4,6.1,face="N")
        for v in (c-2.3,c-1.0,c+0.3):
            s.column(-7.8,v,0.45,3.1,r=0.09)
        s.rail(((-7.85,c-2.5),(-7.85,c+0.5)),0.45,1.3,n=7)
        win(s,6.2,c,1.0,1.2,3.3,face="E"); win(s,6.2,c,0.9,5.6,7.2,face="E")
    if stage<3: return s
    # Stage 3 materials: sandstone foundation/watertable/stringcourse,
    # wood-faced gable (south cottage), stained-glass accents, barge
    # brackets, corbelled chimney caps.
    for i,c in enumerate(CENTERS):
        r=(-6.2,6.2,c-3.7,c+3.7)
        s.band(*r,0,0.65,mat="trim",off=0.1)           # sandstone base
        s.band(*r,2.85,3.12,mat="trim",off=0.09)       # stringcourse
        s.band(*r,EAVE-0.35,EAVE,mat="trim",off=0.08)
        win(s,-6.28,c-1.0,1.15,2.95,3.45,"arch",mat="trim",face="W")
        s.brackets(((-6.35,c-3.4),(-6.35,c+3.4)),5.6,n=8)
    if stage<5:
        s.box(-6.38,-6.18,-11.6,-8.6,5.0,7.4,"accent")  # wood gable (D)
    if stage<5: return s
    # Stage 5: pale painted-wood gable with siding lines + rectilinear
    # window (not glazing), porch gingerbread/turned columns, extra
    # dormer-wall + attic lights, sandstone detail. Still 3 of 9:
    # remaining six have no assigned footprints here, none invented.
    s.box(-6.4,-6.2,-11.55,-8.65,5.0,7.35,"trim")
    for h in (5.45,5.95,6.45,6.95):
        s.box(-6.44,-6.36,-11.5,-8.7,h,h+0.09,"accent")
    win(s,-6.46,-10.1,1.0,5.65,7.55,"rect",face="W")
    s.box(-6.5,-6.38,-10.75,-9.45,5.5,5.68,"trim")
    for i,c in enumerate(CENTERS):
        r=(-6.2,6.2,c-3.7,c+3.7)
        s.band(*r,2.8,3.18,mat="trim",off=0.14)        # stringcourse relief
        s.band(*r,0,0.72,mat="trim",off=0.15)          # battered base
        # sandstone arch + sill on front window, stained transom
        win(s,-6.3,c+1.7,1.35,3.05,3.62,"arch",mat="trim",face="W")
        s.box(-6.42,-6.24,c+1.0,c+2.4,0.92,1.12,"trim")
        win(s,-6.32,c-1.0,1.0,2.98,3.42,"arch",face="W")
        # dormer-wall windows (both levels, side bay) + bay light
        win(s,-0.9,c+4.22,0.85,1.2,3.3,face="N")
        win(s,1.1,c+4.22,0.85,4.35,6.05,face="N")
        win(s,-6.24,c+2.85,0.8,1.15,3.25,face="W")
        # attic lights: Diocletian flanks (mid/north), basket sill
        if i>0:
            for dv in (-1.25,1.85):
                win(s,-6.28,c+dv,0.55,5.75,6.85,"arch",mat="trim",face="W")
        s.box(-6.4,-6.22,c-0.55,c+1.15,5.45,5.68,"trim")
        # porch frieze, gingerbread brackets, turned columns, balustrade
        s.box(-8.02,-7.82,c-2.62,c+0.62,2.72,3.12,"trim")
        s.brackets(((-7.95,c-2.45),(-7.95,c+0.45)),2.72,n=7)
        for v in (c-2.35,c-1.0,c+0.35):
            s.column(-7.85,v,0.45,3.1,r=0.13)
            s.cyl(-7.85,v,0.19,2.25,2.55,mat="trim",seg=8)
            s.cyl(-7.85,v,0.18,0.65,0.9,mat="trim",seg=8)
        s.rail(((-7.9,c-2.5),(-7.9,c+0.5)),0.45,1.32,n=10)
        # corbelled chimney: stepped caps + pots
        s.box(2.82,3.98,c+1.02,c+2.18,9.55,9.82,"trim")
        s.box(2.98,3.82,c+1.18,c+2.02,9.82,10.02,"wall")
        s.cyl(3.4,c+1.6,0.24,10.0,10.32,mat="trim",seg=8)
        # stepped bargeboard trim up the front gable slopes
        for k in range(6):
            f=k/6; h=5.15+3.55*f; dv=3.45*(1-f)
            s.box(-6.42,-6.24,c-dv-0.22,c-dv+0.22,h,h+0.24,"trim")
            s.box(-6.42,-6.24,c+dv-0.22,c+dv+0.22,h,h+0.24,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
