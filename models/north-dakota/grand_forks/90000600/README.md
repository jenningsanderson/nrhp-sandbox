---
nrhp_ref: '90000600'
name: Larimore City Hall
state: north-dakota
county: Grand Forks
city: Larimore
address: Block 64, bounded by Towner, 3rd, Terry and Main
gers_id: 43340a76-91f6-4075-acab-dfb904050c66
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Split footprint
  makes model too tall/narrow; cupola schematic vs documented clock-tower history.
lon: -97.63331321
lat: 47.90631666
eave_height_m: 8.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000600
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Split footprint
    makes model too tall/narrow; cupola schematic vs documented clock-tower history.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.63331321
  lat: 47.90631666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005c1bcf0c876858c04708eaef00f447405afbf14d896858c0dcc7c0f000f44740efbac84e896858c0bf72ce99fef34740f0daa50d876858c02ab3f798fef347405c1bcf0c876858c04708eaef00f44740
  bbox:
  - -97.6333814
  - 47.9062072
  - -97.6332428
  - 47.9064535
publishable: false
---

# 90000600 — Larimore City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Larimore City Hall 2.5-story red-painted buff brick Colonial/Georgian Revival hipped roof central pedimented projection arched windows cupola/dormer; photo viewed. Footprint split in two adjoining Overture polygons, combined extents used.

Chosen GERS `43340a76-91f6-4075-acab-dfb904050c66` v1, area 81.6m2, score 28.0, dist 12.0m, sources ['OpenStreetMap'], evidence ['dist 12.0m'].
Identity: held: split footprint 82+139m2 adjoining polygons combined, score28. Status: held.
Anchor = footprint ring vertex-mean (-97.63331321, 47.90631666), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.5m, total 12.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.7: "Hipped mass reads but central pedimented projection/cupola is a weak roof triangle, arched windows become X grid, porch canopy invented; split footprint." Stage-5 fix in `sculpt.py` `refine()`: invented porch canopy removed; central pedimented projection with arched door/window and pediment light, flanking arched windows, and a proper cupola on the hipped roof (split footprint unchanged, still flagged; accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
