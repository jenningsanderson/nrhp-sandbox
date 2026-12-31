#!/usr/bin/env python3
"""Holland Congregational Church (86003411), Holland, Orleans County, VT.
Evidence: White Greek Revival gable-front church, 2-story rectangular post-and-beam, 3 bays west front x 4 deep, fieldstone foundation, clapboard, black asphalt roof replacing slate.
Evidence: Square three-stage inset steeple over entrance: plain first stage, set-back bell stage with corner pilasters, frieze/boxed cornice, blind segmental-arch louvres, pyramidal roof, rooster/hen weathervane.
Evidence: Recessed central double-leaf doors with architrave/frieze/cornice, 2/2 windows flanking and above; north/south three large stained-glass windows with central mullion; rear unadorned. Photo west/south.
Match: Chosen 8dbf6ab5 score57.7 name-sim 1.00 dist7.3m 16.4x11.8m; rejected nearer 86f6724d (4.1m unnamed) as adjacent fragment/neighbour.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 173 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="86003411"; NAME='Holland Congregational Church'; GERS="8dbf6ab5-60d9-4649-a7a7-319825a71603"
ANG=173; EAVE=6.8; TOTAL=19.5
WALL=[0.93, 0.92, 0.88]; ROOF=[0.22, 0.22, 0.24]; ACCENT=[0.2, 0.26, 0.32]; TEXTURE="clapboard"
ANCHOR=(-72.036812475, 44.9695217)
FOOTPRINTS=[
 {'gersId': '8dbf6ab5-60d9-4649-a7a7-319825a71603', 'version': 1, 'outline': [[-72.0367001, 44.9695645], [-72.0369055, 44.9695835], [-72.0369249, 44.9694789], [-72.0367194, 44.9694599], [-72.0367001, 44.9695645]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a350604b590252c0696e85b01a7c4640b9e2e2a85c0252c0e09ee74f1b7c46401e7a41fa5c0252c0bed474e2177c46403d88539c590252c047a41243177c4640a350604b590252c0696e85b01a7c4640",-72.036812475,44.9695217)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.2,8.2,-5.9,5.9,0,6.8); s.roof_gable(-8.2,8.2,-5.9,5.9,6.8,10.2,axis="u")
    s.box(4.6,7.8,-1.7,1.7,8.6,12.2,mat="wall")
    s.box(5.0,7.4,-1.35,1.35,12.2,15.6,mat="wall")
    s.box(5.25,7.15,-1.1,1.1,15.6,18.2,mat="wall")
    s.pyramid(6.2,0,1.35,1.35,18.2,19.9)
    # stage-2 identity/openings
    s.win(((8.2,-5.9),(8.2,5.9)),0.5,1.9,0.35,3.2,"door")
    for t in (0.18,0.82):
        W(((8.2,-5.9),(8.2,5.9)),(t,),1.05,1.3,3.4); W(((8.2,-5.9),(8.2,5.9)),(t,),1.05,4.4,6.3)
    for seg in (((-8.2,-5.9),(8.2,-5.9)),((-8.2,5.9),(8.2,5.9))):
        for t in (0.3,0.52,0.74): W(seg,(t,),1.7,1.5,5.2)
        W(seg,(0.9,),0.8,4.9,6.1)
    W(((7.15,-1.1),(7.15,1.1)),(0.5,),0.95,16.2,17.9,"arch")
    W(((5.25,-1.1),(5.25,1.1)),(0.5,),0.95,16.2,17.9,"arch")
    # stage-3 materials/refinement
    s.band(-8.2,8.2,-5.9,5.9,6.35,6.8,mat="trim",off=0.11)
    s.box(4.9,7.5,-1.45,1.45,12.0,12.35,mat="trim"); s.box(5.15,7.25,-1.2,1.2,15.4,15.75,mat="trim")
    s.cyl(6.2,0,0.07,19.9,20.9,mat="accent",seg=6)
    s.box(6.2,7.0,-0.06,0.06,20.55,20.85,mat="accent")  # weathervane silhouette
    s.steps(((8.2,-5.9),(8.2,5.9)),0.5,w=2.6,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.2m, steeple to 19.5m from 2-story church + 3-stage steeple photos; Overture height 16.0m corroborates steeple scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
