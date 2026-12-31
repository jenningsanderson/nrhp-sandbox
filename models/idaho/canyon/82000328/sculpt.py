#!/usr/bin/env python3
"""Nampa First Methodist Episcopal Church (82000328), 12th Ave., S. and 4th St., Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): L-shaped Romanesque Revival ensemble: 1922 stone gymnasium two-story flat roof stepped parapet tall two-story window strips four bays; 1923 Sunday School two-story low hipped roof stone, round/square windows recessed panels, entrance double door stained lunette; 1938 buff-brick sanctuary 45ft9in x 76ft10in hip-and-ridge, two-story parapeted gabled bays both street elevations large louvered oculus, tripartite round-arched entrance narrow elevation gabled porch, triple round-arched stained windows, flanked narrow bays corner pilasters. Photo view from north.
MATCH: nearest ensemble outline dist7.7m score32.3 area851m2 named Sandstone Event Center, 41.4x28.5m L group; rejected small neighbor rectangles.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -41deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000328"; NAME='Nampa First Methodist Episcopal Church'; GERS="2c843b6d-74ef-4a90-93e0-4b5251ad8851"
ANG=-41; EAVE=8.4; TOTAL=11.6
WALL=[0.82, 0.68, 0.48, 1]; ROOF=[0.38, 0.34, 0.30, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"  # wall=buff brick sanctuary
STONE=[0.62, 0.56, 0.48, 1]  # rusticated stone gymnasium/Sunday School, own textured material (stage 6)
CENTER=(-2, 0)
ANCHOR=(-116.562683167,43.576108500)
FOOTPRINTS=[
 {'gersId': '2c843b6d-74ef-4a90-93e0-4b5251ad8851', 'version': 2, 'outline': [[-116.562689, 43.576067], [-116.562525, 43.576202], [-116.562757, 43.576349], [-116.562991, 43.576156], [-116.562604, 43.575909], [-116.562533, 43.575968], [-116.562689, 43.576067]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P, plain_texture
PTS=footprint_from_wkb("010300000001000000070000006a34b91803245dc005a73e90bcc94540ac8bdb6800245dc0e5f1b4fcc0c9454016a6ef3504245dc0890ad5cdc5c945404f3c670b08245dc074b2d47abfc94540522635b401245dc06d3cd862b7c94540ee7a698a00245dc072c5c551b9c945406a34b91803245dc005a73e90bcc94540",-116.562683167,43.576108500)
T,_th=uv_transform(ANG)
def pediment(s,u0,u1,v,h0,h1):
    s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h0),P(s.T((u0+u1)/2,v),h1))
def new_sculptor():
    s=UVSculptor(PTS,T,_th)
    _CU,_CV=CENTER
    def _plain(seg,t,w,h0,h1,kind='rect',bars=0):
        # Plain sash helper: seated dark glazing + trim surround, outward
        # from the model centre (not merged-envelope centroid). No fan
        # triangulation; bars only where the caller documents them.
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(w_,h0+(h1-h0)*i/9,h0+(h1-h0)*(i+1)/9) for i,w_ in enumerate((.44,.71,.87,.97,1.0,.97,.87,.71,.44))]  # 9-row round oculus, not plus
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if bars>=1 and kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            if bars>=2 and kind!='disc':
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                    else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    return s
def build_massing(s):
    s.walls(-22,-8,-12,11,0,EAVE); s.roof_hip(-22,-8,-12,11,EAVE,TOTAL,6.0,over=0.45)        # buff-brick sanctuary
    s.walls(-17.5,-12.5,-13.2,-12,0,9.6); s.roof_gable(-17.5,-12.5,-13.2,-11.6,9.6,11.2,axis='v',over=0.25)  # front gabled bay
    s.walls(-23.2,-22,-2.5,2.5,0,9.6); s.roof_gable(-23.2,-21.6,-2.5,2.5,9.6,11.2,axis='u',over=0.25)        # west gabled bay
    s.walls(-8,8,-12,2,0,7.4,mat='stone'); s.roof_hip(-8,8,-12,2,7.4,9.6,5.0,over=0.4)       # stone Sunday School
    s.walls(2,19,2,16,0,8.0,mat='stone'); s.box(1.8,19.2,1.8,16.2,8.0,8.55,mat='stone')       # stone gymnasium flat parapet
    s.box(-23.2,-8,-13.2,11,0,0.6,mat='trim'); s.box(-8,8,-12,2,0,0.6,mat='trim'); s.box(2,19,2,16,0,0.6,mat='trim')
def build_openings(s):
    F=((-22,-12),(-8,-12))
    s.win(((-17.5,-13.2),(-12.5,-13.2)),0.5,3.2,4.6,7.8,'arch',bars=2)
    s.win(((-17.5,-13.2),(-12.5,-13.2)),0.5,1.7,8.2,9.9,'disc')       # front oculus in gabled bay
    s.win(((-23.2,-2.5),(-23.2,2.5)),0.5,3.0,4.6,7.8,'arch',bars=2)
    s.win(((-23.2,-2.5),(-23.2,2.5)),0.5,1.7,8.2,9.9,'disc')          # west oculus in gabled bay
    for t in (0.14,0.86): s.win(F,t,1.15,4.8,7.4,'arch'); s.win(F,t,1.15,1.2,3.6,'rect',bars=1)
    for t in (0.36,0.5,0.64): s.win(F,t,1.25,0.6,3.8,'arch')
    SS=((-8,-12),(8,-12))
    for t in (0.18,0.42,0.66,0.88):
        s.win(SS,t,1.3,4.4,6.6,'arch',bars=2); s.win(SS,t,1.3,1.2,3.4,'rect',bars=2)
    s.win(SS,0.06,1.7,0.6,3.4,'door')
    G=((2,2),(19,2))
    for t in (0.16,0.38,0.62,0.86): s.win(G,t,1.7,1.2,6.9,'rect',bars=2)
def build_refinement(s):
    for uu in (-21.6,-8.4): s.box(uu-0.4,uu+0.4,-12.4,-11.9,0.6,EAVE,mat='trim')
    s.chimney(12,12,8.0,11.0,w=1.0,mat='stone')
    s.band(-8,8,-12,2,3.75,4.05,mat='trim',off=0.12)
    s.steps(((-22,-12),(-8,-12)),0.5,w=4.2,top=0.6,n=3)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 11.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # Two-tone materials (stage 6): buff-brick sanctuary in the textured
    # 'wall' material, stone sections in a fifth 'stone' material with its
    # own stone-course texture. The shared writer knows only
    # wall/roof/trim/accent, so the stone bucket is held back and appended
    # as an extra primitive/material after the write. baseColorFactor is
    # white on both textured materials: the texture already carries the
    # colour, and factor=colour would square (darken/orange) it.
    import base64 as _b64, json as _j, struct as _st
    _g=build().B.g; _stone=_g.materials.pop("stone")
    res=write_model(SPEC,_g,HERE,"candidate")
    _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]
    _buf=bytearray(_b64.b64decode(_d["buffers"][0]["uri"].split(",",1)[1]))
    def _view(data,target=None):
        while len(_buf)%4: _buf.append(0)
        _off=len(_buf); _buf.extend(data)
        _v={"buffer":0,"byteOffset":_off,"byteLength":len(data)}
        if target: _v["target"]=target
        _d["bufferViews"].append(_v); return len(_d["bufferViews"])-1
    _tex=plain_texture("stone")(STONE)
    _d["images"].append({"bufferView":_view(_tex),"mimeType":"image/jpeg","name":"stone-texture"})
    _d["textures"].append({"source":len(_d["images"])-1})
    _d["materials"].append({"name":"stone","doubleSided":True,"pbrMetallicRoughness":{
        "roughnessFactor":0.95,"metallicFactor":0,"baseColorFactor":[1,1,1,1],
        "baseColorTexture":{"index":len(_d["textures"])-1}}})
    _pos,_nor,_uv,_idx=_stone["positions"],_stone["normals"],_stone["uvs"],_stone["indices"]
    _xs,_ys,_zs=_pos[0::3],_pos[1::3],_pos[2::3]
    _base=len(_d["accessors"])
    _d["accessors"].extend([
        {"bufferView":_view(_st.pack(f"<{len(_pos)}f",*_pos),34962),"componentType":5126,"count":len(_xs),"type":"VEC3",
         "min":[min(_xs),min(_ys),min(_zs)],"max":[max(_xs),max(_ys),max(_zs)]},
        {"bufferView":_view(_st.pack(f"<{len(_nor)}f",*_nor),34962),"componentType":5126,"count":len(_xs),"type":"VEC3"},
        {"bufferView":_view(_st.pack(f"<{len(_uv)}f",*_uv),34962),"componentType":5126,"count":len(_xs),"type":"VEC2"},
        {"bufferView":_view(_st.pack(f"<{len(_idx)}I",*_idx),34963),"componentType":5125,"count":len(_idx),"type":"SCALAR"}])
    _d["meshes"][0]["primitives"].append({"attributes":{"POSITION":_base,"NORMAL":_base+1,"TEXCOORD_0":_base+2},
        "indices":_base+3,"material":len(_d["materials"])-1})
    _d["buffers"][0]={"byteLength":len(_buf),
        "uri":"data:application/octet-stream;base64,"+_b64.b64encode(bytes(_buf)).decode()}
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
