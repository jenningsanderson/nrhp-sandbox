---
nrhp_ref: '83003194'
name: Tooele County Courthouse and City Hall
state: utah
county: tooele
city: Tooele
address: 71 E. Vine St.
gers_id: 9dd6e1f6-5e5c-4f8d-b43a-c137de6ff250
overture_version: 1
status: held
lon: -112.2978135875
lat: 40.5308938375
eave_height_m: 5.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003194
anchor:
  lon: -112.2978135875
  lat: 40.5308938375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000003dce2d011135cc0d0ce0e5df54344402c5b90d211135cc0c105346cef434440a613645f0d135cc003c7af69ef43444011548d5e0d135cc007787709f34344402ec6c03a0e135cc09b374e0af34344403ae7a7380e135cc0863eb37ff9434440fe97101810135cc01bfe8980f94344409357e71810135cc0a64f615bf543444003dce2d011135cc0d0ce0e5df5434440
  bbox:
  - -112.2979628
  - 40.5307438
  - -112.297691
  - 40.5310517
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: merged
---

# 83003194 — Tooele County Courthouse and City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1867 Greek Revival temple-form red sandstone courthouse/city hall 27x66ft, gable end street, heavy wood cornice, door centered flanked windows semicircular relieving arches, round date stone gable, three long narrow side windows, picturesque belfry lathe-turned posts scroll brackets spindle band. Photos viewed: stone gable south, belfry, modern addition east not modelled.

## Match decision

Score 39.3 but 560.8m2 merged courthouse+library complex; courthouse sculpted in north 9.7x21m strip converging 27x66ft, identity held. Dup-GERS vs Carnegie candidates flagged.
Anchor = footprint ring vertex-mean (-112.2978135875, 40.5308938375), never the NRHP point [-112.29773692899994, 40.530919753000035].
Footprint 560.8 m2, dist 0.7 m, score 39.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.4 m, total 9.2 m. Eave 5.4m, ridge 7.6, belfry 9.2 from photos; Overture ML 5.6 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Belfry raised with turned posts/brackets/spindle rail + taller pyramid, centred door flanked by relieving-arch windows, round date stone enlarged, three long narrow side windows densified, red sandstone tone. Merged identity held.

## Judge reviews

# Independent judge — 83003194 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Temple-form long hall reads but belfry is squat, side long narrow windows sparse, relieving arches/date stone weak and red sandstone reads beige.
footprintProblem: merged (560.8 m2 courthouse+library complex; north strip sculpted within)

Fix instructions: Re-root to 27x66 ft courthouse, taller picturesque belfry with turned posts/brackets, centred door flanked by arched windows, date stone and red sandstone tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Belfry/date stone/side windows improved but courthouse sits in merged complex trace
footprintProblem: merged (560.8 m2 courthouse+library complex; north strip sculpted within)
Regression check / justification: Regression: bowtie windows, belfry cap appears floating in opposite view, silhouette ok. Merged trace, HELD.
