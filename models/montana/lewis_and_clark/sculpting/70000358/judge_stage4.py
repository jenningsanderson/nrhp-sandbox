
#!/usr/bin/env python3
"""Judge stage-4 largest fix (independent judge, sculptor 91207d39-e19f-4f52-9340-e82ad4bf1228).
Additive only; sculpt.py/candidate.gltf/models-by-gers/index.yaml untouched.
Writes candidate-judge.gltf + iteration-4-judge.png (z-buffer render, 0/180 deg)."""
import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import sculpt as s
from manual_lib import Builder
import build_nrhp_models as bm
def stage4():
    # Largest fix: stage-3 X-braces were 2-point degenerate polys (invisible).
    # Proper diagonal quad strips, long sides + gable ends, upper half-timber story.
    for face in "SN":
        s.B.c=s.C(s.MAIN); a,b=s.edge(face,s.MAIN)
        for t in (0.2,0.5,0.8):
            s.B.poly(a,b,t,1.5,[(-.5,3.15),(-.36,3.15),(.5,5.15),(.36,5.15)],"accent",0.09)
            s.B.poly(a,b,t,1.5,[(-.5,5.15),(-.36,5.15),(.5,3.15),(.36,3.15)],"accent",0.095)
    for face in "EW":
        s.B.c=s.C(s.MAIN); a,b=s.edge(face,s.MAIN)
        for t in (0.25,0.75):
            s.B.poly(a,b,t,1.1,[(-.5,3.15),(-.34,3.15),(.5,5.15),(.34,5.15)],"accent",0.09)
            s.B.poly(a,b,t,1.1,[(-.5,5.15),(-.34,5.15),(.5,3.15),(.34,3.15)],"accent",0.095)
def build4():
    s.B=Builder([[-1,-1],[1,-1],[1,1],[-1,1]])
    s.stage1(); s.stage2(); s.stage3(); stage4()
    th=math.radians(s.PHI_DEG); c,si=math.cos(th),math.sin(th)
    for bucket in s.B.g.materials.values():
        p=bucket["positions"]; n=bucket["normals"]
        for i in range(0,len(p),3):
            u,v=p[i],-p[i+2]; p[i]=u*c-v*si; p[i+2]=-(u*si+v*c)
            nu,nv=n[i],-n[i+2]; n[i]=nu*c-nv*si; n[i+2]=-(nu*si+nv*c)
    return s.B
if __name__=="__main__":
    b=build4(); bm.facade_texture=bm.plain_texture(s.TEXTURE) if hasattr(bm,"plain_texture") else s.plain_texture(s.TEXTURE); bm.OUT=HERE
    model={"slug":"candidate-judge","name":s.NAME,"nrhpRef":s.REF,"buildingId":s.GERS,"photoTitle":"","photoCredit":"NRHP nomination (see README.md)","photoPage":"","photoPdfPage":1,"wallColor":s.WALL,"roofColor":s.ROOF,"accentColor":s.ACCENT,"eaveHeightM":s.EAVE,"totalHeightM":s.TOTAL,"heightNote":"Judge stage-4 candidate; not published to models-by-gers/index."}
    print(bm.write_gltf(model,b.g,b""))
