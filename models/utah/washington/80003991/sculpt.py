#!/usr/bin/env python3
"""Washington Relief Society Hall (100 West and Telegraph Sts., Washington).
Evidence: L-plan stuccoed adobe hall: 1875 east wing (Greek Revival temple-form gable-end street facade, symmetrical piercing, moulded cornice with returns, lava-rock foundation) + c.1904 west wing addition, low gable roofs; photo p.1 viewed main elevation from Telegraph St: gable front, central door, paired windows.
MATCH: Top candidate ac767302 'Passport Wholesale Furnishings' (1115 m2) rejected as wrong building ~500 m west. Reassigned to 4bb58e5c L-shaped 149 m2 trace at SE corner Telegraph/100 West (75 W Telegraph), published coords 37.1300,-113.5113; L plan matches nomination.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="80003991"; NAME='Washington Relief Society Hall'; GERS="4bb58e5c-6cc5-4341-a7a5-4f5329ee4136"
ANG=0; EAVE=4.8; TOTAL=7.2
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.38, 0.33, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-113.51132221666666, 37.13005068333333)
FOOTPRINTS=[
 {'gersId': '4bb58e5c-6cc5-4341-a7a5-4f5329ee4136', 'version': 2, 'outline': [[-113.5112336, 37.1299937], [-113.5112362, 37.1301115], [-113.5113184, 37.1301103], [-113.5113171, 37.1300494], [-113.5114146, 37.130048], [-113.5114134, 37.1299912], [-113.5112336, 37.1299937]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007227220db8605cc0d01731a2a390424001e20918b8605cc0b0aa5e7ea7904240f475cf70b9605cc0b6af4d74a7904240ad985b6bb9605cc0a5ee6f75a59042409a6c4d04bb605cc08274b169a59042401def44ffba605cc04762388da39042407227220db8605cc0d01731a2a3904240",-113.51132221666666,37.13005068333333)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_wa1_panelized',False):
        install_panelization(Builder,[True,2.2]); Builder._wa1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def PORCH(u0,u1,v0,v1,deck,roofh,edge,ncol=4):
        s.box(u0,u1,v0,v1,0,deck,mat='trim')
        s.box(u0-0.15,u1+0.15,v0-0.15,v1+0.15,roofh,roofh+0.18,mat='roof')
        if edge in 'SN':
            v=v0+0.25 if edge=='S' else v1-0.25
            for i in range(ncol):
                u=u0+0.3+(u1-u0-0.6)*i/max(1,ncol-1); s.column(u,v,deck,roofh,r=0.11)
            s.rail(((u0+0.2,v),(u1-0.2,v)),deck+0.05,deck+0.85,n=max(5,int((u1-u0)*2)))
        else:
            u=u0+0.25 if edge=='W' else u1-0.25
            for i in range(ncol):
                v=v0+0.3+(v1-v0-0.6)*i/max(1,ncol-1); s.column(u,v,deck,roofh,r=0.11)
            s.rail(((u,v0+0.2),(u,v1-0.2)),deck+0.05,deck+0.85,n=max(5,int((v1-v0)*2)))
    def FLAT(u0,u1,v0,v1,h,par=0.45):
        s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h,h+0.22,mat='roof')
        s.band(u0,u1,v0,v1,h+0.22,h+0.22+par,mat='wall',off=0.02)
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    # east (1875) wing: temple-form, gable end north to street
    s.walls(CU+0.3,U1-0.3,V0+0.3,V1-0.3,0.5,4.8)
    s.roof_gable(CU+0.3,U1-0.3,V0+0.3,V1-0.3,4.8,7.2,axis='v',over=0.4)
    # west (c.1904) wing, south half of L
    s.walls(U0+0.3,CU+0.5,V0+0.3,CV-0.1,0.5,4.3)
    s.roof_gable(U0+0.3,CU+0.5,V0+0.3,CV-0.1,4.3,6.4,axis='u',over=0.35)
    # north gable front: central door, flanking windows, attic window
    W((CU+0.6,V1-0.3),(U1-0.6,V1-0.3),[0.5],1.4,0.5,3.4,'door')
    W((CU+0.6,V1-0.3),(U1-0.6,V1-0.3),[0.16,0.84],1.05,1.4,4.0)
    W((CU+0.6,V1-0.3),(U1-0.6,V1-0.3),[0.5],0.75,5.3,6.4)
    s.steps(((CU+2.9,V1-0.2),(CU+5.1,V1-0.2)),0.5,w=2.0,top=0.5,n=3)
    # symmetrical side piercing both wings
    W((U1-0.3,V0+0.8),(U1-0.3,V1-0.8),[0.18,0.42,0.66,0.88],1.05,1.4,4.0)
    W((CU+0.3,CV+0.6),(CU+0.3,V1-0.8),[0.3,0.7],1.0,1.4,3.9)
    W((U0+0.6,V0+0.3),(CU+0.2,V0+0.3),[0.2,0.5,0.8],1.0,1.3,3.7)
    W((U0+0.6,CV-0.1),(CU+0.2,CV-0.1),[0.25,0.7],1.0,1.3,3.7)
    W((U0+0.3,V0+0.7),(U0+0.3,CV-0.5),[0.5],1.1,0.5,3.1,'door')
    W((CU+0.6,V0+0.3),(U1-0.6,V0+0.3),[0.3,0.7],1.0,1.4,3.9)
    s.chimney(CU+4.0,CV-3.6,6.0,7.8,w=0.75)
    s.band(CU+0.3,U1-0.3,V0+0.3,V1-0.3,4.45,4.8,mat='trim',off=0.09)
    s.band(U0+0.3,CU+0.5,V0+0.3,CV-0.1,4.0,4.3,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8/ridge 7.2 m one tall story from photo vs ~13.5 m wing length.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
