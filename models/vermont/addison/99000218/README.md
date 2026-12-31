---
nrhp_ref: '99000218'
name: Fletcher, Paris and Anna, House
state: vermont
county: Addison
city: Bridport
address: VT 22A, N of jct. with Middle Rd.
gers_id: dd6a43bf-1aff-41ab-8747-08465f5b91d7
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Subordinate shallow-gable
  rear kitchen ell, semi-elliptical fanlight/sidelights, louvered shutters, mutule blocks, flush-board
  tympanum and column plinths fix the stage-3 second-house/disc discrepancy; still held because rear shutters
  render floating/garbled (over-complication regression), portico detail is plain, and main+ell footprint
  is merged.
lon: -73.3130382875
lat: 43.9852653625
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000218
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Subordinate shallow-gable
    rear kitchen ell, semi-elliptical fanlight/sidelights, louvered shutters, mutule blocks, flush-board
    tympanum and column plinths fix the stage-3 second-house/disc discrepancy; still held because rear
    shutters render floating/garbled (over-complication regression), portico detail is plain, and main+ell
    footprint is merged.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: weak score, near point; main+ell merged footprint
sculpt: sculpt.py
anchor:
  lon: -73.3130382875
  lat: 43.9852653625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000025a0410085452c0d2ca187a1ffe45404e5e09490b5452c04fd257eb1ffe4540faa4c97b0b5452c015504dee1cfe4540ae105663095452c0eb747ba41cfe45405a290472095452c004a3dcc71bfe454044f3a55c065452c06f59cf5a1bfe45401b5def48065452c03f45c4831cfe4540fc82273e085452c0eba28dc81cfe4540025a0410085452c0d2ca187a1ffe4540
  bbox:
  - -73.3132009
  - 43.9852098
  - -73.3128836
  - 43.9853491
publishable: false
---

# 99000218 — Fletcher, Paris and Anna, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Paris and Anna Fletcher House c.1826 Federal clapboard, rubblestone foundation, earlier 1813-15 kitchen ell rear two-story shallow gable (Sec.7).
- Two-story Doric portico front treated in antis ~6ft projection, pedimented gable on four attenuated columns plinths, flush-board tympanum, mutule entablature.
- 2/2 sash replacement, louvered shutters, semi-elliptical louvered fanlight, sidelights, brick store associated separate.

## Match decision

confident (score 33.1 weak, 6.3m). Chosen dd6a43bf-1aff-41ab-8747-08465f5b91d7 score 33.7, dist 6.3m,
area 215.6m2, Overture height 8.0, name None,
evidence ['dist 6.3m']. Anchor = footprint ring vertex-mean
(-73.3130382875, 43.9852653625), never the NRHP point [-73.31295948199994, 43.98538737900003].
Footprint problem: weak score, near point; main+ell merged footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.0m; Overture height 7.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.20/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 3.0). Identity: confident (score 33.7, dist 6.3m).
Largest discrepancy: Two-story Doric portico/pediment reads, but rear kitchen ell is a long near-full-height second house, semi-elliptical fanlight is a disc, and louvered shutters, sidelights, mutule entablature and flush-board tympanum are plain/generic.

Stage-5 changes, addressing that discrepancy first: Rear kitchen ell lowered from a near-full-height second house to a subordinate shallow-gable volume; semi-elliptical fanlight and sidelights at the entry, louvered shutters, mutule blocks under the portico entablature, flush-board tympanum triangle with arched light, and column plinths added.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
