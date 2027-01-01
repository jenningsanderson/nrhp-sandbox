#!/usr/bin/env python3
"""McBride, Charles H. & Theresa H., Bungalow, 127 E. Adair St. Shell Rock (10001205).
Nomination Section 7 + figures/photos in Text PDF viewed (Photos PDF not digitized separately): 1919, 24x36 ft elongated gable-front rectangular plan, separate subordinated gable-front porch, weatherboard walls, asphalt roof, rusticated concrete-block raised foundation, broad eaves/carved rafter tails/knee brackets, Craftsman 3/1-4/1 sash, off-centre facade entrance with flanking windows, east sidewall two double window sets + single, west shallow square bay + full-length living window, brick chimney east of ridge about two-thirds back, porch square-cut weatherboard columns with rounded arches on three sides and solid weatherboard rail, fronts southwest, matching garage behind (separate resource).
Match: REASSIGNED from top candidate fbafc8b4 (165 m2 bent polygon NW, too large for 80 m2 house) to candidate 086f542e named Shell Rock Historical Museum in Overture (the bungalow opened as the society museum; nomination current function museum), 11.9x8.9 m rectangle on the SW-NE axis (front SW), house+porch merged and width oversize; garage footprint 26365381 NE behind is the separate matching garage, not modelled. footprint_problem: one-of-several.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '086f542e-d452-42ed-bf7d-8c7da7f9138e', 'version': 2, 'outline': [[-92.5788045, 42.7127746], [-92.5788977, 42.7126923], [-92.5788143, 42.7126413], [-92.5787211, 42.7127236], [-92.5788045, 42.7127746]]},
]
import math, sys
from pathlib import Path
REF="10001205"; NAME="McBride, Charles H. & Theresa H., Bungalow"; GERS="086f542e-d452-42ed-bf7d-8c7da7f9138e"
ANG=50.1; EAVE=3.6; TOTAL=6.0
WALL=[0.82, 0.8, 0.72, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.36, 0.19, 0.14, 1]; TEXTURE="clapboard"  # stage-5 brick-red accent (chimney brick, sash dark)
ANCHOR=(-92.5788094, 42.71270795)
WKB="01030000000100000005000000c59107220b2557c0b235b6323c5b4540b24ef0a80c2557c0364e5480395b4540423d224b0b2557c0b4a382d4375b4540548039c4092557c02f8be4863a5b4540c59107220b2557c0b235b6323c5b4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    def win(seg,t,w,h0,h1,kind="rect"):
        # regular rectangular quad-panel openings (no fan-triangulated polys)
        a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        cx=a[0]+(b[0]-a[0])*t; cy=a[1]+(b[1]-a[1])*t
        dx=(b[0]-a[0])/L; dy=(b[1]-a[1])/L
        def panel(ww,hh0,hh1,mat,off,shift=0):
            s.seg((cx+dx*(shift-ww/2),cy+dy*(shift-ww/2)),(cx+dx*(shift+ww/2),cy+dy*(shift+ww/2)),hh0,hh1,mat,off)
        if kind=="disc":  # square clock panel with hands (round face simplified)
            mid=(h0+h1)/2
            panel(w+0.3,mid-w/2-0.15,mid+w/2+0.15,"trim",0.055); panel(w,mid-w/2,mid+w/2,"accent",0.075)
            panel(0.08,mid,mid+w*0.38,"trim",0.095); panel(w*0.34,mid-0.04,mid+0.04,"trim",0.095,shift=w*0.17); return
        panel(w+0.18,h0-0.06,h1+0.06,"trim",0.055); panel(w,h0,h1,"accent",0.075)
        if kind=="door":
            panel(w*0.62,h1-0.85,h1-0.18,"trim",0.09); panel(w,h1+0.05,h1+0.38,"accent",0.075)
        else:  # stage-5 Craftsman 3/1 sash: vertical lights in upper sash only
            mid=(h0+h1)/2
            panel(w,mid-0.035,mid+0.035,"trim",0.09)
            for sh in (-w/6,w/6): panel(0.06,mid,h1,"trim",0.09,shift=sh)

    # u=NE along depth (front at -u, SW), v=NW across 24 ft width
    s.walls(-3.4,5.6,-3.65,3.65,0,3.6)                       # house 11.0x7.3 m approx (36x24 ft)
    s.roof_gable(-3.4,5.6,-3.65,3.65,3.6,6.0,axis="u",over=0.65)  # broad-eaved gable front
    s.box(-5.9,-3.4,-3.3,3.3,0,0.55,mat="trim")              # porch deck
    s.roof_gable(-5.9,-3.2,-3.3,3.3,3.05,4.35,axis="u",over=0.45)  # separate subordinated porch gable
    # ---- openings / features
    F=((-3.4,3.65),(-3.4,-3.65)); R=((5.6,-3.65),(5.6,3.65))
    E=((5.6,3.65),(-3.4,3.65)); W=((-3.4,-3.65),(5.6,-3.65))  # E here = NW sidewall in plan, W = SE sidewall
    win(F,0.38,1.05,0.55,2.75,kind="door")                 # off-centre entrance
    win(F,0.14,1.25,1.05,2.85); win(F,0.72,1.25,1.05,2.85)  # flanking facade windows
    win(F,0.5,1.5,4.35,5.05)                              # gable vent/window band in photo
    for t in (0.28,0.58): win(E,t,1.7,1.25,2.8)            # double window sets, one sidewall
    win(E,0.85,0.95,1.25,2.8)
    win(W,0.30,1.0,0.95,2.9); win(W,0.9,0.8,1.5,2.6)  # bay window below replaces centre side window
    s.box(0.6,2.4,-3.95,-3.65,0.55,3.0,mat="wall")           # shallow square-cut bay, SE sidewall
    win(((0.6,-3.95),(2.4,-3.95)),0.5,1.5,1.15,2.8)
    win(R,0.35,1.4,1.2,2.7); win(R,0.78,0.95,0.55,2.6,kind="door")  # rear window + door
    for v in (-3.05,-1.05,1.05,3.05): s.box(-5.82,-5.48,v-0.17,v+0.17,0.55,3.05,mat="wall")  # stage-5 SQUARE-cut weatherboard columns
    for vsgn in (1,-1): s.box(-4.67,-4.33,vsgn*3.15-0.17,vsgn*3.15+0.17,0.55,3.05,mat="wall")  # square side columns
    s.box(-5.85,-5.55,-3.3,3.3,0.55,1.45,mat="wall")         # solid weatherboard porch rail, front
    s.box(-5.9,-3.4,3.05,3.3,0.55,1.45,mat="wall"); s.box(-5.9,-3.4,-3.3,-3.05,0.55,1.45,mat="wall")
    s.box(-5.85,-5.55,-3.3,3.3,2.88,3.05,mat="trim")         # stage-5 thin frieze only (solid arch band removed)
    def arch_front(v0,v1):  # segmented rounded arch between square columns, front
        for i in range(9):
            f=(i+0.5)/9; v=v0+(v1-v0)*f; h=2.18+0.68*math.sin(math.pi*f)
            s.box(-5.80,-5.50,v-0.15,v+0.15,h-0.13,h+0.13,mat="trim")
    for v0,v1 in [(-3.05,-1.05),(-1.05,1.05),(1.05,3.05)]: arch_front(v0,v1)
    def arch_side(vsgn,u0,u1):  # rounded arches on both porch sides (3 sides total)
        for i in range(7):
            f=(i+0.5)/7; u=u0+(u1-u0)*f; h=2.18+0.62*math.sin(math.pi*f)
            s.box(u-0.15,u+0.15,vsgn*3.15-0.15,vsgn*3.15+0.15,h-0.13,h+0.13,mat="trim")
        s.box(u0,u1,vsgn*3.15-0.15,vsgn*3.15+0.15,2.88,3.05,mat="trim")
    for vsgn in (1,-1):
        arch_side(vsgn,-5.65,-4.5); arch_side(vsgn,-4.5,-3.45)
    s.chimney(2.6,0.55,5.2,6.55,w=0.62,mat="accent")  # stage-5 brick-red           # brick chimney east of ridge, 2/3 back
    # ---- materials / refinement
    s.band(-3.4,5.6,-3.65,3.65,0,0.85,mat="roof",off=0.10)   # stage-5 rusticated block foundation, grey-brown (was pale trim)
    s.band(-5.9,-3.4,-3.3,3.3,0,0.55,mat="roof",off=0.08)
    for seg in (E,W):
        for t in (0.22,0.5,0.78): win(seg,t,0.85,0.18,0.68)  # basement windows, 3 per sidewall
    s.brackets(F,3.6,n=5); s.brackets(R,3.6,n=5)             # knee brackets at gable ends
    for u in (-3.2,5.4):
        for v in (-3.5,3.5): s.box(u-0.09,u+0.09,v-0.09,v+0.09,3.15,3.6,mat="trim")  # eave brackets
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Text/Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprint_problem": "too-big"}))
