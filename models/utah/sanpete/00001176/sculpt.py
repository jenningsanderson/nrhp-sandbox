#!/usr/bin/env python3
"""Wales Co-operative Mercantile Institution (150 N. State St., Wales).
Evidence: One-story brick Victorian Eclectic false-front co-op store, east facade with rectangular storefront, recessed entry, glass storefronts + double doors, brick corbelled cornice, dentils, flat sign panel; behind facade painted-brick gable building, c.1926 rear addition with hipped rear roof, clerestory + double-hung windows at rear, two rear chimneys, ~14 ft walls. Photos p.1 viewed (false front).
MATCH: Score 38.3, dist 1.7 m, 305 m2, margin 14.6; accepted. Trace 19.5x16.6 m includes rear shed footprint; historic store modelled inset, shed omitted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="00001176"; NAME='Wales Co-operative Mercantile Institution'; GERS="f1db7e72-08ef-492e-b6ce-653b9981326c"
ANG=0; EAVE=4.8; TOTAL=7.0
WALL=[0.8, 0.72, 0.62, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.634834, 39.487564)
FOOTPRINTS=[
 {'gersId': 'f1db7e72-08ef-492e-b6ce-653b9981326c', 'version': 1, 'outline': [[-111.6349475, 39.4876339], [-111.6349418, 39.4874889], [-111.6347205, 39.4874941], [-111.6347262, 39.4876391], [-111.6349475, 39.4876339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000053cbd6faa2e85bc0e175a2c96abe43404177eee2a2e85bc0de54490966be43407366bb429fe85bc0193fe83466be434085baa35a9fe85bc01d6041f56abe434053cbd6faa2e85bc0e175a2c96abe4340",-111.634834,39.487564)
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
    R=(CU-8.6,CU+8.6,CV-6.2,CV+6.2)
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.5,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.5,4.3)
    s.roof_gable(R[0],R[1],R[2],R[3],4.3,6.35,axis='u',over=0.3)  # gable behind false front; rear hip read as gable end (clean junction)
    s.walls(R[1]-0.45,R[1]+0.06,R[2]-0.15,R[3]+0.15,0.5,6.9)  # tall false-front parapet slab, east, hides gable
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.5],2.0,0.5,3.3,'door'); WIN('E',[0.17,0.83],3.9,0.7,3.3)
    WIN('N',[0.16,0.3,0.44],0.85,3.15,4.05); WIN('S',[0.16,0.3,0.44],0.85,3.15,4.05)
    WIN('N',[0.78],1.0,1.3,3.2); WIN('S',[0.78],1.0,1.3,3.2); WIN('W',[0.3,0.5,0.7],0.8,3.15,4.05)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(R[1]-0.45,R[1]+0.06,R[2]-0.15,R[3]+0.15,6.32,6.9,mat='trim',off=0.16)  # corbelled cornice atop tall false front
    s.box(R[1]+0.06,R[1]+0.24,CV-3.4,CV+3.4,4.05,5.85,mat='trim')  # large flat sign panel (lettering not modelled)
    CHIM(R[0]+2.2,CV-3.4,5.0,6.95,0.55); CHIM(R[0]+2.2,CV+3.4,5.0,6.95,0.55)
    s.brackets(((R[1]+0.1,R[2]),(R[1]+0.1,R[3])),6.3,n=15)  # dentil row under cornice

    # Stage 5: recessed-entry piers/transom, storefront bulkheads+mullions, end piers
    for v in (CV-1.35,CV+1.35): s.box(R[1],R[1]+0.42,v-0.22,v+0.22,0.5,3.85,mat='wall')
    s.box(R[1]+0.02,R[1]+0.2,CV-1.15,CV+1.15,3.38,3.82,mat='accent')  # entry transom
    for v in (R[2]+0.15,R[3]-0.15): s.box(R[1]-0.1,R[1]+0.3,v-0.4,v+0.4,0.5,6.9,mat='wall')
    for c in (CV-4.1,CV+4.1):
        s.box(R[1]+0.02,R[1]+0.18,c-1.95,c+1.95,0.5,0.72,mat='trim')  # bulkhead
        for dv in (-0.65,0.65): s.box(R[1]+0.04,R[1]+0.16,c+dv-0.06,c+dv+0.06,0.7,3.3,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/false-front 4.8 m (~14 ft walls + parapet); gable ridge 7.0 m behind facade from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
