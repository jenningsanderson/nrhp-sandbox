#!/usr/bin/env python3
"""Whittier School (100006629), 1900 NW 10th St., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute nomination excerpt: 1910 Classical Revival school with 1919/1923 additions, three stories, red brick, cast-stone pediments/cornices/subsills, painted metal mullions/panels and modest first-story auditorium at east end. MATCH: score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 899.5 m2; GERS e650885a-cc13-4f3c-9358-6b83bdae508f v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=45.6 m D=23.0 m at -0.6 deg, footprint fill 0.79. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100006629'; NAME='Whittier School'; GERS='e650885a-cc13-4f3c-9358-6b83bdae508f'
ANG=-0.562; EAVE=13.5; TOTAL=15.0; W=45.598; D=23.009; CU=-1.688; CV=0.283; PX=3.056; PY=1.771; BAYS=11; FLOORS=3
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.54379290,35.47832125)
FOOTPRINTS=[{'gersId':'e650885a-cc13-4f3c-9358-6b83bdae508f','version':2,'outline':[[-97.5439839, 35.4784161], [-97.5440732, 35.4784168], [-97.5440752, 35.4782441], [-97.5439825, 35.4782434], [-97.5439824, 35.478257], [-97.5436338, 35.4782543], [-97.5436343, 35.4782138], [-97.54355, 35.4782131], [-97.5435474, 35.4784306], [-97.5436295, 35.4784312], [-97.5436297, 35.4784134], [-97.5439839, 35.4784161]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c0000003c03d9a1d06258c09fb01fbd3cbd414053286618d26258c0b1edfec23cbd414023a4c920d26258c0a280481a37bd41402ac6f99bd06258c09043691437bd414060668e9bd06258c0a20a7f8637bd414003006ce5ca6258c0f0d5d86f37bd4140f7de84e7ca6258c079bf1b1c36bd4140696ff085c96258c067823c1636bd4140dab4087bc96258c0ed33c2363dbd414003e962d3ca6258c06ab1ca3b3dbd414098a839d4ca6258c0ed7b79a63cbd41403c03d9a1d06258c09fb01fbd3cbd4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.box(X0,X1,Y0,Y1,EAVE-.28,EAVE,mat='roof');s.box(CU-4,CU+4,Y1-1.4,Y1+1.1,0,TOTAL,mat='wall');s.box(X1-W*.18,X1,Y0,Y1,0,5.2,mat='wall')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    s.pyramid(CU,Y1+.1,4.6,1.7,TOTAL-1.1,TOTAL+.4,mat='trim');s.band(X0,X1,Y0,Y1,4.45,4.8,mat='trim',off=.09);s.band(X0,X1,Y0,Y1,8.9,9.25,mat='trim',off=.09);s.win(F,.5,2.3,.2,3.9,'arch');s.steps(F,.5,w=3.8,top=.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5 m/total 15.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
