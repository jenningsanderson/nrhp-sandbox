---
nrhp_ref: '05001504'
name: Tinker, C.H., House
state: arizona
county: maricopa
city: Glendale
address: 6838 N. 59th Dr.
gers_id: b6fcc321-b581-40db-b77a-ca7c458605f6
overture_version: 1
status: held
held_reason: identity_held small margin
lon: -112.188023
lat: 33.53826718
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001504
sculpt: sculpt.py
anchor:
  lon: -112.188023
  lat: 33.53826718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a9a10dc0060c5cc0ca6aba9ee8c44040b3cd8de9090c5cc00c5a48c0e8c440406c0723f6090c5cc0aeb9a3ffe5c440402afeef880a0c5cc07e350708e6c4404012bc218d0a0c5cc02c0fd253e4c4404001857afa080c5cc08b170b43e4c4404001857afa080c5cc0446b459be3c44040323d6189070c5cc0a3737e8ae3c4404061c1fd80070c5cc0ccd24ecde5c4404062dba2cc060c5cc0fc56ebc4e5c44040a9a10dc0060c5cc0ca6aba9ee8c44040
  bbox:
  - -112.188144
  - 33.538194
  - -112.187912
  - 33.538353
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held small margin
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001504 — Tinker, C.H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1913 foursquare, painted clapboard, pyramidal hip roof central front hip dormer, enclosed front porch/recessed entry east, 9/1 windows, partial second floor, massive fireplace. Text only, Photos PDF not digitized.

## Match decision

Chosen GERS `b6fcc321-b581-40db-b77a-ca7c458605f6` v1, score 39.0, dist 1.0 m,
area 284.1 m², margin vs next listed candidate 7.4.
nearest 1.0m score39 284m2/6.9m east block fits main house; west one-storey guest houses rejected; identity_held small margin.
Anchor = footprint ring vertex-mean (-112.188023, 33.53826718), never the NRHP point
(-112.18811823399994, 33.53827976100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): enclosed porch legible (corner piers, fascia, paired porch windows, centre recessed door de-overlapped); TEXTURE clapboard for painted clapboard; flat panels/dormer. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 6.0 m / total 9.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.88, 0.84, 0.76, 1], roof [0.34, 0.3, 0.28, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture clapboard. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 05001504 Tinker, C.H., House

Scores: 4/3.5/3.5/3/3 = 3.40
Verdict: HELD
Largest discrepancy: text-only evidence and small-margin identity; enclosed porch/clapboard not legible
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Photos not digitized (cache photo is the not-digitized cover sheet), text-only judging. Foursquare pyramidal hip roof, central front hip dormer, two-storey window rhythm, enclosed-porch shed range and massive chimney match Section 7. Porch reads as open shed slab, not enclosed/recessed entry; openings bowtie. Palette from sculpt.py/README: pale walls, dark roof, dark glass; TEXTURE=stucco does not read as painted clapboard.

Regression/detail: dormer/chimney documented, porch attached, no accent-black misuse, no unevidenced signage, no floating openings. Footprint capped at 3: nearest 284.1 m2 at 1.0 m, score 39, small margin/identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: text-only evidence (photos not digitized) and small-margin identity cap footprint at 3
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Text-only judging against Section 7: foursquare pyramidal hip, central front hip dormer, two-storey rhythm, massive chimney, and now-legible enclosed porch (corner piers, fascia, paired porch windows, centre recessed door de-overlapped) with flat panels. Palette/texture: pale painted clapboard (TEXTURE=clapboard), dark asphalt roof, dark glass (renderer ignores texture). Regression/detail: dormer/chimney documented, porch attached, no accent-black misuse or signage; small-margin identity_held cap unchanged at footprint 3.
