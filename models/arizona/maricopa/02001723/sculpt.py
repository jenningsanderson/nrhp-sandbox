#!/usr/bin/env python3
"""Hunt Bass Hatchery Caretaker's House (02001723), Phoenix Zoo Grounds, 455 N. Galvin Pkwy., Phoenix.
Evidence read/viewed: 1935 CCC cobblestone caretaker house 23.5x25.3ft, porch 6.5ft deep on three cobble piers, two front doors, eaves 10ft peak 17ft, small off-centre chimney, asphalt shingle roof, wood casements. Photo 1 viewed.
MATCH: only nearby footprints are large zoo buildings; house modelled shrunk at west end of 708m2 merged/modern-complex footprint toward point; identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02001723"; NAME="Hunt Bass Hatchery Caretaker's House"; GERS="1c28b236-7671-4ddd-ae79-d22ea27592fa"
ANG=0; EAVE=3.05; TOTAL=5.18
WALL=[0.52, 0.44, 0.36, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-111.94727206,33.45210378)
FOOTPRINTS=[{'gersId': '1c28b236-7671-4ddd-ae79-d22ea27592fa', 'version': 1, 'outline': [[-111.9472432, 33.4521783], [-111.9472347, 33.4521799], [-111.9472116, 33.4520939], [-111.9471355, 33.4521082], [-111.9471673, 33.4522266], [-111.9472435, 33.4522123], [-111.9472408, 33.4522027], [-111.9472494, 33.4522011], [-111.9472535, 33.4522163], [-111.9473921, 33.4521906], [-111.9474515, 33.4521844], [-111.9474235, 33.4521366], [-111.9474385, 33.4521358], [-111.9474117, 33.4520967], [-111.9474273, 33.4520975], [-111.947402, 33.4520607], [-111.9474141, 33.4520567], [-111.9473903, 33.4520172], [-111.9473525, 33.4519402], [-111.9471921, 33.4519666], [-111.9471844, 33.4519465], [-111.9471041, 33.4519587], [-111.9471258, 33.4520268], [-111.9470923, 33.4520331], [-111.9471072, 33.4520882], [-111.9472136, 33.4520682], [-111.9472432, 33.4521783]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001b000000f056f1a19ffc5bc0fe3a81fae0b94040ba884a7e9ffc5bc04b34ed07e1b940401419671d9ffc5bc04d9c8136deb940405c5837de9dfc5bc070a076aedeb94040cd5598639efc5bc0ceb0ac8fe2b940404f7633a39ffc5bc0aaacb717e2b94040f65be0979ffc5bc0dad42fc7e1b94040f689f2bb9ffc5bc08ddbc3b9e1b9404061e124cd9ffc5bc0ec9b4539e2b94040487f7912a2fc5bc08147af61e1b94040f4c29d0ba3fc5bc075e1ac2de1b940408ffd2c96a2fc5bc08e29b39cdfb940402a1e17d5a2fc5bc0e72cfd95dfb9404042d6ae64a2fc5bc09490fe4ddeb940409b351da6a2fc5bc03b8db454deb940408f8aff3ba2fc5bc047270120ddb940403cd1bf6ea2fc5bc0063873fedcb940400cc3ec0aa2fc5bc0609d19b3dbb940402a52616ca1fc5bc0b55f2d2dd9b94040e4219dcb9efc5bc031f1a20adab94040025251ab9efc5bc055850662d9b9404015da835a9dfc5bc043d25dc8d9b94040a90c88b59dfc5bc03075a103dcb94040c7b205299dfc5bc0d19a7a38dcb94040987384679dfc5bc029f4b006deb94040e494ca259ffc5bc0e247eb5eddb94040f056f1a19ffc5bc0fe3a81fae0b94040",-111.94727206,33.45210378)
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
    s.B.c=T(-11.4,0)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-15,-7.8,-4,3.7,0,3.05); s.roof_gable(-15,-7.8,-4,3.7,3.05,5.18,axis='u',over=0.4)
    s.box(-15,-7.8,-6,-4,0,0.25,mat='trim'); s.roof_shed_v(-15,-7.8,-6,-4,2.7,3.1,over=0.2)
    # Stage 2: openings/features
    for u in (-13.2,-9.8): wa(s,u,-4,'x',1.0,0.25,2.5,'door')
    wa(s,-11.5,-4,'x',1.1,1.0,2.5)
    for v in (-2,1.5): wa(s,-15,v,'y',1.0,1.0,2.5); wa(s,-7.8,v,'y',1.0,1.0,2.5)
    wa(s,-11.5,3.7,'x',1.0,0.25,2.5,'door')
    # Stage 3: materials/refinement
    for u in (-14.6,-11.5,-8.2): s.box(u-0.23,u+0.23,-6.05,-5.55,0,2.7,mat='wall')  # narrower piers, doors/window clear
    s.chimney(-11,0,4.2,5.9,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.05m/total 5.18m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
