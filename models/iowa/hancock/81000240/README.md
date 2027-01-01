---
nrhp_ref: '81000240'
name: Hancock County Courthouse
state: iowa
county: Hancock
city: Garner
address: 855 State St.
gers_id: 20aaa392-d3d9-4baf-9627-d02a16815adb
status: held
held_reason: "Independent re-judge below bar (mean 3.10): Stage-5 tower arched recesses/banding and dormer now read and flat caps are correct post-removal, but the signature triple-arch west entrance is still not legible in the render and the outline still covers the unmodelled 1977/1999 sheriff/jail expansion."
footprint_problem: too-big
lon: -93.60143270
lat: 43.09717127
eave_height_m: 12.0
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000240
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "Independent re-judge below bar (mean 3.10): Stage-5 tower arched recesses/banding and dormer now read and flat caps are correct post-removal, but the signature triple-arch west entrance is still not legible in the render and the outline still covers the unmodelled 1977/1999 sheriff/jail expansion."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.60143270
  lat: 43.09717127
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 5
  footprint_wkb_hex: 0103000000010000000f000000683c11c4796657c0345d9901788c4540dda282797e6657c0f26d0be0778c4540e9ac60657e6657c0f5b3fdd0718c45407d699b2c7f6657c0e4761ecb718c454095ab69287f6657c02c9fe579708c4540821dff05826657c038a9c365708c45400ba5e5f6816657c0585e4df96b8c4540061cf807806657c0a557b9066c8c454053fe5a03806657c0db42a1af6a8c45406dd6cf517d6657c03a79ecc26a8c4540ea53d8567d6657c0c3fa9a406c8c4540b5edc5617a6657c04cb093556c8c454092a1197a7a6657c0efd6e88b738c4540bc2363b5796657c00014c891738c4540683c11c4796657c0345d9901788c4540
  bbox: [-93.6016998, 43.0970039, -93.6011658, 43.0974159]
publishable: false
---

# 81000240 - Hancock County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/description. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here. Status: **held, HELD (independent re-judge stage 5, mean 3.10)** (stage-5 fix applied). Nomination Text+Photos PDFs fetched cache-first from NPS
pdfhost (paced, sequential) into the shared Iowa nps-cache and read/viewed,
except where noted not digitized.

## Evidence

1899, F.W. Kinney; two storeys, tan brick with limestone/granite accents on exposed rusticated-stone ground level; cupola, tower, roof balustrade and corner-tower roofs removed, upper windows boarded (inventory). Most interesting feature: main entrance recessed beneath triple-arch facade with short thick columns, heavy stone pedestals and balustrade. Photo (1979, looking southeast): west front with flat-topped corner towers, arched tall windows, dormer on north roof slope, entrance walk/lawn. No cupola modelled.

## Match decision

**Reassigned**: index match `5e64203a` (162.6 m2 ML rectangle, 7.8 m from NRHP point) rejected as a house-sized fragment far too small for this courthouse. Chosen `20aaa392` (OSM, 1175.7 m2, centroid ~102 m north of NRHP point): 855 State St. place location (43.097342,-93.60147) falls inside its north-east block; outline is the historic courthouse plus the 1977 sheriff/jail facility south of it, connected 1999. Historic block modelled in the NE portion only; expansion not modelled. **footprintProblem: too-big**; sculptor footprint-fit estimate 2.5/5. Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py` docstring).
2. Openings/features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette wall [0.62, 0.48, 0.34, 1],
   roof [0.3, 0.28, 0.26, 1], accent [0.17, 0.2, 0.24, 1], texture brick. Eave
   12.0 m, total 14.2 m. Candidate was stage 3, HELD (independent judge mean 2.5/5).
4. Judge gate (stage 4, JUDGE.md): HELD below pass bar.
5. Stage-5 fix addressing the judge's largest discrepancy: triple-arch west entrance enlarged (arches 1.78 m wide, columns r=0.50 m on heavy pedestals with block capitals, denser balustrade with side rails); tall arched recesses added to west/north/south faces of the flat-capped corner towers with stone banding and corner quoins; dormer/chimney verified and kept, no cupola (removed). Footprint too-big (1977/1999 expansion in outline) is unchanged and cannot be fixed in sculpting.
   Candidate = stage 5, HELD (independent re-judge stage 5, mean 3.10); no new scores
   claimed. Sculpt.py cleaned to a no-argument final-model script (no stage
   parameter); verified `rm candidate.gltf && uv run python sculpt.py`
   rewrites a candidate identical to `rounds/stage-5.gltf`, re-rendered
   to `render.png`.

## Gaps

- Historic/expansion boundary inside the merged outline estimated from outline notches; east/south elevations not in photo, regularised; boarded upper windows modelled as arched sash.
