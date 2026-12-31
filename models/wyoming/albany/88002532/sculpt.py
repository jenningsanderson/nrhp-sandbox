#!/usr/bin/env python3
"""First National Bank of Rock River, 131 Ave. C, Rock River (88002532).
Evidence read/seen: NPS nomination Section 7 + Photos from shared Wyoming
NPS cache 2026-12-30 (south facade, south+east, south+west blank wall,
east+north elevations). 1919 tall one-story brick, rectangular 24x130 ft,
flat gravel/tar roof, stepped brick parapet with terra-cotta top course,
molded terra-cotta cornice (egg-and-dart, dentils, FIRST NATIONAL BANK
inscription), three-bay south facade: center entry with wooden pediment on
S-brackets + transom, flanking large fixed windows, concrete columns with
composite capitals, stuccoed corner pilasters. East elevation south->north:
overhead garage door + transoms, two 4-light windows, glass door, 36-light
industrial sash, plate-glass door, two 24-light sash, door, two 4-light
windows, door; beige stucco below, top 20 brick courses intact with
corbelled band + vertical corbel segments. West blank stucco; north single
metal door at west end.
Match: top candidate e24d89bb v1 named exactly, point-in-footprint,
383.6 m2, score 115 (Overture 2026-12-16.0, OSM). footprintProblem:
too-big (single value) -- outline ~9.5x40.6 m vs documented 7.3x39.6 m;
model uses documented 7.3 m width aligned to the east (Second St) edge,
leaving the excess on the blank west side. Frame u north, v west
(east wall v=-4.6, west v=2.7, facade u=-19.8, north u=19.8); origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
rounds/stage-1..3.gltf retained; candidate.gltf (= stage 5 fix). No generic
generator, no photo textures, no Mapillary. Pending-judge, publishable
false."""
FOOTPRINTS=[{'gersId':'e24d89bb-ceba-437d-9aba-0946c177911e','version':1,'outline':[[-105.9785752,41.7436405],[-105.9786919,41.7436335],[-105.9786592,41.7432729],[-105.9785471,41.7432781],[-105.9785752,41.7436405]]}]
import sys
from pathlib import Path
REF="88002532"; NAME="First National Bank of Rock River"
GERS="e24d89bb-ceba-437d-9aba-0946c177911e"
ANG=90; EAVE=4.9; TOTAL=6.0
WALL=[0.78,0.69,0.55,1]; ROOF=[0.27,0.25,0.23,1]; ACCENT=[0.63,0.35,0.24,1]  # stage5 accent=brick/terra-cotta; glass uses dark roof mat, stucco texture carries WALL colour
TEXTURE="stucco"
ANCHOR=(-105.97861835,41.74345625)
WKB="010300000001000000050000004e2be0f9a07e5ac094bda59c2fdf44400cd759e3a27e5ac0e25aed612fdf44407d7b325aa27e5ac065c0fe9023df44401f060484a07e5ac0a0aa9dbc23df44404e2be0f9a07e5ac094bda59c2fdf4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-19.8,19.8,-4.6,2.7  # south,north,east,west (v westward)
VC=(V0+V1)/2
def build(stage=5):
    s=UVSculptor(PTS,T,_th)
    s.B.c=s.T(0,VC)
    # Stage 1: tall one-story rectangular mass, flat roof, stepped south
    # parapet (symmetrical steps up to center), low parapet elsewhere.
    s.prism([(U0,V0),(U1,V0),(U1,V1),(U0,V1)],0,EAVE,mat="wall",cap="roof")
    s.box(U0-0.15,U0+0.35,V0,V1,EAVE,5.55,"wall")            # facade parapet
    s.box(U0-0.15,U0+0.35,VC-2.2,VC+2.2,5.55,TOTAL,"wall")   # center step
    s.box(U0,U1,V0-0.12,V0+0.25,EAVE,5.25,"wall")            # east parapet
    s.box(U0,U1,V1-0.25,V1+0.12,EAVE,5.25,"wall")            # west parapet
    s.box(U1-0.35,U1+0.15,V0,V1,EAVE,5.35,"wall")            # north parapet
    if stage<2: return s
    # Stage 2: south facade three bays -- center door+transom, flanking
    # large fixed windows; east elevation documented sequence S->N.
    GLASS="roof" if stage>=5 else "accent"  # stage5: accent is brick-red
    s.win(((U0,VC+0.65),(U0,VC-0.65)),0.5,1.2,0.1,2.9,"door")
    s.win(((U0,VC+0.65),(U0,VC-0.65)),0.5,1.2,3.55,4.15,"rect",mat=GLASS)  # transom
    for vc in (VC-2.35,VC+2.35):
        s.win(((U0,vc+0.85),(U0,vc-0.85)),0.5,1.6,0.75,3.9,"rect",mat=GLASS)
    # east face v=V0, seg direction +u (facing east/-v)
    def east(u,w,h0,h1,kind="rect"):
        s.win(((u-w/2,V0),(u+w/2,V0)),0.5,w,h0,h1,kind,mat=GLASS)
    east(-16.2,3.0,0.1,3.3)                 # overhead garage door
    east(-16.2,2.6,3.45,3.95)               # its two-light transoms
    east(-12.6,1.1,1.0,3.6); east(-10.6,1.1,1.0,3.6)   # 4-light windows
    east(-7.8,1.3,0.1,3.2,"door")           # glass plate door
    east(-4.6,2.6,0.9,3.9)                  # 36-light industrial sash
    east(-1.2,1.2,0.1,3.2,"door"); east(-1.2,1.2,3.35,3.85)
    east(2.2,2.2,0.9,3.9); east(5.6,2.2,0.9,3.9)       # 24-light sash
    east(8.8,1.2,0.1,3.2,"door"); east(8.8,1.2,3.35,3.85)
    east(11.8,1.1,1.0,3.6); east(13.8,1.1,1.0,3.6)     # 4-light windows
    east(16.8,1.2,0.1,3.2,"door"); east(16.8,1.2,3.35,3.85)
    # north single metal door at west end; west elevation blank (none).
    s.win(((U1,1.7),(U1,0.7)),0.5,0.95,0.1,2.5,"door")
    s.win(((U1,1.7),(U1,0.7)),0.5,0.95,2.6,3.0,"rect",mat=GLASS)
    if stage<3: return s
    # Stage 3: terra-cotta cornice + inscription band on facade, entry
    # pediment on brackets, concrete columns, corner pilasters, east
    # intact-brick top band + corbelled band and vertical corbel segments.
    s.box(U0-0.28,U0+0.1,V0-0.1,V1+0.1,4.45,5.0,"trim")   # cornice/inscription
    s.box(U0-0.2,U0+0.05,V0,V1,5.45,5.62,"trim")           # terra-cotta coping
    s.box(U0-0.55,U0+0.05,VC-1.15,VC+1.15,3.15,3.45,"trim")  # pediment slab
    s.roof_gable(U0-0.55,U0+0.05,VC-1.15,VC+1.15,3.45,3.85,axis="u",over=0.05,mat="trim",gable="trim")
    for vc in (VC-0.95,VC+0.95):
        s.brackets(((U0-0.35,vc+0.2),(U0-0.35,vc-0.2)),3.15,n=1)
    for vc in (VC-1.45,VC+1.45):  # concrete columns w/ capitals
        s.column(U0-0.32,vc,0.35,4.35,r=0.30,mat="trim")
        s.box(U0-0.62,U0-0.02,vc-0.42,vc+0.42,4.35,4.7,"trim")
        s.box(U0-0.6,U0-0.04,vc-0.4,vc+0.4,0,0.35,"trim")
    for vc in (V0+0.35,V1-0.35):  # stuccoed corner pilasters
        s.box(U0-0.22,U0+0.15,vc-0.35,vc+0.35,0,4.45,"trim")
    s.box(U0,U1,V0-0.14,V0+0.06,3.95,EAVE,"trim")          # intact brick top
    s.box(U0,U1,V0-0.2,V0+0.02,4.35,4.62,"trim")           # corbelled band
    for u in range(-17,19,4):                              # corbel segments
        s.box(u-0.22,u+0.22,V0-0.18,V0+0.02,3.55,4.35,"trim")
    s.band(U0,U1,V0,V1,0,0.45,mat="trim",off=0.08)         # base course

    if stage<5: return s
    # Stage 5 (judge fix, HELD 3.30): brick/terra-cotta separated from
    # beige stucco (accent=brick-red, glass=dark roof mat); lettered
    # inscription, dentils/egg-and-dart, larger columns/pediment;
    # panelled metal garage door; dense industrial-sash muntins.
    # East intact-brick top courses + corbelled band/segments (accent).
    for i in range(10):  # segmented: long single boxes mis-sort in render
        a=U0+(U1-U0)*i/10; b=U0+(U1-U0)*(i+1)/10
        s.box(a,b,V0-0.22,V0+0.04,3.72,EAVE,"accent")
        s.box(a,b,V0-0.30,V0+0.02,4.32,4.64,"accent")
        s.box(a,b,V0-0.24,V0+0.02,4.78,4.98,"accent")  # terra-cotta top course E
    for u in range(-17,19,4):
        s.box(u-0.26,u+0.26,V0-0.28,V0+0.02,3.28,4.32,"accent")
    s.box(U0-0.24,U0+0.08,V0-0.08,V1+0.08,5.42,5.66,"accent")  # coping S
    s.box(U0-0.24,U0+0.08,VC-2.25,VC+2.25,5.86,6.02,"accent")
    s.box(U0-0.34,U0+0.06,V0-0.12,V1+0.12,4.96,5.14,"trim")    # egg-and-dart band
    for i in range(24):  # egg/dart + dentil teeth across facade
        v=V0+0.18+i*0.30
        s.box(U0-0.42,U0-0.30,v-0.07,v+0.07,4.98,5.12,"accent")
        s.box(U0-0.40,U0-0.28,v-0.06,v+0.06,4.30,4.46,"trim")
    # Raised block letters FIRST NATIONAL BANK (geometry, no texture).
    FONT={"F":["111","100","110","100","100"],"I":["111","010","010","010","111"],
          "R":["110","101","110","101","101"],"S":["111","100","111","001","111"],
          "T":["111","010","010","010","010"],"N":["101","111","111","101","101"],
          "A":["010","101","111","101","101"],"O":["010","101","101","101","010"],
          "B":["110","101","110","101","110"],"K":["101","110","100","110","101"],
          "L":["100","100","100","100","111"]," ":["000"]*5}
    text="FIRST NATIONAL BANK"; adv=0.345; x0=VC+adv*(len(text)-1)/2
    for i,ch in enumerate(text):
        cv=x0-i*adv  # west->east reading from south: v decreases
        for r,row in enumerate(FONT[ch]):
            for c,bit in enumerate(row):
                if bit=="1":
                    v=cv+(1-c)*0.085; h=4.86-r*0.085
                    s.box(U0-0.40,U0-0.26,v-0.036,v+0.036,h-0.036,h+0.036,"accent")
    # Bolder pediment on S-brackets + larger concrete columns/capitals.
    s.box(U0-0.78,U0+0.05,VC-1.38,VC+1.38,3.18,3.50,"trim")
    s.roof_gable(U0-0.78,U0+0.05,VC-1.38,VC+1.38,3.50,4.08,axis="u",over=0.06,mat="trim",gable="trim")
    s.box(U0-0.84,U0-0.70,VC-1.42,VC+1.42,3.10,3.22,"accent")
    for vc in (VC-1.02,VC+1.02):  # S-bracket suggestion: offset stacked blocks
        for j,(du,dv) in enumerate(((0,0),(0.10,0.06),(0.02,0.12))):
            s.box(U0-0.62+du,U0-0.34+du,vc+dv-0.13,vc+dv+0.13,2.66+j*0.18,2.86+j*0.18,"trim")
    for vc in (VC-1.52,VC+1.52):
        s.column(U0-0.42,vc,0.38,4.28,r=0.43,mat="trim")
        s.box(U0-0.88,U0+0.04,vc-0.52,vc+0.52,4.28,4.52,"trim")  # capital
        s.box(U0-0.80,U0-0.04,vc-0.46,vc+0.46,4.52,4.68,"accent")
        s.box(U0-0.84,U0+0.0,vc-0.50,vc+0.50,0,0.38,"trim")      # base
    # Panelled metal overhead garage door (east, south end) + transoms.
    s.box(-17.72,-14.68,V0-0.30,V0-0.10,0.08,3.32,"trim")
    for h in (0.72,1.36,2.00,2.58):
        s.box(-17.72,-14.68,V0-0.36,V0-0.28,h-0.045,h+0.045,"accent")
    for u in (-16.96,-16.20,-15.44):
        s.box(u-0.045,u+0.045,V0-0.36,V0-0.28,0.08,2.58,"accent")
    for u in (-17.30,-16.58,-15.82,-15.10):  # small door lights
        s.box(u-0.24,u+0.24,V0-0.37,V0-0.29,2.72,3.08,"roof")
    s.box(-17.52,-14.88,V0-0.32,V0-0.20,3.44,3.96,"roof")  # two-light transoms
    s.box(-16.26,-16.14,V0-0.38,V0-0.26,3.44,3.96,"trim")
    # Industrial sash muntin density: 36-light 6x6, 24-light 4x6, 4-light cross.
    def sash(u,w,h0,h1,cols,rows):
        for i in range(1,cols):
            uu=u-w/2+w*i/cols
            s.box(uu-0.03,uu+0.03,V0-0.30,V0-0.23,h0,h1,"trim")
        for j in range(1,rows):
            hh=h0+(h1-h0)*j/rows
            s.box(u-w/2,u+w/2,V0-0.30,V0-0.23,hh-0.03,hh+0.03,"trim")
    sash(-4.6,2.6,0.9,3.9,6,6); sash(2.2,2.2,0.9,3.9,4,6); sash(5.6,2.2,0.9,3.9,4,6)
    for u in (-12.6,-10.6,11.8,13.8): sash(u,1.1,1.0,3.6,2,2)
    for u in (-7.8,-1.2,8.8,16.8):  # plate-glass east doors: dark glass, not brick
        s.box(u-0.52,u+0.52,V0-0.30,V0-0.20,0.25,3.05,"roof")
        s.box(u-0.52,u+0.52,V0-0.34,V0-0.26,1.55,1.65,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Tall one-story 24x130 ft documented; wall 4.9 m, stepped parapet 6.0 m (photo-proportioned).")
if __name__=="__main__":
    import shutil
    # Stage 5 fix round: stages 1-3 retained untouched on disk;
    # candidate == rounds/stage-5.gltf. Pending re-judge.
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"too-big","status":"pending-re-judge",
                "heldReason":"Stage-5 fix of HELD 3.30: brick/terra-cotta accent vs beige stucco, lettered FIRST NATIONAL BANK inscription + dentils, larger columns/pediment, panelled metal garage door, dense sash muntins; documented 24x130 ft inside too-big outline, west inset intentional; pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
