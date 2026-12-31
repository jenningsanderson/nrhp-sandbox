---
nrhp_ref: '77000559'
name: Sioux County Courthouse
state: iowa
county: Sioux
city: Orange City
address: Off IA 10 (Central Ave.)
gers_id: 2da5a1ce-828e-4ca9-b52c-251a1d0ad381
status: finished
held_reason: null
footprint_problem: "CHECKED minor: point-in-footprint, area matches 80x100ft nomination, tower projects north in outline; vertex-mean anchor skewed by tower projection only. No identity conflict."
lon: -96.05884901
lat: 43.00463351
eave_height_m: 13.5
total_height_m: 36.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000559
quality:
  verdict: PASS
  mean: 3.60
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_problem: "CHECKED minor: point-in-footprint, area matches 80x100ft nomination, tower projects north in outline; vertex-mean anchor skewed by tower projection only. No identity conflict."
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.05884901
  lat: 43.00463351
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000100000009ba3d81bc60358c0b2e19f089880454023fa10afc60358c0f4a21b0698804540b8a2de9dc60358c0b0b211e390804540142e9a84c10358c051aad8f390804540b5256195c10358c08ae42b8194804540551d28a6c10358c053d9661998804540734a404cc20358c000db0b1698804540c6489b4fc20358c017e98f7a998045406c87d052c30358c0f36ed16e998045408ae59656c30358c087fa5dd89a804540965f0663c40358c04c3ed1d09a8045408f858d57c50358c0108244c99a8045403c873254c50358c0cff41263998045404dc17520c60358c0ff78af5a9980454059e25c1ec60358c0acc20bc7988045409ba3d81bc60358c0b2e19f0898804540
  bbox: [-96.0590017, 43.0044216, -96.0586864, 43.0047255]
publishable: true
---

# 77000559 - Sioux County Courthouse

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final script = stage 3).
Rounds `rounds/stage-1.gltf` massing, `stage-2.gltf` openings/features,
`stage-3.gltf` materials/refinement. `render.png` via `pipeline/render_gltf_png.py`.
Nomination Text/Photos cache-first from hidden_files/iowa-2026-12-31/nps-cache/;
Mapillary not used. Index/county README untouched (coordinator's). Status: **finished** (independent judge 2026-12-31, mean 3.60, PASS; see JUDGE.md).

## Evidence
Sec.7: 80x100 ft 3-story Richardsonian, red sandstone/white trim/tile hip roof, 120-ft 5-stage tower, corner turrets, octagonal spire + Blind Justice statue, clocks, compound arcades/arch entry, side turret flagpole. Photo confirms.

## Match decision
Point-in-footprint 2da5a1ce accepted; area matches nomination exactly, tower projects north in outline. **footprintProblem minor: vertex-mean anchor skewed by tower projection; local coords rooted to outline.**

## Stages
1. Massing/footprint lock. 2. Openings/identity features. 3. Materials/refinement (candidate).

## Gaps
Statue/clocks simplified; side-entrance azimuth estimated west.

## Independent judge (2026-12-31, did not sculpt)
Mean 3.60 — massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 4.0; verdict PASS. footprint_problem checked: CHECKED minor: point-in-footprint, area matches 80x100ft nomination, tower projects north in outline; vertex-mean anchor skewed by tower projection only. No identity conflict. Largest discrepancy: Tower stages/arcades/clocks are present in script but read plain in render; strengthen stage banding, compound-arch arcade and clock gables, statue silhouette (Blind Justice, not finial). Full review in JUDGE.md.
