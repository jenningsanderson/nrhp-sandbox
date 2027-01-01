#!/usr/bin/env python3
"""Wilson Mail Pouch Barn (12621 Charleston Road, Leon).
Evidence: Large mid-20th-century gambrel-roof barn, cinderblock ground floor painted white, vertical wood-plank upper walls painted red except black southeast sign side, standing-seam metal roof, hay hood on northwest side, eight 2/2 windows on each NE and SW cinderblock side, two on SE, sliding doors NW and SE plus hinged door south, attached front-gable cinderblock shed with porch on SW side, metal grain silo on NE side. SE wood gable entirely the Chew Mail Pouch Tobacco sign (black ground, yellow MAIL POUCH TOBACCO, white CHEW / TREAT YOURSELF TO THE BEST; lettering abstracted as bands, not modelled). NPS Text/Photos not digitized (placeholder PNG returned); WV SHPO substitute nomination form read, 1989 sign photo and photo log viewed.
MATCH: Score 90.0, point-in-footprint, dist 0.0 m, area 308.1 m2, 25.6x12.0 m NW-SE plan exactly matching SE sign gable / NW hay-hood orientation. Accepted; attached shed/silo modelled just outside footprint trace as documented.
Frame u at -37.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held pending independent judge."""
import math, sys
from pathlib import Path
REF="100012516"; NAME='Wilson Mail Pouch Barn'; GERS="aa9eeb3c-7dc7-488e-9fb2-eb23a1bc08c9"
ANG=-37.2; EAVE=5.5; TOTAL=9.6
WALL=[0.62, 0.22, 0.16, 1]; ROOF=[0.72, 0.74, 0.72, 1]; ACCENT=[0.05, 0.05, 0.05, 1]; TEXTURE="clapboard"
ANCHOR=(-82.013214475, 38.78570875)
FOOTPRINTS=[
 {'gersId': 'aa9eeb3c-7dc7-488e-9fb2-eb23a1bc08c9', 'version': 4, 'outline': [[-82.0133742, 38.785736], [-82.0131389, 38.7855958], [-82.0130548, 38.7856815], [-82.01329, 38.7858217], [-82.0133742, 38.785736]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000000de7751fdb8054c01aa54bff926443408c738a44d78054c0ff6f36678e64434093c3cce3d58054c03fc91d369164434049d74cbed98054c05afe32ce956443400de7751fdb8054c01aa54bff92644340",-82.013214475,38.78570875)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m panels: bay rhythm, no single-quad mis-sort
def _W(s):
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    return W

def massing(s):
    s.walls(-12.8,12.8,-6.0,6.0,0,3.4,mat='trim')  # white-painted cinderblock ground floor
    s.walls(-12.8,12.8,-6.0,6.0,3.4,5.5,sides='NSW')  # red upper walls; SE end is black sign gable
    prof=[(-6.35,5.5),(-4.4,8.15),(0,9.6),(4.4,8.15),(6.35,5.5)]  # steep lower gambrel slope
    for i in range(4):
        for j in range(8):
            a=-13.05+26.1*j/8; b=-13.05+26.1*(j+1)/8
            s.B.roof_quad('roof',(s.T(a,prof[i][0]),prof[i][1]),(s.T(b,prof[i][0]),prof[i][1]),(s.T(b,prof[i+1][0]),prof[i+1][1]),(s.T(a,prof[i+1][0]),prof[i+1][1]))
    # Gable ends as horizontal strips (clean black sign field, no fan shards)
    profw=[(6.0,3.4),(6.0,5.5),(4.4,8.15),(0.01,9.6)]
    def halfw(h):
        for (w0,h0),(w1,h1) in zip(profw,profw[1:]):
            if h<=h1: return w0+(w1-w0)*(h-h0)/(h1-h0)
        return 0.01
    for (u,mat) in [(13.02,'accent'),(-12.88,'wall')]:  # SE black sign gable; NW red gable
        h=3.4
        while h<9.59:
            h1=min(9.6,h+0.55); w0,w1=halfw(h),halfw(h1)
            s.B.g.quad(mat,P(s.T(u,-w0),h),P(s.T(u,w0),h),P(s.T(u,w1),h1),P(s.T(u,-w1),h1))
            h=h1
    # Front-gable cinderblock shed on SW side, gable facing SW, with porch
    s.walls(5.5,10.0,-9.3,-6.0,0,2.7,mat='trim')
    s.roof_gable(5.5,10.0,-9.3,-6.0,2.7,4.0,axis='v',over=0.25,gable='trim')
    s.box(5.7,9.8,-10.35,-9.25,2.3,2.5,mat='roof')  # shed porch roof
    for u in (6.0,7.75,9.5): s.column(u,-10.15,0,2.3,r=0.09)
    # Dark metal silo tight against NE side near NW end (Photos 2/3), banded, flat cap
    s.cyl(-10.6,7.35,1.65,0,7.3,mat='accent',seg=16)
    for h in (1.8,3.6,5.4): s.cyl(-10.6,7.35,1.69,h,h+0.09,mat='roof',seg=16)
    s.cyl(-10.6,7.35,1.72,7.3,7.52,mat='accent',seg=16)
    s.cone(-10.6,7.35,1.72,7.52,7.85,mat='accent',seg=16)  # shallow domed cap, no cream cone
    s.box(-14.15,-12.75,-1.3,1.3,6.2,7.6,mat='wall')  # enlarged NW hay hood
    s.roof_gable(-14.15,-12.75,-1.3,1.3,7.6,8.35,axis='u',over=0.15)


def openings(s):
    W=_W(s)
    NE=((-12.8,6.0),(12.8,6.0)); SW=((12.8,-6.0),(-12.8,-6.0))
    SE=((12.8,-6.0),(12.8,6.0)); NW=((-12.8,6.0),(-12.8,-6.0))
    bays8=[(i+0.5)/8 for i in range(8)]
    W(NE,bays8,0.95,1.0,2.8); W(SW,bays8,0.95,1.0,2.8)  # eight 2/2 windows each long side (shed/silo occlude in place)
    W(SE,[0.5],3.7,0.15,3.45); W(SE,[0.16,0.84],0.9,1.0,2.8)  # SE sliding door + two windows
    W(NW,[0.5],3.7,0.15,3.45)  # NW sliding door (undocumented gable windows dropped, stage-5)
    W(NW,[0.5],2.6,5.6,8.2)  # large NW loft opening (Photo 4)
    W(((5.5,-9.3),(10.0,-9.3)),[0.5],1.05,0.1,2.3,'door')
    W(((5.5,-9.3),(10.0,-9.3)),[0.18,0.82],0.8,1.0,2.1)  # shed door/windows


_FONT={
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 'B':["11110","10001","10001","11110","10001","10001","11110"],
 'C':["01110","10001","10000","10000","10000","10001","01110"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'F':["11111","10000","10000","11110","10000","10000","10000"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'I':["01110","00100","00100","00100","00100","00100","01110"],
 'L':["10000","10000","10000","10000","10000","10000","11111"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'R':["11110","10001","10001","11110","10100","10010","10001"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 'T':["11111","00100","00100","00100","00100","00100","00100"],
 'U':["10001","10001","10001","10001","10001","10001","01110"],
 'W':["10001","10001","10001","10101","10101","11011","10001"],
 'Y':["10001","10001","01010","00100","00100","00100","00100"],
 ' ':["00000"]*7}
def _sign_line(s,text,h_top,cell,mat):
    # Block lettering on black SE gable (u=12.9 face), left-to-right = -v to +v
    adv=6*cell; v0=-adv*len(text)/2
    for k,ch in enumerate(text):
        glyph=_FONT[ch]
        for r,row in enumerate(glyph):
            c=0
            while c<5:
                if row[c]=='1':
                    c0=c
                    while c<5 and row[c]=='1': c+=1
                    s.box(13.06,13.2,v0+k*adv+c0*cell,v0+k*adv+c*cell,
                          h_top-(r+1)*cell,h_top-r*cell,mat=mat)
                else: c+=1
def materials(s):
    s.band(-12.8,12.8,-6.0,6.0,3.28,3.52,mat='trim',off=0.07)  # cinderblock/wood junction
    # Chew Mail Pouch Tobacco sign, legible block lettering on clean black field:
    # white (roof gray) CHEW / TREAT line, larger cream-yellow MAIL POUCH TOBACCO
    _sign_line(s,"CHEW",9.25,0.11,'roof')
    _sign_line(s,"MAIL",8.45,0.17,'trim')
    _sign_line(s,"POUCH",7.15,0.17,'trim')
    _sign_line(s,"TOBACCO",5.9,0.15,'trim')
    _sign_line(s,"TREAT YOURSELF TO THE BEST",4.65,0.055,'roof')
    s.brackets(((-12.8,6.0),(12.8,6.0)),5.5,n=14); s.brackets(((12.8,-6.0),(-12.8,-6.0)),5.5,n=14)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5 m / total 9.6 m (stage-5 steepened gambrel, shrunk red band) gambrel from photo proportion (cinderblock story + loft + gambrel); Overture height 5.14 m near eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
