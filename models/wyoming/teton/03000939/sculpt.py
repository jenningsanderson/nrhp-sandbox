#!/usr/bin/env python3
"""Jackson Hole American Legion Post No. 43, 182 N. Cache, Jackson
(03000939). Evidence: NPS Text+Photos cache-first 2026-12-31 (200,
paced); Section 7 read, photos viewed (SE corner Cache/Gill, south
side, sign). 1929 Charles Fox single-storey dark-brown log hall with
basement, cross plan, metal-roofed gables on each wing, ~66ft east x
60ft north; west elevation three entrances each with own gable/porch
on vertical log posts with log rails, central wing projecting west;
6/6 double-hung windows (pairs/triples per Section 7), quarter-round
chinking, saddle-notched corners, dark wood-shingle gables, concrete
foundation rising east with basement casements + shed-canopy basement
entrance, c.1954 SE bathroom addition in log siding with boxed
corners. Match: named aa21f173 v2 'American Legion Hall Post 43',
3.6 m, name-sim 0.69, 317 m2, height 4.10 m; cross outline
22.2x20.7 m vs documented 18.3x20.1 m (porches/addition in outline).
footprintProblem: too-big. Anchor ring vertex-mean. Frame u east,
v north, west front u<0. Stage 5 fix (stage-3 judge mean 2.4, held):
rebuilt at documented 18.3x20.1 m inside the too-big outline,
distinct darker weathered-metal wing gables with ridge/eave trim,
symmetrical three-porch west front with log posts/rails and paired/
triple 6/6 windows (triple bug fixed), smaller lettered sign,
log-sided SE addition, east foundation/basement canopy. candidate=
stage-5, pending re-judge, publishable false. No Mapillary."""
FOOTPRINTS=[{'gersId': 'aa21f173-df9b-4227-adce-a7152265c6a7', 'version': 2, 'outline': [[-110.7621333, 43.4816574], [-110.7621331, 43.4815932], [-110.7620953, 43.4815933], [-110.7620952, 43.4815858], [-110.7620583, 43.4815859], [-110.7620581, 43.4815517], [-110.7620277, 43.4815518], [-110.7620277, 43.4815354], [-110.7619061, 43.4815356], [-110.7619063, 43.4815862], [-110.7618557, 43.4815863], [-110.761856, 43.4816685], [-110.7619312, 43.4816683], [-110.7619314, 43.4817217], [-110.7620198, 43.4817215], [-110.7620197, 43.481697], [-110.7620568, 43.4816969], [-110.7620567, 43.4816681], [-110.7620977, 43.481668], [-110.7620976, 43.4816575], [-110.7621333, 43.4816574]]}]
import sys
from pathlib import Path
REF="03000939"; NAME="Jackson Hole American Legion Post No. 43"
GERS="aa21f173-df9b-4227-adce-a7152265c6a7"
ANG=0; EAVE=3.2; TOTAL=5.4
WALL=[0.34, 0.24, 0.17, 1]; ROOF=[0.40, 0.42, 0.41, 1]; ACCENT=[0.13, 0.15, 0.17, 1]
TEXTURE="clapboard"
ANCHOR=(-110.7620182, 43.4816265)
WKB="0103000000010000001500000053acbfcac6b05bc02e701ef3a6bd4540beece8c9c6b05bc0edfc91d8a4bd4540dc7b5d2bc6b05bc082bc68d9a4bd4540121cf22ac6b05bc0e79b7e9aa4bd45404e092d90c5b05bc07c5b559ba4bd4540b949568fc5b05bc0a66a717ca3bd45405a89d40fc5b05bc03b2a487da3bd45405a89d40fc5b05bc0e26eb5f3a2bd4540de87cd11c3b05bc00cee62f5a2bd45407347a412c3b05bc03b9ad99da4bd45405bf1683ec2b05bc0cf59b09ea4bd4540ba10ab3fc2b05bc0b6813b50a7bd45405573147bc3b05bc08d028e4ea7bd4540e932eb7bc3b05bc003a3810ea9bd4540e3f9b1eec4b05bc0d923d40ca9bd4540189a46eec4b05bc068ca4e3fa8bd4540716ce289c5b05bc0d40a783ea8bd4540a70c7789c5b05bc06383e04ca7bd4540d6766e35c6b05bc0cec3094ca7bd45400c170335c6b05bc0c22ff5f3a6bd454053acbfcac6b05bc02e701ef3a6bd4540"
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

# Documented plan ~66ft east x 60ft north = 20.1 x 18.3 m; modelled
# at documented size inside the too-big 22.2x20.7 m outline (porches/
# addition inflate it). Cross: N-S bar + E-W bar, central wing west.
NS=(-0.4,6.2,-9.15,9.15)    # north-south bar, 18.3 m
EW=(-8.0,10.1,-4.2,4.4)     # east-west bar, 18.1 m + porches west
SE=(6.2,10.1,-9.15,-4.2)    # c.1954 bathroom addition, lower
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2); s.B.c=s.T(1,0)
    for r in (NS,EW):
        s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],0,3.2,mat="wall")
    s.prism([(SE[0],SE[2]),(SE[1],SE[2]),(SE[1],SE[3]),(SE[0],SE[3])],0,3.0,mat="wall")
    # Distinct wing gables, darker weathered metal, modest overhang,
    # dark shingle gable ends (accent), ridge caps + eave shadow.
    s.roof_gable(NS[0],NS[1],NS[2],NS[3],3.2,5.4,axis="v",over=0.32,gable="wall")
    s.roof_gable(EW[0],EW[1],EW[2],EW[3],3.2,5.4,axis="u",over=0.32,gable="wall")
    s.roof_gable(SE[0],SE[1],SE[2],SE[3],3.0,4.6,axis="u",over=0.28,gable="wall")
    s.box(2.78,3.02,-9.4,9.4,5.34,5.48,"accent")      # N-S ridge cap
    s.box(-8.25,10.35,0.0,0.2,5.34,5.48,"accent")     # E-W ridge cap
    for r in (NS,EW):
        s.band(r[0],r[1],r[2],r[3],3.02,3.2,mat="accent",off=0.1)
    # Concrete foundation, rising to the east with basement level.
    s.box(NS[0]-0.12,NS[1]+0.12,NS[2]-0.12,NS[3]+0.12,0,0.55,"trim")
    s.box(9.9,10.35,-4.2,4.4,0,0.95,"trim")           # east basement face
    # West front: THREE entrances, each own gabled porch on vertical
    # log posts with log rails + deck, door flanked by 6/6 windows.
    for (u,v) in ((-8.0,0.1),(-0.4,6.6),(-0.4,-6.5)):
        W(s,u,v,1.1,0.1,2.3,"door")
        W(s,u,v-1.85,0.95,0.95,2.35); W(s,u,v+1.85,0.95,0.95,2.35)
        s.box(u-1.9,u,v-1.75,v+1.75,0,0.16,"roof")    # porch deck
        s.roof_gable(u-1.9,u+0.15,v-1.75,v+1.75,2.72,3.72,axis="u",over=0.14,gable="wall")
        for dv in (-1.5,1.5):
            s.column(u-1.65,v+dv,0.16,2.72,r=0.16,mat="wall")
            s.rail(((u-1.65,v+dv),(u-0.1,v+dv)),0.16,0.92,n=4)
        s.rail(((u-1.65,v-1.5),(u-1.65,v-0.55)),0.16,0.92,n=3)
        s.rail(((u-1.65,v+0.55),(u-1.65,v+1.5)),0.16,0.92,n=3)
    # Triples on central projection north/south sides (stage-3 bug:
    # same window drawn three times; now three real positions).
    for u in (-6.3,-4.6,-2.9):
        N(s,u,4.4,0.95,0.95,2.35); S(s,u,-4.2,0.95,0.95,2.35)
    # North/south gable pairs, east triple + pairs, inner cross faces.
    for u in (1.4,4.4):
        N(s,u,9.15,0.95,0.95,2.35); S(s,u,-9.15,0.95,0.95,2.35)
    for v in (-2.1,0.1,2.3): E(s,10.1,v,0.95,0.95,2.35)
    for u in (7.4,9.2): N(s,u,4.4,0.95,0.95,2.35)
    E(s,6.2,6.6,0.95,0.95,2.35); E(s,6.2,-6.5,0.95,0.95,2.35)
    # SE addition: log siding bands, boxed corners, east/south windows.
    E(s,10.1,-6.6,0.9,0.95,2.3); S(s,8.2,-9.15,0.9,0.95,2.3)
    for k in range(1,8):
        s.band(SE[0],SE[1],SE[2],SE[3],0.38*k,0.38*k+0.045,mat="roof",off=0.03)
    for u,v in ((SE[0],SE[2]),(SE[1],SE[2]),(SE[1],SE[3])):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,3.0,"accent")
    # Basement casements east + shed-canopy basement entrance NE,
    # on three log posts.
    for v in (-2.6,0.1,2.8): E(s,10.38,v,0.8,0.18,0.72)
    s.roof_shed_v(7.6,10.6,4.4,6.0,2.25,1.75,over=0.12,mat="roof")
    for u in (8.0,9.1,10.2): s.column(u,5.8,0,1.85,r=0.13,mat="wall")
    s.box(8.6,9.6,4.4,4.52,0.05,1.7,"accent")         # basement door
    # Log courses / quarter-round chinking: muted dark bands.
    for r in (NS,EW):
        for k in range(1,9):
            s.band(r[0],r[1],r[2],r[3],0.55+0.3*k,0.59+0.3*k,mat="roof",off=0.025)
    # Saddle-notch corner ends at cross corners.
    for u,v in ((-8.0,-4.2),(-8.0,4.4),(-0.4,9.15),(6.2,9.15),(10.1,4.4),(-0.4,-9.15)):
        for k in range(7):
            s.box(u-0.1,u+0.1,v-0.1,v+0.1,0.2+k*0.42,0.42+k*0.42,"roof")
    # Legion sign: smaller board, lettering as pale dash rows
    # (JACKSON HOLE / AMERICAN / LEGION / POST NO. 43 abstracted).
    s.box(-11.3,-11.16,-0.95,1.15,0.95,2.05,"accent")
    for row,h in enumerate((1.78,1.52,1.28,1.05)):
        n=(7,6,5,6)[row]
        for k in range(n):
            v=-0.72+1.55*k/max(n-1,1)
            s.box(-11.34,-11.3,v-0.04,v+0.04,h,h+0.075,"trim")
    for v in (-0.75,0.95): s.column(-11.23,v,0,0.95,r=0.09,mat="wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage 5 cross-plan dark log hall at documented 18.3x20.1 m in too-big outline: eave 3.2 m, darker metal gables 5.4 m, three west porches; stage-3 held mean 2.4, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"stage-3 held mean 2.4 too-big; stage-5 documented-size/three-porch fix, pending re-judge","stage":5,"status":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
