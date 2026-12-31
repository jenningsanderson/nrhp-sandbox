---
nrhp_ref: '88002999'
name: Scipio Town Hall
state: utah
county: millard
city: Scipio
address: UT 63
gers_id: 5336e02d-6fa0-43e0-b7f2-65b037497570
overture_version: 1
status: held
lon: -112.10422666666666
lat: 39.24597757777778
eave_height_m: 4.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002999.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002999.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002999
anchor:
  lon: -112.10422666666666
  lat: 39.24597757777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000147e0459aa065cc08bc404357c9f4340739d465aaa065cc0dea8baec7c9f43408bdc781cab065cc0f6ea88e87c9f4340eafbba1dab065cc0e465f2727d9f4340f4b171b3ae065cc0aeae54617d9f4340773469aeae065cc02cf015dd7a9f4340a31e4718ab065cc062a7b3ee7a9f4340023e8919ab065cc032db5f877b9f4340b55ec257aa065cc01a99918b7b9f4340147e0459aa065cc08bc404357c9f4340
  bbox:
  - -112.1044129
  - 39.245937
  - -112.1041469
  - 39.2460159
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
footprint_problem: unsure-match
---

# 88002999 — Scipio Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1935 one-story brick PWA Moderne Scipio Town Hall, stylized classicism, narrow vertical side window bays divided low-relief pilasters, rock-work flat bay south, late-1940s brick entrance pavilion parapeted flat roof, small entrance flanked narrow windows, raised diamond panel above doorway. NPS Text Sec.7 + Photos viewed.

## Match decision

Score 48.5 margin small over named 5bff7010 'Scipio Town Hall' 845m2 rejected as later larger town hall/school mass east; chosen 5336e02d 178.8m2 23x9m named museum = original hall. Rejection evidence recorded; identity held.
Anchor = footprint ring vertex-mean (-112.10422666666666, 39.24597757777778), never the NRHP point [-112.10419890699995, 39.245890888000076].
Footprint 178.8 m2, dist 5.3 m, score 48.5, sources ['OpenStreetMap'], name 'Scipio Round Valley Camp Museum'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.4 m, total 5.8 m. Eave 4.4m, parapet 5.8 from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Pitched roof replaced with flat parapeted roof, late-1940s entrance pavilion with diamond panel, rock-work south bay enlarged, regular narrow vertical bays between pilasters. Identity held.

## Judge reviews

# Independent judge — 88002999 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Roof is pitched where photo/Section 7 show flat parapeted PWA Moderne hall; entrance pavilion, diamond panel and vertical window bays under-read.
footprintProblem: unsure-match (named larger town-hall candidate rejected; chosen trace named museum)

Fix instructions: Flatten roof to parapet, build late-1940s entrance pavilion with diamond panel, rock-work south bay and regular narrow vertical bays between pilasters.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Flat parapet now correct but entrance pavilion/diamond panel and vertical bays weak
footprintProblem: unsure-match (named larger town-hall candidate rejected; chosen trace named museum)
Regression check / justification: Regression: bowtie windows, flat roof ok, pavilion grounded. Identity unproven, HELD.
