---
nrhp_ref: '85002794'
name: Lura Building
state: north-dakota
county: Traill
city: Mayville
address: 29 W. Main St.
gers_id: 73d0892f-4980-476c-b83d-2a634158851d
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Brick reads and
  awning shrunk, but round-arch/pilaster/dentil front and dated crowning cornice are small/weak at facade
  end.
lon: -97.3265844
lat: 47.4998308
eave_height_m: 4.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002794.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002794.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002794
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Brick reads and
    awning shrunk, but round-arch/pilaster/dentil front and dated crowning cornice are small/weak at facade
    end.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.3265844
  lat: 47.4998308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d27eb5b4e45458c0caf7318bf5bf474055cd6218e65458c05c5da9c2fabf4740cbfa287ee75458c07d7d080500c0474006c88624e95458c00c248337ffbf47400d4c135be65458c0599eacbdf4bf4740d27eb5b4e45458c0caf7318bf5bf4740
  bbox:
  - -97.3267299
  - 47.4996564
  - -97.3264591
  - 47.5000006
publishable: false
---

# 85002794 — Lura Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1-story brick commercial block, symmetrically spaced round arches/pilasters/dentils on front (north), rounded-arch crowning cornice feature with 1900 date, altered storefront with awning, rear cinder-block extension. Photo viewed (from north).

Chosen GERS `73d0892f-4980-476c-b83d-2a634158851d` v1, score 90.0, dist 0.0m,
area 304.3m2, sources ['OpenStreetMap']. Identity: confident: point-in-footprint, score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.3265844, 47.4998308), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.8m, total 6.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): round-arch/pilaster/dentil front and dated crowning cornice enlarged; awning shrunk and brick colour reads via wall baseColorFactor; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
