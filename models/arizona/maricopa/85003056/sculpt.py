#!/usr/bin/env python3
"""Union Station (85003056), Fourth Ave. and Southern Pacific RR tracks, Phoenix.
Evidence: Union Station depot: 2-story Mission Revival, 350x100ft, stucco, gable roof Spanish tile, parapet gables/fire walls, arcades with herringbone glazed brick, wood/glass arched windows, central entry with portico, decorative rafter tails. Text+photo viewed: long arcade front, raised central parapet gable.
Match: named candidate score 115; footprint 146m long merged with platforms/wings, modelled documented 107m central range within footprint, identity_held merged-long. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg (metres about anchor); explicit massing/openings below, no generator."""
import math, sys
from pathlib import Path
REF="85003056"; NAME="Union Station"; GERS="af9aa6de-8009-47b8-b7b8-7129d97d1c91"
ANG=0; EAVE=8.2; TOTAL=11.5
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-112.07911839,33.44424456); CENTRE=(0, -9)
FOOTPRINTS=[{'gersId': 'af9aa6de-8009-47b8-b7b8-7129d97d1c91', 'version': 3, 'outline': [[-112.0798838, 33.444265], [-112.0798826, 33.4440521], [-112.0790589, 33.4440552], [-112.0790589, 33.4440409], [-112.078932, 33.4440414], [-112.0787908, 33.444042], [-112.0787909, 33.4440521], [-112.0783085, 33.444054], [-112.0783092, 33.4441832], [-112.0786667, 33.4441818], [-112.0786672, 33.4442728], [-112.0787434, 33.4442725], [-112.0787436, 33.4443074], [-112.0788166, 33.4443071], [-112.0788167, 33.4443311], [-112.0788088, 33.4443312], [-112.0788089, 33.4443532], [-112.0789346, 33.4443527], [-112.0790372, 33.4443523], [-112.079037, 33.4443312], [-112.079032, 33.4443312], [-112.0790319, 33.4443066], [-112.0791238, 33.4443062], [-112.0791238, 33.4442988], [-112.0791488, 33.4442987], [-112.0791487, 33.4442821], [-112.0791848, 33.4442819], [-112.0791848, 33.4442936], [-112.0793575, 33.4442929], [-112.0793574, 33.4442814], [-112.0794074, 33.4442812], [-112.0794074, 33.4442715], [-112.0794284, 33.4442715], [-112.0794283, 33.4442549], [-112.0794952, 33.4442546], [-112.0795022, 33.4442546], [-112.0795023, 33.4442664], [-112.0797725, 33.4442654], [-112.0798838, 33.444265]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.65])
PTS=footprint_from_wkb("01030000000100000027000000bc1ef1d01c055cc0f4e0eeacddb840403fa1e8cb1c055cc02d9cffb2d6b840404c7d0f4d0f055cc033cf00cdd6b840404c7d0f4d0f055cc00fcb0b55d6b84040e7a6cd380d055cc0f8883d59d6b84040714e91e80a055cc07506465ed6b840403caefce80a055cc02d9cffb2d6b84040ed9fa70103055cc039d4efc2d6b84040763e970403055cc060b7befedab8404031f20de008055cc03d3d00f3dab8404025d126e208055cc04d405deeddb84040a7f1c1210a055cc08e01d9ebddb840403cb198220a055cc0762f9c10dfb8404071d8c7540b055cc0b8f0170edfb840403c3833550b055cc0408c6bd7dfb84040c5a810340b055cc0d54b42d8dfb840408f087c340b055cc0bdefce90e0b840407661b5430d055cc0d5319d8ce0b84040b74a0bf20e055cc081334289e0b84040228b34f10e055cc0d54b42d8dfb8404099d53bdc0e055cc0d54b42d8dfb84040cf75d0db0e055cc0cf32e609dfb840407555455d10055cc07c348b06dfb840407555455d10055cc076d377c8deb8404021e120c610055cc0e113a1c7deb840405781b5c510055cc05fd9603cdeb84040c7951f5d11055cc0355ab33adeb84040c7951f5d11055cc03be9d89cdeb840404fcc7a3114055cc029acf996deb84040856c0f3114055cc04d9c8136deb84040dd83c60215055cc0231dd434deb84040dd83c60215055cc0be8575e3ddb84040e917db5a15055cc0be8575e3ddb840401fb86f5a15055cc03b4b3558ddb84040180c097316055cc07d0cb155ddb84040713d659016055cc07d0cb155ddb840403c9dd09016055cc0175badb8ddb84040b1a71dfe1a055cc047df49b0ddb84040bc1ef1d01c055cc0f4e0eeacddb84040",-112.07911839,33.44424456)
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
    # Stage 5 fix: merged 146m footprint flagged, documented 107m range
    # modelled within it; north arcade now open (recessed wall, piers,
    # arched beam) instead of arched windows on the wall plane.
    s.walls(-53,53,-21,0,0,7.6)                    # recessed arcade back wall
    s.roof_gable(-53,53,-21,3,7.6,10.6,axis='u',over=0.4)
    s.walls(-16,16,-21,4,0,8.6)
    s.roof_gable(-16,16,-21,7,8.6,11.5,axis='u',over=0.4)
    s.box(-9,9,6.82,7.0,8.6,10.4,mat="wall"); s.box(-5,5,6.82,7.0,10.4,11.3,mat="wall")
    # open arcade: piers at v=3, arched spandrel beam above
    for u in range(-53,54,6):
        if abs(u)>16: s.box(u-0.42,u+0.42,2.75,3.25,0,5.1,mat="wall")
    for (a,b) in ((-53,-16),(16,53)):
        s.box(a,b,2.72,3.28,5.1,5.85,mat="wall")
        s.box(a,b,2.66,3.34,5.85,6.1,mat="trim")
        u=a+3
        while u<b-2:  # arch crowns between piers (stepped)
            s.box(u-1.7,u+1.7,2.8,3.2,4.55,5.1,mat="trim")
            s.box(u-0.9,u+0.9,2.8,3.2,5.1,5.45,mat="trim"); u+=6
    s.box(-53,53,-0.15,0.05,4.55,5.0,mat="trim")   # herringbone brick band
    wins(s,segN(-52,-17,0),12,1.0,0.4,4.4,'arch'); wins(s,segN(17,52,0),12,1.0,0.4,4.4,'arch')
    wins(s,segN(-52,-17,0),8,0.95,5.6,7.1,'arch'); wins(s,segN(17,52,0),8,0.95,5.6,7.1,'arch')
    wins(s,segN(-15,15,4),9,1.05,0.4,5.2,'arch')
    wins(s,segS(-52,52,-21),24,0.95,1.6,5.8,'arch')
    wins(s,segE(53,-20,0),6,0.95,1.6,5.8,'arch'); wins(s,segW(-53,-20,0),6,0.95,1.6,5.8,'arch')
    s.win(segN(-4,4,4),0.5,2.0,0.2,5.4,'arch')
    # portico colonnade at central entry + rafter tails under eaves
    s.box(-7,7,4,7.6,5.9,6.25,mat="roof")
    for u in (-6.4,-3.2,0,3.2,6.4): s.column(u,7.2,0,5.9,0.2,mat="trim")
    for u in range(-50,53,4): s.box(u-0.1,u+0.1,2.9,3.55,7.25,7.5,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions, photo proportion and Overture height where consistent; flat roofs pale inset behind parapets.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
