#!/usr/bin/env python3
"""Anderson, James, House (15 S. 200 East, Fairview).
Evidence: 1.5-story hall-parlor house facing west, yellow brick with red brick trim/marquetry corners + window/door arches, steep gable, corbelled ridge chimney, one-story rear T east, segmented bay north end, hipped front porch with spindled balcony + second-level front door, symmetrical three-opening facade with upper wall dormers, fan-bracketing in gables. Photos p.1 viewed (front, three dormers, porch balcony).
MATCH: Assumptive identity held: nearest 15.5 m, score 24.5, 258 m2 oversize/merged trace 23.7x14.5 m; documented house modelled inset at hall-parlor scale, trace not filled. Next candidates 64/136 m2 fragments rejected.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003945"; NAME='Anderson, James, House'; GERS="18abc642-d450-4a08-bac7-ba44e36a27d6"
ANG=0; EAVE=4.8; TOTAL=7.8
WALL=[0.78, 0.6, 0.36, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.43482124545454, 39.62789544545455)
FOOTPRINTS=[
 {'gersId': '18abc642-d450-4a08-bac7-ba44e36a27d6', 'version': 2, 'outline': [[-111.4346963, 39.6278448], [-111.434695, 39.6279295], [-111.4346947, 39.6279482], [-111.434798, 39.6279492], [-111.4347983, 39.6279305], [-111.4348638, 39.6279311], [-111.434864, 39.6279161], [-111.4349697, 39.6279171], [-111.4349712, 39.6278192], [-111.4348416, 39.627818], [-111.4348411, 39.6278462], [-111.4346963, 39.6278448]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000004d0c6e10d2db5bc0597be9375dd04340062ffa0ad2db5bc0c9586dfe5fd04340a60fb809d2db5bc0814a4b9b60d043407097fdbad3db5bc052c6aea360d04340cfb63fbcd3db5bc099d4d00660d04340b7cdf9ced4db5bc01652d90b60d043404c8dd0cfd4db5bc0e110058e5fd043400f10278bd6db5bc0b18c68965fd04340ecac7191d6db5bc083e629615cd043402ebcdc71d4db5bc089eb18575cd043403addc36fd4db5bc07df5a7435dd043404d0c6e10d2db5bc0597be9375dd04340",-111.43482124545454,39.62789544545455)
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
    R=(CU-6.6,CU+1.4,CV-5.6,CV+5.6)  # main west section
    s.box(CU-7.0,CU+8.6,R[2]-0.2,R[3]+0.2,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.8); s.roof_gable(R[0],R[1],R[2],R[3],4.8,7.8,axis='v',over=0.45)
    TAIL=(R[1],CU+8.4,CV-3.4,CV+3.4); s.walls(TAIL[0],TAIL[1],TAIL[2],TAIL[3],0.55,3.5)
    s.roof_gable(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.5,5.7,axis='u',over=0.35)
    s.cyl(CU-2.6,R[3]-0.3,1.95,0.55,4.1,mat='wall',seg=6)  # north segmented bay, enlarged
    s.cone(CU-2.6,R[3]-0.3,2.25,4.1,5.25,seg=6)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.5],1.3,0.55,3.45,'door'); WIN('W',[0.18,0.82],1.15,1.3,3.85)
    WIN('W',[0.18,0.82],1.05,5.05,6.95); WIN('W',[0.5],1.15,4.65,7.05,'door')
    WIN('S',[0.3,0.7],1.05,1.3,3.8); WIN('E',[0.3,0.7],1.0,1.2,3.2,r=TAIL)
    W(((CU-4.05,R[3]+0.85),(CU-1.15,R[3]+0.85)),[0.5],1.55,1.3,3.6)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for t in (0.18,0.5,0.82):
        v=R[2]+t*(R[3]-R[2]); s.walls(R[0]-0.12,R[0]+1.5,v-1.05,v+1.05,4.55,5.85)
        s.roof_gable(R[0]-0.12,R[0]+1.5,v-1.05,v+1.05,5.85,7.05,axis='u',over=0.18)
    PORCH('W',2.0,0.55,3.75,cols=4,span=(0.32,0.68))
    s.rail(((R[0]-1.95,CV-2.1),(R[0]-1.95,CV+2.1)),3.95,4.8,n=11)
    for u,v in ((R[0],R[2]),(R[0],R[3]),(R[1],R[2]),(R[1],R[3])):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0.55,4.8,mat='roof')  # red-brick corner marquetry read
    CHIM(CU-2.2,CV,6.6,8.3,0.62)
    s.band(R[0],R[1],R[2],R[3],4.48,4.82,mat='trim',off=0.12)

    # Stage 5: enlarged dormers, spindled balcony, marquetry arch bands, fan brackets, bay windows
    for t in (0.18,0.5,0.82):
        v=R[2]+t*(R[3]-R[2]); W(((R[0]-0.12,v-1.05),(R[0]-0.12,v+1.05)),[0.5],0.95,4.8,6.35)
        s.box(R[0]-0.2,R[0]-0.04,v-0.68,v+0.68,6.38,6.62,mat='roof')  # red-brick arch band
    s.rail(((R[0]-1.95,CV-2.1),(R[0]-1.95,CV+2.1)),3.95,4.95,n=17)  # spindled balcony
    for v in (CV-3.4,CV+3.4): s.brackets(((R[0]-0.2,v-1.0),(R[0]-0.2,v+1.0)),4.45,n=5)
    W(((CU-4.4,R[3]+1.15),(CU-0.8,R[3]+1.15)),[0.28,0.72],1.0,1.3,3.7)
    s.box(CU-2.68,CU-1.72,CV-0.48,CV+0.48,7.55,7.85,mat='trim')  # corbelled chimney band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8 m, steep ridge 7.8 m, wall dormers full scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
