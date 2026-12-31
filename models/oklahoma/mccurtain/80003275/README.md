---
nrhp_ref: '80003275'
name: Garvin Rock Church
state: oklahoma
county: mccurtain
city: Garvin
address: Love and Williams Sts.
gers_id: 97198539-88c4-47b2-a02f-c66a262c13a1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held size-convergence rematch
lon: -94.94024595
lat: 33.95466593
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003275
sculpt: sculpt.py
anchor:
  lon: -94.94024595
  lat: 33.95466593
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e71725e82fbc57c0d3f6afac34fa40406a9a1ce32fbc57c02286c20c32fa404018607a562dbc57c06f7f2e1a32fa40405a21f6532dbc57c0e126a3ca30fa40403de070d52bbc57c01de32fd230fa4040c67e60d82bbc57c09f5fef5932fa40400e1a55e12abc57c0b19cce5f32fa4040c037f2e52abc57c06ee987c734fa4040e71725e82fbc57c0d3f6afac34fa4040
  bbox:
  - -94.940424
  - 33.954614
  - -94.9401172
  - 33.9547357
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held size-convergence rematch
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003275 — Garvin Rock Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1910 Garvin Rock Church, reddish native limestone, approx 44x64 ft overall, full basement, three square crenelated towers (largest 25 ft at principal corner entry), long concrete steps, banks of four long arched sashes south/west (stained glass lost, plain fill), 33x53 ft sanctuary. Photos 1909/current viewed.

## Match decision

Chosen GERS `97198539-88c4-47b2-a02f-c66a262c13a1` v2, score 11.2, dist 28.8 m,
area 283.3 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 40m2 tower-sized footprint rejected; chosen 2nd candidate 28.8m score11.2 area283m2 28.2x13.3 fits 44x64ft/261m2 by size convergence, identity_held.
Anchor = footprint ring vertex-mean (-94.94024595, 33.95466593), never the NRHP point
(-94.94048694599996, 33.95498727700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.5×13.4 m block on footprint axes
   (u at 0°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): enlarged banks of four long arched sashes on all elevations, widened/lengthened concrete steps, deepened reddish limestone, added tower cap bands; size-convergence identity remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 6.2 m / total 8.2 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80003275 Garvin Rock Church
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: identity by size convergence only (score 11.2, 28.8m, identity_held); banks of four long arched sashes and long concrete steps barely read, reddish limestone renders pale
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Sanctuary mass with three square crenelated towers is present and footprint area fits 44x64ft, but tower/entry hierarchy, arched window banks and basement/steps are weak. Wrong-building risk dominates.
Regression/detail check: Arched windows regular where visible, crenellations present, no spurious spire/dormers; steps/signage missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity by size convergence only (score 11.2, 28.8m, identity_held); banks of four long arched sashes and long concrete steps barely read, reddish limestone renders pale
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged banks of four long arched sashes on all elevations, widened/lengthened concrete steps, deepened reddish limestone, added tower cap bands; size-convergence). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
