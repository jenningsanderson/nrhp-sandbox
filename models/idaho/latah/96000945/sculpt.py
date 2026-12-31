#!/usr/bin/env python3
"""Kappa Sigma Fraternity, Gamma Theta Chapter (96000945), 918 Blake St., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Two-and-one-half-story Neoclassical red-brick house facing west, full-facade porch six plain wooden Doric columns painted white, roof-line balustrade, five pedimented dormers on moderately pitched side-gabled roof, massed box plan, symmetrical seven-rank facade: three tall windows flank center door, seven windows across second floor, blind brick arches/keystones over ground windows (plain flat sash), ground casements sixteen panes, second double-hung six-pane with three-part windows center and flanking, dormer casements with arched transoms, paneled door sidelights, rear plainer sash and two dormers, brick quoins, stepped brick chimneys north/south ends. Photos front west face, looking north, back, side.
MATCH: Named Kappa Sigma footprint 19.9x24.9m, 7.0m from point, west facade/porch side matches; Kappa Delta candidate rejected by name. Candidate 920d18a3-2ba0-49d6-b3b8-fa92118c83d0 v2 score33.0 dist7.0m area466.5m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-117.00799075, 46.72633323], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000945"; NAME="Kappa Sigma Fraternity, Gamma Theta Chapter"; GERS="920d18a3-2ba0-49d6-b3b8-fa92118c83d0"
ANG=0; EAVE=8.0; TOTAL=11.2
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.00799075,46.72633323)
FOOTPRINTS=[{'gersId': '920d18a3-2ba0-49d6-b3b8-fa92118c83d0', 'version': 2, 'outline': [[-117.0078356, 46.7264659], [-117.0080693, 46.7264656], [-117.0080692, 46.7264241], [-117.0080958, 46.7264241], [-117.0080955, 46.7262737], [-117.0080637, 46.7262738], [-117.0080636, 46.7262403], [-117.0078898, 46.7262405], [-117.0078899, 46.7262621], [-117.0078351, 46.7262622], [-117.0078356, 46.7264659]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000a76fe36080405dc06114a9d5fc5c474081e6183584405dc0a2d524d3fc5c4740b686ad3484405dc05c430477fb5c47400a0f3fa484405dc05c430477fb5c4740aaeffca284405dc0f3b85e89f65c474039f29b1d84405dc08878358af65c47406f92301d84405dc0c4c43071f55c4740353e384481405dc0ee43de72f55c4740ff9da34481405dc082e90f28f65c4740b290ca5e80405dc017a9e628f65c4740a76fe36080405dc06114a9d5fc5c4740",-117.00799075,46.72633323)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(p[0] for p in _uv); U1=max(p[0] for p in _uv); V0=min(p[1] for p in _uv); V1=max(p[1] for p in _uv)
def win_u(s,v,fs,w,h0,h1,a=None,b=None):
    a=U0 if a is None else a; b=U1 if b is None else b
    for f in fs: s.win(((a,v),(b,v)),f,w,h0,h1)
def win_v(s,u,fs,w,h0,h1,a=None,b=None):
    a=V0 if a is None else a; b=V1 if b is None else b
    for f in fs: s.win(((u,a),(u,b)),f,w,h0,h1)
def gambrel(s,u0,u1,v0,v1,eave,mid,ridge):
    vm=(v0+v1)/2; inset=(v1-v0)*0.22
    for (va,ha,vb,hb) in [(v0-0.35,eave,v0+inset,mid),(v1+0.35,eave,v1-inset,mid),(v0+inset,mid,vm,ridge),(v1-inset,mid,vm,ridge)]:
        s.B.roof_quad("roof",(s.T(u0-0.35,va),ha),(s.T(u1+0.35,va),ha),(s.T(u1+0.35,vb),hb),(s.T(u0-0.35,vb),hb))
    for u in (u0,u1):
        s.B.g.triangle("wall",P(s.T(u,v0),eave),P(s.T(u,v0+inset),mid),P(s.T(u,vm),ridge))
        s.B.g.triangle("wall",P(s.T(u,v1),eave),P(s.T(u,vm),ridge),P(s.T(u,v1-inset),mid))
def massing(s):
    s.walls(U0+2.4,U1,V0+0.5,V1-0.5,0,8.0)
    s.roof_gable(U0+2.4,U1,V0+0.5,V1-0.5,8.0,11.0,axis='v',over=0.45)
def openings(s):
    win_v(s,U0+2.4,[.10,.24,.38,.62,.76,.90],1.25,1.1,4.2,a=V0+0.5,b=V1-0.5)
    win_v(s,U0+2.4,[.08,.22,.36,.50,.64,.78,.92],1.1,4.9,7.5,a=V0+0.5,b=V1-0.5)
    win_v(s,U1,[.18,.38,.62,.82],1.1,1.2,3.9,a=V0+0.5,b=V1-0.5)
    win_v(s,U1,[.18,.38,.50,.62,.82],1.1,4.9,7.5,a=V0+0.5,b=V1-0.5)
    win_u(s,V0+0.5,[.45,.72],1.05,1.3,3.8,a=U0+2.4,b=U1)
    win_u(s,V1-0.5,[.45,.72],1.05,1.3,3.8,a=U0+2.4,b=U1)
    s.win(((U0+2.4,(V0+V1)/2-1.1),(U0+2.4,(V0+V1)/2+1.1)),0.5,1.6,0.3,3.6,'door')
def details(s):
    for f in [.06,.24,.42,.60,.78,.94]: s.column(U0+0.55,V0+(V1-V0)*f,0.35,7.7,r=0.27,mat='trim')
    s.box(U0+0.05,U0+2.6,V0+0.2,V1-0.2,7.7,8.25,mat='trim')
    s.box(U0+0.05,U0+2.6,V0+0.2,V1-0.2,0,0.4,mat='trim')
    for f in [.14,.32,.50,.68,.86]: s.dormer(U0+4.6,V0+(V1-V0)*f,'W',7.9,w=1.35,h=1.7,depth=1.8)
    for f in [.30,.70]: s.dormer(U1-2.2,V0+(V1-V0)*f,'E',7.9,w=1.35,h=1.7,depth=1.8)
    s.chimney(U0+9,V0+0.9,8.6,11.6,w=1.05,mat='wall')
    s.chimney(U0+9,V1-0.9,8.6,11.6,w=1.05,mat='wall')
    s.rail(((U0+2.6,V0+0.5),(U0+2.6,V1-0.5)),8.25,9.0,n=17)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s)
    openings(s)
    details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 11.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
