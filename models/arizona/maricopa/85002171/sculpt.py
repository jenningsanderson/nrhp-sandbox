#!/usr/bin/env python3
"""B. B. Moeur Activity Building (85002171), ASU Campus (Bldg. 37), Tempe.
Evidence: 1936-39 B.B. Moeur Activity Building: flat-roofed 1-story (over 25ft high) Federal Moderne, frontage 177ft depth 123ft, H-shaped wings extending ~20ft north/5ft south, concrete frame adobe infill, stucco scored horizontally, entry 4 pairs flush doors 9-light with 30-light transoms between Moderne pilasters with polychrome brickwork, similar pilasters other facades. Inventory form read.
Match: named Moeur Building candidate score 107 point-in; footprint 54x41m = 177x123ft approx. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002171"; NAME="B. B. Moeur Activity Building"; GERS="85e7d910-aa4f-43d2-8c65-08ea64322b71"
ANG=0; EAVE=7.8; TOTAL=8.6
WALL=[0.8, 0.7, 0.58, 1]; ROOF=[0.74, 0.7, 0.64, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-111.93616585,33.41790432); CENTRE=(-1, 4)
FOOTPRINTS=[{'gersId': '85e7d910-aa4f-43d2-8c65-08ea64322b71', 'version': 2, 'outline': [[-111.9360085, 33.4177932], [-111.9358848, 33.4177953], [-111.9358878, 33.4181312], [-111.9360113, 33.4181306], [-111.9360109, 33.4180707], [-111.9363449, 33.4180707], [-111.9363449, 33.418128], [-111.9364659, 33.418128], [-111.9364659, 33.4177913], [-111.9363397, 33.4177922], [-111.9363393, 33.4178047], [-111.9362493, 33.4178043], [-111.9362489, 33.417764], [-111.9361002, 33.4177632], [-111.9360995, 33.4178057], [-111.9360092, 33.4178071], [-111.9360085, 33.4177932]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000011000000cb113290e7fb5bc0df3e613f7ab54040b4345c89e5fb5bc015f6fe507ab540406d6ef195e5fb5bc0f7b7ba5285b54040ef8bf09be7fb5bc07a3ab24d85b54040c50c439ae7fb5bc03af5375783b54040b0d12813edfb5bc03af5375783b54040b0d12813edfb5bc05dc5e23785b540406e94ab0eeffb5bc05dc5e23785b540406e94ab0eeffb5bc0d306712f7ab54040935c59fdecfb5bc00fc3fd367ab5404069ddabfbecfb5bc0bb4ed99f7ab54040c9192f82ebfb5bc068507e9c7ab540409f9a8180ebfb5bc01bb96e4a79b54040dc31d010e9fb5bc075bcb84379b540405393e00de9fb5bc08cca3ca87ab5404054b02193e7fb5bc0af44fbb37ab54040cb113290e7fb5bc0df3e613f7ab54040",-111.93616585,33.41790432)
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
    s.B.c=T(*CENTRE)  # outward-normal reference = modelled centre (offset/shrunk ranges)
    # Stage 1: H plan - central block + east/west wings projecting north
    flatblock(s,-17,14,-16,18,7.8,par=0.5)
    flatblock(s,14,26,-12,25,7.8,par=0.5)
    flatblock(s,-28,-17,-12,25,7.8,par=0.5)
    # Stage 2: tall Moderne windows between pilasters; 4-pair entry north centre
    wins(s,segN(-16,-8.5,18),3,1.05,1.6,6.2); wins(s,segN(8.5,13,18),2,1.05,1.6,6.2); wins(s,segN(-8,8,18),6,1.05,5.5,6.4)
    wins(s,segN(15,25,25),4,1.05,1.6,6.2); wins(s,segN(-27,-18,25),4,1.05,1.6,6.2)
    wins(s,segE(26,-11,24),12,1.05,1.6,6.2); wins(s,segW(-28,-11,24),12,1.05,1.6,6.2)
    wins(s,segS(-16,13,-16),10,1.05,1.6,6.2)
    wins(s,segS(15,25,-12),4,1.05,1.6,6.2); wins(s,segS(-27,-18,-12),4,1.05,1.6,6.2)
    wins(s,segE(14,19,24),2,0.95,1.6,6.2); wins(s,segW(-17,19,24),2,0.95,1.6,6.2)
    for i,u in enumerate((-6.5,-2.2,2.2,6.5)):
        s.win(segN(u-1.1,u+1.1,18),0.5,1.7,0.2,3.6,'door')
        s.win(segN(u-1.1,u+1.1,18),0.5,1.05,3.8,5.2)  # transom light
    # Stage 3: pilaster strips + scored-stucco horizontal bands + parapet cap
    for u in range(-15,14,4): s.box(u-0.3,u+0.3,18,18.14,0,7.3,mat="trim")
    for (a,b,c,dd) in ((-17,14,-16,18),(14,26,-12,25),(-28,-17,-12,25)):
        s.band(a,b,c,dd,6.7,7.1,mat="trim",off=0.1)
        s.band(a,b,c,dd,1.15,1.4,mat="trim",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
