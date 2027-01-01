#!/usr/bin/env python3
"""Hopewell Baptist Church (02001018), 5801 NW 178th St., Edmond. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. 1951 twelve-sided Organic church rising 80 ft to a decorative spire, composition-shingle conical roof, twelve exposed trusses, triangular crown skylight, slender steel-rod spire, angled fieldstone entry, corrugated-aluminum wainscot and continuous window band. MATCH: score 39.1, margin 26.0 over next coordinator candidate, dist 0.9 m, area 353.4 m2; GERS 330ee956-aa1d-4f80-b579-c7378585c857 v3; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=22.5 m D=17.9 m at 63.4 deg, footprint fill 0.84. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='02001018'; NAME='Hopewell Baptist Church'; GERS='330ee956-aa1d-4f80-b579-c7378585c857'
ANG=63.407; EAVE=4.5; TOTAL=24.4; W=22.486; D=17.863; CU=0.115; CV=-1.379; PX=-7.396; PY=-1.471; BAYS=12; FLOORS=1
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.25, 0.42, 0.52, 1]; TEXTURE='stone'
ANCHOR=(-97.62046727,35.65330295)
FOOTPRINTS=[{'gersId':'330ee956-aa1d-4f80-b579-c7378585c857','version':3,'outline':[[-97.6204755, 35.6532417], [-97.6205001, 35.6532015], [-97.6204195, 35.653169], [-97.6203062, 35.6533542], [-97.620461, 35.6534168], [-97.6204872, 35.6533739], [-97.6205131, 35.6533843], [-97.6205756, 35.6532822], [-97.6204755, 35.6532417]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000081edfdeb56758c015f18c6c9dd341408b2a0d46b66758c05d19541b9cd341403e93fdf3b46758c069e1b20a9bd3414063a0c618b36758c025da441ca1d3414062dc0da2b56758c018546529a3d341408be5f10fb66758c0ad4786c1a1d3414055cf937cb66758c0241cc418a2d3414084acb882b76758c08b074ac09ed34140081edfdeb56758c015f18c6c9dd34140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,h0,h1,w=1.0,kind='rect'):
        for i in range(n):s.win(seg,(i+.5)/n,w,h0,h1,kind)
    def grid(seg,n,fl,top):
        rows=max(1,min(fl,16));fh=top/max(fl,1)
        for j in range(rows):
            h0=.65+j*fh*(fl/rows);h1=min(top-.45,h0+max(1.15,fh*.58))
            for i in range(n):
                if seg is F and j==0 and i==n//2:continue
                s.win(seg,(i+.5)/n,1.05,h0,h1)
    def door(seg):s.win(seg,.5,1.55,.2,3.15,'door')
    # Stage 1: footprint-rooted massing/roof
    s.cyl(CU,CV,min(W,D)*.46,0,EAVE,mat='wall',seg=12);s.cone(CU,CV,min(W,D)*.50,EAVE,19.5,mat='roof',seg=12);s.column(CU,CV,19.5,TOTAL,.16,mat='trim');s.cone(CU,CV,.75,TOTAL-2.2,TOTAL,mat='accent',seg=8)
    row(F,9,1.5,4.2,1.35);row(Bk,9,1.5,4.2,1.35);row(Lf,7,1.5,4.2,1.25);row(Rt,7,1.5,4.2,1.25);door(F)
    s.box(CU-2.2,CU+2.2,Y1-1,Y1+2.2,0,4.8,mat='trim');s.roof_shed_v(CU-2.5,CU+2.5,Y1-1,Y1+2.4,5.4,4.7,over=.2);s.band(X0,X1,Y0,Y1,.0,1.25,mat='trim',off=.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5 m/total 24.4 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
