#!/usr/bin/env python3
"""Ojo Caliente Mineral Springs (85003496), NM 414, Ojo Caliente.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Ojo Caliente Mineral Springs: complex incl. c.1860 one-story stone recreation building (stucco east, exposed stone west, shed tin portal full east length, pitched asphalt roof, hipped cupola, 12 east openings) and 1917 Spanish Mission Revival adobe hotel, U-shaped open south, rough cement stucco, raised shaped parapets with molded caps, stepped parapets, recessed central veranda on square columns with shallow arches, three windows each end wing + five central. Photos viewed: historic c.1900 complex, courtyard/bathhouse views.
MATCH: Top candidate score57.1 dist3.8m name 'Ojo Caliente Mineral Springs Resort & Spa' area692m2 - name convergence; footprint is resort complex, hotel/recreation/bathhouse not separable. Modelled as Mission Revival hotel massing with veranda/parapets.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 56.80m at 157.1deg, v 21.08m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003496"; NAME='Ojo Caliente Mineral Springs'; GERS="9fd74c87-2404-4b0a-a527-716e42778edc"
ANG=157.12; EAVE=3.8; TOTAL=5.6; W=56.80; D=21.08; CU=2.36; CV=4.28
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.8, 0.7, 0.57, 1]; ROOF=[0.42, 0.37, 0.32, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-106.05256222, 36.30487684)
FOOTPRINTS=[
 {'gersId': '9fd74c87-2404-4b0a-a527-716e42778edc', 'version': 1, 'outline': [[-106.0526588, 36.3049714], [-106.052717, 36.3049245], [-106.0528215, 36.3050156], [-106.0528942, 36.3049542], [-106.0526213, 36.3047516], [-106.0523095, 36.3047571], [-106.0523153, 36.304833], [-106.0523925, 36.3048271], [-106.0523875, 36.3048686], [-106.0525046, 36.3048653], [-106.0526588, 36.3049714]]},
]
PTS_UV=[(12.05,-6.26), (14.84,0.54), (27.39,-5.09), (30.76,3.70), (-0.50,14.82), (-26.03,3.38), (-22.29,-4.15), (-16.17,-0.85), (-14.80,-5.25), (-5.26,-0.83)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000002ff603c35e835ac0909b864d092742405ebc1fb75f835ac0e49f19c407274240a4c16d6d61835ac089624dc00a2742407ac95a9e62835ac090e33dbd08274240aca4ba255e835ac0acb3b519022742404af1f10959835ac0a6dcd8470227424026a5452259835ac0ecde8ac404274240908312665a835ac09eb70c930427424007ce19515a835ac0e5492def05274240eff8403c5c835ac0b6977ed3052742402ff603c35e835ac0909b864d09274240",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    E=lambda i:(PTS_UV[i],PTS_UV[(i+1)%len(PTS_UV)])
    def wing(u0,u1,v0,v1,h,mat='wall',par=0.34):
        # solid wing + inset flat roof + parapet strips (not a roof slab)
        s.box(u0,u1,v0,v1,0,h,mat=mat)
        s.box(u0+0.18,u1-0.18,v0+0.18,v1-0.18,h,h+0.14,mat='roof')
        if par:
            s.box(u0,u1,v1-0.2,v1,h,h+par,mat=mat); s.box(u0,u1,v0,v0+0.2,h,h+par,mat=mat)
            s.box(u0,u0+0.2,v0,v1,h,h+par,mat=mat); s.box(u1-0.2,u1,v0,v1,h,h+par,mat=mat)
    def upper(u0,u1,v0,v1,h0,h1,mat='wall',par=0.3):
        s.box(u0,u1,v0,v1,h0,h1,mat=mat)
        s.box(u0+0.18,u1-0.18,v0+0.18,v1-0.18,h1,h1+0.14,mat='roof')
        if par:
            s.box(u0,u1,v1-0.2,v1,h1,h1+par,mat=mat); s.box(u0,u1,v0,v0+0.2,h1,h1+par,mat=mat)
            s.box(u0,u0+0.2,v0,v1,h1,h1+par,mat=mat); s.box(u1-0.2,u1,v0,v1,h1,h1+par,mat=mat)
    def portal(u0,u1,vface,vout,h=2.7):
        s.box(u0,u1,min(vface,vout),max(vface,vout),h,h+0.16,mat='roof')
        s.box(u0,u1,vout-0.14,vout+0.14,h-0.28,h,mat='accent')  # beam
        n=max(2,int((u1-u0)/2.6))
        for i in range(n+1): s.column(u0+(u1-u0)*i/n,vout,0,h-0.2,0.16)
    def portal_u(v0,v1,uface,uout,h=2.7):
        s.box(min(uface,uout),max(uface,uout),v0,v1,h,h+0.16,mat='roof')
        s.box(uout-0.14,uout+0.14,v0,v1,h-0.28,h,mat='accent')
        n=max(2,int((v1-v0)/2.6))
        for i in range(n+1): s.column(uout,v0+(v1-v0)*i/n,0,h-0.2,0.16)
    def segportal(i,off,h=2.65):
        a,b=E(i); dx,dy=b[0]-a[0],b[1]-a[1]; L=(dx*dx+dy*dy)**0.5
        nx,ny=dy/L,-dx/L
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        if (mx-CU)*nx+(my-CV)*ny<0: nx,ny=-nx,-ny
        n=max(3,int(L/2.6))
        for k in range(n+1):
            t=0.05+0.9*k/n; s.column(a[0]+dx*t+nx*off,a[1]+dy*t+ny*off,0,h-0.2,0.16)
        for k in range(n*2):
            t=0.05+0.9*(k+0.5)/(n*2); cx,cy=a[0]+dx*t+nx*off/2,a[1]+dy*t+ny*off/2
            s.box(cx-0.9,cx+0.9,cy-0.9,cy+0.9,h,h+0.15,mat='roof')
    def iwin(u,vface,w=1.0,h0=1.0,h1=2.6):
        # proud framed opening centred on the actual wing wall plane
        s.box(u-w/2-0.13,u+w/2+0.13,vface-0.06,vface+0.06,h0-0.1,h1+0.1,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.09,vface+0.09,h0,h1,mat='accent')
        s.box(u-0.04,u+0.04,vface-0.11,vface+0.11,h0,h1,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.11,vface+0.11,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat='trim')
    def idoor(u,vface,w=1.1,h=2.45):
        s.box(u-w/2-0.13,u+w/2+0.13,vface-0.06,vface+0.06,0,h+0.12,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.09,vface+0.09,0.04,h,mat='accent')
        s.box(u-w*0.32,u+w*0.32,vface-0.11,vface+0.11,h-0.95,h-0.22,mat='trim')
    def iwin_u(v,uface,w=1.0,h0=1.0,h1=2.6):
        s.box(uface-0.06,uface+0.06,v-w/2-0.13,v+w/2+0.13,h0-0.1,h1+0.1,mat='trim')
        s.box(uface-0.09,uface+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
        s.box(uface-0.11,uface+0.11,v-0.04,v+0.04,h0,h1,mat='trim')
        s.box(uface-0.11,uface+0.11,v-w/2,v+w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat='trim')
    def idoor_u(v,uface,w=1.1,h=2.45):
        s.box(uface-0.06,uface+0.06,v-w/2-0.13,v+w/2+0.13,0,h+0.12,mat='trim')
        s.box(uface-0.09,uface+0.09,v-w/2,v+w/2,0.04,h,mat='accent')
        s.box(uface-0.11,uface+0.11,v-w*0.32,v+w*0.32,h-0.95,h-0.22,mat='trim')
    # Stage 6: hotel U legible around courtyard, recreation building
    # distinct lower stone volume with pitched roof + 12 openings.
    s.prism(PTS_UV,0,0.9,mat='wall',cap=None)    # merged outline, demoted
    wing(-25,-14.5,-4,6.5,EAVE)          # hotel west end wing
    wing(-13,11,2.5,12.5,4.15)           # hotel central block
    wing(11.5,16,-4,6,3.45)              # hotel east end wing (split inferred)
    s.box(-14.2,11.2,-4.6,2.2,0,0.14,mat='trim')  # U courtyard, open south
    portal(-10.5,10.5,2.4,0.2,h=3.05)    # recessed veranda, square columns
    for t in (0.12,0.28,0.44,0.6,0.76,0.9):
        s.win(((-13,2.5),(11,2.5)),t,1.5,0.35,3.05,'arch')  # shallow veranda arches
    for u in (-22.5,-19.8,-17): iwin(u,-4.0,1.0,1.0,2.65)   # three windows, west wing
    for v in (-2,1,4): iwin_u(v,16.0,0.95,1.0,2.6)          # three, east wing
    for u in (-8,-4,0,4,8): iwin(u,2.5,0.95,3.35,4.05)      # five central, upper
    for i,u in enumerate(range(-12,10,4)):  # stepped shaped parapets, central
        s.box(u,u+3.1,11.9,12.55,4.42,4.85+0.38*(i%2),mat='wall')
    s.box(17.5,29,-5,2.6,0,3.0,mat='accent')        # stone recreation building
    s.roof_gable(17.5,29,-5,2.6,3.0,4.35,axis='u',over=0.3)  # pitched roof
    portal(18,28.5,-4.9,-6.5,h=2.55)     # shed portal, full east length
    for u in (19,21,23,25,27,28.4): iwin(u,-5.0,0.95,0.65,2.55)  # 12 openings: 6 south
    for u in (19,21,23,25,27,28.4): iwin(u,2.6,0.95,0.65,2.55)   # 6 north
    s.box(22.1,24.3,-0.2,1.6,4.1,5.05,mat='accent')  # hipped cupola
    s.pyramid(23.2,0.7,1.45,1.2,5.05,5.85,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
