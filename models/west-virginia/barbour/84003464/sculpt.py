#!/usr/bin/env python3
"""Peck-Crim-Chesser House (14 N. Walnut St., Philippi).
Evidence: Victorian brick residence 1884, 2.5-story irregular plan, high pitched multiple gables with sawn bargeboards, green shingle roofs, decorative corbel-capped brick chimneys, arched attic windows with brick hoods/keystones, tall narrow sash with flat brick arches, triple bay windows segmental arches, rusticated stone sills/foundation, primary porch with ten Roman-Tuscan columns across front and part sides, parlor bay, rear porch and dependency, 1907 living-room addition. Photos: dark red brick, steep cross gables, wraparound porch, bay windows.
MATCH: Dist 0.1 m score 39.9, 278.9 m2 irregular footprint incl. porch/addition/dependency zone; accepted, merged trace flagged.
Frame u at 54 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003464"; NAME='Peck-Crim-Chesser House'; GERS="551df5fd-1a74-4be0-a0d8-c6f9bed145ab"
ANG=54; EAVE=7.4; TOTAL=11.6
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.3, 0.38, 0.34, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-80.03898538888888, 39.15320372222222)
FOOTPRINTS=[
 {'gersId': '551df5fd-1a74-4be0-a0d8-c6f9bed145ab', 'version': 2, 'outline': [[-80.0390248, 39.1532506], [-80.039129, 39.1531392], [-80.0390505, 39.153095], [-80.0390206, 39.153127], [-80.0389936, 39.1531119], [-80.0389708, 39.1531362], [-80.0389424, 39.1531202], [-80.0389216, 39.1531424], [-80.0389283, 39.1531622], [-80.0389229, 39.1531778], [-80.0388838, 39.1532195], [-80.0389162, 39.1532377], [-80.0388953, 39.15326], [-80.0389987, 39.1533183], [-80.0390092, 39.1533072], [-80.0390246, 39.1533159], [-80.0390517, 39.153287], [-80.039053, 39.1532589], [-80.0390248, 39.1532506]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000e9eedf617f0254c0d38b35b79d934340d0d4eb16810254c028deb7109a9343401e19abcd7f0254c02f17f19d98934340b33742507f0254c03a9160aa99934340363003df7e0254c07090b52b99934340efdf617f7e0254c0b76a8df799934340609b43087e0254c0b1ad557199934340e9c605b17d0254c0c3d08f2b9a934340e3d81fcd7d0254c0e0fda7d19a93434031a479b67d0254c093bc84549b93434007567a127d0254c003ce52b29c93434037925f9a7d0254c0d301ff4a9d934340f55db6427d0254c07ae40f069e934340894567f47e0254c06d301eef9f9343408f8f71207f0254c0e41e01929f934340542f09617f0254c0793afcda9f9343409b96b3d27f0254c073f38de89e934340e27327d87f0254c014a9d5fc9d934340e9eedf617f0254c0d38b35b79d934340",-80.03898538888888,39.15320372222222)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 6 (re-judge fix): porch identity made legible -- ten Roman-
    # Tuscan columns (8 front + 1 each side return) enlarged with pale
    # entablature, balustrade between columns and real side-return decks/
    # roofs wrapping one-third of each side; triple bays given segmental-
    # arch hoods and pale dividers so the three lights read as one group.
    # Stage-5 merged-trace honesty retained (dependency not modelled).
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # foundation slabs under house+porch only (no dependency zone)
    s.box(-13.1,1.5,-2.6,7.3,0,1.0,mat='trim')
    s.box(1.5,9.6,-6.1,8.4,0,1.0,mat='trim')
    s.box(3.7,7.3,8.4,10.55,0,1.0,mat='trim')  # parlor bay footing
    s.walls(-13.1,1.5,-2.6,5.8,1.0,7.4)
    s.roof_gable(-13.1,1.5,-2.6,5.8,7.4,10.8,axis='u',over=0.4)
    s.walls(1.5,9.6,-6.1,8.4,1.0,7.4)
    s.roof_gable(1.5,9.6,-6.1,8.4,7.4,11.2,axis='v',over=0.4)
    # wraparound porch: front deck/roof + side returns (one-third of each
    # side per nomination), ten Roman-Tuscan columns total
    s.box(-13.1,9.6,5.8,7.45,0.95,1.35,mat='trim')          # front deck
    s.box(-13.1,9.6,7.3,7.55,0.55,0.95,mat='trim')          # deck edge/fascia
    s.roof_shed_v(-13.1,9.6,5.7,7.6,4.55,4.12,over=0.12)
    s.box(-14.35,-13.1,2.7,7.45,0.95,1.35,mat='trim')       # west return deck
    s.roof_shed_u(-14.5,-13.0,2.6,7.6,4.12,4.55,over=0.1)
    s.box(9.6,10.75,5.2,8.4,0.95,1.35,mat='trim')           # east return deck
    s.roof_shed_u(9.5,10.9,5.1,8.55,4.55,4.12,over=0.1)
    # pale entablature carried on the columns, front + both returns
    s.box(-13.25,9.75,7.02,7.42,3.78,4.14,mat='trim')
    s.box(-14.42,-13.02,2.7,7.42,3.78,4.14,mat='trim')
    s.box(9.6,10.82,5.2,7.42,3.78,4.14,mat='trim')
    for u in (-12.5,-9.7,-6.9,-4.1,-1.3,1.5,4.3,7.1):
        s.column(u,7.22,1.35,3.82,r=0.17)
    s.column(-14.05,4.6,1.35,3.82,r=0.17)   # west return (9th)
    s.column(10.45,6.4,1.35,3.82,r=0.17)    # east return (10th)
    # balustrade between front columns (gap at centre steps u~-3.1 and
    # at the parlor bay u~5.5, which breaks the porch mid-section)
    for a,b in [(-12.5,-9.7),(-9.7,-6.9),(-6.9,-4.1),(-1.3,1.5),(1.5,4.3),(7.1,9.45)]:
        s.rail(((a,7.22),(b,7.22)),1.35,2.2,n=7)
    s.rail(((-14.05,4.6),(-14.05,7.22)),1.35,2.2,n=6)
    s.rail(((10.45,6.4),(9.6,7.22)),1.35,2.2,n=3)
    # parlor hex bay with triple tall windows, segmental arches
    # hex parlor bay in uv frame (flat front face) so its triple windows
    # sit on the actual faces, breaking the porch mid-section
    hexpts=[(5.5+1.7*math.cos(math.radians(60*k)),8.9+1.7*math.sin(math.radians(60*k))) for k in range(6)]
    s.prism(hexpts,1.0,7.0,mat='wall')
    s.cone(5.5,8.9,1.95,7.0,7.9,seg=6)
    W(((4.65,10.37),(6.35,10.37)),[0.5],1.25,1.9,4.7,'arch')  # very large central light
    W(((3.8,8.9),(4.65,10.37)),[0.5],0.85,1.9,4.7,'arch')
    W(((6.35,10.37),(7.2,8.9)),[0.5],0.85,1.9,4.7,'arch')
    W(((4.65,10.37),(6.35,10.37)),[0.5],0.95,5.3,6.9,'arch')
    # segmental-arch hood + pale dividers: three lights read as one triple bay
    s.box(4.5,6.5,10.3,10.58,4.78,5.08,mat='trim')
    s.box(4.88,5.06,10.3,10.55,1.85,4.75,mat='trim')
    s.box(5.94,6.12,10.3,10.55,1.85,4.75,mat='trim')
    # triple bay window group on east elevation
    W(((9.6,-1.2),(9.6,3.6)),[0.18,0.5,0.82],1.05,1.8,4.6,'arch')
    s.box(9.52,9.8,-1.05,3.45,4.68,4.98,mat='trim')  # segmental-arch hood over triple
    s.box(9.55,9.78,0.32,0.52,1.75,4.65,mat='trim')  # pale dividers between lights
    s.box(9.55,9.78,1.88,2.08,1.75,4.65,mat='trim')
    # regular tall narrow sash, all elevations, even rhythm
    W(((-13.1,5.8),(9.6,5.8)),[0.08,0.20,0.32,0.56,0.68,0.80,0.92],0.95,1.8,4.6,'arch')
    W(((-13.1,5.8),(9.6,5.8)),[0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92],0.9,5.2,7.1,'arch')
    W(((-13.1,5.8),(9.6,5.8)),[0.44],1.5,1.0,4.3,'door')
    W(((9.6,-6.1),(9.6,8.4)),[0.12,0.30,0.72,0.90],0.95,1.8,4.6,'arch')
    W(((9.6,-6.1),(9.6,8.4)),[0.12,0.30,0.50,0.72,0.90],0.9,5.2,7.1,'arch')
    W(((-13.1,5.8),(-13.1,-2.6)),[0.25,0.55,0.85],0.95,1.8,4.6,'arch')
    W(((-13.1,5.8),(-13.1,-2.6)),[0.25,0.55,0.85],0.9,5.2,7.1,'arch')
    W(((9.6,-6.1),(1.5,-6.1)),[0.2,0.45,0.7,0.9],0.95,1.8,4.6,'arch')
    W(((9.6,-6.1),(1.5,-6.1)),[0.2,0.45,0.7,0.9],0.9,5.2,7.1,'arch')
    W(((1.5,-2.6),(-13.1,-2.6)),[0.15,0.38,0.62,0.85],0.95,1.8,4.6,'arch')
    W(((1.5,-2.6),(-13.1,-2.6)),[0.15,0.38,0.62,0.85],0.9,5.2,7.1,'arch')
    # arched attic window with hood/keystone in each gable
    W(((-13.1,-2.6),(-13.1,5.8)),[0.5],0.85,8.1,9.7,'arch')
    W(((1.5,5.8),(1.5,-2.6)),[0.5],0.85,8.1,9.7,'arch')
    W(((1.5,8.4),(9.6,8.4)),[0.5],0.85,8.3,10.0,'arch')
    W(((9.6,-6.1),(1.5,-6.1)),[0.5],0.85,8.3,10.0,'arch')
    # sawn bargeboards: stepped pale trim following each gable slope
    for i in range(9):
        t=i/8
        s.box(-13.35,-13.05,-2.4+4.0*t,-1.9+4.0*t,7.5+3.1*t,7.85+3.1*t,mat='trim')
        s.box(-13.35,-13.05,5.6-4.0*t,6.1-4.0*t,7.5+3.1*t,7.85+3.1*t,mat='trim')
        s.box(1.7+3.7*t,2.2+3.7*t,8.4,8.68,7.5+3.5*t,7.85+3.5*t,mat='trim')
        s.box(9.4-3.7*t,9.9-3.7*t,8.4,8.68,7.5+3.5*t,7.85+3.5*t,mat='trim')
    s.box(-13.3,1.7,1.42,1.78,10.72,10.94,mat='trim')  # ridge cap, west roof
    s.box(5.37,5.73,-6.3,8.6,11.12,11.34,mat='trim')   # ridge cap, east cross-gable
    s.band(-13.1,1.5,-2.6,5.8,7.05,7.4,mat='trim',off=0.08)
    s.band(1.5,9.6,-6.1,8.4,7.05,7.4,mat='trim',off=0.08)
    for cu,cv,h0,h1 in ((-8.0,1.6,8.4,11.8),(5.5,1.0,8.8,12.2),(8.8,-4.5,7.6,10.8)):
        s.chimney(cu,cv,h0,h1,w=1.0)
        s.box(cu-0.68,cu+0.68,cv-0.68,cv+0.68,h1-0.85,h1-0.45,mat='wall')  # corbel cap
    s.steps(((-13.1,7.55),(9.6,7.55)),0.44,w=2.4,top=1.35,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4 m / total 11.6 m from nomination description + photo proportion; Overture height 4.63715124130249 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
