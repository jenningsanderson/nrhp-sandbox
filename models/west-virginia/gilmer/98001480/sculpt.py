#!/usr/bin/env python3
"""Whiting House (301 E. Main St., Glenville).
Evidence: Queen Anne brick 3-story + raised sandstone basement, red stretcher bond, hipped roof cross-gable plan, 4 cross-gable ends scalloped shingles each 3-part window, wide returns/entablature separating 2nd/3rd, conical tower 6 windows at front cross-gable junction 3 stories, 1-story asymmetrical front porch Tuscan columns, 2-story rear screened porch, 47+ 1/1 sash stone sills/lintels, 4 interior brick chimneys corbelled. Photo viewed front with conical tower + porch.
MATCH: REASSIGNED: top candidate score 90 point-in-footprint is 793.7 m2 named 'First Baptist Church of Glenville' - wrong building. Chosen 2nd candidate 981cb929 score 45.9 dist 19.1 m name-sim 1.00 'Whiting House', 214.7 m2, house-sized. NRHP point evidently misplaced into church polygon. Flagged reassignment; judge verify.
Frame u at 40 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="98001480"; NAME='Whiting House'; GERS="981cb929-b78f-48ff-8398-96bd15775866"
ANG=40; EAVE=8.6; TOTAL=14.5
WALL=[0.54,0.27,0.20,1]; ROOF=[0.30,0.30,0.31,1]; ACCENT=[0.60,0.30,0.22,1]; TEXTURE='brick'  # accent=brick chimneys, glass=roof (stage-5)
ANCHOR=(-80.8363202, 38.93242223)
FOOTPRINTS=[
 {'gersId': '981cb929-b78f-48ff-8398-96bd15775866', 'version': 1, 'outline': [[-80.8363786, 38.9323904], [-80.8364102, 38.9323695], [-80.8363422, 38.9323074], [-80.8361793, 38.9324154], [-80.8362333, 38.9324647], [-80.8362518, 38.9324525], [-80.8362852, 38.9324829], [-80.8363404, 38.9324463], [-80.8363617, 38.9324657], [-80.8364193, 38.9324275], [-80.8363786, 38.9323904]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000c1841b3a873554c05c8d9191587743409dc2a5be873554c0d9243fe257774340f1506fa1863554c0ce6850d955774340e6c52ef6833554c0b4a4486359774340e0d4acd8843554c05496d7005b774340270e4526853554c06649809a5a7743403f085cb2853554c024ca83995b774340b594e299863554c05be37d665a774340204839f3863554c025123b095b77434091cfd0e4873554c00e32c9c859774340c1841b3a873554c05c8d919158774340",-80.8363202,38.93242223)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.3])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.3)
    def W(seg,ts,w,h0,h1,kind='rect',mat='accent'):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)

    def hip(u0,u1,v0,v1,eave,ridge,inset,over=0.3,n=12):
        u0-=over;u1+=over;v0-=over;v1+=over
        if (u1-u0)>=(v1-v0):
            vm=(v0+v1)/2;a,b=u0+inset,u1-inset
            for i in range(n):
                t0,t1=i/n,(i+1)/n
                s.B.roof_quad('roof',(s.T(u0+(u1-u0)*t0,v0),eave),(s.T(u0+(u1-u0)*t1,v0),eave),(s.T(a+(b-a)*t1,vm),ridge),(s.T(a+(b-a)*t0,vm),ridge))
                s.B.roof_quad('roof',(s.T(u1-(u1-u0)*t0,v1),eave),(s.T(u1-(u1-u0)*t1,v1),eave),(s.T(b-(b-a)*t1,vm),ridge),(s.T(b-(b-a)*t0,vm),ridge))
                s.B.g.triangle('roof',P(s.T(u1,v0+(v1-v0)*t0),eave),P(s.T(u1,v0+(v1-v0)*t1),eave),P(s.T(b,vm),ridge))
                s.B.g.triangle('roof',P(s.T(u0,v1-(v1-v0)*t0),eave),P(s.T(u0,v1-(v1-v0)*t1),eave),P(s.T(a,vm),ridge))
        else:
            um=(u0+u1)/2;a,b=v0+inset,v1-inset
            for i in range(n):
                t0,t1=i/n,(i+1)/n
                s.B.roof_quad('roof',(s.T(u1,v0+(v1-v0)*t0),eave),(s.T(u1,v0+(v1-v0)*t1),eave),(s.T(um,a+(b-a)*t1),ridge),(s.T(um,a+(b-a)*t0),ridge))
                s.B.roof_quad('roof',(s.T(u0,v1-(v1-v0)*t0),eave),(s.T(u0,v1-(v1-v0)*t1),eave),(s.T(um,b-(b-a)*t1),ridge),(s.T(um,b-(b-a)*t0),ridge))
                s.B.g.triangle('roof',P(s.T(u0+(u1-u0)*t0,v1),eave),P(s.T(u0+(u1-u0)*t1,v1),eave),P(s.T(um,b),ridge))
                s.B.g.triangle('roof',P(s.T(u1-(u1-u0)*t0,v0),eave),P(s.T(u1-(u1-u0)*t1,v0),eave),P(s.T(um,a),ridge))
    def gable(u0,u1,v0,v1,eave,ridge,axis='u',over=0.25,gmat='wall',n=10):
        if axis=='u':
            vm=(v0+v1)/2
            for i in range(n):
                a=u0-over+(u1-u0+2*over)*i/n;b=u0-over+(u1-u0+2*over)*(i+1)/n
                s.B.roof_quad('roof',(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
                s.B.roof_quad('roof',(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
            for u in (u0,u1):
                for i in range(6):
                    s.B.g.triangle(gmat,P(s.T(u,v0+(v1-v0)*i/6),eave),P(s.T(u,v0+(v1-v0)*(i+1)/6),eave),P(s.T(u,vm),ridge))
        else:
            um=(u0+u1)/2
            for i in range(n):
                a=v0-over+(v1-v0+2*over)*i/n;b=v0-over+(v1-v0+2*over)*(i+1)/n
                s.B.roof_quad('roof',(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
                s.B.roof_quad('roof',(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
            for v in (v0,v1):
                for i in range(6):
                    s.B.g.triangle(gmat,P(s.T(u0+(u1-u0)*i/6,v),eave),P(s.T(u0+(u1-u0)*(i+1)/6,v),eave),P(s.T(um,v),ridge))
    def sash(seg,ts,w,h0,h1,mat='accent'):
        # one rect per 1/1 sash: trim surround = stone sill/lintel, mid-rail = meeting rail
        for t in ts: s.win(seg,t,w,h0,h1,mat=mat)

    # stage-6: counted 47 regular 1/1 sash (see openings) + 4 three-part gable
    # windows + tower lights; tower projected clear of the hip with pale
    # shingled drum and steep cone + finial per 1910/1998 photos
    s.walls(-7.5,7.5,-6.0,6.0,0,1.0,mat='trim')  # sandstone basement
    s.walls(-7.3,7.3,-5.8,5.8,1.0,8.6)
    hip(-7.3,7.3,-5.8,5.8,8.6,10.8,inset=4.4)
    # four cross-gable ends, scalloped-shingle (trim) gable triangles
    s.walls(-2.6,2.6,5.8,7.6,1.0,9.4); gable(-2.6,2.6,5.8,7.6,9.4,11.2,axis='v',over=0.25,gmat='trim')
    s.walls(-2.6,2.6,-7.6,-5.8,1.0,9.4); gable(-2.6,2.6,-7.6,-5.8,9.4,11.2,axis='v',over=0.25,gmat='trim')
    s.walls(7.3,8.8,-2.6,2.6,1.0,9.4); gable(7.3,8.8,-2.6,2.6,9.4,11.0,axis='u',over=0.25,gmat='trim')
    s.walls(-8.8,-7.3,-2.6,2.6,1.0,9.4); gable(-8.8,-7.3,-2.6,2.6,9.4,11.0,axis='u',over=0.25,gmat='trim')
    # conical tower projected at the front cross-gable junction, clear of
    # the main hip: brick 12-gon to the entablature, pale scalloped-shingle
    # drum above, steep single cone with cornice ring and finial (photos)
    tc=(4.3,6.2); tr=2.0
    tpts=[(tc[0]+tr*math.cos(math.radians(30*k)),tc[1]+tr*math.sin(math.radians(30*k))) for k in range(12)]
    for h0,h1 in [(0.85,3.9),(3.9,7.0),(7.0,8.9)]:
        s.prism(tpts,h0,h1,mat='wall')
    s.prism([(tc[0]+1.82*math.cos(math.radians(30*k)),tc[1]+1.82*math.sin(math.radians(30*k))) for k in range(12)],8.9,10.35,mat='trim')
    x,y=s.T(*tc)
    s.B.g.cylinder('trim',[x,10.2,-y],2.28,0.28,segments=12,radius_top=2.28)  # cone cornice ring
    s.B.g.cylinder('roof',[x,10.45,-y],2.3,3.45,segments=12,radius_top=0.1)   # steep cone
    s.B.g.cylinder('trim',[x,13.85,-y],0.07,0.65,segments=8,radius_top=0.02)  # finial
    for i in range(5): s.box(-7.6+2.2*i,-5.5+2.2*i,5.8,8.3,3.52,3.74,mat='roof')  # porch roof lowered, panelized
    s.box(-7.6,3.4,5.8,8.3,0,0.85,mat='trim')
    # openings -- counted regular 1/1 sash = 47 (nomination: "remaining
    # forty seven windows ... 1/1"), plus four 3-part gable windows and
    # tower lights, none overlapping a cross-gable projection:
    # front-left main 4 + front gable 5 + rear gable 6 + east gable 4 +
    # west gable 4 + side flanks 16 + rear flanks 8 = 47
    sash(((-7.3,5.8),(-2.6,5.8)),[0.3,0.72],0.92,1.6,3.35,mat='roof')
    sash(((-7.3,5.8),(-2.6,5.8)),[0.3,0.72],0.92,4.85,7.2,mat='roof')
    W(((-2.6,7.6),(2.6,7.6)),[0.5],1.35,0.85,3.35,'door')
    sash(((-2.6,7.6),(2.6,7.6)),[0.16,0.84],0.8,1.6,3.7,mat='roof')
    sash(((-2.6,7.6),(2.6,7.6)),[0.28,0.5,0.72],0.78,4.9,7.25,mat='roof')
    sash(((2.6,-7.6),(-2.6,-7.6)),[0.28,0.5,0.72],0.78,1.6,3.7,mat='roof')
    sash(((2.6,-7.6),(-2.6,-7.6)),[0.28,0.5,0.72],0.78,4.9,7.25,mat='roof')
    sash(((8.8,2.6),(8.8,-2.6)),[0.35,0.65],0.85,1.6,3.7,mat='roof')
    sash(((8.8,2.6),(8.8,-2.6)),[0.35,0.65],0.85,4.9,7.25,mat='roof')
    sash(((-8.8,-2.6),(-8.8,2.6)),[0.35,0.65],0.85,1.6,3.7,mat='roof')
    sash(((-8.8,-2.6),(-8.8,2.6)),[0.35,0.65],0.85,4.9,7.25,mat='roof')
    # side flanks clear of the east/west cross-gables (2 bays x 2 floors x 4)
    for seg in [((7.3,-5.8),(7.3,-2.6)),((7.3,2.6),(7.3,5.8)),
                ((-7.3,2.6),(-7.3,5.8)),((-7.3,-2.6),(-7.3,-5.8))]:
        sash(seg,[0.3,0.72],0.8,1.6,3.7,mat='roof')
        sash(seg,[0.3,0.72],0.8,4.85,7.2,mat='roof')
    # rear flanks clear of the rear cross-gable (2 bays x 2 floors x 2)
    for seg in [((-7.3,-5.8),(-2.6,-5.8)),((7.3,-5.8),(2.6,-5.8))]:
        sash(seg,[0.3,0.72],0.88,1.6,3.7,mat='roof')
        sash(seg,[0.3,0.72],0.88,4.85,7.2,mat='roof')
    # 3-part window on every gable end (scalloped-shingle gable above)
    sash(((-2.6,7.6),(2.6,7.6)),[0.28,0.5,0.72],0.72,8.05,9.25,mat='roof')
    sash(((2.6,-7.6),(-2.6,-7.6)),[0.28,0.5,0.72],0.72,8.05,9.25,mat='roof')
    sash(((8.8,2.6),(8.8,-2.6)),[0.28,0.5,0.72],0.72,8.05,9.25,mat='roof')
    sash(((-8.8,-2.6),(-8.8,2.6)),[0.28,0.5,0.72],0.72,8.05,9.25,mat='roof')
    # tower lights: tall sash on the three front faces, both main floors,
    # and six small windows around the shingled drum under the cone
    dpts=[(tc[0]+1.82*math.cos(math.radians(30*k)),tc[1]+1.82*math.sin(math.radians(30*k))) for k in range(12)]
    for k in (1,2,3):
        seg=(tpts[k],tpts[(k+1)%12])
        sash(seg,[0.5],0.68,1.7,3.65,mat='roof')
        sash(seg,[0.5],0.68,4.85,7.1,mat='roof')
    for k in (1,2,3,5,7,9):  # six drum windows, three on the front faces
        sash((dpts[k],dpts[(k+1)%12]),[0.5],0.55,9.15,10.05,mat='roof')
    for u in (-7.3,-4.6,-1.9,0.8,3.2): s.column(u,8.05,0.85,3.52,r=0.14)
    s.rail(((-7.3,8.05),(3.2,8.05)),0.85,1.75,n=16)
    # 2-storey screened rear porch
    s.box(-6.5,6.5,-8.6,-5.8,3.7,3.92,mat='roof'); s.box(-6.5,6.5,-8.6,-5.8,6.85,7.1,mat='roof')
    for u in (-6.2,-3.1,0,3.1,6.2): s.column(u,-8.35,1.0,6.85,r=0.11)
    for _u in (-5.45,-2.35,0.75,3.85):
        s.seg((_u,-8.45),(_u+2.0,-8.45),1.15,3.55,mat='trim',off=0.03)
        s.seg((_u,-8.45),(_u+2.0,-8.45),4.05,6.7,mat='trim',off=0.03)
    s.band(-7.3,7.3,-5.8,5.8,7.45,7.85,mat='trim',off=0.1)
    for (u,v) in [(-4.2,-2.4),(4.2,-2.4),(-4.2,2.4),(0,-4.2)]:
        s.chimney(u,v,10.0,12.1,w=0.7,mat='accent'); s.box(u-0.48,u+0.48,v-0.48,v+0.48,11.65,11.88,mat='accent')
    s.steps(((-2.6,7.6),(2.6,7.6)),0.5,w=2.0,top=0.85,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6/total 14.5 (steep conical tower + finial) from 3 stories+photo; Overture height of wrong top candidate not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
