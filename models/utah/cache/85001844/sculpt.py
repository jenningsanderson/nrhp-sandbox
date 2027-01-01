#!/usr/bin/env python3
"""Logan High School Gymnasium (162 W. 100 South, Logan).
Evidence: 1935-36 Logan High School Gymnasium: Art Deco, flat roof over large rectangular plan, projecting flat-roofed square towers at front corners, flat-roofed entrance porch symmetrically on principal facade under low parapet with large pediment over transomed doors on low-relief brick piers, sides divided into vertical window bays by square piers with cast caps breaking through fluted cornice (crenelated), paired round-arched side windows, rear classroom section. Photo p.1 viewed (entrance porch, long bay-divided side, corner tower).
MATCH: Point-in-footprint 14072 m2 score 90 but trace is whole school campus merged; gymnasium block modelled in south-east portion only, do not fill merged trace, identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="85001844"; NAME='Logan High School Gymnasium'; GERS="2695c9da-d23b-42c8-99e2-f87e8cd610c1"
ANG=0; EAVE=10.5; TOTAL=11.4
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.83961822, 41.72885495)
FOOTPRINTS=[
 {'gersId': '2695c9da-d23b-42c8-99e2-f87e8cd610c1', 'version': 1, 'outline': [[-111.8404714, 41.728691], [-111.8404728, 41.7286332], [-111.8403725, 41.7286287], [-111.8403678, 41.7286017], [-111.8403512, 41.7285765], [-111.8403169, 41.7285551], [-111.8402809, 41.7285445], [-111.8402391, 41.7285423], [-111.8401956, 41.7285535], [-111.8401694, 41.7285709], [-111.8401485, 41.7285961], [-111.8401377, 41.7286249], [-111.8400864, 41.7286254], [-111.8400866, 41.7286353], [-111.8400483, 41.7286351], [-111.8400487, 41.7286258], [-111.8400027, 41.7286239], [-111.8400093, 41.7284362], [-111.8400057, 41.7284074], [-111.8399965, 41.7283887], [-111.8399806, 41.7283724], [-111.8399508, 41.7283551], [-111.8399182, 41.7283485], [-111.8398856, 41.7283468], [-111.8398486, 41.7283532], [-111.8398167, 41.7283694], [-111.8397953, 41.7283916], [-111.8397839, 41.7284141], [-111.8397768, 41.728426], [-111.8390092, 41.7284108], [-111.839002, 41.72855], [-111.8385955, 41.7285438], [-111.8385912, 41.7286715], [-111.8382693, 41.7286623], [-111.8382543, 41.7287116], [-111.8382479, 41.7287796], [-111.8382483, 41.7288675], [-111.8382601, 41.7289283], [-111.8383902, 41.7289322], [-111.8383848, 41.7290574], [-111.8383915, 41.7291053], [-111.8384056, 41.7291493], [-111.8384269, 41.7291982], [-111.838453, 41.7292566], [-111.8384932, 41.7293093], [-111.8387595, 41.7292405], [-111.8387729, 41.729267], [-111.8388819, 41.7292385], [-111.8388849, 41.7292446], [-111.8389228, 41.7292333], [-111.8389265, 41.7292426], [-111.839042, 41.7292142], [-111.839169, 41.7291831], [-111.8391651, 41.7291723], [-111.8391933, 41.7291648], [-111.8392044, 41.7291911], [-111.8392204, 41.7292265], [-111.8392501, 41.7292187], [-111.8393382, 41.7291962], [-111.8395246, 41.7291433], [-111.8396039, 41.7293262], [-111.8396825, 41.72932], [-111.8397566, 41.7293002], [-111.8398443, 41.7292661], [-111.839916, 41.729233], [-111.8398913, 41.7291705], [-111.840077, 41.7291254], [-111.8401897, 41.7290969], [-111.8402132, 41.7291575], [-111.840279, 41.7291543], [-111.8403401, 41.7291429], [-111.8404374, 41.7291176], [-111.8404999, 41.7290985], [-111.8405588, 41.7290709], [-111.8404777, 41.7288866], [-111.8405858, 41.7288565], [-111.8405468, 41.7287803], [-111.8404687, 41.7287979], [-111.8404702, 41.7287378], [-111.8404969, 41.7287379], [-111.8404968, 41.7286906], [-111.8404714, 41.728691]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000520000004b0e8e48caf55bc0dcf126bf45dd44405d4b6d4ecaf55bc0d1634ada43dd44404cfdbca9c8f55bc0a8b68ab443dd444022670696c8f55bc0aea70cd242dd4440e1496650c8f55bc02c11a8fe41dd4440acf188c0c7f55bc0c1ea234b41dd4440053d8a29c7f55bc0209738f240dd444083d4377ac6f55bc05620c4df40dd44408f0fc4c3c5f55bc073f1b73d41dd44406506e055c5f55bc09d28aecf41dd444024d236fec4f55bc01fbf12a342dd4440bf68ead0c4f55bc09046aa9443dd44401f74bff9c3f55bc07804dc9843dd4440b43396fac3f55bc0071be8eb43dd4440dee3f159c3f55bc0dd9b3aea43dd444007639f5bc3f55bc0cc02379c43dd44404f43af9ac2f55bc0c0ca468c43dd44407ff55db6c2f55bc07b1cbc653ddd4440087d44a7c2f55bc00b9524743cdd44404910ae80c2f55bc052a346d73bdd44409191fd3dc2f55bc08ea78a4e3bdd4440f00f00c1c1f55bc0fa2f6bbd3add44402c144438c1f55bc09bcb0d863add4440681888afc0f55bc0b812cb773add4440d9a55714c0f55bc0eef77aad3add44409e488b8ebff55bc01d3460353bdd44406935c934bff55bc02f579aef3bdd4440458df804bff55bc0ffb858ac3cdd444021fc30e7bef55bc02ec72b103ddd4440c3c2a453b2f55bc0cf06aa903cdd4440d4d17135b2f55bc01ac05b2041dd4440a8c4758cabf55bc00e5a59ec40dd4440a8ad6c7aabf55bc07d03931b45dd4440692f4734a6f55bc0012a66ce44dd4440cf0e5df5a5f55bc0a01bf56b46dd4440341c85daa5f55bc0f9fe61a648dd44405e9b32dca5f55bc003cfbd874bdd4440abc2b00da6f55bc07fd0c4854ddd44405d925e2fa8f55bc02c007ca64ddd4440aa5db818a8f55bc012f4bcc051dd4440a46fd234a8f55bc08e6b8d5253dd44402132f66fa8f55bc05eb3a6c354dd44408ce54cc9a8f55bc0aaa6da5d56dd4440eb8ec536a9f55bc032b2bf4758dd4440c7fa61dfa9f55bc09615d4015add4440656d533caef55bc09835b1c057dd444059918774aef55bc0a986fd9e58dd4440356db53db0f55bc0f73deaaf57dd4440eda64a4ab0f55bc06ee415e357dd44409a7741e9b0f55bc0bb534b8457dd4440db4fc6f8b0f55bc0cdec4ed257dd44401c7e37ddb2f55bc0b06312e456dd44404ab4e4f1b4f55bc0e0a52fdf55dd4440741c89e1b4f55bc016d3968455dd44406ea1d057b5f55bc07bb2ac4555dd4440322a5f86b5f55bc063844b2256dd4440b5087bc9b5f55bc03370404b57dd44408b2a0d46b6f55bc0d910d20957dd444025d291b7b7f55bc009af134d56dd4440004c63c5baf55bc07bcc519154dd44400506ff11bcf55bc0d88e988f5add44408121ab5bbdf55bc0cc28965b5add444069667792bef55bc0aefb7db559dd4440d98e4e02c0f55bc06dca709758dd4440c7d8092fc1f55bc0fd14c78157dd44407a6c70c7c0f55bc09f5a7d7555dd4440cb4752d2c3f55bc06ad729fb53dd4440e8fb04abc5f55bc0b88e160c53dd4440b8ea950dc6f55bc00a11700855dd4440ff209221c7f55bc06f1e98ed54dd44401dc1d721c8f55bc028cef68d54dd444075d5f2b9c9f55bc01178bbb953dd4440a4b217c0caf55bc00588821953dd44405c1723b7cbf55bc08ffbfb3152dd44401ba1fa62caf55bc00fbff6274cdd4440d91e6228ccf55bc00f7d772b4bdd44407a30ce84cbf55bc00a3c41ac48dd4440f2f33a3dcaf55bc05ef2e43f49dd4440ce908543caf55bc0f32dbd4747dd4440ec7882b3caf55bc088ed934847dd4440211917b3caf55bc089f3cbbb45dd44404b0e8e48caf55bc0dcf126bf45dd4440',-111.83961822,41.72885495)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0

def build():
    if not getattr(Builder,'_ut17_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut17_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def X(f): return U0+f*Wd
    def Y(f): return V0+f*Dp
    def vol(u0,u1,v0,v1,h0,h1,mat='wall'): s.walls(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat)
    def slab(u0,u1,v0,v1,h0,h1,mat='trim'): s.box(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat)
    def flat(u0,u1,v0,v1,h,par=0.45):
        slab(u0,u1,v0,v1,h-0.28,h,mat='roof')
        if par: s.band(X(u0),X(u1),Y(v0),Y(v1),h,h+par,mat='wall',off=0.02)
    def gable(u0,u1,v0,v1,eave,ridge,axis='u',over=0.32):
        s.roof_gable(X(u0),X(u1),Y(v0),Y(v1),eave,ridge,axis=axis,over=over)
    def hip(u0,u1,v0,v1,eave,ridge,inset=2.2,over=0.32):
        s.roof_hip(X(u0),X(u1),Y(v0),Y(v1),eave,ridge,inset,over=over)
    def shed(u0,u1,v0,v1,h0,h1,axis='v'):
        if axis=='v': s.roof_shed_v(X(u0),X(u1),Y(v0),Y(v1),h0,h1)
        else: s.roof_shed_u(X(u0),X(u1),Y(v0),Y(v1),h0,h1)
    def pyr(fu,fv,hu,hv,eave,top,mat='roof'): s.pyramid(X(fu),Y(fv),hu,hv,eave,top,mat=mat)
    def cone(fu,fv,r,h0,h1,seg=10): s.cone(X(fu),Y(fv),r,h0,h1,seg=seg)
    def cyl(fu,fv,r,h0,h1,mat='wall',seg=12): s.cyl(X(fu),Y(fv),r,h0,h1,mat=mat,seg=seg)
    def chim(fu,fv,h0,h1,w=0.75,mat='wall'): s.chimney(X(fu),Y(fv),h0,h1,w=w,mat=mat)
    def band(u0,u1,v0,v1,h0,h1,mat='trim',off=0.07): s.band(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat,off=off)
    def winS(u0,u1,v,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u0),Y(v)),(X(u1),Y(v))),t,w,h0,h1,kind)
    def winN(u0,u1,v,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u1),Y(v)),(X(u0),Y(v))),t,w,h0,h1,kind)
    def winE(u,v0,v1,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u),Y(v0)),(X(u),Y(v1))),t,w,h0,h1,kind)
    def winW(u,v0,v1,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u),Y(v1)),(X(u),Y(v0))),t,w,h0,h1,kind)
    def porch(u0,u1,v0,v1,deck,roofh,edge='S',cols=4,roof='flat',rail=True):
        slab(u0,u1,v0,v1,0,deck,mat='trim')
        if roof=='flat': slab(u0-0.01,u1+0.01,v0-0.01,v1+0.01,roofh-0.22,roofh,mat='roof')
        elif roof=='hip': hip(u0,u1,v0,v1,roofh-0.9,roofh,inset=1.4,over=0.25)
        elif roof=='gableS': gable(u0,u1,v0,v1,roofh-0.8,roofh,axis='v',over=0.2)
        elif roof=='shedS': shed(u0,u1,v0,v1,roofh-0.7,roofh,axis='v')
        elif roof=='shedN': shed(u0,u1,v0,v1,roofh,roofh-0.7,axis='v')
        pts=[]
        if edge=='S': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]
        elif edge=='N': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]
        elif edge=='W': pts=[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols)]
        elif edge=='E': pts=[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols)]
        elif edge=='SW': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]+[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(1,cols)]
        elif edge=='SE': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]+[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(1,cols)]
        elif edge=='NW': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]+[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols-1)]
        elif edge=='NE': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]+[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols-1)]
        for fu,fv in pts: s.column(X(fu),Y(fv),deck,roofh-0.22,r=0.11)
        if rail:
            if 'S' in edge: s.rail(((X(u0),Y(v0+0.01)),(X(u1),Y(v0+0.01))),deck,deck+0.85,n=max(5,int(Wd*(u1-u0)/0.45)))
            if 'N' in edge: s.rail(((X(u0),Y(v1-0.01)),(X(u1),Y(v1-0.01))),deck,deck+0.85,n=max(5,int(Wd*(u1-u0)/0.45)))
            if 'W' in edge: s.rail(((X(u0+0.01),Y(v0)),(X(u0+0.01),Y(v1))),deck,deck+0.85,n=max(5,int(Dp*(v1-v0)/0.45)))
            if 'E' in edge: s.rail(((X(u1-0.01),Y(v0)),(X(u1-0.01),Y(v1))),deck,deck+0.85,n=max(5,int(Dp*(v1-v0)/0.45)))
    def stepsS(u0,u1,v,t=0.5,w=2.0,top=0.7): s.steps(((X(u0),Y(v)),(X(u1),Y(v))),t,w=w,top=top,n=4)
    def stepsN(u0,u1,v,t=0.5,w=2.0,top=0.7): s.steps(((X(u1),Y(v)),(X(u0),Y(v))),t,w=w,top=top,n=4)
    def stepsE(u,v0,v1,t=0.5,w=2.0,top=0.7): s.steps(((X(u),Y(v0)),(X(u),Y(v1))),t,w=w,top=top,n=4)
    def stepsW(u,v0,v1,t=0.5,w=2.0,top=0.7): s.steps(((X(u),Y(v1)),(X(u),Y(v0))),t,w=w,top=top,n=4)
    def dormS(fu,v,hb,w=1.0,h=1.4): s.dormer(X(fu),Y(v),'S',hb,w=w,h=h)
    def dormN(fu,v,hb,w=1.0,h=1.4): s.dormer(X(fu),Y(v),'N',hb,w=w,h=h)
    def dormE(u,fv,hb,w=1.0,h=1.4): s.dormer(X(u),Y(fv),'E',hb,w=w,h=h)
    def dormW(u,fv,hb,w=1.0,h=1.4): s.dormer(X(u),Y(fv),'W',hb,w=w,h=h)
    # Stage 5: gym shrunk to ~48x30 m inset in SE of campus trace (was ~93x65 m);
    # no dimensions in nomination cache, size inferred for a 1930s HS gym, labelled.
    vol(0.62,0.87,0.12,0.40,0,10.5); flat(0.62,0.87,0.12,0.40,10.5,par=0.55)
    vol(0.60,0.655,0.08,0.17,0,11.6); flat(0.60,0.655,0.08,0.17,11.6,par=0.4)
    vol(0.835,0.89,0.08,0.17,0,11.6); flat(0.835,0.89,0.08,0.17,11.6,par=0.4)
    vol(0.705,0.785,0.055,0.13,0,5.4); flat(0.705,0.785,0.055,0.13,5.4,par=0.35)
    gable(0.705,0.785,0.055,0.13,5.4,6.7,axis='v',over=0.18)
    winS(0.705,0.785,0.055,[0.32,0.5,0.68],1.5,0.3,4.5,'door')
    winS(0.62,0.87,0.12,[0.10,0.24,0.76,0.90],1.7,4.2,9.3,'arch')
    winS(0.60,0.655,0.08,[0.5],1.2,6.0,10.2,'arch')
    winS(0.835,0.89,0.08,[0.5],1.2,6.0,10.2,'arch')
    # pier-divided paired arched bays both long sides + rear
    for u in (0.62,0.87):
        for fv in (0.155,0.205,0.255,0.305,0.355):
            slab(u-0.004,u+0.004,fv-0.006,fv+0.006,0,10.9,mat='wall')
    winE(0.87,0.12,0.40,[0.13,0.30,0.47,0.64,0.81,0.94],1.6,3.4,9.3,'arch')
    winW(0.62,0.12,0.40,[0.13,0.30,0.47,0.64,0.81,0.94],1.6,3.4,9.3,'arch')
    winN(0.62,0.87,0.40,[0.15,0.32,0.5,0.68,0.85],1.6,3.4,9.3,'arch')
    winE(0.87,0.12,0.40,[0.21,0.55,0.88],1.3,0.8,2.8)
    winW(0.62,0.12,0.40,[0.21,0.55,0.88],1.3,0.8,2.8)
    band(0.62,0.87,0.12,0.40,9.85,10.5,mat='wall',off=0.12)
    stepsS(0.705,0.785,0.055,t=0.5,w=4.2,top=0.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tall gym volume from photo; flat roof kept flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
