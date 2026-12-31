#!/usr/bin/env python3
"""Old Winters Ranch/Winters Mansion (74001150), N of Carson City, Carson City.
Evidence read/viewed: Winters Mansion 3-story Carpenter Gothic 18 rooms light green dark red trim, Gothic windows, 15ft window east+west, three windows north+south, full veranda turned posts scrollwork, brick ground floor stucco off-white, ground porch. Photo1 steep gable tall Gothic window, full veranda.
MATCH: Top 6552efda score90 point-in area328m2 21x15.6 accepted.
Frame: u at 66deg from east, u -10.5..10.5m, v -7.8..7.8m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.82269252500001, 39.311762), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix applied, held pending independent re-judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="74001150"; NAME='Old Winters Ranch/Winters Mansion'; GERS="6552efda-cb96-4058-a86c-e335c90ff856"
ANG=66; EAVE=8.2; TOTAL=12.4
U0,U1,V0,V1=-10.5,10.5,-7.8,7.8
WALL=[0.72, 0.78, 0.68, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.48, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-119.82269252500001,39.311762)
FOOTPRINTS=[
 {'gersId': '6552efda-cb96-4058-a86c-e335c90ff856', 'version': 2, 'outline': [[-119.8226592, 39.311647], [-119.8225604, 39.31182], [-119.8227259, 39.311877], [-119.8228246, 39.311704], [-119.8226592, 39.311647]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003af0c572a6f45dc0c172840ce4a74340053f60d4a4f45dc08e1ebfb7e9a743409e84888aa7f45dc0f3afe595eba7434009d68228a9f45dc02504abeae5a743403af0c572a6f45dc0c172840ce4a74340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Front cross gable with 15ft Gothic window, wrap veranda turned posts/scroll brackets/rails all sides.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.55)
    s.walls(-3.2,3.2,3,V1+.9,0,8.6); s.roof_gable(-3.2,3.2,3,V1+.9,8.6,12.6,axis='v',over=.45)  # front cross gable
    W((-3.2,V1+.9),(3.2,V1+.9),[.5],1.7,3.6,8.2,'gothic')  # 15ft Gothic window in cross gable
    s.band(U0,U1,V0,V1,0,3.0,mat='trim',off=.05)  # stucco/brick ground floor
    s.box(U0-1.8,U1+1.8,V1,V1+1.9,0,.7,mat='trim'); s.box(U0-1.8,U0,V0,V1,0,.7,mat='trim'); s.box(U1,U1+1.8,V0,V1,0,.7,mat='trim')
    s.roof_shed_v(U0-1.8,U1+1.8,V1-.2,V1+2.2,3.9,3.5,over=.2)
    s.roof_shed_u(U0-2,U0+.2,V0,V1,3.5,3.9,over=.2); s.roof_shed_u(U1-.2,U1+2,V0,V1,3.9,3.5,over=.2)  # wrap veranda
    for u in (-11.5,-7,-3.5,3.5,7,11.5): s.column(u,V1+1.7,.7,3.5,.1)  # turned posts (slim)
    for v in (-6,-2,2,6): s.column(U0-1.6,v,.7,3.5,.1); s.column(U1+1.6,v,.7,3.5,.1)
    s.brackets(((U0-1.7,V1+1.8),(U1+1.7,V1+1.8)),3.5,n=14)  # scrollwork brackets
    s.rail(((U0-1.7,V1+1.8),(U1+1.7,V1+1.8)),.7,1.6,n=26)
    s.rail(((U0-1.7,V0),(U0-1.7,V1+1.8)),.7,1.6,n=16); s.rail(((U1+1.7,V1+1.8),(U1+1.7,V0)),.7,1.6,n=16)
    for t in (.14,.86):
        W(F[0],F[1],[t],1.15,1.4,3.4,'gothic'); W(F[0],F[1],[t],1.1,4.6,6.9,'gothic')
        W(Bk[0],Bk[1],[t],1.1,1.4,3.4,'gothic'); W(Bk[0],Bk[1],[t],1.1,4.6,6.9,'gothic')
    W(Bk[0],Bk[1],[.5],1.6,2.2,7.2,'gothic'); W(F[0],F[1],[.34],1.25,.7,3.3,'door')
    for seg in (Lf,Rt):
        W(seg[0],seg[1],[.5],1.6,2.2,7.2,'gothic'); W(seg[0],seg[1],[.16,.84],1.0,4.6,6.9,'gothic')
    s.chimney(-7,0,9.5,13.2,.8,mat='accent'); s.chimney(7,0,9.5,13.2,.8,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.2m/total 12.4m from nomination form, photo proportion and Overture height 6.747936725616455.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3, 3, 3.5, 3.5],"stage":5}))
if __name__=="__main__":
    main()
