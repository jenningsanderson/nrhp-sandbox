#!/usr/bin/env python3
"""Boright, Sheldon, House (89000433), Richford, Franklin County, VT.
Evidence: Queen Anne house, 2.5-story clapboard balloon frame, asymmetrical plan, three projecting gables and central two-stage tower (Section 7).
Evidence: Grey slate roof with red floral band/cresting, massive exterior brick chimney east, grooved gable boarding/brackets.
Evidence: Wrap porch/porte-cochere, varied stained-glass sash, rear service ell/garage; photos confirm tower/gables/porch.
Match: reassigned from full Overture extract at corrected location; NRHP point far NW. Chosen 128ace9f-c691-4a08-9f91-a66110635e0e score 0 dist Nonem.
Footprint problem: complex irregular footprint merges main/ell/porch; tower/gables simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 54.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="89000433"; NAME='Boright, Sheldon, House'; GERS="128ace9f-c691-4a08-9f91-a66110635e0e"
ANG=54.8; EAVE=7.2; TOTAL=15.0
WALL=[0.93, 0.9, 0.84]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.2, 0.26, 0.38]; TEXTURE="clapboard"
ANCHOR=(-72.67512092222222, 44.99838602222222)
FOOTPRINTS=[
 {'gersId': '128ace9f-c691-4a08-9f91-a66110635e0e', 'version': 2, 'outline': [[-72.6750252, 44.9984721], [-72.6750947, 44.998402], [-72.6751849, 44.9984466], [-72.6752231, 44.9984081], [-72.6751745, 44.998384], [-72.6752069, 44.9983512], [-72.6751778, 44.998319], [-72.6750765, 44.9982689], [-72.6749247, 44.9984223], [-72.6750252, 44.9984721]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000747ee59c332b52c0f6bb0befcd7f4640fd8c66c0342b52c0682101a3cb7f46403210ba3a362b52c0b5e62219cd7f46403d00f3da362b52c0dfc72cd6cb7f4640f6251b0f362b52c0c26c020ccb7f464026620097362b52c010f6dcf8c97f46400e7ff21c362b52c0dbfcbfeac87f464015731074342b52c0940e7b46c77f4640cf705ef7312b52c06e0c4b4dcc7f4640747ee59c332b52c0f6bb0befcd7f4640",-72.67512092222222,44.99838602222222)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    # stage-5: two-stage tower, projecting gables, wrap porch, seated chimney
    s.walls(-8.6,12.2,-10.3,-0.7,0,7.2,mat="wall"); s.roof_hip(-8.6,12.2,-10.3,-0.7,7.2,10.85,3.1)
    s.walls(2.6,12.2,-0.7,8.0,0,6.4,mat="wall"); s.roof_gable(2.6,12.2,-0.7,8.0,6.4,9.5,axis="u")
    s.walls(-8.6,-2.6,-0.7,3.3,0,5.6,mat="wall"); s.roof_gable(-8.6,-2.6,-0.7,3.3,5.6,8.5,axis="v")
    front=((-8.6,-10.3),(12.2,-10.3))
    W(front,[0.1,0.3,0.62,0.82],1.15,1.05,3.45,kind="arch"); W(front,[0.1,0.3,0.62,0.82],1.15,4.45,6.85,kind="arch")
    for seg in [((12.2,-0.7),(-8.6,-0.7)),((-8.6,-0.7),(-8.6,-10.3)),((12.2,-10.3),(12.2,-0.7))]:
        W(seg,[0.18,0.42,0.66,0.88],1.1,1.05,3.4,kind="arch"); W(seg,[0.18,0.42,0.66,0.88],1.1,4.45,6.8,kind="arch")
    W(((12.2,8.0),(2.6,8.0)),[0.2,0.5,0.8],1.05,1.05,3.25,kind="arch"); W(((12.2,8.0),(2.6,8.0)),[0.2,0.5,0.8],1.05,4.25,6.1,kind="arch")
    s.win(front,0.46,1.35,0.25,3.25,"door")
    # projecting gable bays on the front, with brackets and stained sash
    for u in (-6.4,7.6):
        s.walls(u-1.65,u+1.65,-11.35,-10.2,0,7.55,mat="wall")
        s.roof_gable(u-1.65,u+1.65,-11.35,-10.2,7.55,9.55,axis="v",over=0.18)
        W(((u-1.65,-11.35),(u+1.65,-11.35)),[0.5],1.25,1.05,3.45,kind="arch")
        W(((u-1.65,-11.35),(u+1.65,-11.35)),[0.5],1.25,4.45,6.9,kind="arch")
        s.brackets(((u-1.65,-11.4),(u+1.65,-11.4)),7.55,n=5)
    # central two-stage tower
    s.walls(-1.9,2.3,-3.4,0.9,0,8.7,mat="wall"); s.band(-1.9,2.3,-3.4,0.9,8.25,8.7,mat="trim",off=0.13)
    s.walls(-1.45,1.85,-2.95,0.45,8.7,11.45,mat="wall")
    W(((-1.45,-2.95),(1.85,-2.95)),[0.5],1.3,9.15,11.05,kind="arch")
    W(((-1.45,0.45),(-1.45,-2.95)),[0.5],1.15,9.15,11.05,kind="arch")
    W(((1.85,-2.95),(1.85,0.45)),[0.5],1.15,9.15,11.05,kind="arch")
    s.pyramid(0.2,-1.25,2.45,2.45,11.45,14.35); s.cyl(0.2,-1.25,0.08,14.25,15.0,mat="trim",seg=8)
    # wrap porch / porte-cochere with deck, columns, roof and rail
    s.box(-8.6,10.2,-12.55,-10.25,0,0.35,mat="trim"); s.box(-8.6,10.2,-12.6,-10.25,3.3,3.62,mat="trim")
    s.roof_shed_v(-8.6,10.2,-12.65,-10.2,3.62,4.15)
    for u in (-8.2,-5.2,-2.2,0.8,3.8,6.8,9.8): s.column(u,-12.3,0.35,3.3,r=0.14)
    s.rail(((-8.6,-12.45),(10.2,-12.45)),0.4,1.25,n=24)
    s.box(10.2,13.4,-12.55,-6.5,3.3,3.62,mat="trim")  # porte-cochere extension
    for v in (-12.2,-9.5,-6.9): s.column(13.05,v,0,3.3,r=0.14)
    # massive exterior brick chimney, east, tapered and capped (dark masonry)
    s.box(11.55,12.75,-5.6,-2.2,0,5.2,mat="roof"); s.box(11.7,12.6,-5.25,-2.55,5.2,9.35,mat="roof")
    s.box(11.55,12.75,-5.45,-2.35,9.35,9.7,mat="trim")
    s.band(-8.6,12.2,-10.3,-0.7,6.8,7.2,mat="trim",off=0.11)
    s.brackets(((-8.6,-10.37),(12.2,-10.37)),6.8,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 11.0m/tower 14.2m; Overture height 6.2m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
