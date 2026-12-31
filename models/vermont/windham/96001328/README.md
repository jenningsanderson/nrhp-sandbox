---
nrhp_ref: '96001328'
name: Grout, Lewis, House
state: vermont
county: Windham
city: Brattleboro
address: 382 Western Ave.
gers_id: e9e2477b-c8c9-4f1c-8b60-e2021f6da1b0
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix verified: cross-gable
  with four peaks/stickwork valance, central bay box removed, 3-bay porch, five-sided south bay, rear/west
  ells. Still held: pyramidal 5/3/1 front fenestration not legible, long ell blank, porch small vs documented,
  assumptive identity.'
lon: -72.60104471363637
lat: 42.853879331818185
eave_height_m: 6.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001328
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Fix verified:
    cross-gable with four peaks/stickwork valance, central bay box removed, 3-bay porch, five-sided south
    bay, rear/west ells. Still held: pyramidal 5/3/1 front fenestration not legible, long ell blank, porch
    small vs documented, assumptive identity.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: assumptive nearest 8m; barn/garage separate
sculpt: sculpt.py
anchor:
  lon: -72.60104471363637
  lat: 42.853879331818185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000089c38833752652c0a25ef0694e6d4540ee43de72752652c0ef3db72b4f6d4540edb36f93762652c0a863df5f4e6d4540e7c589af762652c08a7846b64e6d454099b27856772652c091f3fe3f4e6d454046860b2f772652c0d82f33c74d6d4540cd2f945d7a2652c06e0fe7864b6d4540c1e09a3b7a2652c0218c440d4b6d45400f7b46c77a2652c0863d48aa4a6d454056fc95847a2652c0aba399dd496d45408cb333967a2652c0f26904d1496d45404bb0389c792652c0b8e7f9d3466d45401c8ef85f782652c0f3b7f3b3476d454021d56652792652c07b05589a4a6d4540b136c64e782652c0cee90d524b6d4540d4827236782652c00f4f65074b6d4540888f3e9c762652c0a37ecd284c6d454070952710762652c08c14257c4a6d4540dc7f643a742652c0c76e55c84b6d4540d0d1aa96742652c04a61dee34c6d4540d075864e742652c0c1070a174d6d454077137cd3742652c0bafce2ad4e6d454089c38833752652c0a25ef0694e6d4540
  bbox:
  - -72.6012438
  - 42.853724
  - -72.600844
  - 42.8539786
publishable: false
---

# 96001328 — Grout, Lewis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- c.1880 Lewis Grout House: 1.75-story clapboard, steep cross-gable asphalt roof four gable peaks stickwork/valance, symmetrical 5-bay east facade pyramidal window arrangement, 3-bay porch cruciform posts, brick foundation/chimney.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen e9e2477b score 32.3, dist 7.7m, area 330m2; evidence ['dist 7.7m']. Rejected neighbours: 41b3efce (13, 27m), 5f7cd71f (0, 40m). Anchor = footprint ring vertex-mean (-72.60104471363637, 42.853879331818185), never
the NRHP point ([-72.60129210599996, 42.853746810000075]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 8m; barn/garage separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 31°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 4 side bays, window bands [(1.0, 2.9), (3.9, 5.2)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 5.2 m, roof ridge 10.8 m, overall 10.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.2, HELD): Bounding-box walls (34.1x16.3 m, 1.69x the 328 m2 footprint) produce a long barn-like single gable instead of the steep cross-gable roof with four peaks and stickwork; the pyramidal 5-bay fenestration is squashed into a low upper band, the 3-bay cruciform-post porch is an overlong flat slab, an invented central bay box protrudes, and the five-sided south bay window is absent.

Fix applied: Cross-gable restored inside the outline: main block plus steep cross-gable wing (four gable peaks with stickwork valance) instead of a long barn-like single gable from bounding-box walls; pyramidal 5/3/1-bay front fenestration at full story heights with triangular hood moldings, 3-bay flat-roof porch on cruciform posts with stick balustrade and roof balustrade, invented central bay box removed, five-sided south bay window and separate rear/west ell masses added.
