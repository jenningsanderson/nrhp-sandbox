#!/usr/bin/env python3
"""Kivlehen House (08001150), 525 N. Jackson St., Edmond. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Two-and-half-story Colonial Revival clapboard house about 36x45 ft including porch, cross-gable asphalt roof, center front cross gable, gabled dormers, full-facade porch under dropped hip roof, square columns, round-arch porch entry, oriel and paired/triple 1/1 windows. MATCH: score 90.0, margin 60.0 over next coordinator candidate, dist 0.0 m, area 127.7 m2; GERS 08760db4-fcf4-40b4-909c-1f2ff0d30b54 v4; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=13.9 m D=8.9 m at -95.7 deg, footprint fill 1.00. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='08001150'; NAME='Kivlehen House'; GERS='08760db4-fcf4-40b4-909c-1f2ff0d30b54'
ANG=-95.726; EAVE=7.2; TOTAL=10.2; W=13.876; D=8.853; CU=-0.000; CV=0.002; PX=-2.206; PY=3.471; BAYS=5; FLOORS=2
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.31, 0.32, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE='clapboard'
ANCHOR=(-97.47744472,35.65934135)
FOOTPRINTS=[{'gersId':'08760db4-fcf4-40b4-909c-1f2ff0d30b54','version':4,'outline':[[-97.4775022, 35.6592817], [-97.4774029, 35.6592737], [-97.4773872, 35.659401], [-97.4774866, 35.659409], [-97.4775022, 35.6592817]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000283163658f5e58c0f72cbe5763d44140ffa0e4c48d5e58c0744ea21463d44140dbe10a838d5e58c090f9804067d44140cfd1f4238f5e58c012d89c8367d44140283163658f5e58c0f72cbe5763d44140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=.35);s.box(CU-2.4,CU+2.4,Y1-2.2,Y1+.4,EAVE-1.4,TOTAL-1.0,mat='wall');s.roof_gable(CU-2.4,CU+2.4,Y1-2.2,Y1+.4,TOTAL-1.0,TOTAL,axis='v',over=.25);s.box(X0,X1,Y1,Y1+2.4,3.35,3.65,mat='roof')
    grid(F,5,2,EAVE);grid(Bk,4,2,EAVE);grid(Lf,3,2,EAVE);grid(Rt,3,2,EAVE);s.win(F,.5,1.25,.2,2.75,'door');s.win(F,.5,1.0,EAVE+.2,TOTAL-1.5,'arch')
    [s.column(X0+W*i/5,Y1+2.25,0,3.35,.14) for i in range(6)];s.dormer(CU-W*.28,Y1-.6,'N',EAVE-.4,1.15,1.35,1.5);s.dormer(CU+W*.28,Y1-.6,'N',EAVE-.4,1.15,1.35,1.5);s.chimney(CU+W*.25,CV,EAVE,TOTAL+.5,.75);s.steps(F,.5,w=2.4,top=.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2 m/total 10.2 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
