#!/usr/bin/env python3
"""Peterson, Canute, House (10 N. Main St., Ephraim).
Evidence: Two-story five-over-five double-depth I-form brick/stone house 1869, rectangular symmetrical broadside front five bays, central Federal doorbays, paired 6/6 sash, boxed cornice returns paired brackets/dentils/frieze, three chimneys, front porch + balcony. Photos p.1 viewed (five-bay front).
MATCH: Score 35.1, dist 4.9 m, 122 m2, margin 10 over 836 m2 merged block rejected by size; accepted. Trace 11.7x10.4 m fits I-form.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="78002689"; NAME='Peterson, Canute, House'; GERS="431d67e0-4fe4-4e53-ae7a-4f4bd8af645f"
ANG=0; EAVE=6.6; TOTAL=9.4
WALL=[0.6, 0.31, 0.23, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.58633449999999, 39.360061900000005)
FOOTPRINTS=[
 {'gersId': '431d67e0-4fe4-4e53-ae7a-4f4bd8af645f', 'version': 1, 'outline': [[-111.5864025, 39.3601089], [-111.5864025, 39.3600149], [-111.5862665, 39.3600149], [-111.5862665, 39.3601089], [-111.5864025, 39.3601089]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bbf2599e87e55bc0d03f660c18ae4340bbf2599e87e55bc04fc9def714ae4340620fed6385e55bc04fc9def714ae4340620fed6385e55bc0d03f660c18ae4340bbf2599e87e55bc0d03f660c18ae4340",-111.58633449999999,39.360061900000005)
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
    R=(CU-5.5,CU+5.5,CV-4.8,CV+4.8)
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.65,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.65,6.6); s.roof_gable(R[0],R[1],R[2],R[3],6.6,9.4,axis='u',over=0.5)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.5],1.35,0.65,3.7,'door'); WIN('W',[0.12,0.3,0.7,0.88],1.1,1.35,4.1)
    WIN('W',[0.5],1.2,4.65,7.05,'door'); WIN('W',[0.12,0.3,0.7,0.88],1.05,4.8,7.1)
    WIN('E',[0.2,0.5,0.8],1.05,1.35,4.0); WIN('E',[0.2,0.5,0.8],1.0,4.8,7.0)
    WIN('N',[0.5],1.05,1.35,4.0); WIN('S',[0.5],1.05,1.35,4.0); WIN('N',[0.5],0.95,4.8,6.9); WIN('S',[0.5],0.95,4.8,6.9)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('W',1.9,0.65,4.05,cols=4,span=(0.34,0.66))
    s.rail(((R[0]-1.85,CV-1.9),(R[0]-1.85,CV+1.9)),4.25,5.05,n=10)
    s.band(R[0],R[1],R[2],R[3],6.24,6.62,mat='trim',off=0.15); s.brackets(((R[0],R[2]),(R[0],R[3])),6.2,n=11)
    CHIM(CU+0.8,CV,8.2,10.0,0.8); CHIM(CU,R[2]+0.55,7.6,9.9,0.8); CHIM(CU,R[3]-0.55,7.6,9.9,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m two-story, ridge 9.4 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
