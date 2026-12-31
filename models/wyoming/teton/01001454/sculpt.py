#!/usr/bin/env python3
"""Miller, Grace and Robert, Ranch (Boundary Increase), 1 mi NE of
Jackson (01001454) -- MILLER BARN modelled. Evidence: NPS Text+Photos
cache-first 2026-12-31; pdfhost returned 500, GetAsset text/photos
200 (paced, no 429); Section 7 read, barn photos viewed (NW side,
east foundation doors, west+south, north+west). Three contributing:
cross-plan log main house, 16x20ft Forest Service cabin (both already
listed 1969 as Miller Cabin 69000195) and the barn, added by this
boundary increase after unintentional oversight. Barn: ~40ft east
elevation x 30ft south, board-and-batten light brown over partially
coursed rubble foundation that becomes a wall on the west slope,
gable wood-shingle roof on N-S ridge, main sliding door east onto
upper plank floor with covered door rail above, two lower-level east
entries (paired plank doors north, boarded south), one boarded west
window, three small boarded foundation windows north and south.
Match: top candidate 0a41e532 v2 (OSM+ML, 20.1 m, 176.9 m2, height
3.88 m) is the northernmost footprint, ~200ft north of house per
Section 7 -- the barn; outline 16.1x10.8 m oversize vs documented
12.2x9.1 m, modelled inset to documented size. House/cabin footprints
(957e28a4, 76fb44b7) belong to 69000195 and are NOT remodelled here.
footprintProblem: one-of-several. Anchor barn ring vertex-mean.
Frame u along ridge 68deg, v+ west side, -v east front. Stage 5 fix
(stage-3 judge mean 2.8, held, partial): coursed rubble foundation
with slope-following west skirt and lower west openings, boarded
(not glazed) west/foundation windows, legible east sliding door +
covered rail, shingle-tone roof with eave shadow. House/FS cabin
remain 69000195 -- partial verdict retained, no invented footprints.
candidate=stage-5, pending re-judge, publishable false. No Mapillary."""
FOOTPRINTS=[{'gersId': '0a41e532-c8c8-491f-b238-55c1ca34e8c1', 'version': 2, 'outline': [[-110.7371443, 43.4894043], [-110.7370685, 43.4895384], [-110.7371936, 43.4895756], [-110.7372694, 43.4894415], [-110.7371443, 43.4894043]]}]
import sys
from pathlib import Path
REF="01001454"; NAME="Miller, Grace and Robert, Ranch (Boundary Increase)"
GERS="0a41e532-c8c8-491f-b238-55c1ca34e8c1"
ANG=68; EAVE=5.3; TOTAL=7.9
WALL=[0.58, 0.46, 0.34, 1]; ROOF=[0.32, 0.27, 0.22, 1]; ACCENT=[0.46, 0.41, 0.35, 1]
TEXTURE="wood"
ANCHOR=(-110.7371689, 43.4894899)
WKB="01030000000100000005000000b33b495f2daf5bc0c982d3cca4be45405b9a5b212caf5bc06e11bd31a9be454083b4102e2eaf5bc0b575cb69aabe4540dc55fe6b2faf5bc010e7e104a6be4540b33b495f2daf5bc0c982d3cca4be4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.0])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def W(s,u,v,w,h0,h1,kind="rect"):  # west-facing wall at u (front, -u side)
    s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
def E(s,u,v,w,h0,h1,kind="rect"):
    s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
def N(s,u,v,w,h0,h1,kind="rect"):  # north-facing wall at v
    s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
def S(s,u,v,w,h0,h1,kind="rect"):
    s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)

def boarded(s,face,u,v,w,h0,h1):
    # boarded opening: wall-toned plank panel + dark board lines,
    # explicitly not a glazed window. face: W/E end, N west, S east.
    if face in "NS":
        s.box(u-w/2,u+w/2,v-0.04,v+0.04,h0,h1,"wall")
        for k in range(1,4):
            uu=u-w/2+w*k/4
            s.box(uu-0.025,uu+0.025,v-0.06,v+0.06,h0,h1,"roof")
        s.box(u-w/2,u+w/2,v-0.06,v+0.06,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"roof")
    else:
        s.box(u-0.04,u+0.04,v-w/2,v+w/2,h0,h1,"wall")
        for k in range(1,4):
            vv=v-w/2+w*k/4
            s.box(u-0.06,u+0.06,vv-0.025,vv+0.025,h0,h1,"roof")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2); s.B.c=s.T(0,0)
    # Rubble foundation storey (accent = grey-brown rubble, not a black
    # plinth) + board-and-batten upper barn at documented 12.2x9.1 m.
    s.prism([(-6.1,-4.55),(6.1,-4.55),(6.1,4.55),(-6.1,4.55)],0,1.7,mat="accent")
    s.prism([(-6.1,-4.55),(6.1,-4.55),(6.1,4.55),(-6.1,4.55)],1.7,5.3,mat="wall")
    s.roof_gable(-6.1,6.1,-4.55,4.55,5.3,7.9,axis="u",over=0.45)
    # Slope-following foundation: stepped rubble skirt rising on the
    # west slope (foundation becomes a wall), lower on the east.
    for k in range(4):
        u0=-6.1+3.05*k; u1=u0+3.05
        s.box(u0,u1,4.55,4.85,0,0.55+0.22*k,"accent")
    # Coursed rubble: staggered stone blocks proud of both long faces
    # and gable ends, alternating roof/wall tones over accent base.
    for row,h in enumerate((0.28,0.78,1.28)):
        off=0.55 if row%2 else 0.0
        for k in range(10):
            u=-5.5+1.15*k+off
            if u>5.6: continue
            m="roof" if (k+row)%3==0 else "wall"
            s.box(u-0.48,u+0.48,4.55,4.62,h,h+0.4,m)
            s.box(u-0.48,u+0.48,-4.62,-4.55,h,h+0.4,m)
        for k in range(7):
            v=-3.6+1.15*k+off
            if v>3.9: continue
            m="roof" if (k+row)%3==1 else "wall"
            s.box(-6.17,-6.1,v-0.48,v+0.48,h,h+0.4,m)
            s.box(6.1,6.17,v-0.48,v+0.48,h,h+0.4,m)
    # East front (-v): main sliding door, plank panel on covered rail.
    s.box(-0.7,1.9,-4.68,-4.55,1.7,4.6,"wall")
    for k in range(6):
        u=-0.45+0.45*k
        s.box(u-0.03,u+0.03,-4.72,-4.68,1.7,4.6,"roof")
    s.box(-0.7,1.9,-4.72,-4.68,3.05,3.18,"roof")     # door mid-rail
    s.box(-2.4,3.6,-4.78,-4.58,4.72,4.95,"roof")     # covered door rail
    # Lower east entries: paired plank doors (north), boarded (south).
    s.box(3.45,5.15,-4.68,-4.55,0.05,1.65,"wall")
    s.box(4.26,4.34,-4.72,-4.68,0.05,1.65,"roof")
    boarded(s,"S",-3.9,-4.58,1.4,0.05,1.6)
    # Lower west openings in the foundation wall (photos): two plank
    # doors + boarded window, proud of the rubble skirt.
    s.box(-3.4,-2.1,4.6,4.72,0.05,1.55,"wall")
    s.box(-2.79,-2.71,4.72,4.76,0.05,1.55,"roof")
    s.box(1.8,3.0,4.6,4.72,0.05,1.55,"wall")
    boarded(s,"N",-0.2,4.66,0.9,0.55,1.35)
    # Sole main-level west window: BOARDED panel, not glazed.
    boarded(s,"N",0,4.58,0.7,3.1,3.9)
    # Three small boarded foundation windows in each gable end.
    for u in (-6.14,6.14):
        for v in (-2.6,0,2.6):
            boarded(s,"W" if u<0 else "E",u,v,0.65,0.95,1.5)
    # Vertical battens on board walls (roof-dark, subtle).
    for k in range(-11,12):
        u=0.55*k
        s.box(u-0.045,u+0.045,-4.63,-4.55,1.7,5.3,"accent")
        s.box(u-0.045,u+0.045,4.55,4.63,1.7,5.3,"accent")
    for k in range(-8,9):
        v=0.55*k
        s.box(-6.18,-6.1,v-0.045,v+0.045,1.7,5.3,"accent")
        s.box(6.1,6.18,v-0.045,v+0.045,1.7,5.3,"accent")
    # Eave shadow board + ridge cap: shingle roof reads with overhang.
    s.band(-6.1,6.1,-4.55,4.55,5.08,5.3,mat="roof",off=0.12)
    s.box(-6.3,6.3,-0.13,0.13,7.84,7.96,"roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage 5 Miller barn only (house/cabin are 69000195, partial retained): 12.2x9.1 m inset, coursed rubble base, boarded openings, east sliding door; stage-3 held mean 2.8, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"stage-3 held mean 2.8 partial one-of-several; stage-5 barn fix, house/cabin in 69000195, pending re-judge","stage":5,"status":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
