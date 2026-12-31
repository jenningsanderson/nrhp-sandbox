#!/usr/bin/env python3
"""83001393 Grace United Methodist Church (9th and West Sts., Wilmington).
Evidence: Sec.7: 'Victorian Gothic'; 'approximately 166 feet by 102 1/2 feet in plan. The needle spire of the church rises to a height of 186 feet and is topped by a Celtic style cross'; 'exterior walls ... serpentine stone of a light pea green color'; spire/roof slate covered 1948 with aluminum; 'stained glass windows are lancet shaped with tracery'; 'main entrance ... from the east (on West Street) through three spacious doorways of compound lancet arched design'; side chapel door 'behind the spire and facing Ninth Street'; adjoining Sunday-school building. Photos pp.1-4: SE tower+needle spire, steep nave, south transept traceried window, smaller west spire, buttresses.
MATCH: Top candidate chosen: exact name, point-in-footprint, score 115.0, dist 0.0 m, area 2214.8 m2. Footprint ANG58 u-24.6..27.1 (51.7 m ~166 ft) is merged church + north Sunday-school annex (v8..25) + SE tower; annex modelled lower and flagged, not part of sanctuary massing.
Frame u at 58 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001393"; NAME="Grace United Methodist Church"; GERS="6668be75-d724-4e2b-a1da-84bcbb091987"
ANG=58; EAVE=11.0; TOTAL=56.7
WALL=[0.45, 0.55, 0.42, 1]; ROOF=[0.42, 0.48, 0.46, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-75.55163662777778, 39.746333566666664)
FOOTPRINTS=[
 {'gersId': '6668be75-d724-4e2b-a1da-84bcbb091987', 'version': 2, 'outline': [[-75.5518943, 39.7464742], [-75.5520318, 39.7462682], [-75.5518755, 39.746204], [-75.5518828, 39.7461903], [-75.5518112, 39.7461649], [-75.551777, 39.7462104], [-75.5515597, 39.7461238], [-75.5515678, 39.7461032], [-75.5515087, 39.7460805], [-75.5513773, 39.7462702], [-75.5513498, 39.7462762], [-75.5512533, 39.7464371], [-75.5513398, 39.7464765], [-75.5513559, 39.7464579], [-75.5516294, 39.7465713], [-75.551616, 39.7465858], [-75.5517582, 39.7466394], [-75.5518708, 39.7464703], [-75.5518943, 39.7464742]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000130000005356783c52e352c0652772778cdf434087d62f7d54e352c0bc8564b785df4340acfd9ded51e352c07b12d89c83df4340654e3c0c52e352c0d58beb2983df43404264ecdf50e352c02876d95482df4340d76b7a5050e352c0b1f787d283df4340a9520ec14ce352c035e213fc80df4340b5a107e34ce352c071b8454f80df4340687d25eb4be352c077d7d9907fdf43406fd003c449e352c05c7d2bc885df4340fee9ab5049e352c03e6480fa85df4340f9d3ebbb47e352c0b3823a408bdf4340ec7eba2649e352c0c45dbd8a8cdf43403abd416a49e352c0a12bb6ee8bdf4340c62066e54de352c0ecd0faa58fdf4340d2fc31ad4de352c039549d1f90df43403013a00150e352c0d9733ee191df43408367e7d951e352c0b8f7ba568cdf43405356783c52e352c0652772778cdf4340",-75.55163662777778,39.746333566666664)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-20.5,24.5,-24.5,8.5,0,0.5,mat='trim'); s.box(-18.5,18.5,8,15.5,0,0.5,mat='trim'); s.box(18.5,27.0,-24.5,-16,0,0.5,mat='trim')  # terrace ~4 ft above West St
    s.walls(-20,20,-20,8,0,11); s.roof_gable(-20,20,-20,8,11,19,axis="u",over=0.5)
    s.walls(2,12,-24,-14,0,12); s.roof_gable(2,12,-24,-14,12,18,axis="v",over=0.45)  # south transept
    s.walls(-20,2,-24,-20,0,6); s.roof_shed_v(-20,2,-24,-20,6,8.5)
    s.walls(12,20,-24,-20,0,6); s.roof_shed_v(12,20,-24,-20,6,8.5)
    s.walls(20,24,-20,8,0,12); s.roof_gable(20,24,-20,8,12,17,axis="u",over=0.4)  # east vestibule front
    # Stage 5: Sunday-school annex subordinate and compressed in plan.
    # Church proper v-24..8 = 32 m, toward documented 102.5 ft (31.2 m) plan
    # depth (166 ft length along u); annex now only v8..15, inset u-18..18,
    # low eave 5.2 with shallow shed to 6.4, instead of a second full gabled
    # block to v25. Merged-footprint strip north of v15 left unmodelled/flagged.
    s.walls(-18,18,8,15,0,5.2); s.roof_shed_v(-18,18,8,15,6.4,5.2,over=0.35)  # Sunday-school annex (merged footprint, subordinate)
    s.walls(19,26.5,-24,-16.5,0,26)  # SE tower
    s.box(18.8,26.7,-24.2,-16.3,26,27.2,mat='wall')
    s.cone(22.75,-20.25,3.3,27.2,55.5,seg=8)  # needle spire
    s.box(22.62,22.88,-20.38,-20.12,55.5,56.7,mat='accent'); s.box(22.35,23.15,-20.38,-20.12,56.05,56.3,mat='accent')  # Celtic cross
    s.walls(-23,-18,3,8,0,16); s.cone(-20.5,5.5,2.3,16,30,seg=8)  # smaller west spire (Photo p.1)
def openings(s):
    for v in (-14,-6,2): s.win(((24,v-1.4),(24,v+1.4)),0.5,2.2,0.2,5.2,"gothic")  # three east doorways
    s.win(((24,-8),(24,-4)),0.5,3.4,8.0,11.5,"disc")
    s.win(((4.5,-24),(9.5,-24)),0.5,4.2,2.0,11.0,"gothic")  # south transept traceried window
    for u in (-17,-13,-9,-5,-1,15,18): s.win(((u-0.7,-24),(u+0.7,-24)),0.5,1.2,1.4,5.4,"gothic")
    s.win(((16.2,-24),(17.8,-24)),0.5,1.4,0.2,3.6,"gothic")  # side chapel door behind spire, 9th St
    for u in (-16,-10,-4,14): s.win(((u-0.8,-20),(u+0.8,-20)),0.5,1.4,6.5,10.5,"gothic")
    for v in (-22.2,-18.3):
        s.win(((26.5,v-0.7),(26.5,v+0.7)),0.5,1.2,17,24,"gothic"); s.win(((26.5,v-0.6),(26.5,v+0.6)),0.5,1.0,8,13,"gothic")
    s.win(((21.2,-24),(24.3,-24)),0.5,2.4,17,24,"gothic"); s.win(((21.2,-24),(24.3,-24)),0.5,1.6,0.2,4.2,"gothic")
    for u in range(-15,16,5): s.win(((u-0.7,15),(u+0.7,15)),0.5,1.2,1.6,4.2,"gothic")  # low annex north windows
    for v in (-14,-6,2): s.win(((-20,v-0.9),(-20,v+0.9)),0.5,1.6,2.5,9.5,"gothic")
def refine(s):
    for u in (-19,-11,-3,1,13,19):  # buttresses, south wall
        s.box(u-0.45,u+0.45,-24.9,-23.9,0,4.5,mat='wall'); s.box(u-0.35,u+0.35,-24.65,-23.95,4.5,7.5,mat='wall')
    for v in (-23.6,-16.9):
        s.box(26.1,27.0,v-0.5,v+0.5,0,12,mat='wall'); s.box(18.6,19.5,v-0.5,v+0.5,0,12,mat='wall')
    s.band(19,26.5,-24,-16.5,15.6,16.1,mat='trim',off=0.14); s.band(19,26.5,-24,-16.5,25.4,26.0,mat='trim',off=0.14)
    s.band(-20,20,-20,8,10.6,11.05,mat='trim',off=0.12)
    for u in range(-18,19,6): s.box(u-0.14,u+0.14,-20.5,-20.15,11.0,11.55,mat='wall')  # eave pinnaclets, subdued (Photo p.1; no sawtooth)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 11/ridge 19 m; needle spire 186 ft = 56.7 m per nomination (incl. Celtic cross).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
