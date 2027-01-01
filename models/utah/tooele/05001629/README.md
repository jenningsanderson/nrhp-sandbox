---
nrhp_ref: 05001629
name: Wrathall, James and Penninah, House
state: utah
county: tooele
city: Grantsville
address: 5 N. Center St.
gers_id: 0397b2aa-705f-471d-9514-804cf1855d6f
overture_version: 5
status: finished
lon: -112.46999084999999
lat: 40.60016
eave_height_m: 6.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001629
anchor:
  lon: -112.46999084999999
  lat: 40.60016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000558fea2a131e5cc0a19dd32cd04c4440558fea2a131e5cc06ac020e9d34c44405486167e151e5cc06ac020e9d34c44405486167e151e5cc0a19dd32cd04c4440558fea2a131e5cc0a19dd32cd04c4440
  bbox:
  - -112.4700618
  - 40.600103
  - -112.4699199
  - 40.600217
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
footprint_problem: none
---

# 05001629 — Wrathall, James and Penninah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two-story brick Queen Anne central-block-with-projecting-bays ~40x40ft, sandstone foundation/lintels, octagonal bay north + projecting square turret south on east facade, Eastlake entrance/second porch center, central truncated pyramidal roof eyebrow dormer, slender turret roof 10-12ft above main fish-scale shingles, dentilated cornice, tall narrow 1/1 windows, NW frame addition. NPS Text Sec.7 + Photos viewed.

## Match decision

Score 36.5 margin, 3.5m, 151.1m2; strong match.
Anchor = footprint ring vertex-mean (-112.46999084999999, 40.60016), never the NRHP point [-112.47009372899998, 40.600112515000035].
Footprint 151.1 m2, dist 3.5 m, score 36.5, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.6 m, total 11.4 m. Eave 6.6m, main ridge 9.4, turret 11.4 from Sec.7 (10-12ft above main approx scaled); Overture ML 3.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Chimney seated, slender turret raised ~10-12ft above truncated pyramidal roof with arched windows, octagonal bay enlarged, Eastlake porch rails, dentil brackets, tall narrow 1/1 rhythm, eyebrow dormer added.

## Judge reviews

# Independent judge — 05001629 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Turret reads only in opposite render and is undersized; octagonal bay, Eastlake porches, eyebrow dormer and tall narrow windows under-read, brick beige, chimney floats.
footprintProblem: none

Fix instructions: Seat chimney, raise slender turret 10-12 ft above truncated pyramidal main roof, enlarge octagonal bay/porches, dentil cornice and tall 1/1 rhythm.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Turret/octagonal bay/Eastlake porches now read; remaining flaw is bowtie tall sash and flat red brick
footprintProblem: none
Regression check / justification: Regression: windows regular placement but bowtie, chimney seated, turret silhouette strong, no float/overlaps. Meets bar.
