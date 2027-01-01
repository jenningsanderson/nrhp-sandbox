---
nrhp_ref: 70000633
name: Wasatch Stake Tabernacle and Heber Amusement Hall
state: utah
county: wasatch
city: Heber City
address: Main St. at 100 North St. and 100 West St. corners
gers_id: 8e9c0b12-1c48-4fec-b548-4e754b18635b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.414207575
lat: 40.50858585
eave_height_m: 9.1
total_height_m: 27.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000633
anchor:
  lon: -111.414207575
  lat: 40.50858585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089cf9d607fda5bc02aa50cc116414440e9eedf617fda5bc0150ecef11b4144400f11926085da5bc02d509ced1b414440e591e45e85da5bc042e7dabc1641444089cf9d607fda5bc02aa50cc116414440
  bbox:
  - -111.4143907
  - 40.5085064
  - -111.4140245
  - 40.5086653
publishable: false
footprint_problem: unsure-match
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
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000633 — Wasatch Stake Tabernacle and Heber Amusement Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

Wasatch Stake Tabernacle (1887-89): 50x90 ft, 30 ft to square, rock walls 2 ft thick with buttresses sides/front/rear, self-supporting wood/iron roof, rock tower extending 10 ft above ridge then redwood/metal tower 25 ft more, about 90 ft to weather vane, tower 14 ft square, east entrance foyer/steps. Heber Amusement Hall (red sandstone T-plan) is the second building in the record, NOT modelled here. Photos p.1 viewed (looking southwest, tower east). Section 7 read.

## Match decision

REASSIGNED by name/form: top 39c560bf (929.7 m2 T-outline west) rejected for this model as the Amusement Hall T (126x61 ft + 61x41 ft); chosen 8e9c0b12 named 'Wasatch Stake Tabernacle' (542.2 m2, 31x18 m, 32.7 m, score 23.7) name + 50x90 ft size convergence. Identity held (complex; hall unmodelled).
Anchor = footprint ring vertex-mean (-111.414207575, 40.50858585),
never the NRHP point [-111.41463079799996, 40.50883763300004]. Footprint 542.2 m2,
dist 32.7 m, score 23.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Wasatch Stake Tabernacle'. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.1 m, total 27.4 m. Eave 9.1 m (30 ft to square), total 27.4 m (90 ft to vane) per Section 7 dimensions.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Rebuilt upper tower as two tapered open belfry stages with arched openings, corner piers, taller spire and vane; stepped buttress caps. Amusement Hall half not modelled (no footprint for it in this trace). FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 70000633 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Tabernacle mass, buttresses and arched windows read, but upper tower is a plain block with squat pyramid instead of open belfry stages to weather vane; Amusement Hall half of record is unmodelled.
footprintProblem: unsure-match

Fix instructions: Open/taper belfry stages with arched openings and taller spire/vane, sharpen buttress caps; keep complex-partial flag until hall is modelled.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Open belfry stages, buttresses and arched windows now read; Amusement Hall half of record remains unmodelled and tower cap is simplified vs photo.
footprintProblem: unsure-match
Regression check: Windows regular; no floating features; silhouette recognisable, minor roof/tower overlaps.
Justification: Rock-wall palette correct; complex identity (hall separate trace) unproven for whole record, HELD.
