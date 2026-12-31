---
nrhp_ref: 05001628
name: Johnson Hall--Deseret Mercantile Building
state: utah
county: tooele
city: Grantsville
address: 4 W. Main St.
gers_id: 7e2faafe-c392-4623-aad1-03b4f64bc112
overture_version: 2
status: held
lon: -112.46408808333332
lat: 40.60017476666667
eave_height_m: 7.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001628
anchor:
  lon: -112.46408808333332
  lat: 40.60017476666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b09696ecb31d5cc0f994ad3fd34c4440cd920035b51d5cc0f994ad3fd34c4440cd920035b51d5cc0cc7edde9ce4c44407511f0b5b11d5cc07eb38300cf4c4440ec8909c5b11d5cc0daff006bd54c44403f3a75e5b31d5cc028cb5a54d54c4440b09696ecb31d5cc0f994ad3fd34c4440
  bbox:
  - -112.464185
  - 40.6000645
  - -112.4639716
  - 40.600263
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: merged
---

# 05001628 — Johnson Hall--Deseret Mercantile Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two brick two-part commercial blocks south facade: Deseret Mercantile c.1890 two-story 24x45ft yellow brick stepped parapet, dentilated string course, storefront plate glass recessed entrance; Johnson Hall 1898 three bays colossal pilasters, central pilasters rise to brick signboard 'Johnson Hall A1898D', corbelled cornice, upper central door + flanking sash (balcony removed). NPS Text Sec.7 + Photos viewed.

## Match decision

Score 38.4, named candidate 339.2m2 merged both blocks (record comprises both); sculpted as two blocks within trace. Dup-GERS vs Johnson House candidate rejected there by name/address. Identity held merged.
Anchor = footprint ring vertex-mean (-112.46408808333332, 40.60017476666667), never the NRHP point [-112.46441832899995, 40.600004467000076].
Footprint 339.2 m2, dist 26.6 m, score 38.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Johnson Hall-Deseret Mercantile Building'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 7.0 m, total 8.4 m. Eave 7.0m, parapet/signboard 8.4 from photos; Overture height 6.7 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Two blocks split in volume/tone with stepped parapets, colossal pilasters rising to signboard panel, corbelled/dentil cornice, recessed plate-glass storefronts, upper sash/central door. Merged identity held.

## Judge reviews

# Independent judge — 05001628 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: Two commercial blocks merge into one flat beige box: stepped parapet, colossal pilasters, Johnson Hall signboard, dentil course and plate-glass storefronts are weak.
footprintProblem: merged (339.2 m2 trace contains both record blocks)

Fix instructions: Split Deseret Mercantile and Johnson Hall volumes/tones, stepped parapets, pilasters to signboard, corbelled cornice, recessed plate-glass storefronts and upper sash/door.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Two blocks still merge into one flat-roof box; pilasters/signboard/storefronts weak at facade edge
footprintProblem: merged (339.2 m2 trace contains both record blocks)
Regression check / justification: Regression: bowtie windows, flat roof ok, parapet grounded. Merged trace, HELD.
