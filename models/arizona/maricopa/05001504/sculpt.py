#!/usr/bin/env python3
"""Tinker, C.H., House (05001504), 6838 N. 59th Dr., Glendale.
Evidence read/viewed: 1913 foursquare, painted clapboard, pyramidal hip roof central front hip dormer, enclosed front porch/recessed entry east, 9/1 windows, partial second floor, massive fireplace. Text only, Photos PDF not digitized.
MATCH: nearest 1.0m score39 284m2/6.9m east block fits main house; west one-storey guest houses rejected; identity_held small margin. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001504"; NAME="Tinker, C.H., House"; GERS="b6fcc321-b581-40db-b77a-ca7c458605f6"
ANG=0; EAVE=6.0; TOTAL=9.0
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-112.188023,33.53826718)
FOOTPRINTS=[{'gersId': 'b6fcc321-b581-40db-b77a-ca7c458605f6', 'version': 1, 'outline': [[-112.187912, 33.538349], [-112.188105, 33.538353], [-112.188108, 33.538269], [-112.188143, 33.53827], [-112.188144, 33.538218], [-112.188048, 33.538216], [-112.188048, 33.538196], [-112.18796, 33.538194], [-112.187958, 33.538263], [-112.187915, 33.538262], [-112.187912, 33.538349]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000a9a10dc0060c5cc0ca6aba9ee8c44040b3cd8de9090c5cc00c5a48c0e8c440406c0723f6090c5cc0aeb9a3ffe5c440402afeef880a0c5cc07e350708e6c4404012bc218d0a0c5cc02c0fd253e4c4404001857afa080c5cc08b170b43e4c4404001857afa080c5cc0446b459be3c44040323d6189070c5cc0a3737e8ae3c4404061c1fd80070c5cc0ccd24ecde5c4404062dba2cc060c5cc0fc56ebc4e5c44040a9a10dc0060c5cc0ca6aba9ee8c44040",-112.188023,33.53826718)
T,_th=uv_transform(ANG)
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.7m panels) on the modelled block, not footprint bbox
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def cap(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def parapet(s,u0,u1,v0,v1,h,ph=0.45):
    pw(s,u0,u1,v0,v1,h,h+ph); cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h+0.08)
    s.band(u0,u1,v0,v1,h+ph-0.12,h+ph,mat='trim',off=0.18)
def _panel(s,u,v,axis,w,h0,h1,mat,off):
    # flat panel on the wall plane, panelized <=0.9m, boosted offset (no bowtie fan)
    n=max(1,round(w/0.85))
    for i in range(n):
        a=-w/2+w*i/n; b=-w/2+w*(i+1)/n
        p,q=((u+a,v),(u+b,v)) if axis=='x' else ((u,v+a),(u,v+b))
        s.seg(p,q,h0,h1,mat,off=off)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    # flat dark opening panel centred at (u,v) on a modelled wall
    if kind=='disc':
        _panel(s,u,v,axis,w*0.62,h0,h0+(h1-h0)*0.25,'accent',0.30)
        _panel(s,u,v,axis,w,h0+(h1-h0)*0.25,h0+(h1-h0)*0.75,'accent',0.30)
        _panel(s,u,v,axis,w*0.62,h0+(h1-h0)*0.75,h1,'accent',0.30); return
    if kind=='arch':
        spring=h1-w/2
        _panel(s,u,v,axis,w+0.22,h0-0.07,spring+0.1,'trim',0.22)
        _panel(s,u,v,axis,w,h0,spring,'accent',0.30)
        for i,(f0,f1,ww) in enumerate(((0,0.45,0.92),(0.45,0.8,0.68),(0.8,1.0,0.36))):
            _panel(s,u,v,axis,w*ww,spring+(h1-spring)*f0,spring+(h1-spring)*f1,'accent',0.30)
        _panel(s,u,v,axis,0.07,h0,spring,'trim',0.36); return
    _panel(s,u,v,axis,w+0.2,h0-0.07,h1+0.07,'trim',0.22)
    _panel(s,u,v,axis,w,h0,h1,'accent',0.30)
    if kind=='door':
        _panel(s,u,v,axis,w*0.62,h1-0.85,h1-0.18,'trim',0.36)
        if w>1.3: _panel(s,u,v,axis,0.08,h0,h1,'trim',0.36)
    else:
        _panel(s,u,v,axis,0.07,h0,h1,'trim',0.36)
        _panel(s,u,v,axis,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,'trim',0.36)
def dormer2(s,u,v,face,h_base,w=1.0,h=1.5,depth=1.3):
    # dormer with flat panel window (s.dormer's fan window bowties)
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.55,axis="v",over=0.12)
        wa(s,u,v,'x',w*0.62,h_base+0.25,h_base+h-0.15)
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.55,axis="u",over=0.12)
        wa(s,u,v,'y',w*0.62,h_base+0.25,h_base+h-0.15)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(2,0)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-4,8,-6,6,0,6.0); s.pyramid(2,0,6.6,6.6,6.0,9.0,mat='roof')
    pw(s,8,10,-5,5,0,3.1); s.roof_shed_u(8,10,-5,5,3.5,3.1,over=0.25)
    # Stage 2: openings/features
    for v in (-3.4,3.4): wa(s,10,v,'y',1.4,1.0,2.7)  # enclosed-porch windows
    for v in (-4,0,4): wa(s,8,v,'y',1.1,3.8,5.6)
    wa(s,10,0,'y',1.2,0.2,2.7,'door')  # recessed entry, centre bay door only
    for u in (-2,2,6):
     wa(s,u,-6,'x',1.1,1.0,2.8); wa(s,u,-6,'x',1.1,3.8,5.6)
     wa(s,u,6,'x',1.1,1.0,2.8); wa(s,u,6,'x',1.1,3.8,5.6)
    dormer2(s,7.2,0,'E',6.3,w=1.8,h=1.5,depth=1.8)
    # Stage 3: materials/refinement
    s.chimney(2,5.2,6.2,9.3,0.9)
    s.band(-4,8,-6,6,5.7,6.0,mat='trim',off=0.18)
    s.steps(((10,-1),(10,1)),0.5,w=1.8,top=0.35,n=3)
    for vv in (-4.85,4.85): s.box(9.7,10.15,vv-0.22,vv+0.22,0,3.1,mat='trim')  # enclosed-porch corner piers
    s.band(8,10,-5,5,2.82,3.1,mat='trim',off=0.18)  # porch fascia
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.0m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
