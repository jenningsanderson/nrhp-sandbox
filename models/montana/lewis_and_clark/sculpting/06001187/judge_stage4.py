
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
    # Largest fix: NE tower bay / pedimented gables / story material split read weakly.
    # Enlarged tower picture windows+transoms, Gothic trios, first-story band, porch brackets.
    s.W("N",s.TOWER,0.5,2.0,0.95,3.0,mull=3); s.W("E",s.TOWER,0.5,1.7,0.95,3.0,mull=2)
    s.W("E",s.EBAY,0.5,2.1,0.95,3.0,mull=3)
    for face,r in (("E",s.EBAY),("N",s.TOWER)):
        s.B.c=s.C(r); a,b=s.edge(face,r); s.B.strip(a,b,3.02,3.42,"accent",0.1)
    for face,r in (("N",s.MAIN),("E",s.EBAY),("W",s.MAIN)):
        for dt in (-0.16,0,0.16): s.W(face,r,0.5+dt,0.72,4.25,6.2,"gothic")
    s.band(s.MAIN,3.15,3.45,"trim",0.09)  # granite strip marking story/material split
    s.band(s.TOWER,6.0,6.35,"trim",0.14); s.band(s.EBAY,6.3,6.65,"trim",0.14)
    for x in (-3.3,-1.4,0.5,2.1): s.B.box("trim",x-0.34,x+0.34,9.95,10.38,3.15,3.7)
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
