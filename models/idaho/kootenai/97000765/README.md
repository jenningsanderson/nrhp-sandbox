---
nrhp_ref: '97000765'
name: Young, Samuel and Ann, House
state: idaho
county: kootenai
city: Post Falls
address: 120 4th Ave.
gers_id: 2c3a5070-3eac-4e18-a4ef-282454ed9e46
overture_version: 2
status: finished
held_reason: null
lon: -116.94685759090909
lat: 47.710724363636366
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000765
sculpt: sculpt.py
anchor:
  lon: -116.94685759090909
  lat: 47.710724363636366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000071db08d5973c5dc03a37120df7da4740b8b87cda973c5dc038c9456bfbda47408e61a989993c5dc0e5caea67fbda474064e2fb87993c5dc09e66dc2ffada4740c3746be3993c5dc009a7052ffada47402eb594e2993c5dc0c29e1b3ff9da4740d53b81559a3c5dc02ddf443ef9da4740407caa549a3c5dc0a5e7cc2cf8da47401d4aa3b8993c5dc03aa7a32df8da4740bd2a61b7993c5dc05279e008f7da474071db08d5973c5dc03a37120df7da4740
  bbox:
  - -116.9469198
  - 47.7106639
  - -116.9467671
  - 47.7107977
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000765 — Young, Samuel and Ann, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-6 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story vernacular Queen Anne frame house, steep cross-gabled colored metal roof, dominant front gable, asymmetrical plan with east/west ells and porches along eastern side, clapboard walls plain corner boards, plain shingles in gables, two full-height ells irregular cross plan (east ell twice west), inset front/rear porches on eastern elevation with turned posts balustrade sawn brackets wide frieze and hipped porch roof dropped below main roofs, large windows three horizontal panes with beveled transom, mostly 1/1 sash, bargeboards curving at top/eave returns, finial on all four gables. Photo view south.

## Match decision

top candidate score30.4 dist9.6m area135.5m2 named Republic Kitchen+Taphouse (current use) at 120 4th Ave; cross-shaped outline verifies ell plan. Chosen 2c3a5070-3eac-4e18-a4ef-282454ed9e46 v2 score 30.4, dist 9.6 m,
area 135.5 m2. Anchor = footprint ring vertex-mean (-116.94685759090909, 47.710724363636366),
never the NRHP point (-116.94663944299998, 47.71074472500004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 4.6 m / total 9.2 m from nomination form, documented dimensions
and photo proportion. Wall [1, 1, 1, 1] (white baseColorFactor over clapboard texture), roof [0.5, 0.52, 0.54, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Flat porch slab on thin posts replaced by hipped inset front porch (grounded deck, turned-post columns, frieze band, balustrade) plus smaller hipped rear porch on eastern elevation, denser documented openings on cross-gabled ells, finials seated on gable peaks. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: none. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Stage-6 fix (judge defects)

White clapboard: wall baseColorFactor is now white [1,1,1,1] over the light clapboard pattern texture, so rendered wall colour is the texture's near-white (base [0.96,0.94,0.90], shadow lines only) instead of texture x taupe-grey double-darkening; window frames, porch deck/columns/frieze, finials and eave band switched from taupe trim to white wall material. Dominant front gable strengthened: main ridge raised (total 8.6->9.2 m), wider gable overhang, proud front-gable face, larger front and gable windows. Front hipped porch enlarged (deeper deck, thicker grounded columns, higher hip roof). Openings proud of wall face, plain sash dark glazing [0.10,0.14,0.18], nothing floating. FOOTPRINTS/anchor (ring vertex-mean incl. closing vertex) unchanged; footprintProblem: none. Candidate = `rounds/stage-6.gltf` (byte-identical, render-verified vs stage-5, no regression); status remains held pending re-judge.

## Judge reviews

Scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Hipped inset porch replaced by flat slab on thin posts; openings sparse for cross-gabled ell plan
footprintProblem: none
Final scores: 3.5/3.5/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Hipped inset porches and denser openings fix stage-3, but walls read taupe/patterned vs white clapboard photo and dominant front gable/porch scale remain understated
footprintProblem: none
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Stage-6 white clapboard, dominant front gable and larger hipped porches fix stage-5 with no regression, but walls still read tall/blank two-storey, porches applied rather than inset, and dark bargeboard trim plus gable-shingle contrast from photos are absent
footprintProblem: none
