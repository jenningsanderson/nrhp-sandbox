#!/usr/bin/env python3
"""Atlantic City Mercantile, 100 E. Main St., Atlantic City (85000869).
Stage-5 fix round (pending-rejudge) after independent judge mean 3.1 HELD.
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(85000869*, photos 1/3/5 viewed). Identity: reassigned-named footprint
confirmed by name/address/operating business at 100 E. Main (NRHP point
~1 km south, zero match candidates); footprintProblem for index: too-big
-- outline (~18.9x23.3 m) swallows porch + east shed. Fix: main block
re-derived at documented 30x60 ft (9.14x18.29 m) inside the outline,
false front spanning the porch, spoked wagon wheels (not solid discs),
slatted porch roof, weathered-wood sides/rear/shed vs metallic false
front, green-shingle shed roof, third display window and invented east
windows removed, short front flue. Local frame u east / v north; origin
= footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf == rounds/stage-5.gltf. Manual, no generic generator,
no photo textures, no Overpass."""
FOOTPRINTS=[
 {'gersId': 'f3e8324b-1329-4eb2-8e27-7f2adf9ba55c', 'version': 2, 'outline': [[-108.730218, 42.4966216], [-108.7304111, 42.4966412], [-108.7304429, 42.4964712], [-108.7304478, 42.4964453], [-108.7303031, 42.4964305], [-108.7302978, 42.4964588], [-108.7302494, 42.4964539], [-108.730218, 42.4966216]]},
]
import math, sys, json, shutil
from pathlib import Path
REF="85000869"; NAME="Atlantic City Mercantile"
GERS="f3e8324b-1329-4eb2-8e27-7f2adf9ba55c"
ANG=0; EAVE=3.66; TOTAL=5.49
WALL=[0.84,0.83,0.78,1]; ROOF=[0.42,0.36,0.30,1]; ACCENT=[0.14,0.24,0.19,1]; TEXTURE="ashlar"
ANCHOR=(-108.7303386,42.4965032)
WKB="01030000000100000008000000d53c47e4bb2e5bc05c3eed4b913f4540aac8320ebf2e5bc050ec57f0913f45401bc69393bf2e5bc0f4b3475e8c3f4540d91b21a8bf2e5bc05fe003858b3f4540b7aa3649bd2e5bc0541edd088b3f4540cfd5fb32bd2e5bc0dce742f68b3f45401dbbfa67bc2e5bc05f3c28cd8b3f4540d53c47e4bb2e5bc05c3eed4b913f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
OUT=[(9.9,13.09),(-5.95,15.25),(-8.56,-3.54),(-8.96,-6.4),(2.91,-8.04),(3.35,-4.91),(7.32,-5.45)]
# Documented main block 30x60 ft = 9.14x18.29 m, inside oversize outline;
# remainder south = porch, east = 1960s shed addition.
MX0,MX1=-8.2,0.94; SY,NY=-4.9,13.39
assert abs((MX1-MX0)-9.14)<0.01 and abs((NY-SY)-18.29)<0.01

def wheel(s,cx,v,r=0.62):
    # Open spoked wagon wheel in vertical plane at plan v (photo 1/5):
    # segmented rim ring + 12 spokes + hub, accent (dark green-black).
    cy=0.74; seg=20
    for i in range(seg):
        a0=2*math.pi*i/seg; a1=2*math.pi*(i+1)/seg
        pts=[(cx+r*math.cos(a0),cy+r*math.sin(a0)),(cx+r*math.cos(a1),cy+r*math.sin(a1)),
             (cx+(r-0.07)*math.cos(a1),cy+(r-0.07)*math.sin(a1)),(cx+(r-0.07)*math.cos(a0),cy+(r-0.07)*math.sin(a0))]
        s.B.g.quad("accent",[pts[0][0],pts[0][1],-v],[pts[1][0],pts[1][1],-v],[pts[2][0],pts[2][1],-v],[pts[3][0],pts[3][1],-v])
    for i in range(12):
        a=2*math.pi*i/12; dx,dy=math.cos(a),math.sin(a); px,py=-dy*0.025,dx*0.025
        s.B.g.quad("accent",[cx+px,cy+py,-v],[cx-px,cy-py,-v],
                   [cx+(r-0.05)*dx-px,cy+(r-0.05)*dy-py,-v],[cx+(r-0.05)*dx+px,cy+(r-0.05)*dy+py,-v])
    s.win(((cx-0.11,v),(cx+0.11,v)),0.5,0.22,cy-0.11,cy+0.11,"disc")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Massing: documented main block. South metallic false front (wall);
    # weathered-wood sides/rear (trim, patched weathered tone in main).
    s.walls(MX0,MX1,SY,NY,0,EAVE,mat="trim",sides="WEN")
    s.walls(MX0,MX1,SY,NY,0,EAVE,mat="wall",sides="S")
    s.roof_gable(MX0,MX1,SY+0.35,NY,EAVE,TOTAL,axis="v",over=0.25,gable="trim")
    # board-and-batten battens on both roof slopes
    um=(MX0+MX1)/2
    for i in range(1,9):
        for sgn in (-1,1):
            x=um+sgn*(MX1-MX0)/2*i/9; h=TOTAL-(TOTAL-EAVE)*i/9+0.03
            s.B.roof_quad("accent",([x-0.035,SY+0.15],h),([x+0.035,SY+0.15],h),
                          ([x+0.035,NY+0.2],h),([x-0.035,NY+0.2],h))
    # false front to documented 18 ft, spanning porch width
    s.seg((MX0,SY),(MX1,SY),EAVE,TOTAL,"wall")
    s.box(MX0-0.08,MX1+0.08,SY-0.16,SY+0.04,TOTAL-0.14,TOTAL,"wall")  # cornice cap
    s.seg((MX0,SY-0.06),(MX1,SY-0.06),5.02,5.26,"wall",off=0.04)     # layered cornice
    # east shed addition: low weathered-wood walls, green-shingle shed roof
    shed=[(MX1,-1.0),(7.6,-1.2),(9.2,12.6),(MX1,NY-0.3)]  # set back from front (photo 1)
    s.prism(shed,0,2.55,mat="trim")
    s.B.roof_quad("accent",([MX1-0.1,-1.2],3.32),([7.75,-1.35],2.58),
                  ([9.35,12.75],2.58),([MX1-0.1,NY-0.1],3.32))
    s.seg((7.6,-1.2),(9.2,12.6),2.35,2.58,"trim",off=0.05)  # shed eave board
    # Openings: south offset double entry + transom, flanking display pair only
    south=((MX1,SY),(MX0,SY))
    def st(x): return (MX1-x)/(MX1-MX0)
    s.win(south,st(-2.1),1.7,0.25,2.75,"door")
    s.win(south,st(-6.1),2.3,0.7,2.9,"rect")   # west display window
    s.win(south,st(0.05),1.35,0.7,2.9,"rect")  # east display window
    west=((MX0,SY+1.0),(MX0,NY-1.0))
    for t in (0.38,0.62,0.86): s.win(west,t,1.05,1.05,2.75,"rect")
    s.win(west,0.16,1.0,0.25,2.6,"door")
    # west bay window near south end (photo 5), pale frame
    s.box(MX0-0.75,MX0,SY+1.1,SY+3.3,0.35,2.95,"wall")
    s.win(((MX0-0.75,SY+3.3),(MX0-0.75,SY+1.1)),0.5,1.5,0.8,2.7,"rect")
    s.box(MX0-0.9,MX0+0.1,SY+0.9,SY+3.5,2.95,3.15,"roof")
    north=((MX0,NY),(MX1,NY))
    for t in (0.22,0.5,0.78): s.win(north,t,1.0,1.05,2.7,"rect")
    # one east shed door, evidenced photo 3 (white door); no invented windows
    s.win(((7.6,-1.2),(9.2,12.6)),0.32,1.0,0.15,2.3,"door")
    # Porch: boardwalk + posts + slatted (open) roof, width ~= false front
    PX0,PX1,PV=MX0-0.25,MX1+0.25,SY-2.6
    s.box(PX0,PX1,PV,SY,0.0,0.28,"trim")                    # boardwalk
    for i in range(6):
        u=PX0+0.25+i*(PX1-PX0-0.5)/5
        s.column(u,PV+0.18,0.28,3.02,r=0.10,mat="trim")
    s.box(PX0,PX1,PV+0.02,PV+0.30,2.92,3.14,"trim")         # front beam
    for i in range(22):                                      # open slats/rafters
        x=PX0+0.15+i*(PX1-PX0-0.3)/21
        s.B.roof_quad("roof",([x-0.07,PV-0.12],3.02),([x+0.07,PV-0.12],3.02),
                      ([x+0.07,SY+0.05],3.48),([x-0.07,SY+0.05],3.48))
    s.box(PX0,PX1,PV+0.05,PV+0.22,1.02,1.18,"trim")         # rails
    s.box(PX0,PX1,PV+0.05,PV+0.22,0.42,0.56,"trim")
    for i in range(5): wheel(s,MX0+1.15+i*1.95,PV-0.10)
    s.steps(south,st(-2.1),w=2.2,top=0.28,n=2)
    # short capped front flue behind parapet (photo 1) + second chimney
    s.cyl(-5.9,-3.1,0.17,4.9,5.92,mat="accent",seg=12)
    s.cyl(-5.9,-3.1,0.24,5.82,5.98,mat="accent",seg=12)
    s.chimney(-2.6,9.5,4.8,6.05,w=0.6,mat="trim")
    # Calm pilasters + small flower rounds at cornice (not black discs)
    for u in (MX0+0.32,(MX0+MX1)/2,MX1-0.32):
        s.box(u-0.13,u+0.13,SY-0.10,SY+0.02,3.35,5.30,"wall")
        s.win(((u-0.17,SY-0.13),(u+0.17,SY-0.13)),0.5,0.34,5.08,5.42,"disc",mat="wall")
        s.box(u-0.20,u+0.20,SY-0.12,SY+0.02,5.40,5.62,"wall")  # triangular cap approx
    # shaped central sign (unlettered) + small flanking signs, photo 1
    s.box(-5.35,-2.15,SY-0.13,SY-0.03,3.92,4.88,"accent")
    s.box(-5.05,-2.45,SY-0.14,SY-0.03,3.78,3.94,"accent")
    for x0,x1,h in ((-6.7,-5.6,4.72),(-1.9,-0.8,4.72),(-1.55,-0.35,4.34),(-1.55,-0.35,4.02)):
        s.box(x0,x1,SY-0.12,SY-0.03,h,h+0.24,"accent")
    s.band(MX0,MX1,SY,NY,0,0.32,mat="roof",off=0.06)  # rock foundation band
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented heights: sides 12 ft, false front / gable centre 18 ft (Section 7); main block 30x60 ft.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; reassigned-named identity confirmed at 100 E Main, footprint too-big (outline includes porch+shed), main block modelled at documented 30x60 ft"}))
    # trim = weathered wood (sides/rear/shed/porch), distinct from metallic wall
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=[0.58,0.50,0.40,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
