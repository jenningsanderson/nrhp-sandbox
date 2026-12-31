#!/usr/bin/env python3
"""Snake River Land Company Residence and Office, west bank of Snake
River 1/4 mi N of Moran Jct, Moose (98001036). Three contributing
buildings modelled together; noncontributing fire cache excluded.
Evidence read/seen: NPS nomination Section 7 + continuation pp.1-4
+ site map (117 residence, 121 blacksmith west, fire cache westmost,
122 garage south) + Photos (1995: residence N/S/E/W, stone chimney,
garage/river cache, blacksmith/sign shed, fire cache), fetched
cache-first paced to shared Wyoming NPS cache 2026-12-31.
Residence #117 ca.1926: 1.5-story log, concrete foundation, central
gable block (ridge N-S, stone chimney centered in wider east part of
north gable wall flanked by picture windows) flanked by 1-story
shed-roof east/west wings, later shed-roof south addition across the
central block (French doors, log-column stoop, east bay), smaller
gable addition west of it, frame enclosure NE corner; saddle-notch
logs, cement daubing/lath stops, dark-brown stain, rolled asphalt
roofs, brown board trim, concrete-block chimney + stovepipe/vents.
Blacksmith #121 ca.1926: 1-story log rectangle, gable rolled-asphalt
roof, doors E (offset S) and N (offset W), awning windows N/W,
sliding window S. Garage #122 ca.1940: long 1-story log, side-gable
enameled-metal roof, north front two bays (east office/shop window +
infilled garage door with plank pedestrian door, west two 9-light
overhead doors), east sliding window, south two fixed windows, west
lean-to on three log columns (raft storage).
Match: candidates in wyoming-matches.json identified by the site
map + size/position convergence: residence b20875dc v1 (245.0 m2,
dist 1.4 m, stepped outline with west notch = gable addition),
blacksmith 9526b1ee v1 (29.7 m2, 16.7 m W), garage 2b42fbf0 v1
(97.9 m2, 18.6 m S, lean-to notch); 274d9d51 further west is the
noncontributing fire cache, excluded. footprintProblem:
one-of-several (three footprints modelled together). Local frame u
ESE along the cluster axis, v NNE; origin = mean of all ring
vertices of the three modelled footprints, never NRHP point.
Stage 5 fix (judge stage 3, mean 2.80): massive tapered rubble-stone
chimney (roof-mat stone + coursing, not pale trim), solid nine-light
garage overhead doors + board infill/pedestrian door, separated
residence roof components with fascia/ridge breaks, larger picture
windows flanking the chimney.
No arguments; writes candidate.gltf (=rounds/stage-5.gltf).
No generator, no photo textures, no Mapillary, no Overpass.
PENDING-JUDGE (re-judge), publishable false."""
FOOTPRINTS=[{'gersId': 'b20875dc-a9fc-4942-bf72-160eae096ce3', 'version': 1, 'outline': [[-110.5129563, 43.842468], [-110.5131519, 43.8425149], [-110.5131867, 43.8424394], [-110.5131512, 43.8424308], [-110.5131575, 43.842417], [-110.5131944, 43.8424258], [-110.5132122, 43.8423872], [-110.5130154, 43.84234], [-110.5129563, 43.842468]]}, {'gersId': '9526b1ee-a7cb-47ad-9e5c-3b8f6c268940', 'version': 1, 'outline': [[-110.5132418, 43.8424304], [-110.5132985, 43.8424452], [-110.5133243, 43.8423936], [-110.5132676, 43.8423788], [-110.5132418, 43.8424304]]}, {'gersId': '2b42fbf0-759f-4786-940f-3525e876471c', 'version': 1, 'outline': [[-110.5129288, 43.8420686], [-110.5128933, 43.8421308], [-110.5130149, 43.8421669], [-110.5130186, 43.8421603], [-110.5130564, 43.8421715], [-110.5130832, 43.8421245], [-110.5130452, 43.8421132], [-110.5130501, 43.8421046], [-110.5129288, 43.8420686]]}]
import sys
from pathlib import Path
REF="98001036"; NAME="Snake River Land Company Residence and Office"
GERS="b20875dc-a9fc-4942-bf72-160eae096ce3"
ANG=-18.3; EAVE=4.4; TOTAL=7.4
WALL=[0.36,0.27,0.19,1]; ROOF=[0.30,0.28,0.26,1]; ACCENT=[0.15,0.17,0.19,1]
TEXTURE="clapboard"  # horizontal log coursing
ANCHOR=(-110.5131124, 43.8423056)  # mean of all 3 rings' vertices
WKB="01030000000100000009000000bd31a946d4a05bc098f6cdfdd5eb45405618117bd7a05bc044f23a87d7eb4540804f070dd8a05bc052eee30dd5eb4540cd792178d7a05bc05292bfc5d4eb45409e0c8e92d7a05bc0164cfc51d4eb4540621f532dd8a05bc04027ce9bd4eb454020bafb77d8a05bc0d5480158d3eb45400a568b3ed5a05bc06b0e10ccd1eb4540bd31a946d4a05bc098f6cdfdd5eb4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Frame coords relative residence ring-mean; shift by anchor offset
# (residence ring-mean is at uv (-5.45,12.44) from that anchor)
# OFF so masses sit on their outlines.
OFF=(-5.45,12.44)
def R(u0,u1,v0,v1): return (u0+OFF[0],u1+OFF[0],v0+OFF[1],v1+OFF[1])
# Residence masses (u,v): central, E wing, W wing, S addition, gable add.
CENT=R(1.0,7.2,-1.0,8.5); EWING=R(7.2,11.7,-6.4,8.5)
WWING=R(-4.9,1.0,-0.3,8.5); SADD=R(-1.0,7.2,-6.4,-1.0)
GADD=R(-5.0,-1.0,-6.4,-1.9)
BLACK=R(-13.8,-8.7,-8.7,-2.5)      # blacksmith #121
GAR=R(17.3,28.2,-32.7,-24.5)       # garage #122 main
LEAN=R(14.0,17.3,-30.9,-25.1)      # garage west lean-to
def solid_n(s,r,uc,w,h0,h1,mat="wall",seams=True):
    """Solid panel on a north (v=r[3]) face: garage/infill/pedestrian
    doors. Never win() for these: its cross reads as a glass wall."""
    s.box(uc-w/2,uc+w/2,r[3],r[3]+0.16,h0,h1,mat)
    if seams:
        for k in range(1,5):
            h=h0+k*(h1-h0)/5
            s.box(uc-w/2,uc+w/2,r[3]+0.16,r[3]+0.21,h-0.03,h+0.03,"accent")
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    def centre(r): s.B.c=s.T((r[0]+r[1])/2,(r[2]+r[3])/2)
    # Massing
    centre(CENT)
    s.walls(*CENT,0,EAVE); s.roof_gable(*CENT,EAVE,6.85,axis="v",over=0.55)
    s.walls(*EWING,0,3.25); s.roof_shed_u(*EWING,4.10,3.02,over=0.4)
    s.walls(*WWING,0,3.25); s.roof_shed_u(*WWING,3.02,4.10,over=0.4)
    s.walls(*SADD,0,3.0); s.roof_shed_v(*SADD,2.82,3.92,over=0.4)
    s.walls(*GADD,0,3.0); s.roof_gable(*GADD,3.0,4.58,axis="v",over=0.4)
    # large exterior stone chimney, north gable wall east part
    cu,cv=5.2+OFF[0],9.02+OFF[1]
    # Massive strongly tapered rubble chimney: broad base, deep
    # projection, roof-mat stone (trim is fixed pale = stucco read),
    # dark coursing strips + proud rubble blocks on the north face.
    for w,d,h0,h1 in [(2.35,1.25,0,1.5),(2.05,1.12,1.5,3.4),
                      (1.72,1.00,3.4,5.2),(1.42,0.90,5.2,6.95)]:
        s.box(cu-w/2,cu+w/2,cv-d/2,cv+d/2,h0,h1,"roof")
    for k in range(12):
        h=0.45+k*0.55; w=2.35-0.13*k; d=1.25-0.03*k
        s.box(cu-w/2,cu+w/2,cv+d/2,cv+d/2+0.07,h,h+0.09,"accent")
        for j in range(3):
            u=cu-w/2+0.35+j*(w-0.7)/2+(0.18 if k%2 else -0.10)
            s.box(u-0.24,u+0.24,cv+d/2,cv+d/2+0.10,h+0.14,h+0.44,
                  "wall" if (k+j)%2 else "accent")
    s.box(cu-0.82,cu+0.82,cv-0.55,cv+0.55,6.95,7.18,"trim")  # slab cap
    for du in (-0.32,0.32):  # ceramic pots + metal hood
        s.cyl(cu+du,cv,0.17,7.25,7.65,mat="accent")
    s.box(cu-0.65,cu+0.65,cv-0.45,cv+0.45,7.65,TOTAL,"roof")
    s.chimney(0.6+OFF[0],2.0+OFF[1],4.2,6.4,w=0.65,mat="trim")  # conc-block
    centre(BLACK)
    s.walls(*BLACK,0,2.9); s.roof_gable(*BLACK,2.9,4.35,axis="v",over=0.45)
    centre(GAR)
    s.walls(*GAR,0,3.2); s.roof_gable(*GAR,3.2,5.0,axis="u",over=0.5)
    for v in (LEAN[2]+0.3,(LEAN[2]+LEAN[3])/2,LEAN[3]-0.3):
        s.column(LEAN[0]+0.25,v,0,2.7,r=0.13,mat="wall")
    s.roof_shed_u(*LEAN,2.65,3.35,over=0.35)
    # Openings/features
    centre(CENT)
    north=((CENT[0],CENT[3]),(CENT[1],CENT[3]))
    s.win(north,0.50,1.55,0.82,2.68)          # large picture window W
    s.win(north,0.935,1.05,0.82,2.68)         # large picture window E
    s.win(north,0.20,1.7,1.1,2.4)             # paired sliding, west part
    s.win(north,0.45,0.8,4.75,5.45)           # half-story hopper by chimney
    s.win(north,0.18,0.85,4.7,5.8)            # half-story 1/1 + ladder
    for du in (-0.3,0.3):
        s.box(CENT[0]+1.1+du-0.05,CENT[0]+1.1+du+0.05,CENT[3]+0.08,
              CENT[3]+0.2,0.2,4.7,"accent")
    # east wing: east entry + ribbons, south bank, NE enclosure door
    ee=((EWING[1],EWING[2]),(EWING[1],EWING[3]))
    s.win(ee,0.5,1.05,0.2,2.4)
    s.win(ee,0.24,2.6,1.15,2.35); s.win(ee,0.76,2.6,1.15,2.35)
    s.win(((EWING[1],EWING[2]),(EWING[0],EWING[2])),0.5,2.8,1.15,2.35)
    s.win(((EWING[0],EWING[3]),(EWING[1],EWING[3])),0.82,0.95,0.2,2.3)
    # west wing: north entry+window, west pair, south window
    wn=((WWING[0],WWING[3]),(WWING[1],WWING[3]))
    s.win(wn,0.14,1.0,0.2,2.35); s.win(wn,0.42,1.35,1.1,2.35)
    we=((WWING[0],WWING[3]),(WWING[0],WWING[2]))
    s.win(we,0.25,1.3,1.1,2.35); s.win(we,0.72,1.3,1.1,2.35)
    s.win(((WWING[1],WWING[2]),(WWING[0],WWING[2])),0.5,1.3,1.1,2.35)
    # south addition: French doors + stoop columns, window, east bay
    sf=((SADD[1],SADD[2]),(SADD[0],SADD[2]))
    s.win(sf,0.44,1.7,0.25,2.55,"door")
    s.win(sf,0.78,1.35,1.1,2.35)
    s.box(SADD[0]+1.2,SADD[1]-1.2,SADD[2]-1.15,SADD[2]-0.05,0,0.28,"wall")
    for du in (-1.25,1.25):
        s.column((SADD[0]+SADD[1])/2+0.5+du,SADD[2]-0.95,0.28,2.95,r=0.14,mat="wall")
    s.win(((SADD[1],SADD[2]),(SADD[1],SADD[3])),0.5,2.2,1.05,2.4)  # bay
    # gable addition: west entry+casement, south sliding window
    gw=((GADD[0],GADD[3]),(GADD[0],GADD[2]))
    s.win(gw,0.5,1.0,0.25,2.35); s.win(gw,0.18,0.85,1.2,2.3)
    s.steps(gw,0.5,w=1.5,top=0.35,n=2)
    s.win(((GADD[1],GADD[2]),(GADD[0],GADD[2])),0.5,1.35,1.1,2.35)
    # half-story side windows above wings/south addition
    s.win(((CENT[1],CENT[2]),(CENT[1],CENT[3])),0.55,0.85,4.7,5.4)
    s.win(((CENT[0],CENT[3]),(CENT[0],CENT[2])),0.35,0.95,4.7,5.4)
    centre(BLACK)
    s.win(((BLACK[1],BLACK[2]),(BLACK[1],BLACK[3])),0.22,1.0,0.2,2.3)
    s.win(((BLACK[0],BLACK[3]),(BLACK[1],BLACK[3])),0.25,1.0,0.2,2.3)
    s.win(((BLACK[0],BLACK[3]),(BLACK[1],BLACK[3])),0.68,0.9,1.5,2.3)
    bw=((BLACK[0],BLACK[3]),(BLACK[0],BLACK[2]))
    s.win(bw,0.2,0.9,1.5,2.3); s.win(bw,0.82,0.9,1.5,2.3)
    s.win(((BLACK[1],BLACK[2]),(BLACK[0],BLACK[2])),0.5,1.35,1.1,2.35)
    centre(GAR)
    gn=((GAR[0],GAR[3]),(GAR[1],GAR[3]))       # north front
    s.win(gn,0.86,1.35,1.2,2.5)               # office/shop window
    gw=GAR[1]-GAR[0]
    # Infilled east garage door: horizontal-board patch (roof mat)
    # with a solid plank pedestrian door standing proud of it.
    solid_n(s,GAR,GAR[0]+0.66*gw,2.55,0.10,2.78,mat="roof")
    s.box(GAR[0]+0.66*gw-0.48,GAR[0]+0.66*gw+0.48,GAR[3]+0.16,GAR[3]+0.30,0.12,2.32,"wall")
    for f in (0.12,0.5,0.88):
        h=0.12+f*2.2
        s.box(GAR[0]+0.66*gw-0.48,GAR[0]+0.66*gw+0.48,GAR[3]+0.30,GAR[3]+0.36,h-0.08,h+0.08,"roof")
    # West two solid nine-light overhead doors: board panels, lights
    # only in the top row (four small lights each), no glass wall.
    for t_ in (0.36,0.10):
        uc=GAR[0]+t_*gw
        solid_n(s,GAR,uc,2.65,0.08,2.82,mat="wall")
        s.box(uc-1.32,uc+1.32,GAR[3]+0.16,GAR[3]+0.22,2.82,2.94,"roof")
        for j in range(4):
            u=uc-0.96+j*0.64
            s.box(u-0.20,u+0.20,GAR[3]+0.16,GAR[3]+0.24,2.28,2.68,"accent")
            s.box(u-0.23,u+0.23,GAR[3]+0.14,GAR[3]+0.17,2.24,2.72,"trim")
    s.win(((GAR[1],GAR[2]),(GAR[1],GAR[3])),0.5,1.35,1.15,2.4)
    gs=((GAR[1],GAR[2]),(GAR[0],GAR[2]))
    s.win(gs,0.14,1.15,1.3,2.4); s.win(gs,0.86,1.15,1.3,2.4)
    # Materials: concrete foundations, log-course lines,
    # flush corner stacks, fascia bands under shed/gable eaves.
    for r,h in [(CENT,EAVE),(EWING,3.25),(WWING,3.25),(SADD,3.0),(GADD,3.0),
                (BLACK,2.9),(GAR,3.2)]:
        centre(r)
        s.band(*r,0,0.38,mat="trim",off=0.09)
        k=1
        while 0.48*k<h-0.25:
            s.band(*r,0.48*k,0.48*k+0.07,mat="accent",off=0.03); k+=1
        s.band(*r,h-0.22,h,mat="roof",off=0.10)
        for u in (r[0],r[1]):
            for v in (r[2],r[3]):
                s.box(u-0.17,u+0.17,v-0.17,v+0.17,0,h,"wall")
    # Roof-component separation: dark fascia/ridge/step breaks so
    # central block, wings and additions do not merge into one blob.
    centre(CENT)
    um=(CENT[0]+CENT[1])/2
    s.box(um-0.14,um+0.14,CENT[2]-0.55,CENT[3]+0.55,6.82,6.98,"accent")  # ridge cap
    for u in (CENT[0]-0.55,CENT[1]+0.55):        # central eave fascia
        s.box(u-0.09,u+0.09,CENT[2]-0.55,CENT[3]+0.55,4.18,4.42,"accent")
    for r,h in [(EWING,3.02),(WWING,3.02),(SADD,2.82)]:  # shed eave fascia
        centre(r); s.band(*r,h-0.20,h+0.04,mat="accent",off=0.46)
    for u in (CENT[0],CENT[1]):                  # junction step strips
        s.box(u-0.08,u+0.08,CENT[3]-0.06,CENT[3]+0.10,3.0,4.4,"accent")
    # imitation-log frame enclosure panel, NE corner of east wing
    centre(EWING)
    s.box(EWING[0]+0.2,EWING[1]-0.2,EWING[3]-0.14,EWING[3]+0.05,0.38,3.2,"wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Photo-estimated: residence central eave 4.4 m ridge 6.6 m, stone chimney hood 7.4 m; wings/additions 3.0-4.3 m, blacksmith ridge 4.35 m, garage ridge 5.0 m. No Overture heights.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",
        extras={"stage":5,"status":"pending-judge","footprintProblem":"one-of-several",
                "heldReason":"stage-5 fix pending re-judge; 3 contributing footprints modelled, noncontributing fire cache excluded; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
