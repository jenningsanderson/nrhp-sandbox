#!/usr/bin/env python3
"""Spring City School (Off UT 117, Spring City).
Evidence: 2.5-story brick school 1899, rectangular hipped roof, stepped gables side facades + stepped front parapet, pattern-brick door/window/cornice detail, projecting round-arch entrance canopy with balcony above + segmental-arch balcony door, round-arch windows in stepped parapet breaking eave, small bell tower framed by two corbelled patterned chimneys. Photos p.1 viewed (front corner, bell tower).
MATCH: Named 'Old Spring City School', score 112.5, point-in-footprint, 466 m2, margin 75.9; accepted. Trace 23.1x22.4 m; school modelled inset.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="78002691"; NAME='Spring City School'; GERS="3254c9b6-d328-4b8c-b140-f41f7670a05d"
ANG=0; EAVE=8.6; TOTAL=15.0
WALL=[0.74, 0.58, 0.44, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.49372364166668, 39.477735466666665)
FOOTPRINTS=[
 {'gersId': '3254c9b6-d328-4b8c-b140-f41f7670a05d', 'version': 2, 'outline': [[-111.4936945, 39.4776395], [-111.4936378, 39.47764], [-111.4936379, 39.4776449], [-111.4936297, 39.477645], [-111.4936303, 39.4776866], [-111.4936034, 39.4776868], [-111.4936049, 39.4777811], [-111.4936318, 39.4777808], [-111.4936324, 39.4778231], [-111.4936407, 39.477823], [-111.4936408, 39.4778349], [-111.4936972, 39.4778343], [-111.4936973, 39.4778378], [-111.4937811, 39.4778371], [-111.493781, 39.4778336], [-111.4938509, 39.4778329], [-111.4938507, 39.4778194], [-111.4938718, 39.4778192], [-111.4938692, 39.4776515], [-111.4938481, 39.4776517], [-111.4938479, 39.4776381], [-111.4937968, 39.4776386], [-111.4937967, 39.4776352], [-111.4936945, 39.4776361], [-111.4936945, 39.4776395]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000c4edd0b098df5bc08fe3874a23bd434071c4ffc297df5bc077a1b94e23bd43403b246bc397df5bc0f44cd47723bd4340657506a197df5bc0890cab7823bd434024b48aa397df5bc0645ea2d524bd4340710cb73297df5bc08edd4fd724bd43404da9013997df5bc0ce925bee27bd43400051d5a997df5bc00f54d7eb27bd4340be8f59ac97df5bc0fde2ad4e29bd43405f9e29cf97df5bc06823d74d29bd434029fe94cf97df5bc09731aab129bd43401d0824bc98df5bc01ab4a1ac29bd4340e7678fbc98df5bc074e5fdc929bd434082f80a1c9adf5bc062a81ec429bd4340b7989f1b9adf5bc00877c2a629bd43406926ce409bdf5bc0f739e3a029bd4340d466f73f9bdf5bc07a32a42f29bd4340aa5a77989bdf5bc050b3f62d29bd43401ca08f8d9bdf5bc053b131af23bd434045ac0f359bdf5bc07d30dfb023bd4340b1ec38349bdf5bc06b69c93e23bd4340a5b7e45d9adf5bc05327fb4223bd4340db57795d9adf5bc08fb5752623bd4340c4edd0b098df5bc0ca71022e23bd4340c4edd0b098df5bc08fe3874a23bd4340",-111.49372364166668,39.477735466666665)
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
    R=(CU-9.6,CU+9.6,CV-9.2,CV+9.2)
    s.box(R[0]-0.35,R[1]+0.35,R[2]-0.35,R[3]+0.35,0,1.0,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],1.0,8.6); s.roof_hip(R[0],R[1],R[2],R[3],8.6,10.9,5.6,over=0.5)  # hip lowered, parapets/bell tower dominate
    for u in (CU-5.4,CU+5.4): s.walls(u-2.2,u+2.2,R[2]-0.55,R[2]+0.6,1.0,10.3)  # stepped front parapet piers
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],2.2,1.0,4.6,'arch'); WIN('S',[0.5],1.7,5.6,8.5,'arch')
    for t in (0.14,0.3,0.7,0.86):
        WIN('S',[t],1.35,1.9,4.9,'arch'); WIN('S',[t],1.35,5.7,8.55,'arch')
    WIN('S',[0.22,0.78],1.25,8.35,10.15,'arch')
    for side in ('E','W'):
        for t in (0.18,0.38,0.62,0.82):
            WIN(side,[t],1.3,1.9,4.9,'arch'); WIN(side,[t],1.3,5.7,8.55,'arch')
    WIN('N',[0.2,0.4,0.6,0.8],1.3,2.0,5.0,'arch'); WIN('N',[0.2,0.4,0.6,0.8],1.3,5.8,8.5,'arch')
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.box(CU-2.3,CU+2.3,R[2]-2.1,R[2],4.95,5.35,mat='roof')  # entrance canopy = balcony floor
    for u in (CU-2.0,CU+2.0): s.column(u,R[2]-1.85,1.0,4.95,0.16)
    s.rail(((CU-2.25,R[2]-2.05),(CU+2.25,R[2]-2.05)),5.35,6.2,n=11)
    s.walls(CU-1.5,CU+1.5,CV-1.5,CV+1.5,10.4,13.6)  # bell tower, full scale above hip
    s.pyramid(CU,CV,1.95,1.95,13.6,15.0)
    W(((CU-1.5,CV-1.5),(CU+1.5,CV-1.5)),[0.5],1.35,11.0,13.35,'arch')
    CHIM(CU-4.1,CV,9.6,13.4,0.85); CHIM(CU+4.1,CV,9.6,13.4,0.85)
    s.band(R[0],R[1],R[2],R[3],5.22,5.55,mat='trim',off=0.13); s.band(R[0],R[1],R[2],R[3],8.28,8.62,mat='trim',off=0.15)
    s.steps(((CU-2.2,R[2]),(CU+2.2,R[2])),0.5,w=3.0,top=1.0,n=5)

    # Stage 5: stepped front/side parapets, round-arch canopy+balcony, parapet windows, patterned chimneys
    for i,hh in enumerate((9.6,10.15,10.7)):
        for sgn in (-1,1):
            a=CU+sgn*(2.4+i*2.45); b=CU+sgn*(4.85+i*2.45)
            s.box(min(a,b),max(a,b),R[2]-0.55,R[2]+0.35,8.6,hh,mat='wall')  # stepped front parapet
    for side_u in (R[0],R[1]):
        for i,hh in enumerate((9.6,10.15,10.7)):
            for sgn in (-1,1):
                a=CV+sgn*(2.6+i*2.2); b=CV+sgn*(4.8+i*2.2)
                s.box(side_u-0.35,side_u+0.35,min(a,b),max(a,b),8.6,hh,mat='wall')  # stepped side gable parapet
    s.box(CU-2.6,CU+2.6,R[2]-2.5,R[2],5.0,5.42,mat='roof')  # projecting canopy/balcony floor
    s.cyl(CU,R[2],2.5,5.0,5.42,mat='roof',seg=12)  # round canopy front, half embedded in facade
    for u in (CU-2.35,CU+2.35): s.column(u,R[2]-2.25,1.0,5.0,0.19)
    s.rail(((CU-2.55,R[2]-2.45),(CU+2.55,R[2]-2.45)),5.42,6.3,n=13)
    for t in (0.14,0.3,0.7,0.86): WIN('S',[t],1.1,8.35,10.0,'arch')  # parapet windows breaking eave
    for u in (CU-4.1,CU+4.1):
        for hh in (11.2,12.3): s.box(u-0.58,u+0.58,CV-0.58,CV+0.58,hh,hh+0.3,mat='trim')
    s.band(CU-1.5,CU+1.5,CV-1.5,CV+1.5,13.25,13.65,mat='trim',off=0.16)
    W(((CU+1.5,CV-1.5),(CU+1.5,CV+1.5)),[0.5],1.2,11.0,13.35,'arch')
    W(((CU-1.5,CV+1.5),(CU+1.5,CV+1.5)),[0.5],1.2,11.0,13.35,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m 2.5-story, hip top 11.4 m, bell tower 12.6 m from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
