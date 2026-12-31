---
nrhp_ref: '66000181'
name: Sierra Bonita Ranch
state: arizona
county: graham
city: Bonita
address: SW of Bonita
gers_id: 96a12af9-73dc-491b-b279-b9466071f8a9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity held complex/merged courtyard footprint
lon: -110.04087964
lat: 32.51090698
eave_height_m: 4.9
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000181
sculpt: sculpt.py
anchor:
  lon: -110.04087964
  lat: 32.51090698
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000003533e9a598825bc0723cfaba67414040fd38f5dc9d825bc0fc34eecd6f4140400dc9247ea0825bc0705e9cf86a414040548cf337a1825bc0d0c831a369414040fc49c67b9f825bc0a8df2af46641404000fe2955a2825bc0043dd4b6614140400e59935d9f825bc07dc7951f5d414040a9dbd9579e825bc0355717015f414040613d4915a0825bc01b7fa2b261414040327ac95a9e825bc00e6954e06441404051b0b5ad9c825bc02d74ca4862414040994e46f09a825bc09cdb847b65414040b1d8cb5b9a825bc0e48d8296644140403533e9a598825bc0723cfaba67414040
  bbox:
  - -110.041158
  - 32.5106544
  - -110.0405669
  - 32.5112245
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity held complex/merged courtyard footprint
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000181 — Sierra Bonita Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1872 adobe hacienda ranch house, walls 16ft high 20in thick, flat roof with defensive parapet, south porch on posts, stable/corral complex; nomination text+photos viewed. Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `96a12af9-73dc-491b-b279-b9466071f8a9` v2, score 55.0, dist 234.9 m,
area 1438.6 m², name 'Sierra Bonita Ranch', sources OpenStreetMap, Microsoft ML Buildings.
complex/merged footprint (house+stable courtyard, 1438m2); modelled as one adobe mass rooted in footprint, identity_held complex
Anchor = footprint ring vertex-mean (-110.04087964, 32.51090698), never the NRHP point
(-110.03824021578872, 32.51019498574766).

## Model / stages / palette / heights

1. Massing: footprint-rooted 59.8×46.4 m block on footprint axes (u at 62.2°),
   flat roof, eave 4.9 m / total 5.4 m.
2. Openings/features: 7-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, parapet; lettering not modelled.
5. Fix round (stage-5): courtyard ranges around open void replacing solid slab; attached south porch posts; unevidenced chimney removed. Modelled block 46.0x34.0 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.76, 0.62, 0.45, 1] / roof [0.55, 0.45, 0.35, 1], texture adobe, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 66000181 Sierra Bonita Ranch (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 1/1/1/3/1 = 1.40
Verdict: HELD
Largest discrepancy: the merged house+stable courtyard footprint (1,438 m2) is modelled as one solid 59.8x46.4 m flat-roofed slab, with porch posts detached metres beyond the walls (glTF extent 116.6 m)
footprintProblem: merged

Evidence: 1872 adobe hacienda, 16 ft walls, flat roof/defensive parapet, south porch on posts, stable/corral complex. Render is a squat solid slab: no courtyard void, no separate house/stable ranges, no readable parapet/porch, openings nearly invisible. Adobe palette is plausible. Regression/detail: detached posts and solid-over-courtyard roof are silhouette defects; no signage/statue issue, chimney not readable.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: courtyard ranges are now present but generic: sparse tiny openings, south porch/parapet unreadable, and house vs stable ranges are not distinguished within the merged 1,438 m2 footprint
footprintProblem: merged

Stage-5 replaces the solid slab with ranges around an open courtyard void and removes detached posts (extent 116.6 m in stage-3 to c.57 m) and the unevidenced chimney — a real improvement. Adobe palette plausible (renderer ignores wall texture). Still not identifiable as the 1872 hacienda/stable complex: flat parapet roofs read as sloped range roofs, openings are token slits, identity_held complex/merged.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
