#!/usr/bin/env python3
"""Zion Nature Center--Zion Inn (N of South Campground facilities, Springdale).
Evidence: NPS-Rustic one-story+basement, roughly Greek cross 56x66 ft, wide clapboard walls, seven massive sandstone piers at front/side corners, shake roof exposed rafter ends, front gable over porch with massive stone piers, rear+small N gables, large single-pane front window, N 7-bay window 4/4 with casements above, S row of five 6-pane casements, double front doors, rubblestone chimney rear. Photo p.1 viewed (front porch, stone piers).
MATCH: Reassigned by exact name: Overture 'Zion Nature Center' c03a502b (336 m2) ~720 m west of erroneous NRHP point, N of South Campground; documented 56x66 ft Greek-cross. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-112.97434477699994, 37.20575112600005]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="86003719"; NAME='Zion Nature Center--Zion Inn'; GERS="c03a502b-de83-4765-8f55-9aec0597ed3f"
ANG=62.91; EAVE=3.6; TOTAL=7.0
WALL=[0.55, 0.42, 0.3, 1]; ROOF=[0.38, 0.33, 0.27, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="clapboard"
ANCHOR=(-112.98243799, 37.20534787)
FOOTPRINTS=[
 {'gersId': 'c03a502b-de83-4765-8f55-9aec0597ed3f', 'version': 3, 'outline': [[-112.982466, 37.2052668], [-112.9824567, 37.2052813], [-112.9824037, 37.2052596], [-112.9823762, 37.2053023], [-112.9823485, 37.205291], [-112.9822978, 37.2053694], [-112.9823529, 37.205392], [-112.982341, 37.2054104], [-112.9824547, 37.2054569], [-112.9824629, 37.2054442], [-112.9824979, 37.2054585], [-112.9825828, 37.2053269], [-112.9825423, 37.2053103], [-112.9825485, 37.2053006], [-112.982466, 37.2052668]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000a5db12b9e03e5cc02f7ab82e469a42401c0f1192e03e5cc07dfd5aa8469a42400bbec4b3df3e5cc0539852f2459a42409ad76c40df3e5cc094258458479a424094313eccde3e5cc0e294b9f9469a4240b27b97f7dd3e5cc0b14c648b499a42405ea8b2dede3e5cc0166ef9484a9a42404721c9acde3e5cc00f2153e34a9a42404c93ad89e03e5cc0681e65694c9a4240224212ace03e5cc09213dcfe4b9a4240e038df3ee13e5cc0b517d1764c9a42402de7f7a2e23e5cc09a3ee026489a4240f25b19f9e13e5cc01704a09b479a4240f78e1a13e23e5cc0b26c414a479a4240a5db12b9e03e5cc02f7ab82e469a4240",-112.98243799,37.20534787)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.92,0.92)
A0=U0+Wd*0.05; A1=U0+Wd*0.95; B0=V0+Dp*0.28; B1=V0+Dp*0.72
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Greek-cross plan inside trace; front arm ends at open stone-pier porch (not solid).
    _cu0,_cu1=U0+Wd*0.32,U0+Wd*0.68          # cross-arm u extent
    _fv=V0+Dp*0.80                            # front wall, behind porch
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')
    s.walls(A0,A1,B0,B1,0.45,3.6)                                   # main bar
    s.roof_gable(A0,A1,B0,B1,3.6,6.1,axis='u',over=0.55)
    s.walls(_cu0,_cu1,V0+Dp*0.06,_fv,0.45,3.6)                      # cross arm
    s.roof_gable(_cu0,_cu1,V0+Dp*0.06,_fv,3.6,5.9,axis='v',over=0.55)
    # Open front porch on massive sandstone piers, gable roof over, inside trace.
    _po=V0+Dp*0.98
    s.box(_cu0-0.3,_cu1+0.3,_fv,_po,0,0.45,mat='trim')              # porch deck
    for _u in (_cu0+0.1,_cu1-0.1):                                  # front corner piers
        s.box(_u-0.38,_u+0.38,_po-0.55,_po+0.05,0.45,3.15,mat='trim')
    for _u in (_cu0+0.1,_cu1-0.1):                                  # porch back piers
        s.box(_u-0.38,_u+0.38,_fv-0.05,_fv+0.55,0.45,3.15,mat='trim')
    s.roof_gable(_cu0-0.3,_cu1+0.3,_fv-0.2,_po,3.15,5.3,axis='v',over=0.4)
    # Remaining three of seven massive corner piers at cross corners.
    for _u,_v in [(A0+0.2,B0+0.2),(A1-0.2,B0+0.2),(A0+0.2,B1-0.2)]:
        s.box(_u-0.36,_u+0.36,_v-0.36,_v+0.36,0,3.6,mat='trim')
    # Front wall behind porch: double doors + large single-pane window.
    W(((_cu0,_fv),(_cu1,_fv)),[0.44,0.6],0.95,0.45,2.5,'door')
    W(((_cu0,_fv),(_cu1,_fv)),[0.17],1.7,0.95,2.9)
    W(((_cu0,_fv),(_cu1,_fv)),[0.86],1.1,0.95,2.9)
    # N 7-bay window with casements above; S row of five casements (gable ends).
    W(((A1,B0),(A1,B1)),[0.08,0.22,0.36,0.5,0.64,0.78,0.92],0.72,0.9,2.55)
    W(((A1,B0),(A1,B1)),[0.08,0.22,0.36,0.5,0.64,0.78,0.92],0.72,2.72,3.38)
    W(((A0,B1),(A0,B0)),[0.1,0.3,0.5,0.7,0.9],0.85,0.95,2.85)
    # Main-bar long walls outside cross arm; cross-arm side walls. Regular, no overlaps.
    for _seg in [((A0,B0),(A1,B0)),((A1,B1),(A0,B1))]:
        W(_seg,[0.08,0.19,0.81,0.92],0.9,0.95,2.85)
    W(((_cu0,_fv),(_cu0,B1)),[0.5],0.9,0.95,2.85)
    W(((_cu1,B1),(_cu1,_fv)),[0.5],0.9,0.95,2.85)
    W(((_cu0,B0),(_cu0,V0+Dp*0.06)),[0.5],0.9,0.95,2.85)
    W(((_cu1,V0+Dp*0.06),(_cu1,B0)),[0.5],0.9,0.95,2.85)
    W(((_cu0,V0+Dp*0.06),(_cu1,V0+Dp*0.06)),[0.3,0.7],0.9,0.95,2.85)   # rear
    W(((_cu0,V0+Dp*0.06),(_cu1,V0+Dp*0.06)),[0.5],1.0,0.45,2.45,'door') # rear entrance
    s.chimney((_cu0+_cu1)/2,V0+Dp*0.14,3.6,6.55,w=0.6)              # rubblestone rear chimney
    s.band(A0,A1,B0,B1,3.3,3.6,mat='trim',off=0.09)
    s.band(A0,A1,B0,B1,0.45,0.72,mat='trim',off=0.07)
    s.steps(((_cu0,_po),(_cu1,_po)),0.52,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m ridge 6.2 m from documented stories/photo proportions; Overture height 5.18.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
