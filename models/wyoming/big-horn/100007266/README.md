---
nrhp_ref: '100007266'
name: Shell Community Hall
state: wyoming
county: Big Horn
city: Shell
address: 201 Smith Ave.
gers_id: bb23ada1-3c36-4583-b5ef-11344a74c150
status: held
lon: -107.77838662
lat: 44.53556914
eave_height_m: 4.28
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007266
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; detail provisional: nomination not digitized, openings
    unevidenced'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.77838662
  lat: 44.53556914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000548d5e0dd0f15ac0366156838b444640e4ac3e0dcef15ac0835ac2908b444640a807bb17cef15ac00a044bbf8e444640b37e8eeacff15ac052cab5b28e444640423976f5cff15ac0327788da914446405f775f3ad2f15ac0bbfe6ecb91444640fa3b2531d2f15ac0f82290018f44464022252ce0d4f15ac02eac1bef8e444640feaa6dd4d4f15ac0d0251c7a8b44464071a0d167d1f15ac0835ac2908b444640e801e264d1f15ac018d819958a444640018f030ad0f15ac07e13549e8a444640548d5e0dd0f15ac0366156838b444640
publishable: false
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; detail provisional: nomination not digitized, openings unevidenced'
---

# 100007266 - Shell Community Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix; no stage-4, judge gate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD at stage 3; stage 5 PENDING-REJUDGE**.

## Evidence

NPS PDFs not digitized. Substitute sources: 1933 CWA log community house (Living New Deal, quoting Cassity), log hall still in use with two additions (Alliance for Historic Wyoming; Wikipedia). Mapillary searched 400 m — no panoramas, so no imagery attribution applies.

## Match decision

Point-in-footprint bb23ada1, score 90.0, 504.0 m2 — accepted. Footprint read as E-W log hall + north addition + south entry projection.

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate = stage 5, PENDING-REJUDGE.

## Stage 5 judge fix (pending re-judge)

Two documented additions reconciled with footprint projections (north addition + south entry projection, labelled as such); horizontal log courses on ALL log elevations including gable ends and both additions, log corner ticks; wall/roof colours separated (log brown vs dark shingle); assumed chimney REMOVED (unevidenced, exceeded stated total); eave set to Overture 4.28 m, ridge/total 7.0 m consistent. Regression check: window rhythm unchanged/regular. STILL HELD: no digitized nomination/photos in cache, so roof forms/openings remain type-based inference pending evidence (judge fix 1 unmet - no imagery available in cache).

## Palette / heights

Eave 4.3 m (Overture height 4.28 m); gable ridge ~7.0 m estimated for log hall volume.

## Gaps

No nomination text/photos: roof form, openings rhythm, chimney and colours are inferred from log-hall type + footprint only — judge should weight accordingly. Ridge height estimated.

## Judge reviews

# Judge — 100007266 Shell Community Hall (stage 3)

Independent judge, not the sculptor. Evidence: NPS Text/Photos PDFs in cache
are 1,965-byte not-digitized placeholders — no Section 7, no photos.
Substitute evidence in README only (1933 CWA log community house, still in
use, two additions). White triangular shards in the render are render
artifacts, not geometry, and were not scored.

Identity flag: IDENTITY PLAUSIBLE / UNVERIFIED — point-in-footprint match
(score 90) supports the site, but with no nomination or imagery the modelled
roof forms, additions and openings cannot be verified as this hall's.

| Category | Score /5 |
|---|---|
| Massing | 3.0 |
| Openings | 2.0 |
| Features | 2.0 |
| Materials | 2.5 |
| Footprint | 4.0 |
| **Mean** | **2.7** |

Verdict: HELD

Pass bar (mean >= 3.5, no category < 3, footprint >= 3) is not met.

## Largest discrepancy

Everything above the footprint is type-based invention presented as a
finished hall: E-W gable ridge and 7.0 m height, a large north addition with
its own cross-gable, a south entry projection with shed roof and steps, six
south windows in an unevidenced rhythm, gable-end windows, and an assumed
chimney (which also rises to 7.6 m, above the stated 7.0 m total height).
The substitute sources say only 'log community house with two additions';
the model does not clearly account for two additions, and the north
addition's mass/roof dominates the composition without evidence. Log
treatment is also partial: courses on the hall's long walls only, none on
ends/addition/entry, and roof and walls are near-identical browns, so the
documented log construction barely reads.

## Fixes

1. Obtain the digitized nomination/photos or other dated imagery and
   re-sculpt roof forms, addition count/extents, entry position and window
   rhythm from evidence; keep HELD until then.
2. Reconcile the two documented additions with the footprint projections
   (north addition and south entry) and justify each roof form/height.
3. Apply horizontal log courses to all log elevations including ends and
   additions, and separate wall/roof colours.
4. Remove or evidence the chimney; in any case keep total height consistent
   with the recorded 7.0 m.
5. Verify eave height against the Overture 4.28 m and ridge height against
   imagery rather than hall-volume estimation.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged from README/substitute sources, prior JUDGE.md, stage-5 render.png and sculpt.py; cached NPS Text/Photos PDFs are 1,965-byte not-digitized placeholders, so no Section 7/photos exist in cache. Render triangulation/shards not scored as geometry. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (md5 b2e1b1f700777b301de8ca79c919e169).

Identity flag: provisional — point-in-footprint supports site, but with no nomination/imagery roof forms, additions, entry and openings are unverified type-based inference; materially provisional, flagged separately and not passed because modelled component looks plausible.

| Category | Score /5 |
|---|---:|
| Massing | 3.0 |
| Openings | 2.0 |
| Features | 2.5 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: mean 2.8 <3.5 and Openings/Features <3, footprint =3 — pass bar not met.

## Largest remaining discrepancy

Everything above footprint remains unevidenced: E-W gable ridge/7.0 m total, large north addition cross-gable dominating composition, south entry projection/shed roof/steps, and window rhythm/counts are inferred from 'log community house with two additions' only.

Stage-3 comparison: slightly improved (2.7 to 2.8), not regressed. Prior fixes: (1) obtain nomination/imagery and re-sculpt from evidence — not addressed (unavailable in cache), remains blocking; (2) reconcile two additions as north + south entry projections — labelled/addressed as interpretation, still unverified; (3) log courses all elevations incl. ends/additions, wall/roof colour separation — addressed, log construction now reads; (4) chimney removed, total height consistent 7.0 m — addressed; (5) eave set to Overture 4.28 m — addressed, ridge still estimated without imagery.

Regression/detail check: window rhythm regular/unchanged, no overlapping openings; silhouette has no invented chimney/dormers/signage now, but gable/cross-gable/entry complexity itself is without direct evidence — that is the defect; log corner ticks/courses are documented-material based.

Next fixes if HELD: obtain digitized nomination/photos or dated imagery (SHPO/local/Mapillary re-check) and re-sculpt roof forms, addition extents/heights, entry position and openings from evidence; verify ridge height, colours and anchor; keep HELD/provisional until then, ship with honest quality noted.
