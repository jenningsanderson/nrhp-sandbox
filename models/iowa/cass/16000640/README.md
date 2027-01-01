---
nrhp_ref: '16000640'
name: Hotel Whitney
state: iowa
county: Cass
city: Atlantic
address: 222 Chestnut St.
gers_id: 165461c7-8a6c-4a40-9251-5e95921e375b
status: held
held_reason: "Below bar (mean 3.40, min 3.0, footprint fit 3.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
footprint_problem: one-of-several
lon: -95.01258390
lat: 41.40884525
eave_height_m: 11.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000640
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.40
  mean: 3.40
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: one-of-several
  held_reason: "Below bar (mean 3.40, min 3.0, footprint fit 3.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-11; agent a221a970-7d5a-4421-9398-63227a83cdb4"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.01258390
  lat: 41.40884525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000218fe046cac057c0bcf7263c57b44440d08e650bd2c057c056eafe5657b4444041eb8612d2c057c0d6a7c1d952b4444093eb014ecac057c011363cbd52b44440218fe046cac057c0bcf7263c57b44440
  bbox: [-95.0128218, 41.408775, -95.012346, 41.4089154]
publishable: false
---

# 16000640 - Hotel Whitney

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence photographs. No generic generator (sculpt_lib primitives only),
no photo textures. County index not edited by the sculptor; coordinator
folds status/GERS corrections in.

## Evidence and match

Section 7 read: three-story two-part Commercial Style block, rectangular ~140x50 ft, tan brick running bond on west/south, red common brick north/east, corbeled brick cornice with stone coping, brick belt course between first/second stories, west windows in pairs, south windows regular, stone sills, recessed center west entry in black Vitrolite with double doors/transom, side wood door, Vitrolite niche, canopy with brackets/colored-glass fringe/hanger rods, flanking storefronts with dark soldier-course lintels and stucco bulkheads; south first story six storefront-scale openings plus distinct east opening with W nameplates, light brick pilasters. Photos in nomination text viewed (Photos PDF is a 1965-byte placeholder, not digitized). Index candidate was the middle 884 m2 slice of a subdivided block; the northern 603.6 m2 slice is 40x15.3 m = documented 140x50 ft hotel, modelled; footprint_problem one-of-several (block split into stacked Overture slices).

Footprint: Overture 2026-12-16.0 GERS `165461c7-8a6c-4a40-9251-5e95921e375b` v1,
603.6 m2. Anchor is the footprint ring vertex-mean
(-95.01258390, 41.40884525), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination Text/Photos PDFs fetched cache-first (paced, no 429)
and read/viewed, except as noted above.

## Status

**Held pending independent judge.** No judge scores are claimed; an
independent judge should score massing/roof, openings/bays, features,
materials/color and footprint fit (footprint_problem: one-of-several) against
the nomination text/photos before any publishable verdict.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Bespoke judge fixes: north/east elevations now red common brick
(proud overlay; roof material recoloured red-brown for this and the
roof slab switched to dark accent) vs tan brick west/south; canopy
ground columns removed, replaced with brackets, hanger rods and an
alternating coloured-glass fringe; cast-plaster medallion discs and
stone pilaster framing on the west upper stories, Vitrolite niche and
side wood door beside the entry, dark soldier-course lintels and
stucco bulkheads on south/west storefronts. Systemic: regular
rectangular windows emitted as single quads, openings/bands proud of
wall panels. Footprint remains one-of-several (603.6 m2 northern slice
= documented 140x50 ft; slice identity residual risk), anchor
unverified.
Regression check: paired west windows, regular south bays, six south
storefronts + distinct east opening, cornice/belt course unchanged,
no silhouette substitution. Saved `rounds/stage-5.gltf` (= candidate,
hash-verified), re-rendered `render.png` and viewed it. Status
remains **held** pending independent re-judge; quality scores above
are the unchanged stage-3 judge scores (see JUDGE.md). Index/county
README sync is coordinator's.
