#!/usr/bin/env python3
"""O'Bannon Mill (96000891), Bristol County, RI.
Evidence: 1905-1914 red-brick mill, 7 bays NW/SE ends x 37 bays sides, ~10ft bays, 345ft3in x 70ft; NW 17 bays 3-story, SE portion 2-story.
Evidence: Segmental-arch windows, triple rowlock arches, concrete sills, 8/8 sash; brick piers on facade+first 7 side bays; entrance 2nd bay from east on NW facade, dated 1912 keystone.
Evidence: Low-pitch tarred end-gable roof; SW engine/boiler (2-story) + bleach/dye (1-story) additions flat roofs, later shed/garage additions.
Evidence: Photo 1 NW facade+NE side: 2-3 story brick, arched windows, shallow roof.
Match: Chosen 901f0a15 score37.2 dist2.8m (>=34, huge margin; next 0.0/138m+); 2551m2 plan = 345x70ft mill + SW additions. Confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -63 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 fix round after independent judge HELD (see README)."""
import sys
from pathlib import Path
REF="96000891"; NAME="O'Bannon Mill"; GERS="901f0a15-e33a-4318-9f5f-6c3b461c2936"
ANG=-61; EAVE=11.0; TOTAL=12.4
WALL=[0.52, 0.32, 0.26, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-71.34489742222223, 41.74761932222222)
FOOTPRINTS=[
 {'gersId': '901f0a15-e33a-4318-9f5f-6c3b461c2936', 'version': 2, 'outline': [[-71.3449919, 41.7480716], [-71.345236, 41.7479835], [-71.3449704, 41.7476393], [-71.3451019, 41.7475833], [-71.344957, 41.7473932], [-71.344831, 41.7474352], [-71.344611, 41.7471571], [-71.3443857, 41.7472391], [-71.3449919, 41.7480716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a2f8e75814d651c0808868cfc0df4440b859bc5818d651c04b395fecbddf4440a285bafe13d651c0285a03a5b2df44406692472616d651c0944440cfb0df4440ae6186c613d651c05ba09394aadf444068e90ab611d651c08af0e5f4abdf4440e1b54b1b0ed651c0b3bc06d8a2df444072ad516a0ad651c07065e487a5df4440a2f8e75814d651c0808868cfc0df4440",-71.34489742222223,41.74761932222222)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 fix round (judge HELD 3.40): 37 side bays (17x3-story NW +
    # 20x2-story SE at 2.85m), piers on facade + SW first 7 bays, SW parapets,
    # brick cornice, split SW additions (1-story bleach / 2-story engine-boiler),
    # SW windows suppressed behind additions, frame rotated to -61deg and plan
    # nudged to compromise footprint skew (dims unchanged 105.3x21.2m).
    U0,STEP,U1,V0,V1=-48.4,-0.05,56.85,-3.8,17.4; SP=2.846
    s.walls(U0,STEP,V0,V1,0,11.0); s.roof_gable(U0,STEP,V0,V1,11.0,12.4,axis='u',over=0.3)
    s.walls(STEP,U1,V0,V1,0,7.6); s.roof_gable(STEP,U1,V0,V1,7.6,9.0,axis='u',over=0.3)
    # SW additions split: bleach/dye 1-story (concrete-trim, filled windows) NW,
    # engine/boiler 2-story brick SE
    s.walls(-4.5,8,-16.2,V0,0,3.9,mat='trim'); s.box(-4.8,8.3,-16.5,-3.5,3.9,4.2,mat='roof')
    s.walls(8,20,V0-12.4,V0,0,6.8); s.box(7.7,20.3,-16.5,-3.5,6.8,7.15,mat='roof')
    # side bays: NE both portions full rows; SW suppressed behind additions u-4.5..20
    for i in range(37):
        u=U0+SP/2+i*SP; hs=((1.2,3.4),(4.6,6.8),(8.0,10.2)) if i<17 else ((1.2,3.4),(4.6,6.8))
        a,b=(U0,STEP) if i<17 else (STEP,U1)
        for h0,h1 in hs:
            s.win(((a,V1),(b,V1)),(u-a)/(b-a),1.5,h0,h1,'arch')
            if not (-4.5<u<20): s.win(((b,V0),(a,V0)),(b-u)/(b-a),1.5,h0,h1,'arch')
    # 7-bay ends; NW entrance second bay from east (NE side)
    for i in range(7):
        v=V0+1.51+i*3.03
        for h0,h1 in ((1.2,3.4),(4.6,6.8),(8.0,10.2)):
            s.win(((U0,V0),(U0,V1)),(v-V0)/21.2,1.5,h0,h1,'arch')
        for h0,h1 in ((1.2,3.4),(4.6,6.8)):
            s.win(((U1,V1),(U1,V0)),(V1-v)/21.2,1.5,h0,h1,'arch')
    s.win(((U0,V0),(U0,V1)),0.786,1.9,0.15,3.4,'door')
    s.steps(((U0,V0),(U0,V1)),0.786,w=2.6,top=0.7,n=3)
    # step-down wall windows above 2-story roof
    for v in (-1.5,2.5,6.5,10.5,14.5):
        s.win(((STEP,V1),(STEP,V0)),(V1-v)/21.2,1.5,8.0,10.2,'arch')
    # additions openings: filled bleach panels, engine/boiler arched rows
    for i in range(4):
        u=-2.8+i*3.1
        s.win(((-4.5,-16.2),(8,-16.2)),(u+4.5)/12.5,1.4,1.1,3.2,'arch',mat='wall')
    for i in range(4):
        u=9.8+i*3.1
        s.win(((8,-16.2),(20,-16.2)),(u-8)/12,1.4,1.2,3.4,'arch')
        s.win(((8,-16.2),(20,-16.2)),(u-8)/12,1.4,4.4,6.4,'arch')
    # brick cornice bands (not near-black accent)
    s.band(U0,STEP,V0,V1,10.55,11.0,mat='wall',off=0.09)
    s.band(STEP,U1,V0,V1,7.15,7.6,mat='wall',off=0.09)
    # brick piers: NE + SW first seven bays, and NW facade between its 7 bays
    for i in range(8):
        u=U0+i*SP
        s.box(u-0.28,u+0.28,V1-0.25,V1+0.25,0,11.0,mat='wall')
        s.box(u-0.28,u+0.28,V0-0.25,V0+0.25,0,11.0,mat='wall')
    for i in range(8):
        v=V0+i*3.03; s.box(U0-0.25,U0+0.25,v-0.28,v+0.28,0,11.0,mat='wall')
    # SW parapet walls: SE two bays of section 1, last two bays of section 2
    s.box(STEP-2*SP,STEP,V0-0.18,V0+0.18,11.0,11.55,mat='wall')
    s.box(U1-2*SP,U1,V0-0.18,V0+0.18,7.6,8.15,mat='wall')
    s.box(U0-0.4,U0+0.2,11.8,14.2,3.4,3.95,mat='trim')  # dated keystone band
    # boiler chimney: small stack on additions roof, visible in SW photo (96000891-05)
    s.chimney(15,-10,7.15,10.2,w=1.2,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'NW 3-story eave 11.0m/ridge 12.4m, SE 2-story eave 7.6m; 345x70ft, 7x37 bays ~10ft; Overture height 7.55m matches 2-story portion.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
