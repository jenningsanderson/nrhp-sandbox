#!/usr/bin/env python3
"""Wells, Edward, House (79000220), Burlington, Chittenden County, VT.
Evidence: Edward Wells House / UVM Alumni House, Queen Anne brick/stone 80x53ft c.45ft tall, 2.5-story central block, steep truncated hip slate roof tall dormers, half-timbered cross gable east, Tudor entrance porch, 3-story cylindrical SW tower conical slate cap, porte-cochere, service wing.
Match: Chosen 9713cd49 score 22.7, dist 17.3m, area 1225m2, named 'UVM Alumni House'; evidence ['dist 17.3m']. Rejected neighbours: 8078d4bc (18, 259m), d09d3072 (16, 237m).
Footprint problem: named 'UVM Alumni House' point-in; merged with additions/service wing in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 93 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 materials/refinement, stage-5 judge fix (candidate, pending independent re-judge)."""
import math, sys
from pathlib import Path
REF="79000220"; NAME='Wells, Edward, House'; GERS="9713cd49-8af5-48cc-a0a2-f5500c2cb1c1"
ANG=93; EAVE=8.6; TOTAL=16.8; FRONT="S"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-73.20294022799999, 44.474468482666666)
FOOTPRINTS=[{'gersId': '9713cd49-8af5-48cc-a0a2-f5500c2cb1c1', 'version': 1, 'outline': [[-73.2028334, 44.4743852], [-73.2027476, 44.4743888], [-73.2027513, 44.4744343], [-73.2027204, 44.4744355], [-73.2027252, 44.4744944], [-73.2027641, 44.4744928], [-73.2027697, 44.4745616], [-73.2028065, 44.4745601], [-73.2028115, 44.4746221], [-73.2028164, 44.4746219], [-73.2028258, 44.4747344], [-73.2027663, 44.474737], [-73.2027872, 44.4749885], [-73.2030536, 44.4749773], [-73.2030326, 44.4747239], [-73.2029401, 44.4747278], [-73.202931, 44.4746186], [-73.2029367, 44.4746184], [-73.2029327, 44.4745701], [-73.2029787, 44.4745681], [-73.2029744, 44.4745157], [-73.2030088, 44.4745142], [-73.2030124, 44.4745108], [-73.2030169, 44.4745061], [-73.2030211, 44.4745014], [-73.2030249, 44.4744967], [-73.2030283, 44.4744919], [-73.2030312, 44.474487], [-73.2030336, 44.4744821], [-73.2030355, 44.4744771], [-73.2030368, 44.4744721], [-73.2030377, 44.474467], [-73.2030379, 44.4744619], [-73.2030376, 44.4744568], [-73.2030368, 44.4744517], [-73.2030354, 44.4744467], [-73.2030334, 44.4744417], [-73.203031, 44.4744369], [-73.203028, 44.474432], [-73.2030246, 44.4744274], [-73.2030207, 44.4744227], [-73.2030163, 44.4744183], [-73.2030115, 44.4744137], [-73.2030072, 44.4744101], [-73.2030064, 44.4744095], [-73.2030003, 44.4744058], [-73.2029761, 44.4744082], [-73.2029751, 44.4744034], [-73.2029741, 44.4744], [-73.2029728, 44.474397], [-73.2029712, 44.4743941], [-73.2029693, 44.4743914], [-73.2029673, 44.4743891], [-73.202965, 44.474387], [-73.2029625, 44.4743852], [-73.2029598, 44.4743835], [-73.2029568, 44.4743821], [-73.2029538, 44.474381], [-73.2029506, 44.47438], [-73.2029472, 44.4743793], [-73.2029435, 44.4743788], [-73.2029398, 44.4743786], [-73.2029358, 44.4743786], [-73.2029317, 44.4743789], [-73.2029273, 44.4743794], [-73.2029227, 44.4743802], [-73.2029179, 44.4743811], [-73.202915, 44.4743818], [-73.2028961, 44.4743826], [-73.2028936, 44.4743512], [-73.202896, 44.4743511], [-73.2028929, 44.4743122], [-73.2028249, 44.474315], [-73.202828, 44.4743537], [-73.2028308, 44.4743536], [-73.2028334, 44.4743852]]}]
U0,U1,V0,V1=(-17.45, 56.77, -17.25, 7.79)  # footprint bounds in frame (m)
BANDS=[(1.0, 3.4), (4.6, 7.4)]; BAYS_FRONT=3; BAYS_SIDE=4; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000004c00000056e2f038fb4c52c06cda7ba7b83c4640ebd511d1f94c52c05acbaec5b83c46402dae96e0f94c52c0e24c5d43ba3c4640da0efc5ef94c52c0dc476e4dba3c4640ce041e73f94c52c04c11853bbc3c464062934616fa4c52c0ff17192ebc3c4640aa87c32dfa4c52c0fef73b6fbe3c4640a33a1dc8fa4c52c045bea662be3c46402cf015ddfa4c52c0bbbabe6ac03c4640eb45a3f1fa4c52c0923b1169c03c46403e721019fb4c52c0a224c918c43c4640c7ce801ffa4c52c0bf99982ec43c464009032a77fa4c52c0f1bc546ccc3c464072d586d4fe4c52c0d3eb600ecc3c46406641727cfe4c52c09690b4c0c33c4640022379f8fc4c52c042c06be1c33c46400e164ed2fc4c52c06289624dc03c46401f6a36eafc4c52c0380ab54bc03c46407f726fd9fc4c52c0699489b6be3c464037925f9afd4c52c0c89cc2a5be3c4640377b5688fd4c52c0227832eebc3c464037339f18fe4c52c06a3e9de1bc3c4640aeabb827fe4c52c0a5cc17c5bc3c46404282983afe4c52c052a0aa9dbc3c46407839364cfe4c52c0ff733d76bc3c46408471265cfe4c52c0ac47d04ebc3c4640662a696afe4c52c0c35b8c26bc3c464054049376fe4c52c047b071fdbb3c46404effa380fe4c52c0ca0457d4bb3c4640541b9c88fe4c52c0b89965aabb3c46409cf80f8efe4c52c0a62e7480bb3c4640b956d691fe4c52c0ff03ac55bb3c46404e16ad92fe4c52c059d9e32abb3c4640eff66a91fe4c52c0b2ae1b00bb3c46409cf80f8efe4c52c00c8453d5ba3c46408abb3088fe4c52c0fa1862abba3c4640b93fcd7ffe4c52c0e8ad7081ba3c4640bf44bc75fe4c52c000c22c59ba3c4640070b2769fe4c52c083161230ba3c46402552e45afe4c52c0c5a97b09ba3c46404eba884afe4c52c0717d0ee2b93c464084431438fe4c52c0dd8f25bdb93c4640904df223fe4c52c01e238f96b93c46409036e911fe4c52c030325c78b93c46403d388e0efe4c52c0b3b45373b93c46400165f8f4fd4c52c030044a54b93c4640a8d7778ffd4c52c024fa6b68b93c4640c019468bfd4c52c03c0e2840b93c4640d85b1487fd4c52c0789ca223b93c4640907ea081fd4c52c00729780ab93c4640e981ea7afd4c52c02a7524f2b83c4640e465f272fd4c52c078407edbb83c464013ea8e6afd4c52c0190a33c8b83c4640e44ee960fd4c52c0e35295b6b83c46401ff46c56fd4c52c06cda7ba7b83c4640c6d9194bfd4c52c08a213999b83c46400da0843efd4c52c066a77a8db83c46405566ef31fd4c52c0016c4084b83c4640076d8324fd4c52c030f0dc7bb83c464025b44016fd4c52c01fb3fd75b83c4640e4dbbb06fd4c52c036f5cb71b83c4640a20337f7fc4c52c00d761e70b83c4640020c70e6fc4c52c00d761e70b83c464096b43dd5fc4c52c0cbb4a272b83c4640cc3dc9c2fc4c52c0b372d476b83c46406d077eaffc4c52c05a6f8a7db83c464079115c9bfc4c52c0962b1785b83c46408b37328ffc4c52c0a868f68ab83c46401a7fec3ffc4c52c04e65ac91b83c464055247035fc4c52c0c068458ab73c46404f1f813ffc4c52c02ba96e89b73c4640cc858032fc4c52c0028c1d43b63c464020144a15fb4c52c049809a5ab63c4640a3ad4a22fb4c52c0491e3e9fb73c4640c727092efb4c52c0b45e679eb73c464056e2f038fb4c52c06cda7ba7b83c4640",-73.20294022799999,44.474468482666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2

    # ---- stage-5 helpers (explicit rects in footprint frame; front=FRONT)
    def SEG(side,a,b,c,d):
        return {'N':((a,d),(b,d)),'S':((b,c),(a,c)),'E':((b,c),(b,d)),'W':((a,d),(a,c))}[side]
    def WINS(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def GRID(a,b,c,d,fb,sb,bands,kind='rect',w=1.0,door=True):
        back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
        sides=('E','W') if FRONT in 'NS' else ('N','S')
        for bi,(h0,h1) in enumerate(bands):
            for i in range(fb):
                t=(i+0.5)/fb
                if bi==0 and door and abs(t-0.5)<0.6/fb:
                    s.win(SEG(FRONT,a,b,c,d),t,1.5,0.15,min(h1,2.9),'door')
                else: s.win(SEG(FRONT,a,b,c,d),t,w,h0,h1,kind)
            WINS(SEG(back,a,b,c,d),[(i+0.5)/fb for i in range(fb)],w,h0,h1,kind)
            for sd in sides:
                WINS(SEG(sd,a,b,c,d),[(i+0.5)/sb for i in range(sb)],w,h0,h1,kind)
    def BLOCK(a,b,c,d,eave,ridge=None,roof='gable_u',mat='wall',inset=None):
        s.walls(a,b,c,d,0,eave,mat=mat)
        if roof=='gable_u': s.roof_gable(a,b,c,d,eave,ridge,axis='u',gable=mat)
        elif roof=='gable_v': s.roof_gable(a,b,c,d,eave,ridge,axis='v',gable=mat)
        elif roof=='hip': s.roof_hip(a,b,c,d,eave,ridge,inset=inset or min(b-a,d-c)*0.32)
        elif roof=='flat':
            s.box(a-0.15,b+0.15,c-0.15,d+0.15,eave,ridge or eave+0.5,mat='roof')
            s.band(a,b,c,d,eave-0.4,eave,mat='trim',off=0.1)
        elif roof=='mansard':  # steep hip + flat cap
            s.roof_hip(a,b,c,d,eave,ridge,inset=inset or 2.4)
            s.box(a+2.0,b-2.0,c+2.0,d-2.0,ridge-0.25,ridge+0.15,mat='roof')
        elif roof=='gambrel':  # steep lower hip, upper gable
            s.roof_hip(a,b,c,d,eave,eave+(ridge-eave)*0.55,inset=1.6)
            ia,ib,ic,id2=a+1.4,b-1.4,c+1.4,d-1.4
            s.walls(ia,ib,ic,id2,eave+(ridge-eave)*0.4,ridge-1.2,mat=mat)
            s.roof_gable(ia,ib,ic,id2,ridge-1.2,ridge,axis='u' if b-a>=d-c else 'v',gable=mat)
        s.band(a,b,c,d,0,0.6,mat='accent',off=0.07)       # foundation
        s.band(a,b,c,d,eave-0.36,eave,mat='trim',off=0.09) # cornice/entablature
    def PORCH(a,b,c,d,width,depth=1.9,deck=0.35,roofh=3.1,levels=1):
        # front-centred porch/veranda with columns + shed roof slab(s)
        for lv in range(levels):
            ph=deck+lv*(roofh-deck+0.25); pr=ph+roofh-deck
            if FRONT in 'NS':
                pa,pb=uc-width/2,uc+width/2; pv=d if FRONT=='N' else c; sgn=1 if FRONT=='N' else -1
                lo,hi=min(pv,pv+sgn*depth),max(pv,pv+sgn*depth)
                s.box(pa,pb,lo,hi,ph-0.3,ph,mat='trim')
                s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*(depth+0.2)),max(pv,pv+sgn*(depth+0.2)),pr,pr+0.26,mat='roof')
                n=max(2,int(width//2.4))
                for i in range(n+1): s.column(pa+width*i/n,pv+sgn*(depth-0.25),ph,pr,r=0.12)
            else:
                pa,pb=vc-width/2,vc+width/2; pu=b if FRONT=='E' else a; sgn=1 if FRONT=='E' else -1
                lo,hi=min(pu,pu+sgn*depth),max(pu,pu+sgn*depth)
                s.box(lo,hi,pa,pb,ph-0.3,ph,mat='trim')
                s.box(min(pu,pu+sgn*(depth+0.2)),max(pu,pu+sgn*(depth+0.2)),pa-0.15,pb+0.15,pr,pr+0.26,mat='roof')
                n=max(2,int(width//2.4))
                for i in range(n+1): s.column(pu+sgn*(depth-0.25),pa+width*i/n,ph,pr,r=0.12)
    def SHUTTERS(a,b,c,d,n,bands):
        # dark louvered shutter panels flanking front windows
        seg=SEG(FRONT,a,b,c,d); L=abs(seg[1][0]-seg[0][0])+abs(seg[1][1]-seg[0][1])
        for h0,h1 in bands:
            for i in range(n):
                t=(i+0.5)/n
                if h0<1 and abs(t-0.5)<0.6/n: continue
                for dt in (-0.85/L,0.85/L):
                    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t+dt,0.5,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'accent',0.06)
    def FANLIGHT(a,b,c,d,h=2.9):
        seg=SEG(FRONT,a,b,c,d)
        s.win(seg,0.5,1.5,h,h+0.75,'arch')
        L=abs(seg[1][0]-seg[0][0])+abs(seg[1][1]-seg[0][1])
        for dt in (-1.05/L,1.05/L): s.win(seg,0.5+dt,0.35,0.2,h)
    # ---- stage 5 fix: documented 80x53ft block inside merged outline (was flat slab): truncated hip with tall dormers, half-timbered cross gable, cylindrical SW tower with conical cap, Tudor porch, porte-cochere, stone base.
    a,b,c,d=uc-12.2,uc+12.2,vc-8.1,vc+8.1   # 80x53ft central block
    BLOCK(a,b,c,d,EAVE,12.9,'hip',inset=5.5)  # truncated hip
    s.box(uc-6.5,uc+6.5,vc-2.6,vc+2.6,12.75,13.15,mat='roof')  # truncation cap
    GRID(a,b,c,d,5,4,[(1.0,3.4),(4.6,7.4)],'arch',w=1.15)
    s.band(a,b,c,d,0,1.1,mat='accent',off=0.12)  # stone base
    for i in range(3): s.dormer(uc+(i-1)*6.5,c+0.7,'S',EAVE+0.3,w=1.5,h=2.4)  # tall dormers
    BLOCK(b-1,b+7,vc-6,vc+6,7.6,11.4,'gable_v')  # half-timbered cross gable, east
    for u in (b+0.6,b+2.6,b+4.6,b+6.4):
        s.box(u-0.14,u+0.14,vc-6.15,vc-5.95,1.0,7.6,mat='trim')  # half-timber strips
    WINS(SEG(FRONT,b-1,b+7,vc-6,vc+6),[0.3,0.7],1.05,1.2,3.4)
    # 3-story cylindrical SW tower, conical slate cap
    tu,tv=a+1.2,c+1.2
    s.cyl(tu,tv,3.0,0,13.2,mat='wall',seg=16)
    s.cone(tu,tv,3.45,13.2,16.8,seg=16)
    for h0,h1 in [(1.4,3.6),(4.8,7.0),(8.2,10.4),(11.2,12.8)]:
        s.win(((tu-1.4,tv-2.75),(tu+1.4,tv-2.75)),0.5,1.0,h0,h1,'arch')
    PORCH(a,b,c,d,5.2,depth=2.2,deck=0.45,roofh=3.5)  # Tudor entrance porch
    s.win(SEG(FRONT,a,b,c,d),0.5,1.9,0.15,3.3,'arch')
    s.box(a-5.5,a,c-4.5,c+1.5,3.6,3.95,mat='roof')     # porte-cochere slab
    for v in (c-4.0,c+1.0): s.column(a-5.1,v,0,3.6,r=0.16)
    for u in (a+4,b-4): s.chimney(u,vc,11.4,13.6,w=1.0,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 candidate; heights from documented stories/form (see README); judge stage-3 HELD, re-judge pending.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
