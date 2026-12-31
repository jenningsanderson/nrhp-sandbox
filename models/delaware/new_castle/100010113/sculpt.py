#!/usr/bin/env python3
"""Scott A.M.E. Zion Church (629 E. 7th Street, Wilmington).
Evidence: 1868-72 Romanesque Revival parged-brick church, tall 2-story 3-bay,
front-gable asphalt roof, brick corbel table, engaged pilasters/buttresses,
covered 1-story entry vestibule, tripartite Palladian arched stained-glass
feature + oval datestone + circular window in gable, narrow arched flank
windows. SE side 5 bays between 7 buttresses (12/12 below, tall arched
stained glass above, 2 chimneys). Attached NW: 2-story 1-bay hyphen
(c.1910, arched window/floor) and 3-story 3-bay Community House (1926,
projects to street, regular 1/1 windows shrinking by floor, central doors),
both stuccoed with matching corbel table; rear 1-story ells.
MATCH: top candidate point-in-footprint score 90 but 857 m2 ML footprint
merges attached rowhouses NW of Community House (Sec.7: in line with row
continuing NW) and its notch does not match rear ells; model church+
hyphen+Community House only, NW strip of footprint left unmodelled -
flagged footprint problem. Front = SW (-v), church at SE (+u) end.
Frame u at -24.7 deg from east; anchor = footprint ring vertex-mean,
never the NRHP point. Bespoke, no procedural generator."""
import math, sys
from pathlib import Path
REF="100010113"; NAME="Scott A.M.E. Zion Church"; GERS="cc187651-e781-4d0b-871d-d51590307bb8"
ANG=-24.7; EAVE=9.0; TOTAL=12.8
WALL=[0.72,0.66,0.58,1]; ROOF=[0.27,0.27,0.29,1]; ACCENT=[0.35,0.45,0.55,1]; TEXTURE="stucco"
ANCHOR=(-75.5426333625, 39.73994735)
FOOTPRINTS=[
 {'gersId': 'cc187651-e781-4d0b-871d-d51590307bb8', 'version': 4, 'outline': [[-75.5427384, 39.7400322], [-75.5427936, 39.7400519], [-75.5428847, 39.7399008], [-75.5424255, 39.7397372], [-75.5422914, 39.7399596], [-75.5425299, 39.7400445], [-75.5426189, 39.7398968], [-75.5427845, 39.7399558], [-75.5427384, 39.7400322]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000002392d739bce252c0547e0860b9de4340991e5e21bde252c0dceb4905bade4340ecff779fbee252c06224c511b5de43400dc17119b7e252c03bd164b5afde4340bbf9fce6b4e252c03d2e05ffb6de43408a6654cfb8e252c0d78a36c7b9de4340416c9f44bae252c0203537f0b4de4340a51133fbbce252c025be24dfb6de43402392d739bce252c0547e0860b9de4340",-75.5426333625,39.73994735)
T,_th=uv_transform(ANG)

def massing(s):
    # Rescaled to bay counts / 50x80 ft lot within the merged footprint:
    # SE (Spruce St) corner kept at footprint corner u=25.6, front plane
    # v=-13.4 kept; church 14.6 m wide (3 bays) x 22 m deep (5-bay side),
    # hyphen 3.5 m (1 bay), Community House 10 m (3 bays). NW footprint
    # strip (u<-2.5) is neighbouring rowhouses, left unmodelled.
    s.walls(11,25.6,-13.4,8.6,0,9.0)                        # church block
    s.roof_gable(11,25.6,-13.4,8.6,9.0,12.8,axis="v",over=0.4)
    s.walls(16.7,19.9,-14.7,-13.4,0,4.2)                    # entry vestibule
    s.roof_gable(16.7,19.9,-14.7,-13.4,4.2,5.6,axis="v",over=0.25)
    s.walls(7.5,11,-13.0,8.6,0,6.4)                         # hyphen, recessed front, full church length
    s.box(7.35,11.15,-13.15,8.75,6.4,6.65,mat="roof")
    s.walls(-2.5,7.5,-13.8,-4.8,0,10.2)                     # Community House, 3 story
    s.box(-2.7,7.7,-14.0,-4.6,10.2,10.5,mat="roof")
    s.walls(-2.5,2.5,-4.8,4.5,0,3.4)                        # rear 1-story ell (kitchen/social hall)
    s.box(-2.65,2.65,-4.95,4.65,3.4,3.62,mat="roof")
    s.box(16.6,20.0,8.6,9.25,2.2,7.6)                       # rear altar bump-out
def openings(s):
    F=((11,-13.4),(25.6,-13.4))
    for t in (0.17,0.83): s.win(F,t,1.0,1.0,3.6,"arch")     # narrow flank windows, 1st
    for t in (0.17,0.83): s.win(F,t,1.0,4.8,8.3,"arch")     # narrow flank windows, sanctuary
    for du in (-1.55,0,1.55):                               # tripartite Palladian feature
        s.win(((18.3+du-0.55,-13.4),(18.3+du+0.55,-13.4)),0.5,1.05,4.8,8.45,"arch")
    s.win(F,0.5,0.7,8.85,9.55,"disc",mat="roof")            # oval datestone (dark)
    s.win(F,0.5,0.95,10.15,11.1,"disc")                     # circular gable window
    s.win(((16.7,-14.7),(19.9,-14.7)),0.5,1.9,0.15,3.1,"door")  # vestibule doors
    s.win(((16.7,-14.7),(19.9,-14.7)),0.5,1.5,3.15,4.05,"arch")
    for v in (-8.2,-4.6,-1.0,2.6,6.2):                     # SE side, 5 bays
        s.win(((25.6,v-0.65),(25.6,v+0.65)),0.5,1.25,1.0,3.5,mat="roof")
        s.win(((25.6,v-0.6),(25.6,v+0.6)),0.5,1.15,4.7,8.35,"arch")
    for v in (-8.2,-4.6,-1.0,2.6,6.2): s.win(((11,v-0.6),(11,v+0.6)),0.5,1.15,4.7,8.35,"arch")  # NW sanctuary above hyphen
    for u in (13.8,22.8):                                   # rear church windows flanking bump-out
        s.win(((u-0.55,8.6),(u+0.55,8.6)),0.5,1.05,1.2,3.4,mat="roof")
        s.win(((u-0.55,8.6),(u+0.55,8.6)),0.5,1.05,4.9,8.2,"arch")
    for h0,h1 in ((1.0,3.4),(4.3,6.1)):                     # hyphen arched window/floor
        s.win(((8.4,-13.0),(10.1,-13.0)),0.5,1.15,h0,h1,"arch")
    s.win(((8.4,8.6),(10.1,8.6)),0.5,1.05,0.4,2.6,"door")   # hyphen rear door (below-grade well)
    for u in (-0.83,2.5,5.83):                              # Community House 3 bays x 3 floors
        for h0,h1 in ((1.0,3.3),(4.35,6.3),(7.55,9.3)):
            if u==2.5 and h0==1.0: continue
            s.win(((u-0.6,-13.8),(u+0.6,-13.8)),0.5,1.15,h0,h1,mat="roof")
    s.win(((1.65,-13.8),(3.35,-13.8)),0.5,1.65,0.15,3.15,"door")
    for u in (-1.2,0.4,2.0):                                # Community House rear triple window
        s.win(((u-0.45,4.5),(u+0.45,4.5)),0.5,0.85,1.1,2.9,mat="roof")
def refine(s):
    s.band(11,25.6,-13.4,8.6,8.55,9.0,mat="wall",off=0.16)  # corbel table, church
    s.band(-2.5,7.5,-13.8,-4.8,9.78,10.2,mat="wall",off=0.15)
    s.band(7.5,11,-13.0,-4.8,6.0,6.4,mat="wall",off=0.13)
    for u in (11.4,15.87,20.73,25.2): s.box(u-0.42,u+0.42,-13.85,-13.35,0,8.6)  # front pilasters at bay divisions
    for v in (-13.0,-10.0,-6.4,-2.8,0.8,4.4,8.2):          # SE buttresses (7; 1-2 close at SW corner)
        s.box(25.55,26.02,v-0.45,v+0.45,0,5.2); s.box(25.55,25.9,v-0.38,v+0.38,5.2,8.55)
    for h in (1.6,3.2,4.8):                                 # datestone plaques, SE front buttress
        s.box(24.85,25.55,-13.92,-13.82,h,h+0.9,mat="trim")
    for v in (-6.4,-2.8): s.chimney(25.0,v,8.6,11.6,0.85)   # SE chimneys above buttresses 3-4
    s.chimney(-1.9,3.9,3.4,6.2,0.8)                         # Community House rear chimney
    s.steps(((16.7,-14.7),(19.9,-14.7)),0.5,w=2.4,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Tall 2-story church eave 9.0 m, front-gable ridge 12.8; Community House 3 stories 10.2 m; from Sec.7 proportions. Overture height 5.25 m below eave, not used.",photo_credit="NRHP nomination form (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
