---
nrhp_ref: 85001310
name: Cote House
state: new-hampshire
county: sullivan
city: Goshen
address: Goshen Center Rd.
gers_id: 8d7462aa-a9bd-4732-94ca-045fce756a7a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (sullivan-3): footprint ~2x nomination area;
  centred nominated-size model plus outhouse does not fix placement/identity, rematch
  or keep anchor flagged, footprint fit 2 (JUDGE)'
lon: -72.1172866
lat: 43.29547865
eave_height_m: 3.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001310
sculpt: sculpt.py
anchor:
  lon: -72.1172866
  lat: 43.29547865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005917b7d1800752c076f810f9d3a545401c0d3be7820752c0821c9430d3a54540cf89986d820752c018721184d0a545400c941458800752c00c4e8e4cd1a545405917b7d1800752c076f810f9d3a54540
  bbox:
  - -72.1173647
  - 43.2954259
  - -72.1172085
  - 43.2955314
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (sullivan-3): footprint ~2x nomination
    area; centred nominated-size model plus outhouse does not fix placement/identity,
    rematch or keep anchor flagged, footprint fit 2 (JUDGE)'
  sculptor_agent: 9b3750e9-3eaf-4aa3-ab87-44aadf73783f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001310 — Cote House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held: assumptive match (identity_held), awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1846 1.5-story former Goshen Center schoolhouse, plank/clapboard, 24x22ft 2x3 bays, fieldstone/granite foundation, asphalt gable, off-centre entry 4-light transom, shed outhouse NW (not modelled). Photo: dark clapboard, white corner boards/trim, steep light shingle roof, 2 large south sash, east gable door+window.

## Match decision

REJECTED top 1e05f1ed 36.1m2 dist10.4 score29.6: 9.9x3.7m sliver cannot be 24x22ft schoolhouse (fragment/outbuilding). Reassigned 8d7462aa 98.5m2 10.6x9.3m dist15.9 score24.1 OSM house, nearest defensible <=25m assumptive identity_held; footprint ~2x nomination area (enlargement/merge), model fills footprint-rooted plan. Chosen GERS `8d7462aa-a9bd-4732-94ca-045fce756a7a` v2, score 24.1, dist 15.9 m, area 98.5 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-72.1172866, 43.29547865), never the NRHP point (-72.11716666999996, 43.29566530300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks (u at 14.4°) with gable roofs per nomination/photo.
2. Openings/features: bay rhythm, doors/windows per Section 7/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, foundation/eave bands, porch/steps/entry surround as documented; lettering not modelled.

Heights eave 3.0 m / total 6.4 m from storey form, nomination dimensions and photo pitch. Mapillary not used — NPS text/photos sufficient. Gaps/inference flagged in match decision.

5. Fix round (stage-5, after HELD judge verdict): rescaled the model to the nominated 24x22 ft (7.3x6.7 m) schoolhouse inside the enlarged 10.0x8.6 m footprint, anchored on the south/east front planes (was roughly double nomination area); ridge lowered to 5.6 m, small rear chimney (was oversized/central), white corner boards, legible entry transom with surround, dark fieldstone foundation.
6. Fix (stage-6, re-judge HELD 3.00): nominated 24x22 ft schoolhouse centred within the oversized footprint (placement explicitly flagged — footprint ~2x nomination area, identity held, rematch still owed); documented shed outhouse NW modelled in leftover NW space. Footprint fit remains held/too-big.

## Judge reviews

# Judge review — 85001310 Cote House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Rescale to the nominated 24x22 ft schoolhouse: modelled 10.0x8.6 m is roughly double the nomination area.
footprintProblem: too-big

Steep gable, dark clapboard, light shingle roof, two large south sash and east gable door+window match the photo's character.
Massing scale is inflated by filling the reassigned footprint; chimney is oversized/central vs the small rear chimney in photo.
White corner boards/trim contrast weak; off-centre entry transom not legible.
Fragment rejection was right, but the replacement footprint is ~2x nomination area.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint remains ~2x nomination area; model now correct size but sits inside oversized outline — rematch or flag anchor/placement.
footprintProblem: too-big
Rescaled to nominated 24x22 ft, ridge 5.6 m, small rear chimney, white corner boards, legible transom, dark fieldstone foundation fix prior scale defect.
South sash/east door rhythm regular, no regression. Improvement 2.60→3.00 but footprint fit 2 keeps HELD.

## Re-judge after stage 6
Re-judge scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint remains ~2x nomination area; centred nominated-size model plus outhouse does not fix placement/identity — rematch or keep anchor flagged.
footprintProblem: too-big
Independent re-judge: candidate==stage-6 verified; 24x22 ft schoolhouse centred in oversized outline, documented NW shed outhouse added at inferred size in leftover space.
South sash/east door/transom rhythm regular, small rear chimney and white corner boards retained, no regression vs stage 3. Mean unchanged 3.00->3.00; footprint fit 2 keeps HELD.
