#!/usr/bin/env python3
"""Drees Brothers General Merchandise, Timber Lake (98000445). Single-story false-front store 1910/c.1920, east side of Main, pressed-metal siding resembling cut stone, denticulated cornice, three pilasters, door + four plate-glass windows each side of centre pilaster, transom, north half gabled / south half simple slope, galvanized tin roof, brick chimney north side, rear garage/dormer additions. No generic generator, no photo textures, no Mapillary needed. Held pending re-judge after stage-5 fix."""
FOOTPRINTS=[
 {'gersId': '5d09e7ec-6f1b-4cd2-8d6e-8dcf20fb3031', 'version': 4, 'outline': [[-101.0733202, 45.4297425], [-101.0733199, 45.4298743], [-101.0737062, 45.4298738], [-101.0737062, 45.4296105], [-101.0734013, 45.4296101], [-101.0734009, 45.4297426], [-101.0733202, 45.4297425]]},
]
import math, sys
from pathlib import Path
REF="98000445"; NAME="Drees Brothers General Merchandise"
GERS="5d09e7ec-6f1b-4cd2-8d6e-8dcf20fb3031"
ANG=0; EAVE=4.6; TOTAL=6.2
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.62, 0.63, 0.62, 1]; ACCENT=[0.25, 0.24, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-101.07347578333334, 45.42974230000001)
WKB="01030000000100000007000000b7483547b14459c0c4995fcd01b746405829f345b14459c009f2fd1e06b74640cca0359ab74459c02134cc1a06b74640cca0359ab74459c055c2137afdb64640f8be5d9bb24459c001c4b876fdb64640ce3fb099b24459c0585936ce01b74640b7483547b14459c0c4995fcd01b74640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Merged L footprint x -18..12.2, y -14.6..14.6. Stage-5 scale: facade
    # 19.5 m (most of three 25-ft lots = 22.9 m frontage; north half alone
    # 24 ft wide), depth 19 m (40-ft north half + rear addition), facade
    # west x=-18, centred in the L. Placement in merged outline still inferred.
    s.prism([(-18.0,-9.75),(1.0,-9.75),(1.0,9.75),(-18.0,9.75)],0,EAVE,mat="wall")
    s.roof_gable(-18.0,1.0,0.0,9.75,4.6,6.0,axis="u",over=0.3)   # north half gable
    s.roof_shed_v(-18.0,1.0,-9.75,0.0,4.35,5.3,over=0.25)        # south half simple slope
    s.box(-18.35,-17.95,-9.75,9.75,EAVE,5.75,"wall")              # false front
    s.box(-18.35,-17.95,-4.2,4.2,5.75,TOTAL,"wall")               # stepped centre parapet
    # Storefront: door + four plate-glass windows each side of centre
    # pilaster. Plate glass as plain panels (no dense mullion grids).
    for sgn in (-1,1):
        dy=sgn*1.55  # door beside centre pilaster, slightly recessed
        s.box(-18.02,-17.88,dy-0.55,dy+0.55,0.05,2.85,"accent")
        s.box(-18.06,-17.98,dy-0.38,dy+0.38,1.55,2.65,"trim")  # door light
        for k in range(4):
            y=sgn*(3.35+k*1.85)
            s.box(-18.14,-18.04,y-0.82,y+0.82,0.55,3.02,"trim")    # frame
            s.box(-18.18,-18.10,y-0.72,y+0.72,0.68,2.90,"accent")  # plate glass
    for y in (-9.55,0.0,9.55):
        s.box(-18.50,-17.90,y-0.38,y+0.38,0,4.6,"trim")  # three decorative pilasters
        s.box(-18.56,-18.44,y-0.30,y+0.30,3.55,4.05,"wall")  # pilaster panel detail
    # Small-light transom band + COUNTRY MARKET sign panels + dentil cornice
    s.box(-18.42,-18.02,-9.55,9.55,3.08,3.52,"trim")
    for i in range(24):
        y=-9.2+i*0.80; s.box(-18.48,-18.40,y,y+0.42,3.16,3.44,"accent")
    for sgn in (-1,1):
        y0,y1=(0.55,9.30) if sgn>0 else (-9.30,-0.55)
        s.box(-18.50,-18.06,y0,y1,3.68,4.28,"trim")  # sign panel
        for i in range(7):  # letter blocks
            y=y0+0.85+i*1.12; s.box(-18.56,-18.48,y,y+0.62,3.84,4.12,"accent")
    s.box(-18.55,-17.85,-9.75,9.75,4.38,4.68,"trim")          # cornice band
    for i in range(19):
        y=-9.45+i*1.05; s.box(-18.62,-18.48,y,y+0.48,4.08,4.38,"trim")  # dentils
    s.chimney(-8.0,9.45,4.6,6.6,w=0.7,mat="accent")      # brick chimney, north side
    # North side: small hipped entry (no invented north windows)
    s.box(-6.5,-4.9,9.75,10.85,0,2.55,"wall")
    s.roof_hip(-6.5,-4.9,9.75,10.85,2.55,3.25,inset=0.55,over=0.18)
    s.win(((-6.5,10.85),(-4.9,10.85)),0.5,0.95,0.1,2.3,"door")
    # Garage at east end of north side, inside merged outline
    s.box(-1.5,2.8,9.75,12.15,0,2.9,"wall")
    s.roof_shed_v(-1.5,2.8,9.75,12.15,3.2,2.9,over=0.2)
    s.win(((2.8,12.15),(2.8,9.75)),0.5,1.9,0.1,2.35,"door")  # garage door, east
    # Rear shed dormer (living area) on north-half roof, east end
    s.box(-2.6,-0.4,3.4,5.6,5.05,6.05,"wall")
    s.roof_shed_v(-2.6,-0.4,3.4,5.6,6.25,6.02,over=0.15)
    s.win(((-2.6,5.6),(-0.4,5.6)),0.5,1.3,5.25,5.9,"rect")
    s.band(-18.0,1.0,-9.75,9.75,0,0.45,mat="trim",off=0.04)  # rock/concrete foundation
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending re-judge after stage-5 fix.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'merged',
                "heldReason":'held pending re-judge after stage-5 storefront/scale fix; stage-3 mean 2.80; merged L footprint, placement inferred'}))
