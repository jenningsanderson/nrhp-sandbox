#!/usr/bin/env python3
"""Young, Brigham, Winter Home and Office (Corner of 200 North and 100 West, St. George).
Evidence: 1874 two-story beige adobe-brick winter home, gabled wood-shingle roofs, bracketed cornices, front entrance north, fireplaces at north/south gables and wing junction; small one-room office east of home 18'6 x 22'6 ft, stuccoed adobe on sandstone foundation, red brick chimney at south end of gable ridge; photo p.1 viewed looking south: double porches across front and wrapping east side, office left (east).
MATCH: Candidate 85869d2b score 39.4, 0.6 m, 377 m2 L-trace incl. home+office, margin 28.6; accepted.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="71000863"; NAME='Young, Brigham, Winter Home and Office'; GERS="85869d2b-82ac-41a6-8df4-8a2bac8adb1e"
ANG=0; EAVE=6.6; TOTAL=9.2
WALL=[0.84, 0.74, 0.6, 1]; ROOF=[0.44, 0.29, 0.23, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-113.58481437500001, 37.1113857125)
FOOTPRINTS=[
 {'gersId': '85869d2b-82ac-41a6-8df4-8a2bac8adb1e', 'version': 1, 'outline': [[-113.5848028, 37.1114521], [-113.5849378, 37.1114517], [-113.584937, 37.1112762], [-113.5848122, 37.1112765], [-113.5848125, 37.1113292], [-113.5847045, 37.1113295], [-113.5847052, 37.1114854], [-113.584803, 37.1114851], [-113.5848028, 37.1114521]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fe26b9686d655cc00749fa0f448e42406e4cf49e6f655cc0b44a9f0c448e42401a4e999b6f655cc05de96b4c3e8e4240515326906d655cc01c28f04e3e8e4240b07268916d655cc0808b0409408e4240bd546ccc6b655cc03eca880b408e424046f35bcf6b655cc0a17d5127458e424092e68f696d655cc0e33ecd24458e4240fe26b9686d655cc00749fa0f448e4240",-113.58481437500001,37.1113857125)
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
    s.box(U0+0.1,U1-0.1,V0+3.2,V1-0.2,0,0.5,mat='trim')
    # main home west block
    # home front wall set back so double porch is open space, not inside the wall
    s.walls(U0+0.3,CU+1.0,V0+3.4,V1-2.6,0.5,6.6)
    s.roof_gable(U0+0.3,CU+1.0,V0+3.4,V1-2.6,6.6,9.2,axis='v',over=0.4)
    # office east, smaller: stuccoed (trim) vs adobe home, sandstone foundation
    s.box(CU+2.05,U1-0.15,CV-1.15,V1-0.25,0,0.65,mat='accent')
    s.walls(CU+2.2,U1-0.3,CV-1.0,V1-0.4,0.5,4.6,mat='trim')
    s.roof_gable(CU+2.2,U1-0.3,CV-1.0,V1-0.4,4.6,6.8,axis='v',over=0.35)
    # double porches across north front (v+) and wrapping east of home
    PORCH(U0+0.3,CU+1.0,V1-2.6,V1-0.4,0.5,3.4,'N',ncol=7)
    s.box(U0+0.15,CU+1.15,V1-2.7,V1-0.25,3.58,3.74,mat='trim')
    for i in range(7):
        u=U0+0.65+(CU+1.0-U0-1.3)*i/6; s.column(u,V1-0.65,3.74,6.15,r=0.12)
    s.rail(((U0+0.55,V1-0.65),(CU+0.75,V1-0.65)),3.82,4.68,n=26)
    s.box(U0+0.1,CU+1.2,V1-2.75,V1-0.2,6.15,6.36,mat='roof')
    # east wrap, both levels, open on columns
    PORCH(CU+1.0,CU+2.2,CV+0.5,V1-0.4,0.5,3.4,'E',ncol=5)
    s.box(CU+0.95,CU+2.25,CV+0.4,V1-0.3,3.58,3.74,mat='trim')
    for i in range(5):
        v=CV+0.9+(V1-1.3-CV)*i/4; s.column(CU+1.95,v,3.74,6.15,r=0.12)
    s.rail(((CU+1.95,CV+0.75),(CU+1.95,V1-0.65)),3.82,4.68,n=16)
    s.box(CU+0.9,CU+2.3,CV+0.35,V1-0.25,6.15,6.36,mat='roof')
    # north facade doors/windows both levels
    W((U0+0.6,V1-2.6),(CU+0.7,V1-2.6),[0.55],1.2,0.5,3.0,'door')
    W((U0+0.6,V1-2.6),(CU+0.7,V1-2.6),[0.10,0.27,0.43,0.70,0.86,0.96],1.0,1.3,3.1)
    W((U0+0.6,V1-2.6),(CU+0.7,V1-2.6),[0.10,0.27,0.43,0.55,0.70,0.86,0.96],1.0,4.4,6.1)
    W((CU+1.0,CV+0.8),(CU+1.0,V1-2.9),[0.3,0.7],1.0,1.3,3.1)
    W((CU+1.0,CV+0.8),(CU+1.0,V1-2.9),[0.3,0.7],1.0,4.4,6.1)
    W((U0+0.3,V0+3.8),(U0+0.3,V1-0.8),[0.25,0.55,0.85],1.0,1.3,3.1)
    W((U0+0.3,V0+3.8),(U0+0.3,V1-0.8),[0.25,0.55,0.85],1.0,4.4,6.1)
    W((U0+0.6,V0+3.4),(CU+0.7,V0+3.4),[0.2,0.5,0.8],1.0,1.3,3.1)
    W((U0+0.6,V0+3.4),(CU+0.7,V0+3.4),[0.2,0.5,0.8],1.0,4.4,6.1)
    # office openings
    W((CU+2.5,V1-0.4),(U1-0.6,V1-0.4),[0.3,0.7],0.95,1.3,3.4)
    W((U1-0.3,CV-0.6),(U1-0.3,V1-0.8),[0.3,0.7],0.95,1.3,3.4)
    W((CU+2.5,CV-1.0),(U1-0.6,CV-1.0),[0.5],1.1,0.5,2.9,'door')
    s.chimney(CU-4.8,V1-3.2,6.9,9.7,w=0.62,mat='wall')
    s.chimney(CU-4.8,V0+4.2,6.9,9.7,w=0.62,mat='wall')
    s.chimney(CU-1.2,CV+1.0,7.4,9.6,w=0.6,mat='wall')
    # red brick office chimney (roof-red) seated in office ridge
    s.chimney(CU+5.6,CV-0.2,4.9,7.3,w=0.58,mat='roof')
    s.steps(((CU-2.2,V1-0.2),(CU+0.2,V1-0.2)),0.5,w=2.0,top=0.5,n=3)
    s.band(U0+0.3,CU+1.0,V0+3.4,V1-2.6,6.2,6.6,mat='trim',off=0.11)
    s.brackets(((U0+0.5,V1-2.55),(CU+0.8,V1-2.55)),6.2,n=16)
    s.brackets(((U0+0.25,V0+3.8),(U0+0.25,V1-3.0)),6.2,n=14)
    s.brackets(((U0+0.5,V0+3.35),(CU+0.8,V0+3.35)),6.2,n=16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6/ridge 9.2 m two stories from photo vs ~20 m combined width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
