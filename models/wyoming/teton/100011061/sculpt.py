#!/usr/bin/env python3
"""Ellen G. Walker Shop, 81 S King Street, Jackson (100011061).
Evidence read/seen: NPS nomination Text/Photos are not digitized
(pdfhost returned a placeholder image 2026-12-31, not cached as a
PDF). Substitute: Wyoming Cultural Properties Form for Ellen
Walker's Smart Shoppe (Longfield 2009 photos east/north/west/south
viewed; cached as 100011061-survey.pdf in the shared Wyoming NPS
cache): one-story gabled cabin, dressed oiled 10-inch saddle-notched
logs, continuous poured concrete foundation, shallow-pitched metal
roof over nine east-west purlins, two masses (front two-thirds, rear
one-third, exterior notching at the division), east gable-end porch
(5 ft deep, post-relocation) with main entry door and two picture
windows, decorative truss-like gable end, north elevation two doors,
west elevation one central door, south elevation boarded former
windows; 13.7 m long x 6.4 m wide, west side of King Street between
Shades Cafe (north) and Sweetwater Restaurant (south).
Match: top candidate e9a97d7c v1 (230.1 m2 L) is shared with Coe
Cabin 100011063 at 85 S King Street; the cabin modelled is its
northern strip (12.5 m east-west x 6.5 m north-south, against the
documented 13.7x6.4 m incl. porch), the southern remainder being
the neighbouring cabin. footprintProblem: merged-second-building
(single allowed value). The rectangular candidate to the north is
the Shades Cafe side, rejected. Local frame u=east, v=north; origin
= footprint ring vertex-mean, never NRHP point. No arguments;
writes rounds/stage-1..3.gltf and candidate.gltf (= stage 3). No
generic generator, no photo textures, no Mapillary. Stage 5 (judge mean 3.10): east truss/purlins enlarged in light
log tone, porch posts log-tone, shopfront divisions brightened,
log crowns reduced to wall tone, north doors de-emphasised to
log-tone panels (survey text vs blank 2009 north photo).
Held pending re-judge."""
FOOTPRINTS=[{'gersId': 'e9a97d7c-5e11-419d-b756-dbcccd1570b3', 'version': 1, 'outline': [[-110.760788, 43.4787963], [-110.760943, 43.4787961], [-110.760943, 43.4786836], [-110.760888, 43.4786837], [-110.760888, 43.4786032], [-110.760788, 43.4786033], [-110.760788, 43.4787963]]}]
import sys
from pathlib import Path
REF="100011061"; NAME="Ellen G. Walker Shop"
GERS="e9a97d7c-5e11-419d-b756-dbcccd1570b3"
ANG=0; EAVE=2.95; TOTAL=5.0
WALL=[0.48, 0.34, 0.21, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.17, 0.21, 0.25, 1]
TEXTURE="clapboard"
ANCHOR=(-110.760873, 43.478694366666666)
WKB="010300000001000000070000001dcc26c0b0b05bc010f9783249bd4540b0c7444ab3b05bc0e679cb3049bd4540b0c7444ab3b05bc0d690138145bd4540cefa9463b2b05bc06b50ea8145bd4540cefa9463b2b05bc067e1a1de42bd45401dcc26c0b0b05bc0fca078df42bd45401dcc26c0b0b05bc010f9783249bd4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=(0.6,8.0)   # cabin centre, for outward window offsets
    def winx(y,x,w,h0,h1,kind="rect"):
        s.win(((x-w/2-0.7,y),(x+w/2+0.7,y)),0.5,w,h0,h1,kind)
    def winy(x,y,w,h0,h1,kind="rect"):
        s.win(((x,y-w/2-0.7),(x,y+w/2+0.7)),0.5,w,h0,h1,kind)
    # Stage 1 massing: northern strip of the merged footprint only --
    # front two-thirds + rear one-third log masses, shallow metal
    # gable ridge east-west, east gable-end porch.
    FRONT=(-1.2,5.35,4.85,11.25)
    REAR=(-5.6,-1.2,4.85,11.25)
    for (u0,u1,v0,v1) in (FRONT,REAR):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.roof_gable(-5.6,6.85,4.85,11.25,EAVE,5.0,axis="u",over=0.45)
    s.box(5.35,6.85,5.6,10.5,0,0.3,"trim")            # porch deck
    for y in (5.95,10.15): s.column(6.55,y,0.3,3.15,r=0.17,mat="wall")  # log posts (stage-5)
    # Stage 2 openings/features: east porch entry + two picture
    # windows, north doors, west central door, south boarded windows,
    # decorative gable truss (abstracted), porch steps.
    winy(FRONT[1],8.05,1.15,0.3,2.5,"door")
    for y in (6.35,9.75): winy(FRONT[1],y,1.9,0.75,2.6)
    for x in (2.6,-3.4):  # north doors: log-tone panels, de-emphasised (stage-5)
        s.box(x-0.52,x+0.52,11.25,11.34,0.12,2.42,"wall")
        s.box(x-0.58,x+0.58,11.25,11.36,2.42,2.54,"trim")
    winy(REAR[0],8.05,1.05,0.12,2.42,"door")
    for x in (2.4,-3.2): winx(4.85,x,1.25,1.05,2.5)
    s.box(6.62,6.98,5.65,10.45,3.42,3.78,"wall")      # truss tie beam, enlarged log tone
    s.box(6.62,6.98,7.86,8.24,3.42,4.9,"wall")        # truss king post
    for i in range(5):  # stepped diagonal braces to the tie beam
        s.box(6.66,6.94,8.24+0.42*i,8.62+0.42*i,4.42-0.2*i,4.68-0.2*i,"wall")
        s.box(6.66,6.94,7.48-0.42*i,7.86-0.42*i,4.42-0.2*i,4.68-0.2*i,"wall")
    for y in (5.85,7.05,9.05,10.25):  # bright shopfront divisions
        s.box(5.35,5.5,y-0.06,y+0.06,0.7,2.68,"trim")
    s.box(5.35,5.5,5.35,10.75,2.6,2.74,"trim")
    s.box(5.35,5.5,5.35,10.75,0.62,0.76,"trim")
    s.steps(((6.85,6.9),(6.85,9.2)),0.5,w=2.0,top=0.3,n=2)
    # Stage 3 materials/refinement: log-course bands (clapboard
    # texture carries the oiled-log colour), concrete foundation
    # band, nine purlin ends at the east gable (central purlin
    # extends furthest, per survey), notching blocks at the
    # front/rear division, saddle-notch corner blocks.
    s.band(-5.6,5.35,4.85,11.25,0,0.42,mat="trim",off=0.08)
    for k in range(1,6):
        s.band(-5.6,5.35,4.85,11.25,0.48*k+0.18,0.48*k+0.26,mat="accent",off=0.03)
    for i in range(9):
        y=5.35+i*0.68; ext=1.15 if i==4 else 0.75
        s.box(5.35,5.35+ext,y-0.15,y+0.15,3.26+0.16*min(i,8-i),3.56+0.16*min(i,8-i),"wall")
    for y in (4.85,11.25):
        for k in range(6):
            s.box(-1.36,-1.04,y-0.16,y+0.16,0.35+0.48*k,0.64+0.48*k,"wall")
    for (x,y) in ((-5.6,4.85),(-5.6,11.25),(5.35,4.85),(5.35,11.25)):
        for k in range(6):
            s.box(x-0.16,x+0.16,y-0.16,y+0.16,0.35+0.48*k,0.64+0.48*k,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "1948 one-story saddle-notched log shop cabin, 13.7x6.4 m documented (modelled strip 12.5x6.4 m in merged outline); eave 2.95 m, ridge 5.0 m; stage-5 truss/purlin/crown fix; pending re-judge (stage-3 mean 3.10).", photo_credit="Wyoming Cultural Properties Form survey (substitute; NPS nomination not digitized)")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
