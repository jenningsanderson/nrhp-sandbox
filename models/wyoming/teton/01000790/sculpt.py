#!/usr/bin/env python3
"""Queen's Laundry Bath House, Sentinel Meadows, Lower Geyser Basin,
Yellowstone (01000790). Evidence: NPS Text+Photos fetched cache-first
2026-12-31 to shared Wyoming cache (200, paced); Section 7 +
continuation read, photos viewed (views NE/SW/W/NW, south wall,
interior). 1881 two-room pine-log bath house, 8ft2in x 19ft centre to
centre, vee-notched 6-9in logs, centre partition, rooms 7.5x9ft and
7.5x8ft8in; shed roof originally ~6ft at front (west) to <5ft rear
(east) on three purlins + puncheons + dirt -- roof GONE at nomination
(materials: roof gone; only front purlin remains), so modelled
roofless as photographed, NOT reconstructed. Larger room: door
4.5x2.5ft one foot south of partition, 5x12in window cut half through
a south-wall log; smaller room: unfinished doorway gap in west wall.
Match: named candidate acd00359 v1 'Queen's Laundry Bath House',
point-in-footprint, name-sim 1.00, 17.3 m2; outline ~6.6x2.7 m vs
documented 5.79x2.49 m. footprintProblem: none. Anchor ring
vertex-mean, never NRHP point. Frame u along length at 71deg, v+ west
front. Stage 5 fix (stage-3 judge mean 2.6, held): hollow two-room
shell with real wall thickness/interior void and full-height sloped
partition, openings as plain documented voids (no glazing/frames/
transom), dark rounded purlin, muted log courses/corner notches.
candidate=stage-5, pending re-judge, publishable false. No generator,
no photo textures, no Mapillary (NPS sufficient)."""
FOOTPRINTS=[{'gersId': 'acd00359-8566-4ee6-a8c2-919fec839885', 'version': 1, 'outline': [[-110.8705412, 44.5636957], [-110.8705758, 44.5637041], [-110.8705999, 44.5636535], [-110.8705653, 44.5636452], [-110.8705412, 44.5636957]]}]
import sys
from pathlib import Path
REF="01000790"; NAME="Queen's Laundry Bath House"
GERS="acd00359-8566-4ee6-a8c2-919fec839885"
ANG=71; EAVE=1.83; TOTAL=2.0
WALL=[0.46, 0.37, 0.28, 1]; ROOF=[0.24, 0.19, 0.15, 1]; ACCENT=[0.05, 0.045, 0.04, 1]
TEXTURE="clapboard"
ANCHOR=(-110.8705705, 44.5636746)
WKB="0103000000010000000500000085f46ff2b6b75bc0aa32422e27484640196c8f83b7b75bc0810fb97427484640a899a4e8b7b75bc0526342cc2548464013228557b7b75bc01146a2862548464085f46ff2b6b75bc0aa32422e27484640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.0])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def log_x(s,u0,u1,v,h,r=0.09,mat="roof"):
    # horizontal round log along u (surviving front purlin)
    import math
    seg=10
    for i in range(seg):
        a0=2*math.pi*i/seg; a1=2*math.pi*(i+1)/seg
        def pt(u,a):
            x,y=s.T(u,v+r*math.cos(a)); return [x,h+r*math.sin(a),-y]
        s.B.g.quad(mat,pt(u0,a0),pt(u1,a0),pt(u1,a1),pt(u0,a1))

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6); s.B.c=s.T(0,0)
    # Stage 5: HOLLOW roofless shell -- thick log walls (0.23 m, 6-9in
    # logs) with visible interior void, not a capped solid prism.
    # West front wall (v 1.02..1.25, 1.83 m) built around real gaps:
    # unfinished gap u -1.62..-1.08 (sill to 0.55, lintel above 1.37)
    # and larger-room door u 0.47..1.23, 0..1.37 (4.5x2.5 ft), plain
    # voids, no frames/panes/transom.
    for u0,u1 in ((-2.9,-1.62),(-1.08,0.47),(1.23,2.9)):
        s.box(u0,u1,1.02,1.25,0,1.83,"wall")
    s.box(-1.62,-1.08,1.02,1.25,0,0.55,"wall")       # gap sill logs
    s.box(-1.62,-1.08,1.02,1.25,1.37,1.83,"wall")    # gap lintel logs
    s.box(0.47,1.23,1.02,1.25,1.37,1.83,"wall")      # door lintel logs
    # East rear wall (v -1.25..-1.02, under 5 ft = 1.45 m), solid.
    s.box(-2.9,2.9,-1.25,-1.02,0,1.45,"wall")
    # End walls, stepped tops sloping 1.83 (west) to 1.45 (east).
    for u0,u1 in ((-2.9,-2.67),(2.67,2.9)):
        for k in range(5):
            v0=-1.02+0.408*k; v1=v0+0.408
            h=1.45+0.38*(k+0.5)/5
            s.box(u0,u1,v0,v1,0,h,"wall")
    # Centre partition, full height, stepped top following shed slope,
    # hewn inner faces read through the open top.
    for k in range(5):
        v0=-1.02+0.408*k; v1=v0+0.408
        h=1.45+0.38*(k+0.5)/5
        s.box(0.02,0.28,v0,v1,0,h,"wall")
    # Interior earth floor (no floor evidence) far below wall tops,
    # so both rooms read as open voids.
    s.box(-2.67,2.67,-1.02,1.02,0,0.05,"accent")
    # Tiny 5x12in south-wall slot: plain dark recess, no frame/panes.
    s.box(-2.94,-2.9,-0.15,0.15,0.92,1.05,"accent")
    # Surviving front purlin: dark round log, slight overhang only.
    log_x(s,-3.0,3.0,1.13,1.91,r=0.09,mat="roof")
    # Muted log courses: thin dark shadow lines, not pale trim bands.
    for k in range(1,8):
        s.band(-2.9,2.9,-1.25,1.25,0.2*k,0.2*k+0.028,mat="roof",off=0.018)
    # Vee-notch corner ends: small, wall-toned, alternating protrusion.
    for u in (-2.9,2.9):
        for v in (-1.25,1.25):
            for k in range(6):
                e=0.07 if k%2==0 else 0.03
                s.box(min(u,u+e if u>0 else u-e),max(u,u+e if u>0 else u-e),
                      v-0.09,v+0.09,0.1+k*0.24,0.26+k*0.24,"roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage 5: hollow roofless 1881 log ruin, 5.79x2.49 m, front 1.83 m rear 1.45 m, plain void openings, dark round front purlin; stage-3 held mean 2.6, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"stage-3 held mean 2.6; stage-5 hollow-shell/plain-void fix, pending re-judge","stage":5,"status":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
