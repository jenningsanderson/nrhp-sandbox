---
nrhp_ref: 00000992
name: Brandt, Dr. Albert M. and Evelyn M., House
state: north-dakota
county: Burleigh
city: Bismarck
address: 323 E. Ave. B
gers_id: e29998c2-2104-44e1-bb3d-4aeb4451c52e
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Tudor entry/balcony
  enlarged, but footprint reassigned ~1.2km from GIS point so identity/footprint fit cannot pass.
lon: -100.785682
lat: 46.810457
eave_height_m: 5.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000992
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Tudor entry/balcony
    enlarged, but footprint reassigned ~1.2km from GIS point so identity/footprint fit cannot pass.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -100.785682
  lat: 46.810457
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000003e962d34a3259c094675e0ebb6747400551f701483259c094675e0ebb6747400551f701483259c082c8224dbc674740b2101d02473259c082c8224dbc674740b2101d02473259c09888b7cebf67474003e962d34a3259c09888b7cebf67474003e962d34a3259c094675e0ebb674740
  bbox:
  - -100.785817
  - 46.810396
  - -100.785584
  - 46.810541
publishable: false
---

# 00000992 — Brandt, Dr. Albert M. and Evelyn M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2-story English Tudor Revival, comb-finished yellow-beige Hebron brick with dark red-brown trim, steep cedar-shake (waved/thatch) roofs, long axial clipped gable + dominant front (north) gable projecting 4ft, Tudor-arch doorway in cast stone, balcony/French doors above, leaded casements, massive side chimney, hipped/arched dormers, detached garage excluded. Photo viewed (camera SE). GIS point + nomination UTM northing ~1.2km south of Ave B; reassigned by address/SE-corner-of-Ave-B-and-4th + facing mansion across street to footprint south of Ave B east of 4th.

Chosen GERS `e29998c2-2104-44e1-bb3d-4aeb4451c52e` v2, score 0.0, dist 1195.0m,
area 265.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned by address/corner convergence; GIS point rejected; held.
Status: held pending judge. Held: reassigned footprint at 323 E Ave B (GIS point ~1.2km off); identity held.
Anchor = footprint ring vertex-mean (-100.785682, 46.810457), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.4m, total 9.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): Tudor-arch entry surround and balcony/French doors enlarged; reassigned-footprint identity trap unchanged (no geometry can fix it); documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
