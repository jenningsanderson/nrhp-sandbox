#!/usr/bin/env python3
"""Industrial Arts Building (85002168), ASU Campus (Bldg. 4), Tempe.
Evidence: 1914 Industrial Arts (now School of Human Evolution & Social Change): H-shaped 2-story reinforced concrete faced tan brick, Neo-Classical Revival, central entry recessed 55ft facing east mall, watertable, brick band courses, decorative cornice, windows single and paired (sun-screened). Text+photo viewed.
Match: candidate named Sch. Human Ev. Soc. Chg = this building renamed, 9.6m, H outline; score 30 assumptive by name convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85002168"; NAME="Industrial Arts Building"; GERS="2d0a2190-db95-4f1a-bc8d-9cdba15c4d17"
ANG=0; EAVE=9.8; TOTAL=10.9
WALL=[0.76, 0.64, 0.48, 1]; ROOF=[0.72, 0.68, 0.62, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.93553469,33.42057718); CENTRE=(4, 1)
FOOTPRINTS=[{'gersId': '2d0a2190-db95-4f1a-bc8d-9cdba15c4d17', 'version': 2, 'outline': [[-111.9357297, 33.4205126], [-111.9357293, 33.4203935], [-111.9352572, 33.4203948], [-111.9352577, 33.4205179], [-111.9354505, 33.4205174], [-111.935451, 33.4206483], [-111.9352593, 33.4206487], [-111.9352597, 33.4207725], [-111.9357309, 33.4207714], [-111.9357305, 33.4206504], [-111.935683, 33.4206505], [-111.9356825, 33.4205127], [-111.9357297, 33.4205126]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("0103000000010000000d00000056d9d2fee2fb5bc029475c5bd3b540402d5a25fde2fb5bc0baf94674cfb540404ed60341dbfb5bc048b42e7fcfb5404042b51c43dbfb5bc0f9f0d187d3b54040b821c66bdefb5bc01133a083d3b54040ac00df6ddefb5bc01bcfb1cdd7b54040e9b1d249dbfb5bc06ecd0cd1d7b540401331804bdbfb5bc030478fdfdbb54040d356db03e3fb5bc0cb0b55d6dbb54040aad72d02e3fb5bc050864fdfd7b54040151bf33ae2fb5bc0e54526e0d7b54040213cda38e2fb5bc0be06335cd3b5404056d9d2fee2fb5bc029475c5bd3b54040",-111.93553469,33.42057718)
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
    # Stage 5 fix: true symmetrical H plan from footprint outline --
    # projecting north/south wings, connector recessed ~55ft (17.9m)
    # west of wing tips; west wing is full width, not a sliver.
    flatblock(s,-18.2,25.6,7.9,21.6,9.8,par=0.45)    # north wing
    flatblock(s,-18.1,25.8,-20.3,-6.6,9.8,par=0.45)   # south wing
    flatblock(s,-13.8,7.8,-6.6,7.9,9.8,par=0.45)      # recessed connector
    def pw(seg,n,z0,z1):  # paired windows
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); d=0.58/L
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t-d,0.92,z0,z1); s.win(seg,t+d,0.92,z0,z1)
    for z0,z1 in ((1.3,3.9),(5.6,8.4)):
        pw(segN(-17,24.5,21.6),11,z0,z1); pw(segS(-17,24.5,-20.3),11,z0,z1)
        pw(segE(25.6,9.2,20.4),3,z0,z1); pw(segE(25.8,-19.2,-7.8),3,z0,z1)
        pw(segW(-18.2,9.2,20.4),3,z0,z1); pw(segW(-18.1,-19.2,-7.8),3,z0,z1)
        pw(segS(9,24.8,7.9),4,z0,z1); pw(segN(9,24.8,-6.6),4,z0,z1)  # court faces
        pw(segW(-13.8,-5.5,6.8),3,z0,z1)                              # west court
        pw(segE(7.8,-6,-2.2),1,z0,z1); pw(segE(7.8,3.5,7.3),1,z0,z1)
    pw(segE(7.8,-1.6,2.9),1,5.6,8.4)
    # central entry recessed between wings: 4 Doric columns + pediment
    s.win(segE(7.8,-1.6,2.9),0.5,1.9,0.35,4.2,'door')
    s.win(segE(7.8,-1.6,2.9),0.5,1.05,4.35,5.15)
    s.box(7.8,12.2,-3.2,4.5,0,0.35,mat="trim")
    for v in (-2.6,-0.43,1.73,3.9): s.column(11.6,v,0.35,5.2,0.28,mat="trim")
    s.box(7.8,12.3,-3.4,4.7,5.2,5.65,mat="trim")
    s.pyramid(10.05,0.65,2.25,4.05,5.65,7.0,mat="trim")
    s.box(12.2,12.9,-2.2,3.5,0,0.24,mat="trim"); s.box(12.9,13.6,-2.2,3.5,0,0.12,mat="trim")
    for (a,b,c,dd) in ((-18.2,25.6,7.9,21.6),(-18.1,25.8,-20.3,-6.6),(-13.8,7.8,-6.6,7.9)):
        s.band(a,b,c,dd,0.7,1.05,mat="trim",off=0.09)
        s.band(a,b,c,dd,4.85,5.15,mat="trim",off=0.09)
        s.band(a,b,c,dd,9.15,9.8,mat="trim",off=0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
