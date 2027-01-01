#!/usr/bin/env python3
"""Manti Motor Company Building (87 N. Main St., Manti).
Evidence: One-story one-part block commercial auto building 1916, flat roof, original 50x116 ft, c.1920 south brick addition set back 21 ft (29x32 ft), later stucco west addition; east facade three irregular bays, central wide showroom entrance, secondary north door, wood storefront with transoms, corbelled brick piers, sign panel above transoms, parapet projections center/ends; large 8/12 windows south/west shop elevations. Photos PDF not digitized; Text Section 7 + figures read, facade inferred from text (labelled).
MATCH: Score 35.3, dist 4.7 m, 1250 m2, margin 12.4; accepted with oversize trace (36x42.9 m incl. pergola/parking/merging). Documented volumes modelled inset, trace not filled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="08000384"; NAME='Manti Motor Company Building'; GERS="78751722-bd9a-4336-8252-24a7b346f06f"
ANG=0; EAVE=5.2; TOTAL=5.9
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.6373927, 39.26652062)
FOOTPRINTS=[
 {'gersId': '78751722-bd9a-4336-8252-24a7b346f06f', 'version': 2, 'outline': [[-111.6371599, 39.2667505], [-111.6374579, 39.2667516], [-111.6374589, 39.2665877], [-111.6375769, 39.2665882], [-111.6375779, 39.2664514], [-111.6375289, 39.2664512], [-111.6375289, 39.2663643], [-111.6372389, 39.2663632], [-111.6372379, 39.2664492], [-111.6371609, 39.2664489], [-111.6371599, 39.2667505]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a634513ac7e85bc088d860e124a24340eb44381ccce85bc0ed139bea24a24340d3026a20cce85bc00882b68b1fa24340d88b570fcee85bc0f03fe88f1fa24340c0498913cee85bc0997c58141ba2434050f00346cde85bc06ffdaa121ba2434050f00346cde85bc035a9b23918a243404ccfaa85c8e85bc0d06d783018a2434064117981c8e85bc0ce05e4011ba243408ef2823ec7e85bc010c75fff1aa24340a634513ac7e85bc088d860e124a24340",-111.6373927,39.26652062)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
_loc=[(x,y) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def WIN(side,ts,w,h0,h1,kind="rect",r=None):
        x0,x1,y0,y1=r if r is not None else R
        seg={'S':((x0,y0),(x1,y0)),'N':((x1,y1),(x0,y1)),'E':((x1,y0),(x1,y1)),'W':((x0,y1),(x0,y0))}[side]
        W(seg,ts,w,h0,h1,kind)
    def PORCH(side,depth,deck,roofh,cols=4,span=(0.06,0.94),r=None):
        # open porch: deck + slender columns + thin roof slab, never a solid block
        x0,x1,y0,y1=r if r is not None else R
        if side in 'SN':
            a=x0+span[0]*(x1-x0); b=x0+span[1]*(x1-x0)
            py0,py1=(y0-depth,y0) if side=='S' else (y1,y1+depth)
            s.box(a,b,py0,py1,0,deck,mat='trim')
            s.box(a-0.18,b+0.18,py0-0.18,py1+0.18,roofh,roofh+0.24,mat='roof')
            edge=py0+0.18 if side=='S' else py1-0.18
            for i in range(cols): s.column(a+(b-a)*(i/(cols-1) if cols>1 else 0.5),edge,deck,roofh,0.11)
        else:
            a=y0+span[0]*(y1-y0); b=y0+span[1]*(y1-y0)
            px0,px1=(x0-depth,x0) if side=='W' else (x1,x1+depth)
            s.box(px0,px1,a,b,0,deck,mat='trim')
            s.box(px0-0.18,px1+0.18,a-0.18,b+0.18,roofh,roofh+0.24,mat='roof')
            edge=px0+0.18 if side=='W' else px1-0.18
            for i in range(cols): s.column(edge,a+(b-a)*(i/(cols-1) if cols>1 else 0.5),deck,roofh,0.11)
    def CHIM(u,v,h0,h1,w=0.75):
        s.chimney(u,v,h0,h1,w)  # seated: h0 below ridge/eave line it pierces
    # Stage 1: footprint lock + massing
    R=(CU+2.0,CU+16.5,CV-7.6,CV+7.6)  # original block, east front (50 ft wide N-S)
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.45,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.45,5.2)
    s.box(R[0]-0.18,R[1]+0.18,R[2]-0.18,R[3]+0.18,5.2,5.45,mat='roof')  # flat roof stays flat
    ADD=(CU-6.5,CU+2.2,CV-14.5,CV-5.6)  # c.1920 south addition, set back from front
    s.walls(ADD[0],ADD[1],ADD[2],ADD[3],0.45,4.9); s.box(ADD[0]-0.15,ADD[1]+0.15,ADD[2]-0.15,ADD[3]+0.15,4.9,5.12,mat='roof')
    STU=(CU-15.5,CU-6.5,CV-14.5,CV-6.0)  # later stucco west addition
    s.walls(STU[0],STU[1],STU[2],STU[3],0.45,4.6); s.box(STU[0]-0.15,STU[1]+0.15,STU[2]-0.15,STU[3]+0.15,4.6,4.82,mat='roof')
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.5],3.6,0.45,3.95,'door'); WIN('E',[0.15,0.85],4.0,0.65,3.8)
    WIN('E',[0.9],1.15,0.45,3.4,'door')
    WIN('S',[0.25,0.5,0.75],1.7,1.5,4.1); WIN('W',[0.3,0.7],1.7,1.5,4.1); WIN('N',[0.5],1.7,1.5,4.1)
    WIN('E',[0.5],1.6,0.45,3.3,'door',r=ADD); WIN('S',[0.3,0.7],1.4,1.4,3.7,r=ADD)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for v in (R[2],CV-3.9,CV+3.9,R[3]): s.box(R[1]-0.35,R[1]+0.3,v-0.6,v+0.6,0.45,6.05,mat='wall')  # corbelled piers + parapet projections
    s.box(R[1],R[1]+0.26,CV-5.4,CV+5.4,4.05,5.05,mat='trim')  # sign panel above transoms
    s.band(R[0],R[1],R[2],R[3],4.72,5.05,mat='trim',off=0.09)

    # Stage 5: showroom transoms/mullions/bulkheads, corbel steps on piers, addition setback read
    for c in (CV-5.32,CV,CV+5.32):
        s.box(R[1]+0.02,R[1]+0.2,c-1.85,c+1.85,3.85,4.25,mat='accent')  # transom band
        s.box(R[1]+0.02,R[1]+0.18,c-1.85,c+1.85,0.45,0.68,mat='trim')
    for v in (CV-6.6,CV-4.0,CV-1.3,CV+1.3,CV+4.0,CV+6.6):
        s.box(R[1]+0.04,R[1]+0.16,v-0.07,v+0.07,0.65,3.85,mat='trim')  # storefront mullions
    for v in (R[2],CV-3.9,CV+3.9,R[3]):
        s.box(R[1]-0.2,R[1]+0.42,v-0.72,v+0.72,5.55,5.85,mat='trim')  # corbel step
    s.band(ADD[0],ADD[1],ADD[2],ADD[3],4.55,4.92,mat='trim',off=0.12)
    s.box(ADD[1]-0.3,ADD[1]+0.15,ADD[2],ADD[2]+1.0,0.45,5.35,mat='wall')  # setback pier
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Flat roof/parapet 5.2 m, parapet projections 5.9 m, one-story showroom proportion.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
