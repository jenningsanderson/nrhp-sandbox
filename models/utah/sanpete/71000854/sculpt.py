#!/usr/bin/env python3
"""Manti Temple (N edge of Manti, on U.S. 89, Manti).
Evidence: Manti Temple: oolite limestone temple on hill, twin towers each end (east pair taller with bell-shaped/Victorian roofs, west pair), steep gabled central block, tall arched windows in tiers, corner turrets/buttresses, entrance stairs, annex west/north. Photos p.1 viewed (east front, dominating tower). Signature towers modelled full scale.
MATCH: Named 'Manti Utah Temple', score 110.7, point-in-footprint, 3173 m2, margin 96; accepted. Trace 65x81.5 m includes annex/terraces; temple block modelled inset at documented massing, annex low wing only.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="71000854"; NAME='Manti Temple'; GERS="496fa696-1b85-4a04-b8a1-46a8f9eb3032"
ANG=0; EAVE=17.0; TOTAL=44.0
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-111.63392440465117, 39.27307448139535)
FOOTPRINTS=[
 {'gersId': '496fa696-1b85-4a04-b8a1-46a8f9eb3032', 'version': 2, 'outline': [[-111.6334985, 39.2733033], [-111.6335045, 39.2733744], [-111.6336536, 39.2733726], [-111.6336549, 39.2734585], [-111.6337039, 39.2734588], [-111.6337085, 39.2735222], [-111.6338329, 39.2735231], [-111.6338311, 39.2734579], [-111.6338704, 39.2734559], [-111.6338614, 39.2733203], [-111.6339463, 39.2733187], [-111.6339416, 39.273186], [-111.6340263, 39.2731853], [-111.6340237, 39.2731457], [-111.6340459, 39.273145], [-111.6340436, 39.2730832], [-111.6339076, 39.273085], [-111.6339078, 39.2730335], [-111.6341247, 39.2730311], [-111.6341238, 39.2730083], [-111.6341853, 39.2730073], [-111.6342036, 39.2730003], [-111.6342134, 39.2729843], [-111.6342085, 39.2729693], [-111.6341973, 39.2729611], [-111.6341931, 39.2729545], [-111.6342536, 39.2729528], [-111.634253, 39.2728734], [-111.6341925, 39.2728744], [-111.6342059, 39.272866], [-111.6342086, 39.2728478], [-111.6342022, 39.2728313], [-111.6341855, 39.2728219], [-111.634129, 39.2728226], [-111.6341282, 39.2727955], [-111.6336547, 39.2727861], [-111.633653, 39.2728121], [-111.6335711, 39.2728095], [-111.6335581, 39.2728088], [-111.6335224, 39.2728138], [-111.6335131, 39.2730053], [-111.6335578, 39.2730051], [-111.6335485, 39.2731307], [-111.6334985, 39.2733033]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002c0000002ae44a3d8be85bc0c7b13f9afba243409b5775568be85bc025c8adeefda24340883fd4c78de85bc0ae4f94dffda24340cf1c48cd8de85bc0172829b000a343404076cd9a8ee85bc0d666adb200a343409fac18ae8ee85bc070dd83c602a343403f28deb790e85bc0ab9910ce02a34340036c51b090e85bc09aaa20ab00a34340c279275591e85bc0fab2599a00a3434098cc672f91e85bc09deada28fca24340e57a809392e85bc04ff16e1bfca24340bbe4c97f92e85bc0cfdc43c2f7a2434073d30be393e85bc0bd9f64bcf7a24340e41824d893e85bc082453470f6a243406d2a413594e85bc07008556af6a243403d8f9b2b94e85bc0248bea63f4a24340e5ab2ef191e85bc09b030473f4a243407a6b05f291e85bc0309b00c3f2a243407e05c47f95e85bc03ca5deaef2a2434060a7fd7b95e85bc0ae049ceff1a24340a7c6f07d96e85bc0de8838e7f1a243405a40b2ca96e85bc02b2680acf1a24340d6ebccf396e85bc025694826f1a2434018963fdf96e85bc0f02774a8f0a2434089ad45b096e85bc044caaa63f0a2434054f6a79e96e85bc0e4654d2cf0a24340b257699c97e85bc002ad0a1ef0a24340f418e59997e85bc06379fc83eda2434095b7239c96e85bc033f55f8ceda2434089db57d496e85bc05d18e945eda24340e2f5aadf96e85bc08de43cadeca243404803d3c496e85bc09f69d322eca243403c86c77e96e85bc0f810f9d3eba243407e1ccd9195e85bc00a4ed8d9eba243402b1e728e95e85bc07c7f83f6eaa243403a5d71cc8de85bc0d526a9a7eaa24340c90050c58de85bc0ffb9c381eba24340358ccc6d8ce85bc0e144f46beba243406be745378ce85bc0cf071566eba24340245289a18be85bc0e1720690eba243409b85877a8be85bc03d9171d6f1a243400cc803368ce85bc01312c4d4f1a2434083fb010f8ce85bc04d0460f2f5a243402ae44a3d8be85bc0c7b13f9afba24340",-111.63392440465117,39.27307448139535)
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
    R=(CU-11.0,CU+11.0,CV-24.0,CV+24.0)  # central temple block, long axis N-S
    s.box(R[0]-1.2,R[1]+1.2,R[2]-1.2,R[3]+1.2,0,1.6,mat='trim')  # terrace plinth
    s.walls(R[0],R[1],R[2],R[3],1.6,17.0)
    s.roof_gable(R[0],R[1],R[2],R[3],17.0,25.0,axis='v',over=0.7)  # steepened central gable
    for u,v,hh,top in ((R[0]+2.5,R[3]-2.5,33.0,44.0),(R[1]-2.5,R[3]-2.5,33.0,44.0),
                       (R[0]+2.5,R[2]+2.5,24.0,32.0),(R[1]-2.5,R[2]+2.5,24.0,32.0)):  # east (north) pair dominant
        s.walls(u-2.6,u+2.6,v-2.6,v+2.6,1.6,hh)  # four corner towers, east (north) pair taller
        s.B.mansard_rect(u-2.9,u+2.9,v-2.9,v+2.9,hh,top-2.2,1.7,mat='roof',bell=True)
        s.cone(u,v,1.15,top-2.4,top,seg=8)
    ANN=(R[0]-9.0,R[0],CV-12.0,CV+8.0); s.walls(ANN[0],ANN[1],ANN[2],ANN[3],1.6,7.5)
    s.box(ANN[0]-0.3,ANN[1]+0.3,ANN[2]-0.3,ANN[3]+0.3,7.5,7.9,mat='roof')
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    for side in ('E','W'):
        for i in range(7):
            t=0.14+i*0.12; WIN(side,[t],1.7,3.2,8.6,'arch'); WIN(side,[t],1.7,10.2,15.4,'arch')
    WIN('N',[0.5],2.6,1.6,6.4,'door'); WIN('N',[0.5],2.0,8.2,14.6,'arch'); WIN('N',[0.5],1.5,17.6,21.6,'arch')
    WIN('S',[0.5],2.2,1.6,6.0,'door'); WIN('S',[0.5],1.8,8.2,14.0,'arch')
    for u,v in ((R[0]+2.5,R[3]-2.5),(R[1]-2.5,R[3]-2.5)):
        W(((u-2.6,v+2.6),(u+2.6,v+2.6)),[0.5],1.35,19.5,26.8,'arch')
        W(((u-2.6,v+2.6),(u+2.6,v+2.6)),[0.5],1.1,7.0,12.6,'arch')
    WIN('W',[0.25,0.5,0.75],1.5,2.8,6.2,r=ANN)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for h in (9.2,16.4): s.band(R[0],R[1],R[2],R[3],h,h+0.65,mat='trim',off=0.22)
    for i in range(8):  # buttress piers along long sides
        v=R[2]+4.0+i*5.7; s.box(R[1],R[1]+0.85,v-0.55,v+0.55,1.6,16.6,mat='wall'); s.box(R[0]-0.85,R[0],v-0.55,v+0.55,1.6,16.6,mat='wall')
    s.steps(((CU-3.4,R[3]),(CU+3.4,R[3])),0.5,w=5.2,top=1.6,n=6)
    s.cyl(R[0]+2.5,R[3]-2.5,0.3,37.6,38.8,mat='trim',seg=8); s.cyl(R[1]-2.5,R[3]-2.5,0.3,37.6,38.8,mat='trim',seg=8)

    # Stage 5: east tower tiers/bell caps, corner turrets, stepped buttresses, entrance stairs, annex
    for u,v in ((R[0]+2.5,R[3]-2.5),(R[1]-2.5,R[3]-2.5)):
        for hh in (12.0,20.0,28.0,32.6):
            s.band(u-2.6,u+2.6,v-2.6,v+2.6,hh,hh+0.7,mat='trim',off=0.28)  # tower tier bands
        W(((u-2.6,v+2.6),(u+2.6,v+2.6)),[0.5],1.35,21.5,30.5,'arch')
        s.cyl(u,v,0.32,43.6,45.2,mat='trim',seg=8)  # finial
    for u,v in ((R[0]+0.4,R[3]-0.4),(R[1]-0.4,R[3]-0.4),(R[0]+0.4,R[2]+0.4),(R[1]-0.4,R[2]+0.4)):
        s.cyl(u,v,1.05,1.6,19.5,mat='wall',seg=8)  # corner turrets
        s.cone(u,v,1.35,19.5,22.6,seg=8)
    for i in range(8):
        v=R[2]+4.0+i*5.7
        for sgn,uu in ((1,R[1]),(-1,R[0])):
            s.box(min(uu,uu+sgn*1.35),max(uu,uu+sgn*1.35),v-0.7,v+0.7,1.6,6.5,mat='wall')  # stepped buttress base
            s.box(min(uu,uu+sgn*1.05),max(uu,uu+sgn*1.05),v-0.62,v+0.62,6.5,11.5,mat='wall')
    s.steps(((CU-4.2,R[3]+0.8),(CU+4.2,R[3]+0.8)),0.5,w=6.4,top=1.6,n=7)  # broad entrance stairs
    for u in (CU-5.2,CU+5.2): s.box(u-0.7,u+0.7,R[3],R[3]+3.4,0,3.2,mat='wall')  # stair cheek walls
    s.band(ANN[0],ANN[1],ANN[2],ANN[3],6.9,7.55,mat='trim',off=0.2)
    WIN('N',[0.3,0.7],1.6,2.8,6.2,'arch',r=ANN); WIN('S',[0.5],1.8,1.6,5.6,'door',r=ANN)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 17 m, east towers to 34 m (temple ~100+ ft towers) scaled from photo vs 81 m trace length; Overture ML height 10 m disregarded.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
