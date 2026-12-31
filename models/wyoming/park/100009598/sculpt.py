#!/usr/bin/env python3
"""American Legion Hall, 324 East 1st Street, Powell (100009598). NPS pdfhost returned a placeholder image (nomination not posted online, checked 2026-12-30); form from published photos viewed in shared cache (Cody Yellowstone + winter street view): 1933-34 log community hall, now Homesteader Museum, large gabled log hall, east gable with sign, long south roof slope with two vents, south cross-gable entry projection with sign, small multi-pane windows, ramp/steps. MATCH TRAP: wyoming-matches.json point (-108.0542,44.4906) and top candidate 1de664f0 are in Greybull - that is American Legion Hall Post 32 (14000386), a different listed building ~55 km away. Reassigned to the named 'Homesteader Museum' Overture footprint 7a324ced v1 at 324 E 1st St, Powell (44.75253,-108.75562), consistent with the Park County listing coordinates. footprintProblem wrong-building (single value) records the match failure. Mapillary: no panoramas within 300 m. No generic generator, no photo textures. Held, pending judge."""
FOOTPRINTS=[
 {'gersId': '7a324ced-6299-41c8-a184-3bcfc9118fed', 'version': 1, 'outline': [[-108.755665, 44.7524455], [-108.755665, 44.7524158], [-108.7555453, 44.7524158], [-108.7555453, 44.7524416], [-108.7554259, 44.7524416], [-108.7554259, 44.752456], [-108.755426, 44.7526232], [-108.7555344, 44.7526232], [-108.7555344, 44.752647], [-108.7556766, 44.7526469], [-108.7556766, 44.7526251], [-108.7557927, 44.7526251], [-108.7557927, 44.7524455], [-108.755665, 44.7524455]]},
]
import math, sys
from pathlib import Path
REF="100009598"; NAME="American Legion Hall"
GERS="7a324ced-6299-41c8-a184-3bcfc9118fed"
ANG=0; EAVE=4.6; TOTAL=9.2
WALL=[0.48, 0.32, 0.19, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.16, 0.13, 0.1, 1]; TEXTURE="clapboard"
ANCHOR=(-108.75559275384616, 44.7525271)
WKB="0103000000010000000e000000d66ebbd05c305bc0dd42572250604640d66ebbd05c305bc031ff32294f6046406089acda5a305bc031ff32294f6046406089acda5a305bc03013a001506046404ac3dfe558305bc03013a001506046404ac3dfe558305bc0e9d66b7a5060464014234be658305bc0fe1afff45560464031c0f4ac5a305bc0fe1afff45560464031c0f4ac5a305bc05d37a5bc566046408fd662015d305bc0c877cebb566046408fd662015d305bc00a53ef04566046408e4358e85e305bc00a53ef04566046408e4358e85e305bc0dd42572250604640d66ebbd05c305bc0dd42572250604640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local metres (anchor=ring vertex-mean): outline x -15.8..13.18, y -12.35..13.31.
# Main hall x -15.8..13.18, y -9.49..10.88, ridge E-W (photo: east gable,
# long south slope); south cross-gable entry projection x -5.71..3.75.
def build(stage=3):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    poly=[(-15.8,-9.06),(-5.71,-9.06),(-5.71,-12.35),(3.75,-12.35),(3.75,-9.49),
          (13.18,-9.49),(13.18,10.67),(4.61,10.67),(4.61,13.31),(-6.62,13.31),
          (-6.62,10.88),(-15.8,10.88)]
    s.prism(poly,0,EAVE,mat="wall")
    s.roof_gable(-15.8,13.18,-9.49,10.88,EAVE,TOTAL,axis="u",over=0.45)
    s.roof_gable(-5.71,3.75,-12.35,-5.5,EAVE,7.1,axis="v",over=0.35)
    if stage<2: return s
    S=((3.75,-9.49),(13.18,-9.49)); SW=((-15.8,-9.06),(-5.71,-9.06))
    E=((13.18,-9.49),(13.18,10.67)); W=((-15.8,10.88),(-15.8,-9.06))
    N=((13.18,10.67),(-15.8,10.88))
    s.win(((-5.71,-12.35),(3.75,-12.35)),0.5,1.6,0.25,2.9,"door")   # entry, S projection
    s.win(((-5.71,-12.35),(3.75,-12.35)),0.5,2.6,3.35,4.05,"rect")  # sign band zone
    for t in (0.3,0.62,0.88): s.win(S,t,1.5,1.35,3.15,"rect")        # south hall windows
    for t in (0.35,0.7): s.win(SW,t,1.3,1.35,3.15,"rect")
    s.win(E,0.5,1.6,1.35,3.15,"rect"); s.win(E,0.5,1.2,5.6,7.3,"rect")  # east gable + sign window
    s.win(W,0.5,1.3,1.35,3.15,"rect"); s.win(W,0.5,1.0,5.6,7.1,"rect")
    for t in (0.2,0.45,0.7,0.9): s.win(N,t,1.3,1.35,3.15,"rect")
    s.win(((3.75,-12.35),(3.75,-9.49)),0.5,1.1,1.35,3.0,"rect")
    s.win(((-5.71,-9.06),(-5.71,-12.35)),0.5,1.1,1.35,3.0,"rect")
    s.steps(((-2.4,-12.35),(0.45,-12.35)),0.5,w=2.4,top=0.3,n=2)
    if stage<3: return s
    # Stage 3: log-course shadow bands, corner posts, foundation, roof vents.
    for z in (1.1,2.2,3.3,4.35):
        s.band(-15.8,13.18,-9.49,10.88,z,z+0.14,mat="accent",off=0.05)
    for u,v in ((-15.8,-9.06),(13.18,-9.49),(13.18,10.67),(-15.8,10.88),(-5.71,-12.35),(3.75,-12.35)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,"accent")
    for u in (1.5,4.5):  # two small vents on south roof slope (photo)
        s.box(u-0.18,u+0.18,-4.4,-4.05,6.55,7.35,"accent")
    s.box(-2.6,0.65,-12.62,-12.35,3.15,3.38,"trim")  # entry awning/sign ledge
    return s

# Stage 5 (judge HELD 2.60 fix): south wall blank log with door near east
# end + one wide horizontal window (photos), east gable light sign board
# high + small low horizontal opening, north footprint strip roofed as a
# lean-to, entry sign board light (not dark band), ramp+rails, lighter logs.
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    poly=[(-15.8,-9.06),(-5.71,-9.06),(-5.71,-12.35),(3.75,-12.35),(3.75,-9.49),
          (13.18,-9.49),(13.18,10.67),(4.61,10.67),(4.61,13.31),(-6.62,13.31),
          (-6.62,10.88),(-15.8,10.88)]
    s.prism(poly,0,EAVE,mat="wall")
    s.roof_gable(-15.8,13.18,-9.49,10.88,EAVE,TOTAL,axis="u",over=0.45)
    s.roof_gable(-5.71,3.75,-12.35,-5.5,EAVE,7.1,axis="v",over=0.35)
    s.roof_shed_v(-6.62,4.61,10.45,13.31,5.05,4.55,over=0.3)  # north strip lean-to
    S=((3.75,-9.49),(13.18,-9.49)); E=((13.18,-9.49),(13.18,10.67))
    W=((-15.8,10.88),(-15.8,-9.06))
    s.win(((-5.71,-12.35),(3.75,-12.35)),0.5,1.6,0.25,2.9,"door")  # entry door
    # light entry sign board with dark border, above entry door
    s.box(-3.2,1.25,-12.53,-12.35,3.3,4.02,"trim")
    s.box(-3.2,1.25,-12.59,-12.53,3.92,4.02,"accent"); s.box(-3.2,1.25,-12.59,-12.53,3.3,3.4,"accent")
    s.box(-3.2,-3.08,-12.59,-12.53,3.3,4.02,"accent"); s.box(1.13,1.25,-12.59,-12.53,3.3,4.02,"accent")
    # south hall wall: largely blank log; wide horizontal window + door near east end
    s.win(S,0.40,3.4,1.7,2.7,"rect")
    s.win(S,0.84,1.05,0.15,2.55,"door")
    # east gable: light museum sign board high, small low horizontal opening
    s.box(13.18,13.36,-1.85,3.25,6.15,7.3,"trim")
    s.box(13.36,13.43,-1.85,3.25,7.18,7.3,"accent"); s.box(13.36,13.43,-1.85,3.25,6.15,6.27,"accent")
    s.box(13.36,13.43,-1.85,-1.72,6.15,7.3,"accent"); s.box(13.36,13.43,3.12,3.25,6.15,7.3,"accent")
    s.box(13.36,13.41,-1.35,2.75,6.66,6.74,"accent")  # sign lettering line (no text)
    s.win(E,0.5,1.9,1.55,2.3,"rect")
    s.win(W,0.5,1.9,1.55,2.3,"rect"); s.win(W,0.5,1.0,5.8,6.5,"rect")
    # north: windows on lean-to strip face + exposed main-wall segments
    for t in (0.3,0.7): s.win(((4.61,13.31),(-6.62,13.31)),t,1.2,1.5,2.9,"rect")
    s.win(((13.18,10.67),(4.61,10.67)),0.5,1.2,1.5,2.9,"rect")
    s.win(((-6.62,10.88),(-15.8,10.88)),0.5,1.2,1.5,2.9,"rect")
    s.win(((3.75,-12.35),(3.75,-9.49)),0.5,1.3,1.8,2.6,"rect")
    s.win(((-5.71,-9.06),(-5.71,-12.35)),0.5,1.3,1.8,2.6,"rect")
    # entry ramp with rails (photos), replacing steps alone
    s.B.roof_quad("trim",(s.T(-1.95,-12.3),0.34),(s.T(-0.05,-12.3),0.34),
                  (s.T(-0.05,-15.3),0.03),(s.T(-1.95,-15.3),0.03))
    for rx in (-2.02,0.02):
        for i in range(4):
            y0=-12.45-i*0.72; z=1.12-i*0.09
            s.box(rx-0.045,rx+0.045,y0-0.72,y0,z-0.07,z,"accent")
            s.box(rx-0.045,rx+0.045,y0-0.08,y0,0.05,z,"accent")
    for z in (1.1,2.2,3.3,4.35):  # log-course bands on true perimeter
        for i in range(len(poly)):
            s.seg(poly[i],poly[(i+1)%len(poly)],z,z+0.14,"accent",off=0.05)
    for i in range(len(poly)):  # foundation strip, true perimeter
        s.seg(poly[i],poly[(i+1)%len(poly)],0,0.35,"trim",off=0.04)
    for u,v in ((-15.8,-9.06),(13.18,-9.49),(13.18,10.67),(-15.8,10.88),
                (-5.71,-12.35),(3.75,-12.35),(-6.62,13.31),(4.61,13.31)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,"accent")
    for u in (1.5,4.5):  # two small vents on south roof slope (photo, kept)
        s.box(u-0.18,u+0.18,-4.4,-4.05,6.55,7.35,"accent")
    return s

SPEC5=ModelSpec(REF,NAME,GERS,[0.63,0.48,0.33,1],ROOF,[0.24,0.18,0.13,1],TEXTURE,EAVE,TOTAL,
 "Stage-5 fix: eave 4.6 m / ridge 9.2 m photo-estimated, unverified (no nomination); lighter tan-brown logs per photos; held pending re-judge.")

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending independent judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Stages 1-3 are frozen (judged); no-arg run writes stage 5 = candidate.
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'wrong-building',
                "heldReason":'pending-rejudge after stage-5 fix (judge 2.60 HELD); provisional substitute-photo identity: match candidate is Greybull Post 32 hall (14000386), reassigned to named Homesteader Museum footprint at 324 E 1st St Powell; nomination not posted online'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
