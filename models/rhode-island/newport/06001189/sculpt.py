#!/usr/bin/env python3
"""Bourne Mill (06001189), Tiverton, Newport County, RI.
Evidence: Building 1 Main Building 1881: five-story 345x80 ft coursed quarry-faced ashlar granite, shallow gable roof (original mansard/clock tower cap collapsed), five-story central tower double wood freight doors each floor, ornate stair, classical-capital cornice detailing, 12/12 wood sash rectangular openings granite lintels/sills, exposed-rafter overhang cut back sheet-metal cap. Building 2 east ell 1881 four-story granite perpendicular wing, matching 12/12 windows. 23-building complex; only main+ell modelled inset in merged footprint.
Match: Top candidate 36cb9d43 score68.2 dist1.8m polygon-overlap area6532m2 merged mill complex. Confident complex identity, footprint too-big/one-of-several; documented 105x24.4m main building inset centred-west in merged footprint, position approximate within complex.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials candidate; stage-5 fix (judge 3.30): 12/12 windows enlarged to documented mill scale/rhythm with granite lintel/sill trim, central tower projected further with ornate front staircase/balustrade. NO monitor on main (monitor was weave-shed Building 5, collapsed) and NO mansard clock cap (collapsed) - deliberately not added. Too-big flag kept; no GERS/footprint/anchor change."""
import base64, json, struct, sys
from pathlib import Path
REF="06001189"; NAME="Bourne Mill"; GERS="36cb9d43-f12c-4b93-9b61-afc446a73751"
ANG=0; EAVE=18.5; TOTAL=23.5
WALL=[0.64, 0.61, 0.56]; ROOF=[0.52, 0.52, 0.54]; ACCENT=[0.12, 0.16, 0.20]; TRIM=[0.72, 0.68, 0.62]; TEXTURE="ashlar"  # coursed quarry-faced granite
EXTRA={"granite_dark":[0.48,0.45,0.41], "freight":[0.36,0.27,0.19]}
ANCHOR=(-71.1777413, 41.6705892)
FOOTPRINTS=[
 {'gersId': '36cb9d43-f12c-4b93-9b61-afc446a73751', 'version': 2, 'outline': [[-71.17764, 41.671012], [-71.177554, 41.671313], [-71.177874, 41.671364], [-71.177993, 41.670948], [-71.178068, 41.670942], [-71.178081, 41.670896], [-71.17825, 41.670923], [-71.178376, 41.670484], [-71.178178, 41.670453], [-71.178188, 41.670418], [-71.178184, 41.670389], [-71.178139, 41.670382], [-71.177867, 41.670404], [-71.177861, 41.670366], [-71.177806, 41.670357], [-71.177834, 41.670259], [-71.177654, 41.670231], [-71.177685, 41.670123], [-71.177431, 41.670083], [-71.177389, 41.670228], [-71.177618, 41.670265], [-71.177606, 41.670306], [-71.177554, 41.67031], [-71.17756, 41.67035], [-71.177415, 41.670327], [-71.177306, 41.670708], [-71.177365, 41.670717], [-71.177352, 41.67076], [-71.177322, 41.670763], [-71.177337, 41.670861], [-71.177632, 41.670908], [-71.177604, 41.671006], [-71.17764, 41.671012]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000021000000889d29745ecb51c09d9ca1b8e3d5444089d1730b5dcb51c098309a95edd54440c233a14962cb51c01adb6b41efd54440af7ac03c64cb51c087a8c29fe1d54440b41d537765cb51c0a4c16d6de1d544407fc2d9ad65cb51c034828debdfd54440c520b07268cb51c02e910bcee0d544400b992b836acb51c0e23e726bd2d5444078b7b24467cb51c0a7406667d1d544408a22a46e67cb51c02a53cc41d0d54440e92add5d67cb51c0904c874ecfd5444019c91ea166cb51c0dde9ce13cfd544406902452c62cb51c0c58d5bcccfd54440f78e1a1362cb51c0d82c978dced5444016c26a2c61cb51c085d21742ced544407b87dba161cb51c0c26c020ccbd544403b00e2ae5ecb51c0f8e12021cad5444058ffe7305fcb51c011a62897c6d54440fb928d075bcb51c0834d9d47c5d54440e46a64575acb51c0876ef607cad54440944be3175ecb51c0a453573ecbd54440b2648ee55dcb51c002284696ccd5444089d1730b5dcb51c04417d4b7ccd54440fa449e245dcb51c0d26f5f07ced5444078b471c45acb51c01a506f46cdd544409dd843fb58cb51c031957ec2d9d544401f9dbaf259cb51c085effd0ddad5444055f833bc59cb51c084bbb376dbd5444020b75f3e59cb51c0f52ede8fdbd54440bad7497d59cb51c0b894f3c5ded5444047ae9b525ecb51c0f84f3750e0d54440e2e82add5dcb51c0bbb54c86e3d54440889d29745ecb51c09d9ca1b8e3d54440",-71.1777413,41.6705892)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.8])  # ~0.9m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    s.B.c=(-25.8,0.5)  # inset main-block centre: outward normals for openings
    # u east, v north; main 105x24.4m inset west-centre of merged footprint
    s.walls(-38,-13.6,-52,53,0,18.5)                 # Building 1, 5 stories
    s.roof_gable(-38,-13.6,-52,53,18.5,21.0,axis="v")
    s.walls(-42.6,-36.5,-5.0,5.0,0,22.6)             # central tower projected 4.6m west of main face
    s.box(-43.0,-36.2, -5.4,5.4,22.6,23.5,mat="roof")  # flat cap only (mansard/clock collapsed)
    s.walls(-13.6,18,34,52,0,15.0)                   # Building 2 east ell, 4 stories
    s.roof_gable(-13.6,18,34,52,15.0,17.2,axis="u")
    s.walls(15,19,40,46,0,17.5)                      # east dust-chimney tower
    s.box(14.7,19.3,39.7,46.3,17.5,18.1,mat="roof")

    # 12/12 sash grid: 5 floors, regular bays both long faces; tower freight doors
    # documented 12/12 mill sash: 1.7m wide x 2.7m tall, 4.4m bay rhythm, granite lintel/sill trim
    for f in range(5):
        h0=1.25+f*3.55
        for i in range(24):
            v=-50.6+i*4.4
            if abs(v)<6.5: continue
            s.win(((-38,-52),(-38,53)),(v+52)/105,1.7,h0,h0+2.7)
            s.win(((-13.6,53),(-13.6,-52)),(53-v)/105,1.7,h0,h0+2.7)
        s.win(((-42.6,-5.0),(-42.6,5.0)),0.5,3.1,h0-0.55,h0+2.45,"door",mat="freight")
        for u in (-33,-27.5,-22,-16.5):
            s.win(((-38,-52),(-13.6,-52)),(u+38)/24.4,1.7,h0,h0+2.7)
            s.win(((-13.6,53),(-38,53)),(-13.6-u)/24.4,1.7,h0,h0+2.7)
    s.B.c=(2.2,43.0)  # east-ell centre: outward normals for ell openings
    for f in range(4):
        h0=1.25+f*3.55
        for i in range(7):
            u=-9.5+i*4.4
            s.win(((-13.6,34),(18,34)),(u+13.6)/31.6,1.7,h0,h0+2.7)
            s.win(((18,52),(-13.6,52)),(18-u)/31.6,1.7,h0,h0+2.7)
        for v in (38,43,48):
            s.win(((18,34),(18,52)),(v-34)/18,1.7,h0,h0+2.7)
    s.win(((-42.6,-5.0),(-42.6,5.0)),0.5,2.4,19.4,21.9,"arch")  # tower top opening

    for f in range(6):                                # granite string courses / cornice
        h=0.4+f*3.55
        s.band(-38,-13.6,-52,53,h,h+0.28,mat="trim",off=0.09)
    s.band(-42.6,-36.5,-5.0,5.0,21.9,22.6,mat="trim",off=0.16)  # classical-capital cornice
    s.band(-13.6,18,34,52,14.7,15.05,mat="trim",off=0.09)
    s.band(-38,-13.6,-52,53,0,1.2,mat="granite_dark",off=0.12)
    # ornate front staircase + balustrade (documented, survives)
    s.steps(((-42.6,-5.0),(-42.6,5.0)),0.5,w=4.2,top=1.05,n=6)
    for k in range(6):
        hh=1.05*(6-k)/6+0.55; uu=-43.0-k*0.34
        s.box(uu-0.34,uu,-2.45,-2.05,0,hh,mat="trim")
        s.box(uu-0.34,uu, 2.05, 2.45,0,hh,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 18.5m (5 stories), ridge 21m shallow gable, tower 23.5m; ell eave 15m; Overture h9.5 is complex average, rejected for main.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=5,texture_from_stage=3,
                  wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]][:3]+[1]
    if extra:  # append explicit documented-material primitives
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        def add_view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data)
            v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            d["bufferViews"].append(v); return len(d["bufferViews"])-1
        for name,bucket in extra.items():
            pos,norm,uv,idx=(bucket["positions"],bucket["normals"],bucket["uvs"],bucket["indices"])
            pv=add_view(struct.pack(f"<{len(pos)}f",*pos),34962)
            nv=add_view(struct.pack(f"<{len(norm)}f",*norm),34962)
            tv=add_view(struct.pack(f"<{len(uv)}f",*uv),34962)
            iv=add_view(struct.pack(f"<{len(idx)}I",*idx),34963)
            xs,ys,zs=pos[0::3],pos[1::3],pos[2::3]; base=len(d["accessors"])
            d["accessors"].extend([
                {"bufferView":pv,"componentType":5126,"count":len(xs),"type":"VEC3",
                 "min":[min(xs),min(ys),min(zs)],"max":[max(xs),max(ys),max(zs)]},
                {"bufferView":nv,"componentType":5126,"count":len(xs),"type":"VEC3"},
                {"bufferView":tv,"componentType":5126,"count":len(xs),"type":"VEC2"},
                {"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"}])
            d["materials"].append({"name":name,"doubleSided":True,
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name][:3]+[1],
                "roughnessFactor":0.9,"metallicFactor":0}})
            d["meshes"][0]["primitives"].append({
                "attributes":{"POSITION":base,"NORMAL":base+1,"TEXCOORD_0":base+2},
                "indices":base+3,"material":len(d["materials"])-1})
        d["buffers"][0]={"byteLength":len(buf),
            "uri":"data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()}
    p.write_text(json.dumps(d,separators=(",",":")))
    return r
def main():
    print(REF,write_candidate())
if __name__=="__main__":
    main()
