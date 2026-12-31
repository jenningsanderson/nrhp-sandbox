#!/usr/bin/env python3
"""Stutsman County Courthouse and Sheriff's Residence/Jail, 504 3rd Ave., SE, Jamestown.
Evidence: Stutsman County Courthouse (1883) and Sheriff's Residence/Jail, 504 3rd Ave SE, Jamestown. Section 7 + Photos: eclectic 2-story Gothic Revival courthouse, ashlar granite foundation, brick/stone polychromy, east facade, north elevation, NE corner stair tower with clock-arch compositions, steep pediments, truncated pyramidal tower roof, dormer with bell-cast mansard on facade slope, transept gables bisecting hipped roof, tall paneled chimneys; 1926 2-story west addition; sheriff residence/jail 2-story red brick, hipped roof with dormers, 1-story front porch. Overture footprint is a merged complex (2840m2 incl. modern east county building, excluded); historic courthouse modelled in west/north portion, residence/jail south-west portion, both inside merged outline.
Match: point-in merged complex footprint (score 90); modern east building excluded, historic blocks placed by facade/tower orientation. GERS da286ce2-d1bd-46f2-83c9-da64ef82ea2f v2, score 90.0, 0.0m from NRHP point, 2840.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.70612003448275, 46.90367381034483), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='76001356'; NAME="Stutsman County Courthouse and Sheriff's Residence/Jail"; GERS='da286ce2-d1bd-46f2-83c9-da64ef82ea2f'
ANG=0; EAVE=10.5; TOTAL=24.0
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE='brick'
ANCHOR=(-98.70612003448275,46.90367381034483)
FOOTPRINTS=[
 {"gersId": 'da286ce2-d1bd-46f2-83c9-da64ef82ea2f', "version": 2, "outline": [[-98.7064829, 46.9036896], [-98.7064813, 46.9036439], [-98.7062921, 46.903647], [-98.7062913, 46.9036233], [-98.7062574, 46.9036238], [-98.7062567, 46.9036024], [-98.7061943, 46.9036034], [-98.7061923, 46.9035444], [-98.70602, 46.9035471], [-98.7060188, 46.9035138], [-98.7059664, 46.9035146], [-98.7059637, 46.9034339], [-98.7058766, 46.9034353], [-98.7058749, 46.9033881], [-98.7055376, 46.9033936], [-98.7055498, 46.9037473], [-98.7059923, 46.9037402], [-98.705994, 46.9037896], [-98.7055952, 46.903796], [-98.7055997, 46.9039257], [-98.7062095, 46.9039159], [-98.7062078, 46.9038659], [-98.7062325, 46.9038655], [-98.7062319, 46.9038487], [-98.7063397, 46.903847], [-98.7063379, 46.903796], [-98.7065775, 46.9037922], [-98.7064539, 46.9037162], [-98.706453, 46.9036901], [-98.7064829, 46.9036896]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001e000000baab0d0437ad58c01fdece19ac73474013af57fd36ad58c06ddd729aaa73474015bbc7e333ad58c0731074b4aa734740c2bc6ce033ad58c0a9b3a4eda9734740b6e33c5233ad58c09171d6f1a97347402d454d4f33ad58c0264b523ea9734740c9c7934932ad58c0f7c6b546a9734740f84b304132ad58c0f23dc857a77347409a94826e2fad58c0a4726e6ea77347401d177a692fad58c00a3e1757a6734740ca04b28d2ead58c0b13acd5da673474071ea5e822ead58c0834cd7b8a3734740bf000c152dad58c0a6c695c4a37347404ea4ea0d2dad58c03c8ca438a27347404b862d8727ad58c036b5c766a2734740c22c59ba27ad58c095acd4fdad73474095ee53fa2ead58c04e8a45c2ad734740064b75012fad58c0833bab60af734740bc0dc57828ad58c0b8205b96af73474050e4a48b28ad58c0c8c15bd6b3734740f8a7548932ad58c0ce6a2684b3734740874b338232ad58c01c3cb8e0b1734740d4b7cce932ad58c0c93d5dddb1734740167948e732ad58c01c846f50b173474074d76dab34ad58c03acb2c42b1734740381be1a334ad58c0b8205b96af734740b9a5d59038ad58c0a0b07a76af7347406d286b8a36ad58c0c5eef1f8ac7347404fcaa48636ad58c0079c001eac734740baab0d0437ad58c01fdece19ac734740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-24,6,-6,20,0,10.5)
    s.roof_hip(-24,6,-6,20,10.5,14.5,9)
    s.walls(-3,9,-6,8,0,11.2)
    s.roof_gable(-3,9,-6,8,11.2,15.0,axis="u",over=0.3)
    s.walls(-24,-10,2,12,0,11.2)
    s.roof_gable(-24,-10,2,12,11.2,14.6,axis="v",over=0.3)
    s.walls(2,9,13,20,0,17)
    s.pyramid(5.5,16.5,4.2,4.2,17,23.2)
    s.walls(-24,-6,-18,-8,0,8.5)
    s.roof_hip(-24,-6,-18,-8,8.5,11.5,5)

def identity(s):
    row(s,((9,-6),(9,8)),[0.25,0.5,0.75],1.4,2.2,5.2,"arch")
    row(s,((9,-6),(9,8)),[0.25,0.5,0.75],1.4,6.2,9.4,"arch")
    s.win(((6,-6),(6,20)),0.12,2.0,0.4,4.2,"arch")
    row(s,((-24,20),(6,20)),[0.15,0.32,0.5,0.68,0.85],1.4,2.2,5.2,"arch")
    row(s,((-24,20),(6,20)),[0.15,0.32,0.5,0.68,0.85],1.4,6.2,9.4,"arch")
    row(s,((-24,-6),(6,-6)),[0.15,0.35,0.55,0.75],1.4,2.2,5.2,"arch")
    row(s,((-24,-6),(6,-6)),[0.15,0.35,0.55,0.75],1.4,6.2,9.4,"arch")
    s.win(((9,13),(9,20)),0.5,1.6,12.5,16.2,"arch")
    s.win(((2,20),(9,20)),0.5,1.6,12.5,16.2,"arch")
    s.win(((9,13),(9,20)),0.5,1.3,6.0,9.2,"arch")
    row(s,((-24,-18),(-6,-18)),[0.2,0.4,0.6,0.8],1.2,1.8,4.4)
    row(s,((-24,-18),(-6,-18)),[0.2,0.4,0.6,0.8],1.2,5.2,7.8)
    s.win(((-24,-18),(-6,-18)),0.5,1.6,0.3,3.2,"door")

def finish(s):
    s.band(-24,6,-6,20,10.1,10.55,mat="trim",off=0.12)
    s.band(2,9,13,20,16.5,17.05,mat="trim",off=0.12)
    s.box(4.9,6.1,15.9,17.1,23.2,24.0,mat="trim")
    s.dormer(8.2,1,face="E",h_base=11.6,w=1.6,h=1.8,depth=1.6)
    for u,v in [(-18,-2),(-18,16),(0,-2)]: s.chimney(u,v,12.5,15.6,0.9,mat="wall")
    s.box(-20,-10,-19.6,-18,3.4,3.65,mat="roof")
    for u in (-19.5,-16.5,-13.5,-10.5): s.column(u,-19.3,0.3,3.4,0.13)
    s.steps(((6,-6),(6,20)),0.12,w=2.6,top=0.5,n=3)

def refine(s):
    # Polychromy, clock tower, dormer, residence porch/dormers (modern east trap unchanged)
    for h in (2.0,5.35,8.7): s.band(-24,6,-6,20,h,h+0.42,mat="trim",off=0.11)
    s.band(-24,6,-6,20,0.12,1.15,mat="accent",off=0.12)
    for u,v in ((6,20),(6,-6),(-24,20),(-24,-6)):
        for i in range(7): s.box(u-0.42,u+0.42,v-0.42,v+0.42,0.4+i*1.45,1.05+i*1.45,mat="trim")
    s.win(((9,13),(9,20)),0.5,1.85,13.6,15.45,"disc")
    s.win(((2,20),(9,20)),0.5,1.85,13.6,15.45,"disc")
    s.win(((2,13),(2,20)),0.5,1.85,13.6,15.45,"disc")
    s.band(2,9,13,20,12.35,12.8,mat="trim",off=0.13)
    s.band(2,9,13,20,15.85,16.3,mat="trim",off=0.13)
    for u in (-19,-13,-7,-1): s.dormer(u,19.2,face="N",h_base=10.9,w=1.35,h=1.7,depth=1.5)
    s.dormer(-15,-17.2,face="S",h_base=8.7,w=1.3,h=1.5,depth=1.4)
    s.dormer(-9,-17.2,face="S",h_base=8.7,w=1.3,h=1.5,depth=1.4)
    s.band(-24,-6,-18,-8,4.75,5.1,mat="trim",off=0.1)
    s.rail(((-20,-19.45),(-10,-19.45)),0.45,1.25,n=17)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Courthouse eave 10.5m, tower 24m from Photos (tower ~2.3x eave); Overture height 8.99m is complex mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
