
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
    # Largest fix: north bay read as rectangle, not octagonal. Round/octagonal
    # bay drum + larger bay windows + pedimented dormer emphasis.
    s.cyl(-1.0,8.15,1.55,0,3.4,"wall",cone_h=0)
    s.B.hip(-2.75,0.75,6.9,9.45,3.4,4.75,0.9,over=0.2)
    for t in (0.22,0.5,0.78): s.W("N",s.BAY,t,0.95,0.9,2.9,mull=2)
    s.dormer("N",s.MAIN,0.72,1.3,4.7,6.8)
    s.band(s.BAY,3.25,3.45,"trim",0.1)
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
