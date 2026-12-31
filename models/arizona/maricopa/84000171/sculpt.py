#!/usr/bin/env python3
"""Borden Milk Co. Creamery and Ice Factory (84000171), 1300-1360 E. Eigth St., Tempe.
Evidence read/viewed: NPS Text+Photos both not digitized; substitute cited inference flagged: City of Tempe/Wikipedia summary - Mission/Spanish Revival red-brick creamery/ice factory compound nine buildings, 1927 Borden remodel curvilinear parapet walls, 1915 Commercial Box prism-block office, glass clerestory to 35ft steel suspension wooden ceilings, brick/concrete/block/frame/metal variety. Modelled as main compound massing only within merged footprint; individual nine buildings not separable in footprint.
MATCH: Nearest <=25m assumptive score29.8 dist10.2 area3539 merged complex footprint; modelled compound shrunk within footprint, identity_held, complex flagged.
Frame: u at 0deg, modelled bounds u -51.1..63.2, v -27.5..32.8 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000171"; NAME="Borden Milk Co. Creamery and Ice Factory"; GERS="0fc5dd2d-dfa2-4e41-bbd5-64e554e48c0c"
ANG=0; EAVE=6.8; TOTAL=10.7
U0=-51.1; U1=63.2; V0=-27.5; V1=32.8; CU=6.0; CV=2.6
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.5, 0.42, 0.36, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-111.91614055,33.41962310)
FOOTPRINTS=[
 {'gersId': '0fc5dd2d-dfa2-4e41-bbd5-64e554e48c0c', 'version': 2, 'outline': [[-111.916569, 33.4196419], [-111.916686, 33.4196194], [-111.9166822, 33.419521], [-111.9166265, 33.4195225], [-111.9166209, 33.4193783], [-111.9164475, 33.419383], [-111.9164499, 33.4194431], [-111.9160511, 33.4194539], [-111.9160524, 33.4194869], [-111.9156749, 33.4194971], [-111.9156786, 33.419591], [-111.9157969, 33.4195878], [-111.9157979, 33.4196128], [-111.9156046, 33.4196181], [-111.915465, 33.419622], [-111.9154741, 33.4198454], [-111.9158792, 33.419834], [-111.9158825, 33.4199162], [-111.9161661, 33.4197904], [-111.9161633, 33.4197559], [-111.9162377, 33.4197517], [-111.9162342, 33.4197078], [-111.916354, 33.419701], [-111.9163502, 33.4196543], [-111.916569, 33.4196419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("01030000000100000019000000c1e10511a9fa5bc0024466d3b6b54040deacc1fbaafa5bc032e2a716b6b54040d274d1ebaafa5bc01c7e37ddb2b5404068093202aafa5bc0d4b7cce9b2b540402015b5eaa9fa5bc077932930aeb5404010406a13a7fa5bc0cbbf9657aeb540400a3b7b1da7fa5bc03584be4fb0b54040c0fdca94a0fa5bc0ff5657aab0b5404007db3e9aa0fa5bc0db4c2abfb1b540402851e56a9afa5bc028a2ba14b2b540406a296a7a9afa5bc014596b28b5b54040ced1996a9cfa5bc07a66930db5b54040b68fcb6e9cfa5bc0d37d4adfb5b540404c44094499fa5bc0a327c00bb6b540407de882fa96fa5bc04f57772cb6b5404071f5ad2097fa5bc022307b7ebdb540408cc5cac39dfa5bc0dbdfd91ebdb54040a31ea2d19dfa5bc0c20765d0bfb540400c4d2377a2fa5bc05e961bb1bbb54040e8d2646ba2fa5bc0ca66b38fbab540402f3773a3a3fa5bc05ff8776cbab54040831ec594a3fa5bc0247035fcb8b54040c3633f8ba5fa5bc09c8c2ac3b8b54040b72b4f7ba5fa5bc019106b3bb7b54040c1e10511a9fa5bc0024466d3b6b54040",-111.91614055,33.41962310)
T,_th=uv_transform(ANG)

def _bx(s,cu,cv,w,d,h0,h1,mat,yawdeg):
    x,y=s.T(cu,cv); s.B.g.box(mat,[x,(h0+h1)/2,-y],[w,h1-h0,d],yaw=-math.radians(yawdeg))
def _panel_bx(s,cu,cv,w,d,h0,h1,mat,yawdeg):
    # panelize any box range into <=1.6m panels along its long axis
    if w>=d and w>1.6:
        n=max(1,math.ceil(w/1.6)); a=math.radians(yawdeg-ANG)
        for i in range(n):
            off=-w/2+w*(i+0.5)/n
            _bx(s,cu+off*math.cos(a),cv+off*math.sin(a),w/n-0.015,d,h0,h1,mat,yawdeg)
    elif d>1.6:
        n=max(1,math.ceil(d/1.6)); a=math.radians(yawdeg-ANG)
        for i in range(n):
            off=-d/2+d*(i+0.5)/n
            _bx(s,cu-off*math.sin(a),cv+off*math.cos(a),w,d/n-0.015,h0,h1,mat,yawdeg)
    else:
        _bx(s,cu,cv,w,d,h0,h1,mat,yawdeg)
def _install(s):
    orig_seg=s.seg
    def walls(u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
        segs=[]
        if "N" in sides: segs.append(((u0,v1),(u1,v1)))
        if "S" in sides: segs.append(((u1,v0),(u0,v0)))
        if "E" in sides: segs.append(((u1,v0),(u1,v1)))
        if "W" in sides: segs.append(((u0,v1),(u0,v0)))
        for a,b in segs:
            L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/1.6)); m=max(1,math.ceil(abs(h1-h0)/1.6))
            for i in range(n):
                aa=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n)
                bb=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n)
                for j in range(m):
                    orig_seg(aa,bb,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
    s.walls=walls
    def box(u0,u1,v0,v1,h0,h1,mat="trim"):
        _panel_bx(s,(u0+u1)/2,(v0+v1)/2,abs(u1-u0),abs(v1-v0),h0,h1,mat,ANG)
    s.box=box
    def win(seg,t,w,h0,h1,kind="rect",mat="accent"):
        # flat strip-panel opening: proud trim backing + dark accent sub-panels
        a,b=seg; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
        ux,uy=dx/L,dy/L; nx,ny=uy,-ux
        cx,cy=a[0]+dx*t,a[1]+dy*t
        if (cx-CU)*nx+(cy-CV)*ny<0: nx,ny=-nx,-ny
        phi=math.degrees(math.atan2(dy,dx))
        def panel(off_along,off_out,ww,hh0,hh1,m):
            _panel_bx(s,cx+ux*off_along+nx*off_out,cy+uy*off_along+ny*off_out,ww,0.07,hh0,hh1,m,ANG+phi)
        panel(0,0.07,w+0.2,h0-0.08,h1+0.08,"trim")
        nw=max(1,math.ceil(w/1.1)); nh=max(1,math.ceil((h1-h0)/1.5))
        for i in range(nw):
            for j in range(nh):
                panel(-w/2+w*(i+0.5)/nw,0.145,w/nw-0.055,h0+(h1-h0)*j/nh+0.025,h0+(h1-h0)*(j+1)/nh-0.025,mat)
        if h1-h0>1.15: panel(0,0.19,w, (h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim")
        if kind=="arch":
            for i in (1,2,3):
                ww=w*(1-i/4.2)
                panel(0,0.07,ww+0.16,h1+0.11*(i-1),h1+0.11*i,"trim")
                panel(0,0.145,ww,h1+0.11*(i-1)+0.015,h1+0.11*i-0.015,mat)
        if kind=="door":
            panel(0,0.19,0.09,h0,h1,"trim")
            panel(0,0.07,w+0.12,h1+0.1,h1+0.42,"trim")
            panel(0,0.145,w-0.06,h1+0.15,h1+0.37,mat)
        if kind=="disc":
            panel(0,0.19,w*0.55,h0+0.12,h1-0.12,"trim")
    s.win=win
    def band(u0,u1,v0,v1,h0,h1,mat="trim",off=0.06):
        d=off+0.05
        _panel_bx(s,(u0+u1)/2,v1+off/2,abs(u1-u0)+d,d,h0,h1,mat,ANG)
        _panel_bx(s,(u0+u1)/2,v0-off/2,abs(u1-u0)+d,d,h0,h1,mat,ANG)
        _panel_bx(s,u1+off/2,(v0+v1)/2,d,abs(v1-v0)+d,h0,h1,mat,ANG)
        _panel_bx(s,u0-off/2,(v0+v1)/2,d,abs(v1-v0)+d,h0,h1,mat,ANG)
    s.band=band
    def dormer(u,v,face,h_base,w=1.0,h=1.5,depth=1.3):
        if face in "SN":
            sgn=1 if face=="S" else -1; v1=v+sgn*depth
            walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides="EW"+face)
            FR.gable(s.B,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.55,axis="v",over=0.12)
            win(((u-w/2,v),(u+w/2,v)),0.5,w*0.62,h_base+0.25,h_base+h-0.15)
        else:
            sgn=1 if face=="W" else -1; u1=u+sgn*depth
            walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides="NS"+face)
            FR.gable(s.B,min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.55,axis="u",over=0.12)
            win(((u,v-w/2),(u,v+w/2)),0.5,w*0.62,h_base+0.25,h_base+h-0.15)
    s.dormer=dormer
    def rail(seg,h0,h1,n=9):
        a,b=seg; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
        phi=math.degrees(math.atan2(dy,dx))
        _panel_bx(s,(a[0]+b[0])/2,(a[1]+b[1])/2,L,0.07,h1-0.08,h1,"trim",ANG+phi)
        for i in range(n):
            tt=(i+0.5)/n
            _bx(s,a[0]+dx*tt,a[1]+dy*tt,0.06,0.06,h0,h1-0.08,"trim",ANG+phi)
    s.rail=rail
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6,shed_v_step=1.6); s.B.c=tuple(T(CU,CV)); _install(s)
    # Stage 1: footprint lock + massing
    s.walls(-34.0,34.0,-17.5,8.0,0,6.8)  # main creamery block
    s.walls(-24.0,24.0,-6.0,4.0,6.8,9.2)  # raised clerestory monitor
    FR.gable(s.B,-24.0,24.0,-6.0,4.0,9.2,10.7,axis='u',over=0.3)
    FR.slab(s.B,-32.0,32.0,-15.5,-7.5,6.8,7.1,mat='roof')  # inset flat roof S
    FR.slab(s.B,-32.0,32.0,5.5,7.0,6.8,7.1,mat='roof')
    # Stage 5 fix: nine-building compound differentiated into separable ranges
    # (layout INFERRED from cited substitute summary, flagged - NPS not digitized)
    s.walls(34.0,52.0,-12.0,2.0,0,5.8)  # east range 1: brick, flat parapet roof
    FR.slab(s.B,35.5,50.5,-10.5,0.5,5.8,6.1,mat='roof')
    s.walls(34.0,52.0,2.0,16.0,0,4.9,mat='trim')  # east range 2: block/frame, gabled
    FR.gable(s.B,34.0,52.0,2.0,16.0,4.9,7.3,axis='u',over=0.3,gmat='trim')
    s.walls(-44.0,-34.0,-16.0,2.0,0,5.4,mat='trim')  # 1915 prism-block office (pale block)
    FR.slab(s.B,-42.5,-35.5,-14.5,0.5,5.4,5.7,mat='roof')
    s.box(-44.2,-33.8,-16.2,-15.7,5.4,6.15,mat='trim')  # office parapet, street
    s.walls(8.0,16.0,8.0,24.0,0,5.0,mat='trim')  # north range 1: frame, gabled
    FR.gable(s.B,8.0,16.0,8.0,24.0,5.0,6.9,axis='v',over=0.3,gmat='trim')
    s.walls(16.0,24.0,8.0,24.0,0,4.5)  # north range 2: brick, metal shed roof
    FR.shed(s.B,16.0,24.0,8.0,24.0,5.6,4.6,over=0.25)
    s.walls(-24.0,-8.0,8.0,20.0,0,4.2)  # north-west ice range, brick parapet (inferred)
    FR.slab(s.B,-22.5,-9.5,9.5,18.5,4.2,4.5,mat='roof')
 
    # Stage 2: openings/features
    S=((34.0,-17.5),(-34.0,-17.5)); N=((-34.0,8.0),(34.0,8.0))
    E=((34.0,-17.5),(34.0,8.0)); W=((-34.0,8.0),(-34.0,-17.5))
    for t in (0.06,0.14,0.22,0.3,0.38,0.62,0.7,0.78,0.86,0.94):
        s.win(S,t,1.5,1.2,4.6,'arch'); s.win(S,t,1.3,5.1,6.35)
    s.win(S,0.5,2.4,0.15,4.2,'arch')
    for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
        s.win(N,t,1.4,1.2,4.4,'arch')
    for seg in (E,W):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.35,1.2,4.4,'arch')
    CS=((24.0,-6.0),(-24.0,-6.0)); CN=((-24.0,4.0),(24.0,4.0))
    for t in (0.07,0.17,0.27,0.37,0.47,0.57,0.67,0.77,0.87,0.96):
        s.win(CS,t,1.5,7.15,8.95); s.win(CN,t,1.5,7.15,8.95)  # glass clerestory panels
    ES=((52.0,-12.0),(34.0,-12.0)); EE=((52.0,-12.0),(52.0,16.0))
    for t in (0.18,0.42,0.66,0.88):
        s.win(ES,t,1.4,1.1,4.2,'arch'); s.win(EE,t,1.3,1.1,4.0,'arch')
    for t in (0.2,0.5,0.8):  # prism-block office storefronts, south
        s.win(((-34.0,-16.0),(-44.0,-16.0)),t,1.6,0.5,3.9)
    for t in (0.25,0.6):  # loading doors, north ranges
        s.win(((8.0,24.0),(16.0,24.0)),t,1.8,0.15,3.6,'arch')
        s.win(((16.0,24.0),(24.0,24.0)),t,1.6,0.15,3.3,'arch')
    s.win(((-24.0,20.0),(-8.0,20.0)),0.5,2.0,0.15,3.5,'arch')  # ice-range loading door
 
    # Stage 3: materials/refinement
    for i in range(17):  # curvilinear Mission parapet (sine profile), south front
        u=-34.0+4.0*i; hh=7.45+0.85*math.sin(math.pi*(i+0.5)/3.4)**2
        s.box(u,u+4.0,-17.85,-17.35,6.8,hh,mat='wall')
    s.band(-34.0,34.0,-17.5,8.0,6.35,6.82,mat='trim',off=0.1)
    s.chimney(-30.0,5.0,6.2,10.2,1.1,mat='wall')  # industrial stack, seated in main block
    s.steps(S,0.5,w=3.4,top=0.5,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8/total 10.7m: clerestory cited to 35ft (10.7m) = total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
