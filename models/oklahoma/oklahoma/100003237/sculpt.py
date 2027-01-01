#!/usr/bin/env python3
"""Slaughter, Dr. W.H., House (100003237), 3101 NE 50th St., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Two-and-half-story Craftsman house over raised basement, about 64x51 ft including porches, low-pitched cross-gabled composition roof, uncut uncoursed brown rubble-stone walls, broad south/east wrap porch with massive posts and solid balustrades, battered corners, brick arches with stone keystones and steel casements. MATCH: score 90.0, margin 69.3 over next coordinator candidate, dist 0.0 m, area 307.5 m2; GERS cd02b500-441e-4ea2-bc5d-d0a9419821be v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=21.4 m D=16.6 m at 179.9 deg, footprint fill 0.83. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100003237'; NAME='Slaughter, Dr. W.H., House'; GERS='cd02b500-441e-4ea2-bc5d-d0a9419821be'
ANG=179.898; EAVE=8.5; TOTAL=11.5; W=21.426; D=16.640; CU=0.706; CV=0.662; PX=1.344; PY=-0.635; BAYS=6; FLOORS=2
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE='stone'
ANCHOR=(-97.45643517,35.52292523)
FOOTPRINTS=[{'gersId':'cd02b500-441e-4ea2-bc5d-d0a9419821be','version':2,'outline':[[-97.4564019, 35.5229943], [-97.4564019, 35.522996], [-97.4564702, 35.5229961], [-97.4564702, 35.5229845], [-97.4565635, 35.5229846], [-97.4565636, 35.5229208], [-97.4565453, 35.5229208], [-97.4565454, 35.5228692], [-97.4564577, 35.5228691], [-97.4564566, 35.5228476], [-97.456421, 35.5228485], [-97.4564215, 35.5228684], [-97.4564057, 35.5228684], [-97.4564058, 35.5228424], [-97.4563225, 35.5228423], [-97.4563222, 35.5229762], [-97.4563647, 35.5229763], [-97.4563639, 35.5229797], [-97.4563647, 35.5229942], [-97.4564019, 35.5229943]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000014000000449550b0355d58c0493f2b7af1c24140449550b0355d58c02bf86d88f1c241404f26c9ce365d58c0c0b74489f1c241404f26c9ce365d58c04fe8f527f1c2414007431d56385d58c0e4a7cc28f1c24140d1a28856385d58c0f7329b11efc241401f29c709385d58c0f7329b11efc24140e988320a385d58c0f80ac160edc2414079605b9a365d58c0634bea5fedc24140c642be95365d58c063658fabecc241404a0d6d00365d58c09f211cb3ecc241403eec8502365d58c0510e0b5aedc2414050cd40c0355d58c0510e0b5aedc241401a2dacc0355d58c0287bf07fecc24140747b4963345d58c093bb197fecc24140155c0762345d58c00ecb55e2f0c2414020634914355d58c0a38a2ce3f0c24140cd64ee10355d58c067fcb1fff0c2414020634914355d58c0b47f5479f1c24140449550b0355d58c0493f2b7af1c24140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=.35);s.box(CU-2.6,CU+2.6,Y1-2,Y1+.5,EAVE-1.2,TOTAL-.8,mat='wall');s.roof_gable(CU-2.6,CU+2.6,Y1-2,Y1+.5,TOTAL-.8,TOTAL,axis='v',over=.25);s.box(X0,X1,Y1,Y1+2.6,3.55,3.9,mat='roof');s.box(X1,X1+2.4,Y0,Y1,3.55,3.9,mat='roof')
    grid(F,6,2,EAVE);grid(Bk,5,2,EAVE);grid(Lf,4,2,EAVE);grid(Rt,4,2,EAVE);s.win(F,.5,1.4,.2,3.0,'door')
    [s.box(X0+W*i/6-.32,X0+W*i/6+.32,Y1+2.25,Y1+2.65,0,3.55,mat='wall') for i in range(7)];s.box(X0,X1,Y1+2.45,Y1+2.7,.45,1.15,mat='wall');s.chimney(CU-W*.28,CV,EAVE,TOTAL+.5,.85,mat='accent');s.steps(F,.5,w=2.8,top=.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 11.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
