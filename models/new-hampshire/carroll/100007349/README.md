---
nrhp_ref: '100007349'
name: Union Railroad Station and Freight Shed
state: new-hampshire
county: carroll
city: Wakefield
address: 1 Chapel St.
gers_id: 956578ee-54d5-467b-a7a2-fbfd9d6c13b1
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; held (carroll-0): nomination not digitized, Mapillary 0 (tranche-notes);
  opening counts/rhythm inferred and unverified by substitute source (JUDGE)'
lon: -71.02357620000001
lat: 43.4916944625
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007349
sculpt: sculpt.py
anchor:
  lon: -71.02357620000001
  lat: 43.4916944625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001eeb98a97fc151c02276018aecbe45407b5a8f0c83c151c05399bdc7f4be45402e7590d783c151c0d1306b18f4be4540a5f0452083c151c0840f255af2be4540c203b97a84c151c08ba4822ff1be45400541367f82c151c0938d075becbe4540b8921d1b81c151c0f233e48eedbe4540a16af46a80c151c06f8912e3ebbe45401eeb98a97fc151c02276018aecbe4540
  bbox:
  - -71.0237109
  - 43.4914859
  - -71.0230836
  - 43.4918451
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; held (carroll-0): nomination not digitized, Mapillary
    0 (tranche-notes); opening counts/rhythm inferred and unverified by substitute
    source (JUDGE)'
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007349 — Union Railroad Station and Freight Shed

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, HELD fix round).
Status held: awaiting independent judge; nomination not digitized, openings inferred from substitute photos/type. No judge scores claimed; awaiting independent judge.

## Evidence (not-digitized (NPS Text+Photos placeholders); Mapillary 0 panoramas in 400m; substitute web photo descriptions + footprint)

NPS nomination NOT digitized (both PDFs are placeholder images). Substitute evidence: Wakefield Heritage Commission / NH Preservation: restored 1911/12 Boston & Maine Union passenger station + 1875 freight house at 1 Chapel St, Heritage Park Railroad Museum; image-search photo descriptions viewed: long single-story station, gray shingled gabled roof, green trim, covered platform on dark posts trackside (NE, v+), UNION sign under eaves (lettering not modelled), semaphore/train-order boards. Freight shed: long single-story gable-roof freight house with large loading doors (inferred, flagged). Footprints: station main 19x8m + platform strip; freight 19x7.5m offset NE. Openings/bay rhythm are inference from type + photos, not nomination text.

## Match decision

confident: 956578ee-54d5-467b-a7a2-fbfd9d6c13b1 v2 score 39.7 dist 0.3m area 292.1m2 name=Heritage Park Railroad Museum evidence=['dist 0.3m']; eb4dc9b5-f394-4314-971b-270dd96d7d00 v2 score 20.2 dist 19.8m area 127.8m2 name=Heritage Park Railroad Museum evidence=['dist 19.8m']. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.02357620000001, 43.4916944625), never the NRHP point [-71.02350357699999, 43.49170458300006].
Additional footprint(s) modelled in same script: eb4dc9b5-f394-4314-971b-270dd96d7d00.

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at -59°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.
5. Stage-5 fix (judge HELD 3.00, largest discrepancy: ~32m platform canopy/deck vs 19m station): canopy and deck shrunk to the station footprint strip (u -9.8..9.9) on 7 regular posts; semaphore mast/blade and train-order board added (documented in substitute photos). Openings remain inferred - nomination not digitized.

Heights eave 3.6 m / total 5.8 m. Eave 3.6m/total 5.8m station (freight 6.0m) inferred 1-story depot form; no nomination heights digitized.
Mapillary: searched 400m, 0 panoramas; not used.

6. Stage-6 fix (re-judge HELD 3.40, largest discrepancy: openings remain inferred, nomination not digitized): verified against Wakefield Heritage Commission substitute source (historicwakefieldnh.com/hp-railroad-museum, checked stage 6) — confirms 1912 station restored to original appearance, waiting room + station master's office, train-order boards reinstalled, freight house museum; it does NOT verify opening counts/rhythm, so none invented. Geometry: freight loading doors rebuilt as braced sliding doors on a rail (were glazed transom doors), canopy brackets, cornerboards on station+freight, platform edge line. Openings remain inferred/flagged; footprintProblem none.

## Judge reviews

# Judge review — 100007349 Union Railroad Station and Freight Shed
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Shrink platform canopy/deck to station footprint strip (now ~32m vs 19m station)
footprintProblem: too-big
Nomination not digitized; station+freight shed massing, green trim, sign board and loading doors are plausible from substitute photos.
Covered platform extends far beyond both station ends as a green deck/canopy, contradicting footprint strip.
Openings are inferred, not documented; semaphore/train-order boards absent.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Openings remain inferred — nomination not digitized; verify against substitute photos
footprintProblem: none
Platform canopy/deck shrunk to the station footprint strip on regular posts; semaphore and train-order board added from substitute-photo evidence.
Station/freight massing and green trim plausible, but undocumented openings cap openings/materials. Improvement +0.40 over prior 3.00, below pass bar.

## Re-judge after stage 6
Re-judge scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Opening counts/rhythm remain inferred — nomination not digitized and substitute source does not verify them
footprintProblem: none
Braced sliding freight doors on a rail, canopy brackets, cornerboards and platform edge improve type fidelity without inventing opening counts.
No regression vs stage 3: canopy/deck remain within station strip, semaphore/train-order board retained, openings regular. No mean change from stage-5 3.40, below pass bar.
