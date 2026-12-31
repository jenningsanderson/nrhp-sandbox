#!/usr/bin/env python3
"""Grady Gammage Memorial Auditorium (85002170), NE Corner of Mill and Apache, Tempe.
Evidence: Grady Gammage Memorial Auditorium (Frank Lloyd Wright): circular plan, 50 concrete columns each 55ft supporting outer roof, brick and marblecrete desert-rose walls, grand tier on 145ft steel beam, seats 3000. Text+photo viewed; footprint 83x82m named candidate.
Match: named candidate score 145 point-in-footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002170"; NAME="Grady Gammage Memorial Auditorium"; GERS="e1d615f9-9bf4-4616-a7db-81e3c5abffe2"
ANG=0; EAVE=16.8; TOTAL=24.8
WALL=[0.72, 0.58, 0.48, 1]; ROOF=[0.78, 0.7, 0.62, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.93799425,33.41627796); CENTRE=(0, -1)
FOOTPRINTS=[{'gersId': 'e1d615f9-9bf4-4616-a7db-81e3c5abffe2', 'version': 1, 'outline': [[-111.938317, 33.4164652], [-111.938374, 33.4164171], [-111.9384254, 33.4163466], [-111.9384597, 33.416273], [-111.9384691, 33.4161824], [-111.9384548, 33.416117], [-111.938429, 33.4160619], [-111.9383947, 33.4160212], [-111.9383534, 33.4159789], [-111.9383417, 33.4159669], [-111.9382617, 33.41592], [-111.93818, 33.4158936], [-111.9380896, 33.4158851], [-111.9379926, 33.4158904], [-111.9379666, 33.4158993], [-111.9378872, 33.4159263], [-111.9378093, 33.4159721], [-111.9377488, 33.4160301], [-111.9377185, 33.4160794], [-111.9376963, 33.4161297], [-111.9376856, 33.4161864], [-111.9376803, 33.4162452], [-111.9376113, 33.4163014], [-111.9375868, 33.4163418], [-111.9375763, 33.4163857], [-111.937575, 33.4164342], [-111.9375844, 33.4164759], [-111.9376052, 33.4165171], [-111.9376381, 33.4165583], [-111.9376812, 33.4165925], [-111.9377229, 33.4166146], [-111.9377866, 33.4166279], [-111.9378529, 33.4166284], [-111.9379216, 33.416614], [-111.9379895, 33.4165801], [-111.9380338, 33.4165354], [-111.9381145, 33.4165362], [-111.9381838, 33.4165222], [-111.9382538, 33.4164996], [-111.938317, 33.4164652]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000028000000f911bf620dfc5bc007f64ebb4eb54040ab5ad2510efc5bc061ffd0274db5404016af68290ffc5bc080666bd84ab540404b0746b90ffc5bc0999a046f48b540409f33b3e00ffc5bc0dc95027745b540408db1b8a40ffc5bc0a227655243b540408d2782380ffc5bc04ace2e8441b5404058cfa4a80efc5bc0aa38c42e40b54040c9456bfb0dfc5bc0bca9edcb3eb54040467e58ca0dfc5bc0f8db43673eb54040b825cd7a0cfc5bc04ce0d6dd3cb54040b97020240bfc5bc0cf4e61003cb54040ef2df6a809fc5bc064b213b93bb54040f6381d1208fc5bc0355c89e53bb5404061ef0fa507fc5bc0f3f631303cb5404092d5085806fc5bc0ed05b0123db540409e584c1105fc5bc033c6e2923eb540403ff78a1304fc5bc068d36c7940b54040ab96749403fc5bc008c5fb1642b540402285573703fc5bc07832eebc43b54040877b760a03fc5bc01e85909845b540409fa63bf402fc5bc0f98ed08547b540400b77d3d201fc5bc0b723415d49b5404053ca106c01fc5bc0987a27b04ab540404d80064001fc5bc0d3026a204cb5404005a3923a01fc5bc0ccf742b74db5404059cfff6101fc5bc03d0911154fb54040cfa33db901fc5bc0c55cad6e50b54040f3be3b4302fc5bc04db049c851b54040bd0402f802fc5bc023a12de752b54040750de9a603fc5bc0a00491a053b54040216816b204fc5bc0f38c221054b540405c7d2bc805fc5bc0db4a541454b54040918d51e806fc5bc02387889b53b54040739f1c0508fc5bc00bd5287f52b54040ba62ebbe08fc5bc02a50300851b54040d15966110afc5bc0d14ce60e51b54040c5a810340bfc5bc06c87759950b540404196aa590cfc5bc00766e0db4fb54040f911bf620dfc5bc007f64ebb4eb54040",-111.93799425,33.41627796)
T,_th=uv_transform(ANG)

def segN(u0,u1,v): return ((u0,v),(u1,v))
def segS(u0,u1,v): return ((u1,v),(u0,v))
def segE(u,v0,v1): return ((u,v0),(u,v1))
def segW(u,v0,v1): return ((u,v1),(u,v0))
def wins(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def store(s,seg,n,h0=0.25,h1=3.0):
    # plate-glass storefront as <=1.05m dark sub-panels with trim backing
    for i in range(n): s.win(seg,(i+0.5)/n,1.05,h0,h1)
def flatroof(s,u0,u1,v0,v1,h):
    n=max(1,int((u1-u0)/1.7))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a+0.02,b-0.02,v0+0.45,v1-0.45,h-0.28,h-0.06,mat="roof")
def parapet(s,u0,u1,v0,v1,h0,h1,mat="wall"):
    s.band(u0,u1,v0,v1,h0,h1,mat=mat,off=0.07)
def flatblock(s,u0,u1,v0,v1,h,par=0.55):
    s.walls(u0,u1,v0,v1,0,h); parapet(s,u0,u1,v0,v1,h-par,h); flatroof(s,u0,u1,v0,v1,h)
def tower(s,u0,u1,v0,v1,floors,fh,base=4.2,winw=1.0):
    """Flat-roof office tower: storefront base, dense regular upper bays all faces."""
    h=base+floors*fh
    flatblock(s,u0,u1,v0,v1,h,par=0.7)
    s.band(u0,u1,v0,v1,base-0.35,base,mat="trim",off=0.09)
    nu=max(3,int((u1-u0)/2.6)); nv=max(3,int((v1-v0)/2.6))
    store(s,segN(u0+1,u1-1,v1),max(3,int((u1-u0)/1.6)),0.3,base-0.7)
    store(s,segS(u0+1,u1-1,v0),max(3,int((u1-u0)/1.6)),0.3,base-0.7)
    store(s,segE(u1,v0+1,v1-1),max(3,int((v1-v0)/1.6)),0.3,base-0.7)
    store(s,segW(u0,v0+1,v1-1),max(3,int((v1-v0)/1.6)),0.3,base-0.7)
    for f in range(floors):
        z0=base+f*fh+0.75; z1=z0+fh-1.35
        wins(s,segN(u0,u1,v1),nu,winw,z0,z1); wins(s,segS(u0,u1,v0),nu,winw,z0,z1)
        wins(s,segE(u1,v0,v1),nv,winw,z0,z1); wins(s,segW(u0,v0,v1),nv,winw,z0,z1)
    return h
def hip_panel(s,u0,u1,v0,v1,eave,ridge,inset,over=0.3):
    u0-=over;u1+=over;v0-=over;v1+=over; vm=(v0+v1)/2; a,b=u0+inset,u1-inset
    n=max(2,int((u1-u0)/1.7))
    for i in range(n):
        x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n
        def rx(x): return min(max(x,a),b)
        s.B.roof_quad("roof",(s.T(x0,v0),eave),(s.T(x1,v0),eave),(s.T(rx(x1),vm),ridge),(s.T(rx(x0),vm),ridge))
        s.B.roof_quad("roof",(s.T(x1,v1),eave),(s.T(x0,v1),eave),(s.T(rx(x0),vm),ridge),(s.T(rx(x1),vm),ridge))

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(*CENTRE)
    # Stage 5 fix: documented 50 columns (55ft=16.76m) as stout ring,
    # wide arched openings between them, single true cone roof,
    # grand-tier entrance bay west. No triple-disc stepped roof.
    import math as _m
    cx,cy=-2.5,-2.3
    pts=[(cx+36.5*_m.cos(i*2*_m.pi/50),cy+36.5*_m.sin(i*2*_m.pi/50)) for i in range(50)]
    s.prism(pts,0,13.5,mat="wall",cap="roof")
    for i in range(50):
        a=pts[i]; b=pts[(i+1)%50]
        s.win((a,b),0.5,2.8,1.0,12.8,'arch')
    for i in range(50):
        a=i*2*_m.pi/50
        s.column(cx+39.3*_m.cos(a),cy+39.3*_m.sin(a),0,16.76,0.48,mat="trim")
    # grand-tier entrance west: platform, canopy, 4 tall arched doors
    s.box(-42.6,-38.2,-9.2,4.6,0,0.4,mat="trim")
    s.box(-42.9,-37.8,-9.7,5.1,7.9,8.3,mat="roof")
    for v in (-8.8,-5.2,-1.6,2.0,4.4): s.column(-42.4,v,0.4,7.9,0.3,mat="trim")
    for t in (0.18,0.42,0.66,0.9): s.win(segW(-38.9,-8.6,4.0),t,1.7,0.4,7.4,'arch')
    s.box(-39.1,-38.75,-9.2,4.6,7.4,7.9,mat="trim")
    # exit ramps north/south (stepped slabs inside footprint)
    for k in range(3):
        s.box(-10+k*1.2,5-k*1.2,33.5+k*1.6,35.1+k*1.6,0,1.8-k*0.55,mat="trim")
        s.box(-10+k*1.2,5-k*1.2,-40.6+k*1.6,-39.0+k*1.6,0,1.8-k*0.55,mat="trim")
    # single true cone from column ring to crown
    s.cone(cx,cy,41.0,16.76,24.8,mat="roof",seg=50)
    s.cyl(cx,cy,2.6,23.7,24.8,mat="trim",seg=20)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
