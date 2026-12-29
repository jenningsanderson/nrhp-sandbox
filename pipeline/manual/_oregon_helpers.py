"""Shared primitives for Oregon tranche manual models. Geometry decisions
(form/heights/openings/features) live in each <ref>.py, from nomination
text+photos read/viewed; this only roots rects/panels/roofs in the actual
Overture footprint (queue geometry) via _oregon_builder."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from _oregon_builder import B, record, render, ROOT

def finish(ref, az, b, eave, total, evidence, gaps, mismatch=None, held=None):
    rec = record(ref); gers = rec["gers"]
    out = ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True, exist_ok=True)
    res = b.write(out/"model.gltf")
    meta = {"gersId": gers,
      "nrhp": {"ref": ref, "name": rec["name"], "city": rec["city"], "county": rec["county"],
               "address": rec.get("address"), "contributingBuildings": rec.get("contributingBuildings")},
      "model": {"slug": ref, "name": rec["name"], "nrhpRef": ref, "buildingId": gers,
                "eaveHeightM": eave, "totalHeightM": total, "bytes": res["bytes"],
                "triangles": res["triangles"], "path": f"models/oregon/by-gers/{gers}/model.gltf",
                "applied": {"manual": True, "method": "manual-bespoke-sculpted",
                            "script": f"pipeline/manual/{ref}.py",
                            "review": f"pipeline/manual-review/{ref}-REVIEW.md"}},
      "provenance": {"method": "MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration (2); Overture footprint/GERS roots/orients it; no generic generator, no photo textures",
                "nominationTextUrl": rec["nominationTextUrl"], "nominationPhotosUrl": rec["nominationPhotosUrl"],
                "nrhpUrl": rec["nrhpUrl"],
                "match": {"confidence": rec.get("confidence"), "score": rec.get("score"),
                          "distanceM": rec.get("distanceM"), "areaM2": rec.get("areaM2"),
                          "heightM": rec.get("heightM"), "floors": rec.get("floors"),
                          "evidence": rec.get("evidence")},
                "evidence": evidence, "gaps": gaps, "footprintMismatch": mismatch,
                "iterations": 2,
                "renders": [f"pipeline/manual-review/{ref}-render1.png",
                            f"pipeline/manual-review/{ref}-render2.png"]}}
    if held:
        meta["held"] = True; meta["heldReason"] = held
        meta["provenance"]["held"] = True; meta["provenance"]["heldReason"] = held
    (out/"metadata.json").write_text(json.dumps(meta, indent=1))
    render(out/"model.gltf", ROOT/f"pipeline/manual-review/{ref}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png", az=az)
    print(ref, gers, res, "HELD" if held else "publishable")

def panels(b, edge_idx, count, h0, h1, w=0.9, mat="glass", arch=False, doors=(), ts=None):
    a, c = b.edges()[edge_idx]; n, L = b.outward(a, c)
    yaw = math.atan2(c[1]-a[1], c[0]-a[0])
    ts = ts or [(k+1)/(count+1) for k in range(count)]
    for k, t in enumerate(ts):
        x = a[0]+(c[0]-a[0])*t; y = a[1]+(c[1]-a[1])*t
        m = "door" if k in doors else mat; hh0 = 0.05 if m == "door" else h0
        b.box("trim", x+n[0]*0.05, y+n[1]*0.05, hh0-0.09, h1+0.09, w+0.22, 0.14, yaw=yaw)
        b.box(m, x+n[0]*0.10, y+n[1]*0.10, hh0, h1, w, 0.14, yaw=yaw)
        if arch:
            b.box("trim", x+n[0]*0.08, y+n[1]*0.08, h1, h1+0.28, w*0.74, 0.16, yaw=yaw)
            b.box(m, x+n[0]*0.11, y+n[1]*0.11, h1, h1+0.19, w*0.56, 0.16, yaw=yaw)

def band(b, h0, h, mat="trim", off=0.09):
    b.walls(h, h0, mat, b._offset(off))

class T:
    """Local frame: u along U (deg EN), v=u+90; offsets from footprint centroid-ish origin (ox,oy)."""
    def __init__(s, b, ox, oy, u_deg):
        s.b = b; s.ox, s.oy = ox, oy; s.yaw = math.radians(u_deg)
        s.U = (math.cos(s.yaw), math.sin(s.yaw)); s.V = (-s.U[1], s.U[0])
    def pt(s, u, v): return [s.ox+u*s.U[0]+v*s.V[0], s.oy+u*s.U[1]+v*s.V[1]]
    def P(s, u, v, h):
        p = s.pt(u, v); return [p[0], h, -p[1]]
    def corners(s, cu, cv, su, sv):
        return [s.pt(cu+du, cv+dv) for du, dv in [(-su/2,-sv/2),(su/2,-sv/2),(su/2,sv/2),(-su/2,sv/2)]]
    def walls(s, cu, cv, su, sv, h, h0=0.0, mat="wall"):
        pts = s.corners(cu, cv, su, sv); s.b.walls(h, h0, mat, pts); return pts
    def box(s, cu, cv, h0, h, su, sv, mat="wall"):
        p = s.pt(cu, cv); s.b.box(mat, p[0], p[1], h0, h, su, sv, yaw=s.yaw)
    def panel(s, cu, cv, nu, nv, h0, h1, w=0.9, mat="glass", arch=False):
        s.box(cu+nu*0.05, cv+nv*0.05, h0-0.09, h1+0.09, w+0.22 if nv else 0.14, 0.14 if nv else w+0.22, "trim")
        s.box(cu+nu*0.10, cv+nv*0.10, h0, h1, w if nv else 0.14, 0.14 if nv else w, mat)
        if arch:
            s.box(cu+nu*0.08, cv+nv*0.08, h1, h1+0.30, w*0.74 if nv else 0.16, 0.16 if nv else w*0.74, "trim")
            s.box(cu+nu*0.11, cv+nv*0.11, h1, h1+0.21, w*0.56 if nv else 0.16, 0.16 if nv else w*0.56, mat)
    def row(s, face, cu, cv, su, sv, count, h0, h1, w=0.9, mat="glass", arch=False, doors=()):
        for k in range(count):
            t = (k+1)/(count+1)-0.5; m = "door" if k in doors else mat
            if face == "+u": s.panel(cu+su/2, cv+t*sv, 1, 0, h0, h1, w, m, arch)
            elif face == "-u": s.panel(cu-su/2, cv+t*sv, -1, 0, h0, h1, w, m, arch)
            elif face == "+v": s.panel(cu+t*su, cv+sv/2, 0, 1, h0, h1, w, m, arch)
            else: s.panel(cu+t*su, cv-sv/2, 0, -1, h0, h1, w, m, arch)
    def gable(s, cu, cv, su, sv, eave, ridge, axis="u", over=0.35, gable_mat="wall", mat="roof"):
        u0,u1,v0,v1 = cu-su/2,cu+su/2,cv-sv/2,cv+sv/2; b = s.b
        if axis == "u":
            b.quad(mat, s.P(u0-over,v0-over,eave), s.P(u1+over,v0-over,eave), s.P(u1+over,cv,ridge), s.P(u0-over,cv,ridge))
            b.quad(mat, s.P(u1+over,v1+over,eave), s.P(u0-over,v1+over,eave), s.P(u0-over,cv,ridge), s.P(u1+over,cv,ridge))
            for u in (u0,u1): b.tri(gable_mat, s.P(u,v0,eave), s.P(u,v1,eave), s.P(u,cv,ridge))
        else:
            b.quad(mat, s.P(u1+over,v0-over,eave), s.P(u1+over,v1+over,eave), s.P(cu,v1+over,ridge), s.P(cu,v0-over,ridge))
            b.quad(mat, s.P(u0-over,v1+over,eave), s.P(u0-over,v0-over,eave), s.P(cu,v0-over,ridge), s.P(cu,v1+over,ridge))
            for v in (v0,v1): b.tri(gable_mat, s.P(u0,v,eave), s.P(u1,v,eave), s.P(cu,v,ridge))
    def hip(s, cu, cv, su, sv, eave, ridge, over=0.4, mat="roof"):
        u0,u1,v0,v1 = cu-su/2-over,cu+su/2+over,cv-sv/2-over,cv+sv/2+over; b = s.b
        inset = min(su,sv)/2
        r = [(cu-su/2+inset,cv),(cu+su/2-inset,cv)] if su>=sv else [(cu,cv-sv/2+inset),(cu,cv+sv/2-inset)]
        cs = [(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
        for i in range(4):
            a,c = cs[i],cs[(i+1)%4]
            ra = min(r,key=lambda p:(p[0]-a[0])**2+(p[1]-a[1])**2)
            rb = min(r,key=lambda p:(p[0]-c[0])**2+(p[1]-c[1])**2)
            if ra == rb: b.tri(mat, s.P(a[0],a[1],eave), s.P(c[0],c[1],eave), s.P(ra[0],ra[1],ridge))
            else: b.quad(mat, s.P(a[0],a[1],eave), s.P(c[0],c[1],eave), s.P(rb[0],rb[1],ridge), s.P(ra[0],ra[1],ridge))
    def slab(s, cu, cv, su, sv, h, mat="roof", thick=0.16):
        s.box(cu, cv, h-thick, h, su, sv, mat)
    def pyramid(s, cu, cv, su, sv, eave, apex, mat="roof"):
        cs = [(cu-su/2,cv-sv/2),(cu+su/2,cv-sv/2),(cu+su/2,cv+sv/2),(cu-su/2,cv+sv/2)]
        for i in range(4):
            a,c = cs[i],cs[(i+1)%4]
            s.b.tri(mat, s.P(a[0],a[1],eave), s.P(c[0],c[1],eave), s.P(cu,cv,apex))
