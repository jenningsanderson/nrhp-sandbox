#!/usr/bin/env python3
"""Washington Cotton Factory (On U.S. 91 (Frontage Rd. West), Washington).
Evidence: 1865-70 large sandstone cotton factory, one story then two additional stories added (three levels), long rectangular mill on Mill Creek; photo p.1 viewed looking east: long two-main-story stone elevation with regular small windows in two rows plus attic row, central door, lean-to shed at one end, gabled roof.
MATCH: Candidate 78987fd7 nearest 8.7 m, score 31.3, 547 m2 complex trace; size/site convergence with documented factory, identity_held (below 34 threshold, merged trace). Documented mill block modelled within trace, not filling it.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="71000864"; NAME='Washington Cotton Factory'; GERS="78987fd7-02b7-48fc-9c89-69bfb76155b2"
ANG=0; EAVE=9.6; TOTAL=12.0
WALL=[0.7, 0.52, 0.4, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.51573520833334, 37.12908279166667)
FOOTPRINTS=[
 {'gersId': '78987fd7-02b7-48fc-9c89-69bfb76155b2', 'version': 2, 'outline': [[-113.5155975, 37.1291973], [-113.5157564, 37.1291966], [-113.5158904, 37.129196], [-113.5158901, 37.1291471], [-113.5158328, 37.1291473], [-113.5158321, 37.1290467], [-113.5158313, 37.1289182], [-113.5156242, 37.1289191], [-113.5156246, 37.1289871], [-113.5156726, 37.1289869], [-113.5156735, 37.1291254], [-113.515597, 37.1291258], [-113.5155975, 37.1291973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008f19a88cff605cc0a21d818989904240f9ac212702615cc090e0a1838990424081142b5904615cc01363997e8990424021f5e85704615cc0c66f65e487904240108d936703615cc0f0ee12e68790424087eea36403615cc010142e9a8490424034f0486103615cc0fa6d3e6480904240ad01a5fcff605cc0352acb6b80904240d68052feff605cc08e0d38a6829042405f1ca6c700615cc0648e8aa4829042407d7a6ccb00615cc09d0a5d2e879042409b3a8f8aff605cc0f008b831879042408f19a88cff605cc0a21d818989904240",-113.51573520833334,37.12908279166667)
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
    # long mill block across north part of trace + lean-to at west end
    s.box(U0+1.0,U1-1.0,CV+1.5,V1-0.4,0,0.7,mat='trim')
    s.walls(U0+3.4,U1-1.0,CV+2.2,V1-0.4,0.7,9.6)
    s.roof_gable(U0+3.4,U1-1.0,CV+2.2,V1-0.4,9.6,12.0,axis='u',over=0.4)
    s.walls(U0+1.0,U0+3.6,CV+2.6,V1-1.2,0.7,4.6)
    s.roof_shed_u(U0+1.0,U0+3.6,CV+2.6,V1-1.2,3.9,5.2,over=0.25)
    # dense regular mill windows: two main rows + attic row, both long sides
    # small square mill windows, two main rows + attic row, dense regular bays
    for vv in (CV+2.2,V1-0.4):
        W((U0+4.2,vv),(U1-1.8,vv),[0.05,0.16,0.27,0.38,0.62,0.73,0.84,0.95],0.95,2.2,3.7)
        W((U0+4.2,vv),(U1-1.8,vv),[0.05,0.16,0.27,0.38,0.50,0.62,0.73,0.84,0.95],0.95,5.9,7.4)
        W((U0+4.2,vv),(U1-1.8,vv),[0.11,0.27,0.43,0.57,0.73,0.89],0.8,8.35,9.25)
    W((U0+4.2,CV+2.2),(U1-1.8,CV+2.2),[0.5],1.6,0.7,3.9,'door')
    W((U1-1.0,CV+2.6),(U1-1.0,V1-0.8),[0.3,0.7],0.95,2.2,3.7)
    W((U1-1.0,CV+2.6),(U1-1.0,V1-0.8),[0.3,0.7],0.95,5.9,7.4)
    W((U1-1.0,CV+2.6),(U1-1.0,V1-0.8),[0.5],0.8,10.1,11.1)
    W((U0+1.0,CV+3.0),(U0+1.0,V1-1.6),[0.5],1.2,0.7,3.4,'door')
    W((U0+1.4,CV+2.6),(U0+3.4,CV+2.6),[0.5],0.95,1.6,3.6)
    s.chimney(U1-3.2,CV+6.5,10.2,12.6,w=0.68,mat='wall')
    s.band(U0+3.4,U1-1.0,CV+2.2,V1-0.4,9.3,9.6,mat='trim',off=0.09)
    s.band(U0+3.4,U1-1.0,CV+2.2,V1-0.4,4.95,5.25,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6/ridge 12.0 m: three mill levels from photo vs ~26 m length.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
