---
nrhp_ref: '100009035'
name: Wiswell House
state: vermont
county: Washington
city: Cabot
address: 3296 Main St.
gers_id: f859a543-19dd-4388-a547-7059ac4e3d78
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Red walls/dark-grey
  roof, tiered round bay, oriel, balcony and pedimented hoods added, but mansard still reads as a big
  hip roof, one elevation renders cream instead of the documented red/ochre scheme, and ornament is small
  clutter at this scale. Nomination PDFs placeholders.
lon: -72.3085838
lat: 44.404729608333334
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009035
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Red walls/dark-grey
    roof, tiered round bay, oriel, balcony and pedimented hoods added, but mansard still reads as a big
    hip roof, one elevation renders cream instead of the documented red/ochre scheme, and ornament is
    small clutter at this scale. Nomination PDFs placeholders.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 2.5
  - 3
footprint_problem: footprint merges house and rear ell/barn wing; main block + wing modelled; mansard
  approximated as steep gable/hip mass, flagged
sculpt: sculpt.py
anchor:
  lon: -72.3085838
  lat: 44.404729608333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000a302c7fbe1352c0dc5328c1d13346403821be5dc01352c0f9c2bf63d333464038ed73c6c11352c0ada7b118d0334640731c2e28c21352c0fbfc416ed03346401fd61bb5c21352c07ee19524cf334640c8de41a2bf1352c0c138b874cc334640c17a922ac01352c06897ca36cb33464022a3a8d8bd1352c0875a892fc9334640c358f0ecbc1352c0eb47d455cb3346401b255415bf1352c0cd560339cd3346400fd65af3be1352c0086fb488cd33464044b86eefbf1352c0f0405365ce3346400a302c7fbe1352c0dc5328c1d1334640
  bbox:
  - -72.308759
  - 44.4045772
  - -72.3084061
  - 44.4048886
publishable: false
---

# 100009035 — Wiswell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute SAH Archipedia entry via web search 2026-12-30.
- 1868/c.1890 Classic Cottage rebuilt with second story to front, eclectic ornament: pedimented window hoods, oriel window, iron-crested balcony over Greek Revival entrance, mansard roof added 1889 replacing dormers.
- Tiered two-story shingle-covered round bay one side of entrance, rounded porch other side (squared/expanded 1923); original colours red, ochre, white, dark gray.

## Match decision

confident (point-in-footprint, score 90). Chosen f859a543-19dd-4388-a547-7059ac4e3d78 score 90.0, dist 0.0m,
area 342.1m2, Overture height 11.1, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.3085838, 44.404729608333334), never the NRHP point [-72.30863999999997, 44.40482000000003].
Footprint problem: footprint merges house and rear ell/barn wing; main block + wing modelled; mansard approximated as steep gable/hip mass, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/top 9.6m from 2.5 stories; Overture height 11.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.5 (massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2, footprint fit 3). Largest discrepancy: Mansard is approximated as a steep gable/hip mass, tiered round bay has a flat cap, and oriel window, iron-crested balcony, pedimented hoods and rounded porch are absent or a plain slab. Beige walls with yellow X windows lose documented red/ochre/white/dark-grey scheme. Nomination PDFs are placeholders, judged on substitute summary.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Replaced the steep gable/hip with a mansard frustum and cap, tiered the round bay with a ring course, upper tier and conical cap, and added the oriel window, iron-crested balcony over the entrance, pedimented window hoods and rounded porch deck; palette corrected to red walls, cream trim, dark-grey roof and dark glass. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
