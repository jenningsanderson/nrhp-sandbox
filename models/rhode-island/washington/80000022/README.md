---
nrhp_ref: '80000022'
name: Lawton's Mill
state: rhode-island
county: Washington
city: Exeter
address: Ten Rod Rd.
gers_id: 8daf6ac6-ca6d-4354-bcb8-be1211a5b309
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.57130345714286
lat: 41.58161264285714
eave_height_m: 6.0
total_height_m: 9.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000022
sculpt: sculpt.py
anchor:
  lon: -71.57130345714286
  lat: 41.58161264285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000228b34f18ee451c024a82be972ca4440222c746f8fe451c0787874c872ca4440573f36c98fe451c0edb60bcd75ca4440e5c5d33c91e451c011a7936c75ca4440030d912e91e451c02f641af274ca44409e7296a391e451c04173e7d374ca44407a9cb34f91e451c0ae1ba50172ca44406e1fa80991e451c07892191472ca4440334c12f090e451c090c07a3771ca444021b30ea290e451c085b69c4b71ca4440bc1bb05090e451c05095a58c6eca4440b1451cfc8ee451c05c29bae46eca4440340d2f2d8fe451c08bd5308d70ca4440346cefae8ee451c03705e8ad70ca4440228b34f18ee451c024a82be972ca4440
  bbox:
  - -71.5713891
  - 41.5814987
  - -71.5712087
  - 41.58172
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 754d2f64-32f4-4d73-b5f5-e280c3acf980
  rejudge_agent: 9bdb5fee-a06b-47ac-ae52-3fbd818435a0
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000022 — Lawton's Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-80000022.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Mill ~5 ft north of Ten Rod Road: two-storey rectangular wood frame, uncoursed fieldstone basement full storey on west, three bays wide x six bays deep, clapboard walls, gable roof with clerestory monitor; centre facade double-leaf doors at first and second storey flanked by two-storey paneled pilasters; sliding door rear east side; 8/8 basement, 12/12 and 12/6 first-floor, 5/5 clerestory windows.
- Rear: one-storey wheelhouse to one/two-storey L-shaped 1915 addition, gable/hip roofs, shingle walls, almost as large as mill. Complex also house 80 ft NE, barn, greenhouse, shed (not modelled). Photos viewed: house from NW/S (gambrel, dormers) and mill from SE (monitor roof, stacked loading doors, fieldstone basement, shingled adjunct behind).

## Match decision

Matches-file candidates are all polygon-overlap-only fragments inside the circumscribed NPS polygon (scores 30, dist 41-158 m). Chosen by reassignment from overture-ri-candidates.json: 8daf6ac6 v1, area ~218 m2, 16x25 m N-S footprint at (-71.57130,41.58161), size/shape converging with mill+1915 rear addition and house ~80 ft NE toward b98f0214/8af24a77 fragments; rejected those fragments (19-53 m2, too small for 3x6-bay mill) and 408a2664 north (301 m2, too far north for roadside mill). Footprint sits at/west of NPS polygon west edge (-71.57109) so identity provisional/partial-complex, held. Mapillary 300 m: 0 panoramas.
Chosen GERS 8daf6ac6-ca6d-4354-bcb8-be1211a5b309 (Overture version 1, area 218.1 m2,
height 5.093996047973633, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.57130345714286, 41.58161264285714), never the NRHP
point (-71.56985812345674, 41.58180653947847). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.8 m /
   total 9.4 m from documented storeys/form and photos
   (Overture height: 5.093996047973633).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Clerestory monitor rebuilt as continuous full-length raised strip along ridge with six 5/5 windows each side; lower main roof slopes retained.
- Six-bay-deep side rhythm both sides; stacked centre double-leaf doors with two-storey paneled pilasters as facade focus.
- Uncoursed fieldstone basement raised to full storey on west with 8/8 windows; east sliding rear door added.
- 1915 L-shaped shingled addition differentiated (gable + hip sections, regular openings) with one-storey wheelhouse link.
- Judge fix 5 (verify reassigned footprint) NOT applied: identity cannot be resolved from cache alone; FOOTPRINTS/anchor unchanged, remains held.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31, second fix iteration; neither sculptor, judge, nor stage-5 fixer)

- Clerestory monitor lowered and narrowed to a documented clerestory strip (wall 7.55-8.95 m, shallow roof to 9.55 m, half-width 1.65 m; was 7.35-10.4 m at half-width 2.3 m reading as a stacked second block); six 5/5 clerestory windows per side retained at the lower height.
- Fieldstone basement coursing joints added on west (full-storey) and front faces so the basement no longer reads as a flat band. Colours/panelization/offsets, FOOTPRINTS/GERS/anchor unchanged; identity flag (unsure-match/partial-complex, footprint at NPS polygon edge) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 80000022 Lawton's Mill (Rhode Island, Washington County, tranche W5)

Final scores: 3/2.5/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: The defining full-length clerestory monitor roof is reduced to a small dormer-like bump, so the mill reads as an ordinary gabled block.
footprintProblem: unsure-match

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 3/5: Two-storey mill block plus rear 1915 addition are present, but Section 7 and the mill photo from the southeast show a gable roof with a long clerestory monitor and a lower side roof slope; the render monitor is token-sized and the addition is a plain tall block.
- Openings 2.5/5: Documented three bays wide x six bays deep with stacked centre double-leaf doors flanked by two-storey paneled pilasters; render side shows only three regular bays over two floors and the stacked doors/pilasters are barely legible at the front corner. Basement 8/8, first-floor 12/12 and 12/6, clerestory 5/5 distinctions are absent.
- Features 2.5/5: Fieldstone basement (full storey on the west) is only a thin dark plinth; wheelhouse link and sliding rear door are not readable.
- Materials 2.5/5: Beige clapboard and brown addition gesture at clapboard vs shingle walls, but no fieldstone, weathered wood or shingle texture; addition is flat brown.
- Footprint 2.5/5: Reassigned, provisional/partial-complex identity per README: footprint sits at/west of the NPS polygon edge and the wider complex (house, barn, greenhouse, shed) is unmodelled.

## Regression / detail pass

Side windows were regularised into a neat 3x2 grid, contradicting the six-bay-deep mill rhythm. Monitor clerestory (a silhouette feature) was shrunk to a dormer; addition over-simplified to a blank block.

## Concrete fixes

1. Build the clerestory monitor as a continuous raised strip along the ridge with 5/5 windows and the lower side roof slope shown in the photo.
2. Restore six-bay-deep side rhythm and make stacked centre double-leaf doors with two-storey paneled pilasters the facade focus.
3. Raise the uncoursed fieldstone basement to a full storey on the west/front with 8/8 windows.
4. Differentiate the 1915 L-shaped shingled addition (gable/hip roofs, more openings) and the one-storey wheelhouse link.
5. Verify the reassigned footprint against the roadside mill position before any pass.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: The reassigned footprint sits at/west of the NPS polygon edge, so mill identity remains provisional despite the corrected monitor roof.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: two-storey mill plus rear 1915 addition and wheelhouse link present; full-length clerestory monitor now runs the ridge but is tall/wide enough to read as a stacked second block. Openings 3.5: six-bay side rhythm, six clerestory windows per side and stacked centre double-leaf doors with pilasters verified. Features 3.5: monitor, loading doors and differentiated shingled addition read; sliding rear door not visible in this view. Materials 3: clapboard/shingle tones plausible but fieldstone basement is a flat brown band. Footprint 2.5: reassigned, at polygon edge, house/barn/greenhouse/shed of complex unmodelled (unsure-match/partial). Monitor fix is a major gain over stage-3 with no obvious regression; identity caps the verdict.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-7
Re-judge scores: 4/3.5/3.5/3/2.5 = 3.30
Verdict: HELD
Largest discrepancy: The reassigned footprint sits at/west of the NPS polygon edge, so mill identity remains provisional despite the corrected monitor roof.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 4: two-storey mill, rear 1915 addition and wheelhouse link read clearly, and the lowered/narrowed clerestory monitor now sits as a documented strip along the ridge rather than the stacked second block of stage-5, matching the southeast mill photo. Openings 3.5: six-bay side rhythm, six clerestory windows per side and stacked centre double-leaf doors with two-storey pilasters are legible; sash-light distinctions remain generic. Features 3.5: monitor, loading doors, differentiated shingled addition and coursed fieldstone basement (no longer a flat band on west/front) read; sliding rear door is not visible in this view. Materials 3: clapboard/shingle tones and basement coursing are plausible but surfaces remain flat, with the side basement a solid brown mass. Footprint 2.5: reassigned, at the polygon edge, house/barn/greenhouse/shed of the complex unmodelled (unsure-match/partial). Monitor-lowering is a gain over stage-5 with no regression; identity caps the verdict below the bar.
Candidate hash verified equal to rounds/stage-7.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
