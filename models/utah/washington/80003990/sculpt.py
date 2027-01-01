#!/usr/bin/env python3
"""Naegle Winery (Main and 5th Sts., Toquerville).
Evidence: 1866-68 two-story coursed rubble stone winery 65x33 ft, dressed red sandstone quoins/water table/lintels, low hipped bellcast roof, moulded wood cornice with dentils, symmetrical piercing all elevations, basement winery below; photo p.1 viewed north/west elevations from northwest: five-bay long side, two floors tall windows.
MATCH: NRHP point ~1.19 km west of winery; candidates there rejected. Reassigned to 8299fcb6 at published coords 37.24888,-113.28397 (110 S Toquer Blvd), 273 m2 trace, 20.5 m long edge vs documented 65 ft (19.8 m); size converges.
Frame: u at -83 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="80003990"; NAME='Naegle Winery'; GERS="8299fcb6-33aa-4681-b684-394415afc8f7"
ANG=-83; EAVE=7.6; TOTAL=10.2
WALL=[0.72, 0.62, 0.52, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-113.28394879999999, 37.24887225)
FOOTPRINTS=[
 {'gersId': '8299fcb6-33aa-4681-b684-394415afc8f7', 'version': 2, 'outline': [[-113.2840377, 37.2489568], [-113.2840088, 37.2487728], [-113.2838599, 37.2487877], [-113.2838888, 37.2489717], [-113.2840377, 37.2489568]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000301576ac2d525cc0f40e01d1dd9f4240adf13e332d525cc0321180c9d79f424055c9b6c22a525cc0d3927d46d89f4240d8eced3b2b525cc09490fe4dde9f4240301576ac2d525cc0f40e01d1dd9f4240",-113.28394879999999,37.24887225)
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
    # u along 65-ft length; documented 19.8 x 10.1 m within wider trace
    s.box(CU-10.1,CU+10.1,CV-5.3,CV+5.3,0,1.0,mat='trim')
    s.walls(CU-9.9,CU+9.9,CV-5.05,CV+5.05,1.0,7.6)
    s.roof_hip(CU-9.9,CU+9.9,CV-5.05,CV+5.05,7.6,10.2,inset=4.6,over=0.5)
    # symmetrical five-bay long sides, two floors + basement openings
    W((CU-9.2,CV-5.05),(CU+9.2,CV-5.05),[0.08,0.29,0.71,0.92],1.15,2.0,4.6)
    W((CU-9.2,CV-5.05),(CU+9.2,CV-5.05),[0.5],1.5,1.0,4.4,'door')
    W((CU-9.2,CV-5.05),(CU+9.2,CV-5.05),[0.08,0.29,0.5,0.71,0.92],1.15,5.2,7.2)
    W((CU-9.2,CV+5.05),(CU+9.2,CV+5.05),[0.08,0.29,0.5,0.71,0.92],1.15,2.0,4.6)
    W((CU-9.2,CV+5.05),(CU+9.2,CV+5.05),[0.08,0.29,0.5,0.71,0.92],1.15,5.2,7.2)
    W((CU-9.9,CV-4.4),(CU-9.9,CV+4.4),[0.28,0.72],1.1,2.0,4.6)
    W((CU-9.9,CV-4.4),(CU-9.9,CV+4.4),[0.28,0.72],1.1,5.2,7.2)
    W((CU+9.9,CV-4.4),(CU+9.9,CV+4.4),[0.28,0.72],1.1,2.0,4.6)
    W((CU+9.9,CV-4.4),(CU+9.9,CV+4.4),[0.28,0.72],1.1,5.2,7.2)
    W((CU-9.2,CV-5.05),(CU+9.2,CV-5.05),[0.18,0.82],0.85,0.25,0.95)
    # dressed quoins at corners
    for uu,vv in ((CU-9.9,CV-5.05),(CU-9.9,CV+5.05),(CU+9.9,CV-5.05),(CU+9.9,CV+5.05)):
        s.box(uu-0.42,uu+0.42,vv-0.42,vv+0.42,1.0,7.6,mat='trim')
    s.band(CU-9.9,CU+9.9,CV-5.05,CV+5.05,7.15,7.6,mat='trim',off=0.1)
    s.band(CU-9.9,CU+9.9,CV-5.05,CV+5.05,1.0,1.35,mat='trim',off=0.08)
    s.brackets(((CU-9.4,CV-5.12),(CU+9.4,CV-5.12)),7.15,n=26)
    s.brackets(((CU-9.4,CV+5.12),(CU+9.4,CV+5.12)),7.15,n=26)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/hip ridge 10.2 m: basement+2 stories from photo vs 19.8 m length.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
