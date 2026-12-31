#!/usr/bin/env python3
"""Enosburg Congregational Memorial Church (01000222), Enosburg, Franklin County, VT.
Evidence: Italianate church built 1820/rebuilt 1870, white clapboard rectangle 3x3 bays, standing-seam metal roof, sanctuary above meeting room (Section 7).
Evidence: Centred square front tower half-detached from pediment, octagonal louvered level and tall wood-shingle spire.
Evidence: Round-arch entrance, stained-glass side windows, rear narrow tower; photos confirm white church and central spire.
Match: confident: point-in exact-name footprint. Chosen 5be46672-02a9-42f9-a1af-73da97d71f1a score 115.0 dist 0.0m.
Footprint problem: none material: rectangle is church body; tower/porch modelled at front edge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3.3 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.80 HELD): tall wood-shingle spire over full octagonal louvered level, round-arch entry, stained-glass sides, rear tower capped, white clapboard."""
import sys
from pathlib import Path
REF="01000222"; NAME='Enosburg Congregational Memorial Church'; GERS="5be46672-02a9-42f9-a1af-73da97d71f1a"
ANG=3.3; EAVE=6.2; TOTAL=19.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.15, 0.17, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-72.753670075, 44.882807675)
FOOTPRINTS=[
 {'gersId': '5be46672-02a9-42f9-a1af-73da97d71f1a', 'version': 2, 'outline': [[-72.7537704, 44.8827392], [-72.7535591, 44.8827479], [-72.7535698, 44.8828762], [-72.753781, 44.8828674], [-72.7537704, 44.8827392]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000572c34c63d3052c0d8721d99fd7046409b86f24f3a3052c06c8e18e2fd7046403590d37c3a3052c058b55a160271464028d6a9f23d3052c02fda88cc01714640572c34c63d3052c0d8721d99fd704640",-72.753670075,44.882807675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-8.4,8.4,-7.1,7.1,0,6.2)
    s.roof_gable(-8.4,8.4,-7.1,7.1,6.2,10.2,axis='u')
    W(((-8.4,-7.1),(8.4,-7.1)),[0.167, 0.5, 0.833],1.05,0.9,2.8,'arch')
    W(((8.4,7.1),(-8.4,7.1)),[0.167, 0.5, 0.833],1.05,0.9,2.8,'arch')
    W(((-8.4,7.1),(-8.4,-7.1)),[0.167, 0.5, 0.833],1.05,0.9,2.8,'arch')
    W(((8.4,-7.1),(8.4,7.1)),[0.167, 0.5, 0.833],1.05,0.9,2.8,'arch')
    W(((-8.4,-7.1),(8.4,-7.1)),[0.167, 0.5, 0.833],1.05,3.9,5.9,'arch')
    W(((8.4,7.1),(-8.4,7.1)),[0.167, 0.5, 0.833],1.05,3.9,5.9,'arch')
    W(((-8.4,7.1),(-8.4,-7.1)),[0.167, 0.5, 0.833],1.05,3.9,5.9,'arch')
    W(((8.4,-7.1),(8.4,7.1)),[0.167, 0.5, 0.833],1.05,3.9,5.9,'arch')
    s.win(((-8.4,-7.1),(8.4,-7.1)),0.5,1.25,0.25,2.85,'door')
    # centred square tower, octagonal louvered level, tall wood-shingle spire
    s.box(-1.7,1.7,-8.6,-5.9,0,9.4,mat='trim')
    s.cyl(0,-7.25,1.42,9.4,12.3,mat='trim',seg=8)
    s.cone(0,-7.25,1.66,12.3,19.2,mat='roof',seg=8)
    s.win(((-1.7,-8.6),(1.7,-8.6)),0.5,1.7,0.25,3.6,'arch')  # round-arch entry
    s.win(((-1.7,-8.6),(1.7,-8.6)),0.5,1.05,6.2,8.8,'arch')
    s.win(((0,-8.68),(0,-8.68)),0.5,0.9,9.9,11.9,'arch')
    s.box(6.8,8.4,-1.2,1.2,0,7.6,mat='trim'); s.pyramid(7.6,0,0.95,1.35,7.6,9.6,mat='roof')  # rear tower
    s.win(((8.4,-1.2),(8.4,1.2)),0.5,0.85,4.6,6.9,'arch')
    s.band(-8.4,8.4,-7.1,7.1,5.8,6.2,mat='trim',off=0.09); s.chimney(5.5,3.5,8.8,10.8,w=0.65,mat='wall')
    s.box(-2.15,2.15,-8.85,-8.45,3.75,4.05,mat='trim')  # entry entablature
    s.steps(((-1.7,-8.6),(1.7,-8.6)),0.5,w=2.0,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 10.2m/spire 16.5m; Overture height 5.6m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
