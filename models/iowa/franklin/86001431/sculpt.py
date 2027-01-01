#!/usr/bin/env python3
"""Wood, Herman, Round Barn, US 65, Iowa Falls vicinity (86001431).
Evidence: 1916 true-round Iowa/King barn, vitrified clay-tile exterior wall, 122 ft diameter rolled-asphalt flat roof suspended by cables from central silo, roof under 20 ft high, central 20 ft diameter clay-tile silo 60 ft high rising above roof, flat-roofed variation. Photo (north view): very low wide disc roof, small square windows around tile wall, large north door + pedestrian door, tall pale silo with flat top.
Match/footprint: Index GERS kept, footprintProblem wrong-building: matched 4.4x3.7 m / 15.3 m2 polygon 16.4 m from NRHP point is a small outbuilding, not the 37.2 m diameter round barn; barn modelled centred on NRHP point offset NW of vertex-mean anchor. Anchor unverified, rematch needed. footprint_problem wrong-building (INDEX_SCHEMA vocab).
Sculpt origin = footprint ring vertex-mean anchor, unverified. Stage-5 fix per JUDGE.md; held awaiting independent re-judge. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9b5b33ed-bd27-4676-b756-bf5850bfcdb2', 'version': 1, 'outline': [[-93.2504862, 42.557592], [-93.2505382, 42.5575929], [-93.2505393, 42.5575606], [-93.2504873, 42.5575596], [-93.2504862, 42.557592]]},
]
import math, sys
from pathlib import Path
REF="86001431"; NAME='Wood, Herman, Round Barn'; GERS="9b5b33ed-bd27-4676-b756-bf5850bfcdb2"
ANG=0; EAVE=5.8; TOTAL=18.3
WALL=[0.55,0.32,0.22,1]; ROOF=[0.25,0.24,0.23,1]; ACCENT=[0.15,0.16,0.18,1]; TEXTURE="brick"
ANCHOR=(-93.25051275, 42.557576275)
WKB="010300000001000000050000005b4645f7075057c07041b62c5f47454084d95fd1085057c0acfd42345f47454037f7fcd5085057c0e2444f255e4745400e64e2fb075057c011c9eb1c5e4745405b4645f7075057c07041b62c5f474540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
PTS=[[-30, -3], [8, -3], [8, 34], [-30, 34]]  # modelled-plan pts (outward-normal reference; FOOTPRINTS/WKB = matched polygon)
T,_th=uv_transform(ANG)

CX,CY=-11.3,15.3  # NRHP point offset NW of matched-shed anchor
def massing(s):
    s.cyl(CX,CY,16.8,0,5.5,mat="wall",seg=40)              # true-round clay-tile wall
    s.cyl(CX,CY,18.6,5.4,5.68,mat="roof",seg=48)           # stage-5: flat 122ft rolled-asphalt disc (single plane)
    s.cyl(CX,CY,3.05,0,18.3,mat="wall",seg=24)             # 20ft dia, 60ft central clay-tile silo
    s.cyl(CX,CY,3.22,18.3,18.5,mat="roof",seg=24)          # silo cap
def openings(s):
    for k in range(16):                                    # small square windows around wall
        a=math.radians(k*22.5+11)
        if abs(math.degrees(a)-90)<20: continue            # north door bay
        px,py=CX+16.8*math.cos(a),CY+16.8*math.sin(a)
        tx,ty=-math.sin(a),math.cos(a)
        s.win(((px-tx,py-ty),(px+tx,py+ty)),0.5,0.85,2.7,3.7)
    s.win(((CX-2.2,CY+16.8),(CX+2.2,CY+16.8)),0.5,3.4,0,4.3,kind="door")   # large north door
    s.win(((CX+3.4,CY+16.45),(CX+5.4,CY+16.45)),0.5,1.0,0,2.6,kind="door")
    s.win(((CX-1.5,CY-16.8),(CX+1.5,CY-16.8)),0.5,2.6,0,3.8,kind="door")   # south door (inferred)
def refinement(s):
    s.cyl(CX,CY,16.95,0,0.55,mat="trim",seg=40)            # tile base band
    s.cyl(CX,CY,16.92,5.05,5.5,mat="trim",seg=40)          # eave band
    for z in (6.0,10.0,14.0):                              # silo tile coursing rings
        s.cyl(CX,CY,3.13,z,z+0.22,mat="trim",seg=24)
    for k in range(12):                                    # stage-5: suspension cables silo->roof edge
        a=math.radians(k*30+15); ca,sa=math.cos(a),math.sin(a); px,py=-sa*0.07,ca*0.07
        s.B.g.quad("accent",P([CX+2.9*ca+px,CY+2.9*sa+py],15.8),P([CX+2.9*ca-px,CY+2.9*sa-py],15.8),
                   P([CX+17.9*ca-px,CY+17.9*sa-py],5.7),P([CX+17.9*ca+px,CY+17.9*sa+py],5.7))

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Held stage-5 awaiting re-judge; footprint_problem wrong-building; anchor unverified.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-stage5-awaiting-rejudge","footprintProblem":"wrong-building"}))
