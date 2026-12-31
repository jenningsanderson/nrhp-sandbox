---
nrhp_ref: '83004231'
name: Wilder, John, House
state: vermont
county: Windsor
city: Weston
address: Lawrence Hill Rd.
gers_id: b8313b64-6f9d-4143-8e8a-76f36bea132a
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Ridge chimneys,
  five-bay front with fanlight/sidelights/blind panels/date niche/pediment sash, relieving arches and
  rear clapboard wings now read, no regression; still held: rear wings read as detached cream mini-houses,
  front sash are oversized dark arches.'
lon: -72.794974075
lat: 43.29222875
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004231
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Ridge chimneys,
    five-bay front with fanlight/sidelights/blind panels/date niche/pediment sash, relieving arches and
    rear clapboard wings now read, no regression; still held: rear wings read as detached cream mini-houses,
    front sash are oversized dark arches.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3.5
  - 3
footprint_problem: footprint main block only; rear wings excluded, flagged
sculpt: sculpt.py
anchor:
  lon: -72.794974075
  lat: 43.29222875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e5c46867e23252c0559f50f465a54540045a153ce03252c079d78f0365a545407c90af4edf3252c01d948b8c69a54540939b9779e13252c0f95b4c7d6aa54540e5c46867e23252c0559f50f465a54540
  bbox:
  - -72.7950686
  - 43.2921452
  - -72.7948796
  - 43.2923123
publishable: false
---

# 83004231 — Wilder, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.7/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Federal 2.5-story brick house slate gable perpendicular road, semielliptical relieving arches windows/doors (Section 7).
- Broad five-bay south gable front central entrance fanlight + curvilinear sidelights, blind quadrant panels, 1827 date niche, full pediment brick tympanum sash pair.
- Wood clapboard gable wings rear corners; carriage barn north separate. Photos viewed.

## Match decision

confident-ish (nearest 0.3m, score 39.7). Chosen b8313b64-6f9d-4143-8e8a-76f36bea132a score 39.7, dist 0.3m,
area 179.8m2, Overture height 11.0, name None,
evidence ['dist 0.3m']. Anchor = footprint ring vertex-mean
(-72.794974075, 43.29222875), never the NRHP point [-72.79491130399998, 43.29219599900006].
Footprint problem: footprint main block only; rear wings excluded, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.6m; Overture height 11.0m.
4. Judge gate (stage 3, HELD mean 2.7/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Floating chimneys moved onto the ridge, five-bay south gable front given fanlight, curvilinear sidelights, blind quadrant panels, plain 1827 date-niche panel and the pediment sash pair, semielliptical relieving arches over the front sash, and the rear clapboard (trim) gable wings built at both rear corners; window accent darkened.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
