#!/usr/bin/env python3
"""Coeur d'Alene Mission of the Sacred Heart (75000623), Off U.S. 95, Desmet.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Mission schoolhouse complex: big three-story clapboard front section c.1900, truncated hip roof, three-story ell protruding from each corner, four hip-roofed dormers each side and one each roof end, wide siding bands at first/second floor window lines, flat-roofed open portico over entrance, smaller hip-roofed two-story brick structure connected at rear. Original chapel burned 1939, not modelled. Photos looking west/east viewed.
MATCH: Rejected nearer unnamed 136.5 m2 at 47.6 m. Chosen named 'Sacred Heart Mission' 447.7 m2, 33.3x13.5 m at 54.9 m; identity by exact name+schoolhouse scale, NRHP point offset. Assumptive flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.5m at -41.3deg, v depth 13.5m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: ACCENT repurposed as brick red so rear annex reads brick (was near-black roof-colour), all glazing moved to roof-dark; annex shrunk (depth/width) to reduce footprint overrun, annex side windows/door added. Stage-5 fix (HELD round): main block inset so three-storey corner ells protrude with hip roofs; true hip dormers 4/side + 1/end; truncated hip with deck; open portico; brick annex moved behind main block. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="75000623"; NAME="Coeur d'Alene Mission of the Sacred Heart"; GERS="e0f14e36-6d92-4577-ba93-077bd02a3172"
ANG=-41.3; EAVE=10.4; TOTAL=13.4; W=33.45; D=13.47
U0=-16.72; U1=16.73; V0=-6.74; V1=6.73
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.52, 0.27, 0.19, 1]; TEXTURE="clapboard"
ANCHOR=(-116.914958850,47.145380025)
FOOTPRINTS=[
 {'gersId': 'e0f14e36-6d92-4577-ba93-077bd02a3172', 'version': 2, 'outline': [[-116.9151835, 47.1454341], [-116.9148505, 47.1452357], [-116.9147342, 47.1453259], [-116.9150672, 47.1455244], [-116.9151835, 47.1454341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000af95d05d923a5dc0929ca7959d924740ac8e1ce98c3a5dc018db5a1597924740186250018b3a5dc082e1010a9a9247401b690476903a5dc09062258ba0924740af95d05d923a5dc0929ca7959d924740",-116.914958850,47.145380025)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    # main block inset so the three-storey corner ells actually protrude at each corner
    pwalls(U0+1.8,U1-1.8,V0+1.6,V1-1.6,0,EAVE)
    s.roof_hip(U0+1.8,U1-1.8,V0+1.6,V1-1.6,EAVE,TOTAL-0.35,6.5,over=0.5)  # truncated hip
    s.box(-6.2,6.2,-1.9,1.9,TOTAL-0.5,TOTAL-0.28,mat='roof')  # truncation deck
    for a,b in ((U0,U0+3.7),(U1-3.7,U1)):
        for c,d in ((V0,V0+3.3),(V1-3.3,V1)):
            pwalls(a,b,c,d,0,EAVE-0.15)  # protruding corner ell, three storeys
            s.roof_hip(a,b,c,d,EAVE-0.15,EAVE+1.55,1.25,over=0.42)  # ell hip roof
            s.band(a,b,c,d,3.55,3.95,mat='trim',off=0.07); s.band(a,b,c,d,6.7,7.1,mat='trim',off=0.07)
    Fm=((U0+1.8,V1-1.6),(U1-1.8,V1-1.6)); Bm=((U1-1.8,V0+1.6),(U0+1.8,V0+1.6))
    for fl in range(3):  #S2 regular bays on inset main walls, clear of ells
        for t in (0.16,0.3,0.42,0.58,0.7,0.84): s.win(Fm,t,0.95,1.15+fl*3.15,2.85+fl*3.15,mat='roof'); s.win(Bm,t,0.95,1.15+fl*3.15,2.85+fl*3.15,mat='roof')
    for fl in range(3):  # ell windows on protruding front/rear faces, regular
        for u in (U0+1.85,U1-1.85):
            s.win(((u-1.85,V1),(u+1.85,V1)),0.5,0.95,1.15+fl*3.15,2.85+fl*3.15,mat='roof')
            s.win(((u+1.85,V0),(u-1.85,V0)),0.5,0.95,1.15+fl*3.15,2.85+fl*3.15,mat='roof')
    s.win(Fm,0.52,1.7,0.3,3.0,'door')  #S2 entrance
    # true hip-roofed dormers: four each side, one each end (body + hip cap + window, not skylights)
    for u in (-11,-3.7,3.7,11):
        for sgn in (1,-1):
            v0,v1=(3.3,5.05) if sgn>0 else (-5.05,-3.3)
            s.walls(u-0.85,u+0.85,v0,v1,EAVE+0.25,EAVE+1.85)
            s.roof_hip(u-0.85,u+0.85,v0,v1,EAVE+1.85,EAVE+2.55,0.62,over=0.2)
            s.win(((u-0.85,sgn*5.05),(u+0.85,sgn*5.05)),0.5,0.95,EAVE+0.55,EAVE+1.65,mat='roof')
    for sgn in (1,-1):
        u0,u1=(U1-4.6,U1-2.85) if sgn>0 else (U0+2.85,U0+4.6)
        s.walls(u0,u1,-0.85,0.85,EAVE+0.25,EAVE+1.85)
        s.roof_hip(u0,u1,-0.85,0.85,EAVE+1.85,EAVE+2.55,0.62,over=0.2)
        s.win(((sgn*(U1-2.85) if sgn>0 else U0+2.85,-0.85),(sgn*(U1-2.85) if sgn>0 else U0+2.85,0.85)),0.5,0.95,EAVE+0.55,EAVE+1.65,mat='roof')
    for h in (3.55,6.7): s.band(U0+1.8,U1-1.8,V0+1.6,V1-1.6,h,h+0.42,mat='trim',off=0.07)  # wide siding bands
    # flat-roofed open portico over entrance, clear of the wall
    s.box(-3.1,3.1,V1-1.6,V1+0.75,3.35,3.68,mat='trim')
    s.box(-3.1,3.1,V1+0.55,V1+0.78,3.02,3.35,mat='trim')  # portico fascia
    for u in (-2.75,-0.95,0.95,2.75): s.column(u,V1+0.45,0.3,3.35,0.13)
    # smaller two-storey BRICK annex at rear (accent=brick red), shrunk to limit footprint overrun
    pwalls(-4.5,4.5,V0-3.2,V0+1.2,0,6.4,mat='accent')
    s.roof_hip(-4.5,4.5,V0-3.2,V0+1.2,6.4,8.15,2.0,over=0.35)
    s.band(-4.5,4.5,V0-3.2,V0+1.2,6.05,6.4,mat='trim',off=0.08)
    s.band(-4.5,4.5,V0-3.2,V0+1.2,0,0.55,mat='roof',off=0.05)  # annex foundation
    for fl in range(2):
        for t in (0.18,0.39,0.61,0.82): s.win(((-4.5,V0-3.2),(4.5,V0-3.2)),t,0.95,1.1+fl*2.9,2.75+fl*2.9,mat='roof')
        for u in (-4.5,4.5): s.win(((u,V0-3.2),(u,V0+1.2)),0.5,0.95,1.1+fl*2.9,2.75+fl*2.9,mat='roof')
    s.win(((-4.5,V0-3.2),(4.5,V0-3.2)),0.5,1.15,0.25,2.7,'door')  # annex rear door
    s.steps(Fm,0.52,w=2.6,top=0.3,n=2)  #S3
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 13.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
