#!/usr/bin/env python3
"""Generate procedural glTF models for matched NRHP buildings in a state.

NRHP canonical for what the building is (synthesis from nomination text when
public/data/nrhp-enrich/<state>-synthesis.json present: material, color,
roof form, stories, features, each with quoted evidence). Overture roots it:
footprint/height/GERS from pinned release cache. No photo textures.
Output: public/models/<state>/<nrhpRef>.gltf + manifest.json, plus copies in
public/models/by-gers/<gersId>/model.gltf with updated metadata/TASK.md.
"""
import hashlib, json, math, re, shutil, time
from collections import Counter
from pathlib import Path
from shapely import wkb
from shapely.geometry import mapping
import build_nrhp_models as bm

ROOT = Path(__file__).resolve().parent.parent
import sys
STATE = sys.argv[1] if len(sys.argv)>1 else "montana"
OUT = ROOT / f"public/models/{STATE}"
PALETTES = [
    ([0.78,0.70,0.58,1],[0.36,0.30,0.26,1],[0.45,0.38,0.30,1]),
    ([0.62,0.36,0.28,1],[0.30,0.24,0.22,1],[0.55,0.30,0.22,1]),
    ([0.82,0.78,0.70,1],[0.42,0.36,0.30,1],[0.60,0.52,0.42,1]),
    ([0.70,0.62,0.50,1],[0.34,0.30,0.28,1],[0.50,0.42,0.34,1]),
    ([0.58,0.44,0.34,1],[0.28,0.24,0.22,1],[0.48,0.36,0.28,1]),
]

def height_for(row, b):
    if b.get("height"): return float(b["height"]), "overture-height"
    if b.get("num_floors"): return max(2.8, float(b["num_floors"])*3.2), "overture-floors"
    area = row.get("areaM2") or 200
    cls = b.get("class") or ""
    if cls in ("house","detached","residential","semidetached_house"): return (5.6 if area>180 else 4.6), "class-default"
    if cls in ("apartments","office","commercial","retail","school","government"): return 9.0, "class-default"
    if cls in ("warehouse","industrial","hangar"): return 7.0, "class-default"
    if area > 2500: return 9.0, "area-default"
    if area > 700: return 6.5, "area-default"
    if area < 45: return 3.0, "area-default"
    return 5.0, "area-default"


MATERIAL_PALETTES=[
 ("brick",([0.62,0.32,0.24,1],[0.32,0.27,0.24,1],[0.50,0.28,0.20,1])),
 ("terracotta",([0.72,0.42,0.30,1],[0.40,0.30,0.24,1],[0.60,0.36,0.26,1])),
 ("adobe",([0.76,0.60,0.44,1],[0.45,0.36,0.27,1],[0.62,0.48,0.34,1])),
 ("log",([0.45,0.33,0.22,1],[0.30,0.24,0.19,1],[0.38,0.28,0.19,1])),
 ("stucco",([0.88,0.82,0.70,1],[0.48,0.38,0.30,1],[0.70,0.60,0.46,1])),
 ("concrete",([0.66,0.66,0.64,1],[0.40,0.40,0.39,1],[0.52,0.52,0.50,1])),
 ("limestone",([0.80,0.76,0.66,1],[0.42,0.39,0.34,1],[0.64,0.60,0.50,1])),
 ("sandstone",([0.78,0.66,0.50,1],[0.44,0.36,0.28,1],[0.62,0.52,0.38,1])),
 ("granite",([0.58,0.58,0.60,1],[0.36,0.36,0.38,1],[0.46,0.46,0.48,1])),
 ("marble",([0.90,0.89,0.86,1],[0.50,0.50,0.48,1],[0.72,0.71,0.68,1])),
 ("stone",([0.70,0.65,0.56,1],[0.40,0.37,0.32,1],[0.56,0.51,0.43,1])),
 ("clapboard",([0.86,0.83,0.76,1],[0.38,0.34,0.30,1],[0.66,0.62,0.54,1])),
 ("wood",([0.82,0.76,0.66,1],[0.40,0.34,0.28,1],[0.64,0.57,0.47,1])),
 ("frame",([0.84,0.80,0.72,1],[0.40,0.35,0.30,1],[0.66,0.61,0.53,1])),
 ("metal",([0.62,0.64,0.66,1],[0.38,0.40,0.42,1],[0.50,0.52,0.54,1])),
]
COLOR_TINTS={"white":[0.94,0.93,0.90,1],"red":[0.66,0.30,0.22,1],"buff":[0.82,0.72,0.55,1],
 "blond":[0.84,0.74,0.56,1],"gray":[0.62,0.62,0.62,1],"grey":[0.62,0.62,0.62,1],
 "brown":[0.52,0.38,0.27,1],"yellow":[0.86,0.74,0.42,1],"green":[0.42,0.55,0.42,1],
 "blue":[0.45,0.55,0.68,1],"cream":[0.92,0.87,0.74,1],"tan":[0.78,0.66,0.50,1],
 "black":[0.25,0.25,0.26,1],"orange":[0.80,0.50,0.30,1],"pink":[0.85,0.66,0.62,1]}

def syn_value(syn,key):
    v=(syn or {}).get(key)
    return v.get("value") if isinstance(v,dict) else None

def parse_stories(syn):
    v=syn_value(syn,"stories")
    if v is None: return None
    if isinstance(v,(int,float)): return float(v)
    m=re.search(r"\d+(?:\.\d+)?",str(v))
    return float(m.group()) if m else None

def classify_roof(syn,overture_shape):
    v=str(syn_value(syn,"roofForm") or "").lower()
    if v:
        if "mansard" in v: return "mansard"
        if "gambrel" in v: return "gambrel"
        if "conical" in v: return "conical-note"
        if "dom" in v: return "domed-note"
        if any(k in v for k in ("flat","low-slope","low slope","shed")): return "flat"
        if any(k in v for k in ("gabl","hip","pyramidal","jerkin","cross","intersecting","steep","pitched","gable")): return "pitched"
        return "other-note"
    return overture_shape or None

def palette_for(ref,syn,building):
    applied={}
    wall=roof=accent=None
    mat=str(syn_value(syn,"primaryMaterial") or "").lower()
    for key,pal in MATERIAL_PALETTES:
        if key in mat:
            wall,roof,accent=[list(c) for c in pal]; applied["material"]=key; break
    color=str(syn_value(syn,"color") or "").lower()
    # roof-only colors should not tint walls
    if color and "roof" not in color and "shingle" not in color:
        for key,tint in COLOR_TINTS.items():
            if re.search(r"\b"+key+r"\b",color):
                if wall is None: wall,roof,accent=[list(c) for c in PALETTES[2]]
                wall=list(tint); applied["color"]=key; break
    if wall is None:
        wall,roof,accent=[list(c) for c in PALETTES[int(hashlib.md5(ref.encode()).hexdigest(),16)%len(PALETTES)]]
    if building.get("facade_color"):
        try:
            c=building["facade_color"].lstrip("#"); wall=[int(c[i:i+2],16)/255 for i in (0,2,4)]+[1]
            applied["overtureFacadeColor"]=building["facade_color"]
        except Exception: pass
    return wall,roof,accent,applied

def feature_kinds(syn):
    kinds=[]
    for f in (syn or {}).get("features") or []:
        v=str(f.get("value","")).lower()
        if any(k in v for k in ("removed","demolished","gone","historic)")): continue
        if any(k in v for k in ("porch","veranda","porte-cochere","portico")) and "porch" not in kinds: kinds.append("porch")
        if any(k in v for k in ("tower","cupola","turret","dome","steeple","belfry")) and "tower" not in kinds:
            kinds.append("tower")
            if "square" in v: kinds.append("tower-square")
            if any(k in v for k in ("steeple","spire","conical","pointed")): kinds.append("tower-spire")
            if "recessed" in v or "subdued" in v: kinds.append("tower-low")
        if "chimney" in v and "chimney" not in kinds: kinds.append("chimney")
    return kinds

def generic_geometry(feature, eave, roof_shape, stories=None, features=(), photo=None):
    points, _ = bm.project_ring(feature)
    geom = bm.Geometry()
    edge_lengths=[math.hypot(points[(i+1)%len(points)][0]-points[i][0],points[(i+1)%len(points)][1]-points[i][1]) for i in range(len(points))]
    principal=max(range(len(points)),key=lambda i:edge_lengths[i]) if points else -1
    for i in range(len(points)):
        start, end = points[i], points[(i+1)%len(points)]
        dx, dn = end[0]-start[0], end[1]-start[1]
        length = math.hypot(dx, dn)
        if length < 0.4: continue
        outward = [dn/length, -dx/length]
        mid = [(start[0]+end[0])/2, (start[1]+end[1])/2]
        if mid[0]*outward[0]+mid[1]*outward[1] < 0: outward=[-outward[0],-outward[1]]
        normal=[outward[0],0,-outward[1]]
        geom.quad("wall",[start[0],0,-start[1]],[end[0],0,-end[1]],[end[0],eave,-end[1]],[start[0],eave,-start[1]],
                  u=(float(photo["bays"]) if photo and photo.get("bays") and i==principal else max(0.3,length/3.2)), v=(max(0.5,stories) if stories else max(0.4,eave/3.2)), normal=normal)
        for y0,y1 in [(0,0.4),(eave-0.4,eave)]:
            o=0.12
            geom.quad("trim",[start[0]+outward[0]*o,y0,-(start[1]+outward[1]*o)],
                      [end[0]+outward[0]*o,y0,-(end[1]+outward[1]*o)],
                      [end[0]+outward[0]*o,y1,-(end[1]+outward[1]*o)],
                      [start[0]+outward[0]*o,y1,-(start[1]+outward[1]*o)],normal=normal)
    # roof: synthesis roofForm wins; else pitched fan small, flat cap otherwise
    area = abs(bm.signed_area(points))
    photo_roof=str((photo or {}).get("roof","")).lower()
    if "flat" in photo_roof: pitched=False
    elif any(k in photo_roof for k in ("gable","hip","mansard","gambrel","pitched")): pitched=True
    else: pitched = roof_shape in ("pitched","mansard","gambrel","gabled","hipped") or (roof_shape is None and area < 350)
    if pitched:
        rise = min(4.5, max(1.6, math.sqrt(area)*0.24)) if roof_shape=="mansard" else min(3.2, max(1.2, math.sqrt(area)*0.18))
        peak = eave + rise
        cx = sum(p[0] for p in points)/len(points); cn = sum(p[1] for p in points)/len(points)
        for i in range(len(points)):
            a,b = points[i], points[(i+1)%len(points)]
            geom.triangle("roof",[a[0],eave,-a[1]],[b[0],eave,-b[1]],[cx,peak,-cn])
        total = peak
    else:
        for i,j,k in bm.ear_clip(points):
            geom.triangle("roof",[points[i][0],eave,-points[i][1]],[points[j][0],eave,-points[j][1]],[points[k][0],eave,-points[k][1]])
        total = eave
    # evidenced features, inferred placement, modest triangles
    cx = sum(p[0] for p in points)/len(points); cn = sum(p[1] for p in points)/len(points)
    if "porch" in features:
        edges=[]
        for i in range(len(points)):
            a,b=points[i],points[(i+1)%len(points)]; L=math.hypot(b[0]-a[0],b[1]-a[1]); edges.append((L,a,b))
        L,a,b=max(edges)
        if L>3:
            dx,dn=b[0]-a[0],b[1]-a[1]; out=[dn/L,-dx/L]; mid=[(a[0]+b[0])/2,(a[1]+b[1])/2]
            if (mid[0]-cx)*out[0]+(mid[1]-cn)*out[1]<0: out=[-out[0],-out[1]]
            depth=2.2; ph=min(3.2,eave*0.55)
            c=[mid[0]+out[0]*depth/2, ph/2, -(mid[1]+out[1]*depth/2)]
            yaw=math.atan2(-(dn/L),dx/L)
            geom.box("trim",[c[0],0.15,c[2]],[L*0.8,0.3,depth],yaw=yaw)
            geom.box("roof",[c[0],ph,c[2]],[L*0.85,0.18,depth+0.3],yaw=yaw)
            for t in (0.12,0.5,0.88):
                px=a[0]+dx*t+out[0]*(depth-0.15); pn=a[1]+dn*t+out[1]*(depth-0.15)
                geom.box("trim",[px,ph/2,-pn],[0.18,ph,0.18])
    tower_removed = photo and any(k in str(photo.get("tower","")).lower() for k in ("removed","absent","gone","no tower"))
    if "tower" in features and not tower_removed:
        r=max(1.2,min(3.0,math.sqrt(area)*0.14))
        th=max(1.2,eave*0.28) if "tower-low" in features else max(2.2,eave*0.45)
        tx,tn=cx,cn
        if photo and photo.get("tower"):
            a,b=points[principal],points[(principal+1)%len(points)]
            tx,tn=cx+(((a[0]+b[0])/2)-cx)*0.55, cn+(((a[1]+b[1])/2)-cn)*0.55
        if "tower-square" in features:
            geom.box("wall",[tx,total+th/2-0.3,-tn],[r*1.7,th,r*1.7])
            geom.box("trim",[tx,total+th-0.2,-tn],[r*1.85,0.25,r*1.85])
            total=total+th
        elif "tower-spire" in features:
            geom.cylinder("wall",[tx,total-0.5,-tn],r,th,segments=12)
            geom.cone("roof",[tx,total-0.5+th,-tn],r*1.15,r*1.6,segments=12)
            total=total-0.5+th+r*1.6
        else:
            geom.cylinder("wall",[tx,total-0.5,-tn],r,th,segments=12)
            geom.cone("roof",[tx,total-0.5+th,-tn],r*1.05,r*0.7,segments=12)
            total=total-0.5+th+r*0.7
    if photo and "dormer" in str(photo.get("roof","")) and pitched:
        a,b=points[principal],points[(principal+1)%len(points)]
        for t in (0.3,0.5,0.7):
            px,pn=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
            px,pn=px+(cx-px)*0.18,pn+(cn-pn)*0.18
            geom.box("wall",[px,eave+rise*0.35,-pn],[0.9,1.1,0.9])
            geom.cone("roof",[px,eave+rise*0.35+0.55,-pn],0.75,0.6,segments=4)
    if "chimney" in features:
        geom.box("accent",[cx+math.sqrt(area)*0.18,total+0.7,-(cn+math.sqrt(area)*0.1)],[0.7,1.8,0.7])
        total=max(total,total+1.6)
    return geom, total

def main():
    started=time.perf_counter()
    matches=json.loads((ROOT/f"public/data/nrhp-match/{STATE}-matches.json").read_text())
    rows=[r for r in matches["rows"] if r.get("matchStatus")=="matched" and r.get("resourceType")=="building"]
    cache=json.loads((ROOT/f".cache-nrhp-match/overture-{STATE}.json").read_text())
    buildings={b["id"]:b for b in cache["buildings"]}
    OUT.mkdir(parents=True,exist_ok=True)
    # redirect write_gltf output
    bm.OUT = OUT
    syn_path=ROOT/f"public/data/nrhp-enrich/{STATE}-synthesis.json"
    synthesis=json.loads(syn_path.read_text()) if syn_path.exists() else {}
    photo_path=ROOT/f"public/data/nrhp-enrich/{STATE}-photo-synthesis.json"
    photo_syn=json.loads(photo_path.read_text()) if photo_path.exists() else {}
    manifest=[]; skipped=[]; applied_counter=Counter(); conflict_count=0
    old_manifest_path=OUT/"manifest.json"
    old_manual={}
    if old_manifest_path.exists():
        old_manual={m["nrhpRef"]:m for m in json.loads(old_manifest_path.read_text()).get("models",[]) if m.get("applied",{}).get("manual")}
    manual_refs={f.stem for f in (ROOT/"pipeline/manual").glob("*.py") if f.stem!="render_review"}
    for row in rows:
        if row["ref"] in manual_refs:
            print("preserve manual",row["ref"])
            if row["ref"] in old_manual: manifest.append(old_manual[row["ref"]])
            continue
        b=buildings.get(row["buildingId"])
        if not b: skipped.append(row["ref"]); continue
        geom_wkb=wkb.loads(bytes.fromhex(b["geometry_wkb_hex"]))
        feature={"geometry":mapping(geom_wkb),"properties":{"lon":row["lon"],"lat":row["lat"]}}
        eave, hsrc = height_for(row,b)
        syn=synthesis.get(row["ref"])
        wall,roof,accent,applied=palette_for(row["ref"],syn,b)
        stories=parse_stories(syn)
        roof_class=classify_roof(syn,b.get("roof_shape"))
        if syn and syn_value(syn,"roofForm"): applied["roofForm"]=roof_class
        if stories: applied["stories"]=stories
        feats=feature_kinds(syn)
        for f in feats: applied[f"feature:{f}"]=True
        conflicts=[]
        if stories and eave>0 and abs(stories*3.2-eave)/eave>0.40:
            conflicts.append({"type":"stories-vs-height","stories":stories,"impliedHeightM":round(stories*3.2,1),
                              "eaveHeightM":round(eave,2),"note":"Overture height kept; NRHP stories kept for window rows; review."})
            conflict_count+=1
        for k in applied: applied_counter[k.split(":")[0] if not k.startswith("feature") else k]+=1
        photo=(photo_syn.get(row["ref"]) or {}).get("photo")
        if photo and photo.get("bays"): applied["photoBays"]=photo["bays"]
        if photo and any(k in str(photo.get("tower","")).lower() for k in ("removed","absent","gone")):
            applied.pop("feature:tower",None); feats=[f for f in feats if f!="tower"]; applied["photoTowerRemoved"]=True
        if photo and "flat" in str(photo.get("roof","")).lower(): applied["photoRoof"]="flat"
        geom,total=generic_geometry(feature,eave,roof_class,stories=stories,features=feats,photo=photo)
        model={"slug":row["ref"],"name":row["name"],"nrhpRef":row["ref"],"buildingId":row["buildingId"],
               "photoTitle":"","photoCredit":"","photoPage":"","photoPdfPage":0,
               "wallColor":wall,"roofColor":roof,"accentColor":accent,
               "eaveHeightM":round(eave,2),"totalHeightM":round(total,2),
               "heightNote":f"Height source: {hsrc}. NRHP synthesis applied: {applied or 'none'}. Footprint/height Overture; unseen elevations inferred."}
        result=bm.write_gltf(model,geom,b"")
        manifest.append({**{k:model[k] for k in ["slug","name","nrhpRef","buildingId","eaveHeightM","totalHeightM","heightNote"]},
            "city":row.get("city"),"county":row.get("county"),"address":row.get("address"),
            "confidence":row.get("confidence"),"provisional":row.get("provisional"),
            "lon":row["lon"],"lat":row["lat"],"heightSource":hsrc,
            "path":f"models/{STATE}/{row['ref']}.gltf","bytes":result["bytes"],"triangles":result["triangles"],
            "synthesis":syn,"photoSynthesis":photo_syn.get(row["ref"]),"applied":applied,"conflicts":conflicts,
            "provenance":{"overtureRelease":"2026-11-18.0","gersId":row["buildingId"],"nrhpRef":row["ref"],
              "heightSource":hsrc,"method":"NRHP canonical (nomination-text synthesis with evidence) + Overture footprint/height/GERS; procedural glTF, no photo textures; feature placement inferred.",
              "nrhpUrl":f"https://npgallery.nps.gov/AssetDetail/NRIS/{row['ref']}"}})
    # by-gers packets: model copy + metadata synthesis/provenance + TASK.md
    bygers=ROOT/"public/models/by-gers"
    for entry in manifest:
        d=bygers/entry["buildingId"]; d.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(OUT/f"{entry['nrhpRef']}.gltf", d/"model.gltf")
        meta_path=d/"metadata.json"
        meta=json.loads(meta_path.read_text()) if meta_path.exists() else {"gersId":entry["buildingId"]}
        meta["model"]={k:entry[k] for k in entry if k not in ("synthesis",)}
        meta["synthesis"]=entry.get("synthesis"); meta["photoSynthesis"]=entry.get("photoSynthesis"); meta["applied"]=entry.get("applied")
        meta["conflicts"]=entry.get("conflicts"); meta["provenance"]=entry.get("provenance")
        meta["state"]=STATE
        meta_path.write_text(json.dumps(meta,indent=1))
        (d/"TASK.md").write_text(f"""# Agent task: build model for {entry['name']}

NRHP is canonical for what the building is; Overture roots it into place
(footprint/height/GERS in metadata.json, release 2026-11-18.0).

Inputs: metadata.json (NRHP record, match evidence, synthesis with quoted
evidence, applied attributes, conflicts), README.md, model.gltf (current
procedural model). Sources if needed: nomination Text/Photos PDFs at
https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{entry['nrhpRef']}.pdf and
.../Photos/{entry['nrhpRef']}.pdf (sequential polite fetching, stop on 429;
never Overpass; no photo textures).

Output: improved model.gltf here + updated metadata.json/README.md with
synthesized attributes, evidence, conflicts flagged, inference labeled.
Provisional matches stay flagged.
""")
    (OUT/"manifest.json").write_text(json.dumps({"state":STATE,"overtureRelease":"2026-11-18.0",
        "count":len(manifest),"skipped":skipped,"models":manifest},indent=1))
    total_bytes=sum(m["bytes"] for m in manifest)
    print(f"models {len(manifest)} skipped {len(skipped)} totalMB {total_bytes/1e6:.1f} avgKB {total_bytes/max(1,len(manifest))/1024:.0f} time {time.perf_counter()-started:.1f}s")
    print("applied",dict(applied_counter),"conflicts",conflict_count)

if __name__=="__main__": main()
