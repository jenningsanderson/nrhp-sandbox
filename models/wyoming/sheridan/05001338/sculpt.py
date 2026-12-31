#!/usr/bin/env python3
"""Dayton Community Hall, 410 Bridge St, Dayton (05001338).
Evidence (NPS Text Sec.7 + Photos, viewed): 1936 WPA peeled-log hall,
37.5x105 ft overall, 1-ft concrete foundation, rectangular main block with
hipped asphalt-shingle roof, hipped enclosed porch across east facade
(double door flanked by 20-over-20 fixed windows, ramp/deck), hipped
kitchen appendage at west end, rock chimney ~10 ft wide on north side
rising ~10 ft above eave, five paired 12-over-12 windows north and south.
Match: match-file candidates cluster ~285 m south of a misplaced NRHP
point and none fits; reassigned (flagged) to 6900538a v2 from the local
Overture 2026-12-16.0 extract at the Bridge/Third corner: 41.4x10.7 m,
NS width matching 37.5 ft, east edge on Bridge St. footprintProblem:
footprint is ~9 m longer EW than the documented 105 ft (merged/ML west
extension); the documented 32 m building is modelled anchored to the
east facade edge, west extension left unmodelled. Anchor = footprint
ring vertex-mean, never the NRHP point. No arguments; writes
candidate.gltf. No generator, no photo textures.
Stage 5 (HELD, pending re-judge): stone-coursed chimney narrowed to
3.0x0.76 m, white multi-lite porch windows + white double door, paired
12-over-12 side windows at photo scale, foundation/deck slabs replaced
by bands/wood deck (no cream overshoot), grey-green asphalt roof.
West footprint extension still unmodelled; identity still provisional."""
FOOTPRINTS=[{'gersId':'6900538a-a899-42b0-ad10-a2667f26ccc2','version':2,'outline':[[-107.263723,44.8760914],[-107.2639336,44.8760914],[-107.2639336,44.8760831],[-107.2640089,44.8760831],[-107.2640089,44.8759972],[-107.2634852,44.8759973],[-107.2634852,44.8760939],[-107.2636922,44.8760939],[-107.2636922,44.8760797],[-107.263723,44.8760797],[-107.263723,44.8760914]]}]
import sys
from pathlib import Path
REF="05001338"; NAME="Dayton Community Hall"; GERS="6900538a-a899-42b0-ad10-a2667f26ccc2"
EAVE=3.6; TOTAL=6.85
WALL=[0.30,0.20,0.13,1]; ROOF=[0.24,0.29,0.25,1]; ACCENT=[0.32,0.40,0.44,1]; TEXTURE="clapboard"
ANCHOR=(-107.26376858,44.87606907)
WKB="0103000000010000000b000000fe0c6fd6e0d05ac047a753c3237046403214c149e4d05ac047a753c3237046403214c149e4d05ac0068ab37d2370464096d69585e5d05ac0068ab37d2370464096d69585e5d05ac09cb11ead20704640b93e07f1dcd05ac03171f5ad20704640b93e07f1dcd05ac0d05c4cd82370464075cd3f55e0d05ac0d05c4cd82370464075cd3f55e0d05ac041182e6123704640fe0c6fd6e0d05ac041182e6123704640fe0c6fd6e0d05ac047a753c323704640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(0)
# Local frame: u east, v north, metres from anchor. Footprint u -19..22.4,
# v -7.9..2.7. Documented building u -9.6..22.4 (32 m), v -7.9..2.7 (10.6 m).
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(6,-2.6)
    # Stage 1 massing: log main block, east porch, west kitchen appendage.
    s.walls(-4.6,18.4,-7.9,2.7,0,3.6)                    # main hall
    s.roof_hip(-4.6,18.4,-7.9,2.7,3.6,6.2,5.3,over=0.45)
    s.walls(18.4,22.4,-7.9,2.7,0,2.9)                    # enclosed east porch
    s.roof_hip(18.4,22.4,-7.9,2.7,2.9,4.3,2.0,over=0.35)
    s.walls(-9.6,-4.6,-6.6,1.4,0,2.8)                    # west kitchen appendage
    s.roof_hip(-9.6,-4.6,-6.6,1.4,2.8,4.2,2.5,over=0.3)
    s.band(-4.6,22.4,-7.9,2.7,0,0.3,mat="trim",off=0.05)    # 1-ft concrete foundation
    s.band(-9.6,-4.6,-6.6,1.4,0,0.3,mat="trim",off=0.05)
    # Openings: white double door + wide 20/20 multi-lite windows east
    # (photo); five paired 12/12 sets N (2 NE + 3 NW of chimney) and S.
    s.win(((22.4,-7.9),(22.4,2.7)),0.5,1.8,0.3,2.5,"door")
    s.box(22.52,22.62,-3.48,-1.72,0.32,2.48,"trim")            # white solid double doors
    s.box(22.62,22.68,-2.64,-2.56,0.32,2.48,"accent")        # centre seam
    for t in (0.18,0.82): s.win(((22.4,-7.9),(22.4,2.7)),t,2.9,0.95,2.35)
    for u in (-2.2,1.2,4.6,12.6,16.2):                      # north paired sets
        for du in (-0.48,0.48):
            s.win(((-4.6,2.7),(18.4,2.7)),(u+du+4.6)/23,0.78,1.25,2.55)
    for u in (-1.8,2.4,6.6,10.8,15.0):                      # south paired sets
        for du in (-0.48,0.48):
            s.win(((18.4,-7.9),(-4.6,-7.9)),(18.4-u-du)/23,0.78,1.25,2.55)
    for u in (-3.9,-3.1):                                   # SW single-lite hoppers
        s.win(((18.4,-7.9),(-4.6,-7.9)),(18.4-u)/23,0.6,1.9,2.5)
    s.win(((-9.6,1.4),(-9.6,-6.6)),0.5,1.0,0.3,2.3,"door")   # west kitchen door
    for t in (0.42,0.58):                                   # paired 6/6 kitchen sliders
        s.win(((-4.6,1.4),(-9.6,1.4)),t,0.7,1.25,2.25)
        s.win(((-9.6,-6.6),(-4.6,-6.6)),t,0.7,1.25,2.25)
    s.win(((-4.6,2.7),(18.4,2.7)),0.03,1.0,0.3,2.4,"door")   # NW steel door
    # Rock chimney, north side: 10 ft wide x 2.5 ft deep, ~10 ft above
    # eave; dark stone (wall) with pale stone coursing bands.
    s.box(7.0,10.0,2.32,3.08,0,6.6,"roof")  # grey stone
    for h in (0.8,1.8,2.8,3.8,4.8,5.8):
        s.band(7.0,10.0,2.32,3.08,h,h+0.09,mat="trim",off=0.03)
    s.chimney(-7.0,-2.6,3.4,5.6,0.8,"wall")                   # kitchen brick chimney
    # Refinement: wood entry ramp with rails (photo), chimney cap,
    # small pediment gablet + hall sign on east facade (photo).
    s.box(22.4,25.5,-3.55,-1.65,0,0.32,"wall")               # entry deck/ramp
    s.rail(((22.5,-3.5),(25.4,-3.5)),0.32,1.05,n=7)
    s.rail(((22.5,-1.7),(25.4,-1.7)),0.32,1.05,n=7)
    s.box(6.9,10.1,2.24,3.16,6.6,6.85,"roof")                # chimney cap
    from sculpt_lib import P
    s.B.g.triangle("wall",P(s.T(22.45,-4.2),2.55),P(s.T(22.45,-1.0),2.55),P(s.T(22.45,-2.6),3.25))
    s.box(22.52,22.6,-7.2,-5.6,1.7,2.25,"trim")              # DAYTON COMMUNITY HALL sign
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Dark peeled-log walls, grey-green asphalt hip roofs, white multi-lite windows/doors; stone-coursed rock north chimney 3.0x0.76 m to 6.85 m cap, main ridge 6.2 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage5 pending-rejudge; reassigned footprint too-big, west extension unmodelled; see README"}))
