---
nrhp_ref: 1049170
name: Hendricks Confectionery Building
state: utah
county: cache
city: Richmond
address: 19 W. Main St.
gers_id: 33137aee-77a7-4a48-b923-3ef2cac0c9b1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.80953448
lat: 41.92235082
eave_height_m: 8.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001122
anchor:
  lon: -111.80953448
  lat: 41.92235082
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a37895b5cdf35bc00d22084614f6444095a4c6dfd1f35bc0d8987c5814f64440d67c4befd1f35bc09566f3380cf644407910f1c5cdf35bc0caef7e260cf644407910f1c5cdf35bc08e475ff70cf64440a37895b5cdf35bc00d22084614f64440
  bbox:
  - -111.8096884
  - 41.9222458
  - -111.8094305
  - 41.9224959
publishable: false
footprint_problem: merged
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001122 — Hendricks Confectionery Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1909 two-part commercial block brick, approx 18x72 ft, two stories with single-story rear extension, built-up flat roof, storefront plate glass + transoms, recessed entrances, upper windows, Neo-Classical/Victorian ornament, party walls adjoining blocks. Photos p.1 viewed (south facade). Trace merges adjoining commercial blocks; 18-ft-wide building modelled as strip within trace, remainder not filled.

## Match decision

Point-in-footprint, score 90.0, margin 57.6; accepted with merged-trace flag.
Anchor = footprint ring vertex-mean (-111.80953448, 41.92235082),
never the NRHP point [-111.80950276999994, 41.92229872200005]. Footprint 576.4 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.4 m, total 9.2 m. 2-story commercial block; parapet 9.2 from photo (tallest storefront in Richmond); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Depth shortened to documented ~72ft total within merged trace (main V .04-.70 + 1-story rear extension to .833), plate-glass storefront with trim transoms and recessed arched entry, projecting piers, step-down parapet with raised centre, accent cornice band, upper windows enlarged.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [6.3, 9.8, 23.6] m, ymax 9.8 m,
1132 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001122 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (south facade) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Merged party-wall trace modelled 27.7 m deep vs documented ~18x72 ft (5.5x21.9 m); parapet/Neo-Classical ornament absent, long side walls blank.
footprintProblem: merged
Fix instructions: Shorten to documented depth within merged trace, add parapet cornice/ornament, plate-glass storefront with transoms and recessed entrances, upper window rhythm.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 472 -> stage2 652 -> stage3 852 (monotonic detail add, no stage-4 geometry change by judge). Bbox [6.1, 9.2, 27.7] m (x/y/z), ymax 9.2 m. Palette wall/roof/trim/accent = [[0.55, 0.32, 0.24], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged party-wall trace: modelled strip is 23.6 m deep versus documented ~72 ft (21.9 m) and red brick contradicts the light storefront facade in the photo.
footprintProblem: merged
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 852 -> stage5 1132; bbox [6.3, 9.9, 23.6] m (x/y/z), ymax 9.9 m; palette [[0.55, 0.32, 0.24], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Storefront/transoms, recessed entry, piers and stepped parapet now read at az0; footprint identity remains merged.
