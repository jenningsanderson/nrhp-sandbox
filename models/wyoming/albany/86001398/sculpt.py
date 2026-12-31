#!/usr/bin/env python3
"""Barn at Oxford Horse Ranch, 868 US 287, Laramie vicinity (86001398).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30 (side/end views looking NW and SSE, earthen
ramp to loft looking east, SW front-facade view; fold barn/shed/interiors
also viewed). Massive 1887 log barn 158 ft 8 in x 50 ft, sandstone
foundation, horizontal squared logs mortised into vertical posts at exact
17 ft intervals dividing long facades into nine equal sections; massive
ground sliding doors in gable ends and in 1st/5th/9th sections of long
facades, fixed 4-light windows centred in even sections 2/4/6/8, larger
square sliding plank loft doors in 3rd and 6th sections, 4/4 double-hung
gabled dormers directly above the loft doors, gabled ventilator cupolas
straddling the ridge immediately above the dormers, cedar-shingle gable
roof, earthen ramp on the back for wagon access to the loft, strict
bilateral symmetry. Two contributing outbuildings unmodelled.
Match: top candidate 14c668f8 v4 (Microsoft ML Buildings, 837.7 m2,
1.8 m from NRHP point), bbox 17.6x49.7 m vs documented 15.2x48.4 m --
identity firm by size/position/orientation, outline somewhat too wide;
documented plan sculpted centred inside it. footprintProblem single
value one-of-several (3 contributing buildings, barn only modelled).
Local frame u north along the barn / v west (back/ramp side; front is
east, v<0); origin = footprint ring vertex-mean, never NRHP point.
Stage 5 (2026-12-30 judge fix round, HELD 3.20): larger square loft
doors, photo-scale dormers/cupolas, steeper roof (ridge 9.6 m),
log coursing + separated cedar/log/plank palette, continuous earthen
ramp with plank deck to an enlarged centre loft door. Loft-door/dormer/cupola bays moved to 3rd/7th sections: the ramp
photo shows dormers and cupolas symmetric about the centre ramp
(strict bilateral symmetry per Section 7), contradicting the
literal 3rd/6th text, which also stacks a loft door over the
6th-section even window.
No arguments; writes rounds/stage-1..3.gltf (unchanged), candidate.gltf
(= rounds/stage-5.gltf, byte-identical copy). No generic generator,
no photo textures, no Mapillary. Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '14c668f8-9c03-43a7-9730-00d0335905ff', 'version': 4, 'outline': [[-105.592795, 41.187797], [-105.592594, 41.187794], [-105.592585, 41.188242], [-105.592786, 41.188244], [-105.592795, 41.187797]]}]
import sys
from pathlib import Path
REF="86001398"; NAME="Barn at Oxford Horse Ranch"
GERS="14c668f8-9c03-43a7-9730-00d0335905ff"
ANG=90; EAVE=4.6; TOTAL=9.8
WALL=[0.66,0.55,0.43,1]; ROOF=[0.50,0.43,0.36,1]; ACCENT=[0.30,0.24,0.19,1]
TEXTURE="clapboard"
ANCHOR=(-105.59269, 41.1880192)
WKB="01030000000100000005000000de8e705af0655ac0baa46abb099844409373620fed655ac0483140a20998444069c6a2e9ec655ac0e8dd585018984440b5e1b034f0655ac088d51f6118984440de8e705af0655ac0baa46abb09984440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Documented 48.4x15.2 m plan centred in the outline; nine 5.38 m bays.
U0,U1,V0,V1=-24.2,24.2,-7.6,7.6
BAY=[U0+(i+0.5)*(U1-U0)/9 for i in range(9)]  # sections 1..9, S->N

def _pt(s,u,v,h):
    x,y=s.T(u,v); return [x,h,-y]
def _quad(s,mat,a,b,c,d):
    s.B.g.quad(mat,_pt(s,*a),_pt(s,*b),_pt(s,*c),_pt(s,*d),u=3,v=1)
def _tri(s,mat,a,b,c):
    s.B.g.triangle(mat,_pt(s,*a),_pt(s,*b),_pt(s,*c))

def build(stage=5):
    s5=stage>=5
    ridge=9.6 if s5 else 8.6
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: long log box, steep cedar gable, earthen loft ramp
    # on the west (back) side at centre (stepped earth/plank deck).
    # Stage 5: ridge raised (photo pitch) and ramp rebuilt as one
    # continuous earthen wedge with a plank deck (ramp photo).
    s.prism([(U0,V0),(U1,V0),(U1,V1),(U0,V1)],0,EAVE,mat="wall")
    s.roof_gable(U0,U1,V0,V1,EAVE,ridge,axis="u",over=0.45)
    if s5:
        rv0,rv1,rh=V1,V1+10.6,4.35
        for u in (-3.6,3.6):  # earthen side cheeks
            _tri(s,"accent",(u,rv0,0),(u,rv1,0),(u,rv0,rh))
        _quad(s,"wall",(-3.6,rv0,rh),(3.6,rv0,rh),(3.6,rv1,0.15),(-3.6,rv1,0.15))
        for i in range(9):  # plank cross-joints down the deck
            va=rv0+(rv1-rv0)*i/9; vb=va+0.14
            ha=rh-(rh-0.15)*i/9; hb=rh-(rh-0.15)*(vb-rv0)/(rv1-rv0)
            _quad(s,"accent",(-3.6,va,ha+0.03),(3.6,va,ha+0.03),
                  (3.6,vb,hb+0.03),(-3.6,vb,hb+0.03))
    else:
        for i in range(6):
            s.box(-3.4,3.4,V1+i*1.7,V1+(i+1)*1.7,0,4.4-i*0.72,"accent")
    if stage<2: return s
    # Stage 2 openings/features, both long facades per Section 7:
    # ground sliding doors sections 1/5/9, 4-light windows even sections,
    # square loft doors sections 3/6 with dormers above, ridge cupolas.
    def plank_door(u,v,sgn,w,h0,h1):
        # Stage-5 sliding plank door: proud slab + horizontal rails +
        # vertical stiles (no glazed transom, unlike the door primitive).
        s.box(u-w/2,u+w/2,v-0.10,v+0.10,h0,h1,"accent")
        for hh in (h0+0.35,(h0+h1)/2,h1-0.35):
            s.box(u-w/2-0.04,u+w/2+0.04,v+sgn*0.10-0.05,v+sgn*0.10+0.05,
                  hh-0.09,hh+0.09,"roof")
        for du in (-w/2+0.18,0,w/2-0.18):
            s.box(u+du-0.07,u+du+0.07,v+sgn*0.10-0.05,v+sgn*0.10+0.05,
                  h0,h1,"roof")
    for v,sgn in ((V0,-1),(V1,1)):
        for i in (0,4,8):
            u=BAY[i]
            if s5: plank_door(u,v,sgn,3.4,0.12,3.55)
            else:
                s.win(((u+1.7,v),(u-1.7,v)) if sgn<0 else ((u-1.7,v),(u+1.7,v)),
                      0.5,3.2,0.15,3.5,"door")
        for i in (1,3,5,7):
            u=BAY[i]
            s.win(((u+0.55,v),(u-0.55,v)) if sgn<0 else ((u-0.55,v),(u+0.55,v)),
                  0.5,1.0,1.7,2.8,"rect")
        for i in ((2,6) if s5 else (2,5)):
            u=BAY[i]
            if s5:
                # Larger square loft door (2.0 x 1.95 m, top at eave,
                # as in photos) under a photo-scale 4/4 gabled dormer;
                # bays 3/7 per ramp-photo symmetry (see docstring).
                plank_door(u,v,sgn,2.0,2.6,4.55)
                s.dormer(u,v-sgn*0.35,"S" if sgn<0 else "N",5.0,
                         w=1.9,h=1.75,depth=2.7)
            else:
                s.win(((u+1.15,v),(u-1.15,v)) if sgn<0 else ((u-1.15,v),(u+1.15,v)),
                      0.5,2.2,3.3,4.55,"door")
                s.dormer(u,v-sgn*0.4,"S" if sgn<0 else "N",5.1,w=1.5,h=1.4,depth=2.4)
    # Centre loft door opening onto the west ramp (ramp photo).
    if s5:
        plank_door(0,V1,1,4.3,4.3,7.45)
        _quad(s,"roof",(-2.05,V1+0.16,4.5),(-1.8,V1+0.16,4.5),
              (2.05,V1+0.16,7.25),(1.8,V1+0.16,7.25))  # X-brace leg
        _quad(s,"roof",(1.8,V1+0.16,4.5),(2.05,V1+0.16,4.5),
              (-1.8,V1+0.16,7.25),(-2.05,V1+0.16,7.25))
    else:
        s.win(((-1.8,V1),(1.8,V1)),0.5,3.4,4.35,6.9,"door")
    # Gable-end massive doors + loft windows, both ends.
    for u in (U0,U1):
        if s5:
            s.box(u-0.10,u+0.10,-1.8,1.8,0.12,3.65,"accent")
            for hh in (0.6,1.9,3.2):
                s.box(u+(0.12 if u>0 else -0.22),u+(0.22 if u>0 else -0.12),
                      -1.84,1.84,hh-0.09,hh+0.09,"roof")
        else:
            s.win(((u,-1.8),(u,1.8)) if u==U0 else ((u,1.8),(u,-1.8)),
                  0.5,3.4,0.15,3.6,"door")
        s.win(((u,-0.55),(u,0.55)) if u==U0 else ((u,0.55),(u,-0.55)),
              0.5,1.0,5.2,6.5,"rect")
    # Gabled ventilator cupolas on the ridge above the dormer bays.
    for i in ((2,6) if s5 else (2,5)):
        u=BAY[i]
        if s5:
            # Proud of the raised ridge, vent openings on all faces.
            s.box(u-0.9,u+0.9,-0.9,0.9,9.2,10.3,"wall")
            s.roof_gable(u-0.9,u+0.9,-0.9,0.9,10.3,11.05,axis="u",over=0.2)
            s.win(((u+0.55,-0.9),(u-0.55,-0.9)),0.5,1.0,9.45,10.15,"rect")
            s.win(((u-0.55,0.9),(u+0.55,0.9)),0.5,1.0,9.45,10.15,"rect")
            s.win(((u-0.9,-0.55),(u-0.9,0.55)),0.5,1.0,9.45,10.15,"rect")
            s.win(((u+0.9,0.55),(u+0.9,-0.55)),0.5,1.0,9.45,10.15,"rect")
        else:
            s.box(u-0.85,u+0.85,-0.85,0.85,8.25,9.15,"wall")
            s.roof_gable(u-0.85,u+0.85,-0.85,0.85,9.15,9.8,axis="u",over=0.18)
            s.win(((u+0.5,-0.85),(u-0.5,-0.85)),0.5,0.9,8.45,9.05,"rect")
            s.win(((u-0.5,0.85),(u+0.5,0.85)),0.5,0.9,8.45,9.05,"rect")
    if stage<3: return s
    # Stage 3 materials/refinement: sandstone foundation band, vertical
    # posts at the 17 ft bay divisions on both long facades, eave trim,
    # ramp side rails.
    s.band(U0,U1,V0,V1,0,0.65,mat="trim",off=0.08)
    for i in range(10):
        u=U0+i*(U1-U0)/9
        for v in (V0,V1):
            s.box(u-0.17,u+0.17,v-0.17,v+0.17,0,EAVE,"accent")
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat="accent",off=0.1)
    if not s5:
        for u in (-3.4,3.4):
            for i in range(6):
                s.box(u-0.12,u+0.12,V1+i*1.7,V1+(i+1)*1.7,4.4-i*0.72,5.1-i*0.72,"trim")
        return s
    # Stage 5 materials: horizontal squared-log coursing on all walls,
    # deeper sandstone foundation with joints, ramp fence rails/posts
    # following the continuous slope.
    for k in range(1,10):
        hh=0.65+k*0.42
        if hh<EAVE-0.3:
            s.band(U0,U1,V0,V1,hh,hh+0.07,mat="accent",off=0.035)
    s.band(U0,U1,V0,V1,0,0.9,mat="trim",off=0.17)
    for i in range(21):
        u=U0+i*(U1-U0)/20
        for v in (V0-0.17,V1+0.17):
            s.box(u-0.05,u+0.05,v-0.04,v+0.04,0.05,0.85,"accent")
    for u in (-3.6,3.6):
        for i in range(6):
            va=V1+i*1.77; vb=va+1.77
            ha=4.35-4.2*i/6; hb=4.35-4.2*(i+1)/6
            _quad(s,"trim",(u,va,ha+0.95),(u,vb,hb+0.95),
                  (u,vb,hb+1.08),(u,va,ha+1.08))
            s.box(u-0.07,u+0.07,va-0.07,va+0.07,ha,ha+1.05,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented 158x50 ft plan centred in 17.6x49.7 m outline; eave 4.6 m, ridge 8.6 m, cupolas 9.8 m photo-estimated; barn only of 3 contributing buildings (see README).")
# Stage-5 palette: weathered log walls (texture carries the colour) vs
# darker weathered cedar roof vs near-black plank doors/posts.
SPEC5=ModelSpec(REF,NAME,GERS,[0.74,0.62,0.46,1],[0.36,0.32,0.28,1],
 [0.24,0.18,0.13,1],TEXTURE,EAVE,11.05,
 "Stage 5: documented 158x50 ft plan centred in 17.6x49.7 m outline; eave 4.6 m, ridge 9.6 m, cupolas 11.05 m photo-estimated; barn only of 3 contributing buildings; pending re-judge (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"one-of-several: barn only of 3 contributing buildings; outline wider than documented plan; pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"one-of-several: barn only of 3 contributing buildings; outline wider than documented plan; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"one-of-several: barn only of 3 contributing buildings; outline wider than documented plan; stage 5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
