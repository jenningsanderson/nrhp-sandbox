---
nrhp_ref: '79001657'
name: Alleghany County Courthouse
state: north-carolina
county: alleghany
city: Sparta
address: Main and Whitehead Sts.
gers_id: c894a524-2f4d-42cb-909c-7004f0965220
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.1206924
lat: 36.50582821
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001657
  nara_nomination: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/79001657.pdf
sculpt: sculpt.py
anchor:
  lon: -81.1206924
  lat: 36.50582821
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000047f8286dbb4754c003e38519bf404240cf7c7324bc4754c08dfadae9bd40424070a5e892bb4754c06a6caf05bd4042402f6ea301bc4754c0ac47d04ebc404240e2bf8a9dba4754c0361da622ba404240537b6c26ba4754c0d6fac7e7ba4042402a2d6d82b94754c0eefa16e7b9404240304c01c4b84754c0885d8022bb404240cb6ceb02b94754c08eeca584bb4042406765fb90b74754c0637b2de8bd404240d277126cb74754c046d84baebd4042403dd2e0b6b64754c069c29bdabe404240ba66f2cdb64754c069f0adfebe404240a9d08ab9b54754c0af0c05c7c0404240497a62e7b74754c0e9184630c4404240e397b0ecb84754c07fb04280c2404240c5f13279b94754c0d2c20a5cc3404240cb694fc9b94754c0f68480d7c2404240e868554bba4754c03d5f58a3c34042407db262b8ba4754c0a8b926eec2404240773de2a1b94754c0eb52c83ac140424059d9e32abb4754c0ec1681b1be40424047f8286dbb4754c003e38519bf404240
  bbox:
  - -81.1208583
  - 36.5056733
  - -81.1204666
  - 36.5059872
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: f822895a-9030-4139-b882-fcada65fef88 F2
  rejudge_agent: 8773f098-1db1-4d51-a71b-31ec149111a8 RJ2 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001657 — Alleghany County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

1933 Harry Barton Classical Revival courthouse: two-story H-shaped brick building, tetrastyle Tuscan portico front (west, Main St), wide white masonry bands below window sills on each floor and as architrave/cornice of entablature, brick pilasters with masonry caps defining corners, third story treated as setback attic, simple severe Neo-Classical detail. NPS PDFs not digitized; NARA nomination text extract + Downtown Sparta district nomination summary read. Window rhythm inferred regular (not enumerated in extract).
Evidence quality: NARA nomination text extract (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `c894a524-2f4d-42cb-909c-7004f0965220` v3, score 64.3, dist 0.2 m,
area 606.8 m², sources OpenStreetMap.
score 64.3, dist 0.2 m, name-sim 0.98 'Alleghany County Court House', area 606.8 m2 H-shaped 23-vertex outline; margin 45.2 over neighbour.
Anchor = footprint ring vertex-mean (-81.12069240, 36.50582821), never the NRHP point
(-81.12063315899996, 36.50596209300005).
Identity held: no.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 136.0°, 24.0×19.0 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.
5. Fix round (stage-5, judge HELD 3.3): triangular pediment (apex 9.7 m) with sloping roof planes over the tetrastyle portico; attic shrunk to 13x9 m, fenestrated on all four faces with cornice band; roof slabs and white bands follow the H plan per wing+connector (no longer bridging/crossing the rear notch); inner-H and connector-rear openings added.

Heights eave 8.2 m / total 10.6 m inferred from documented storey
count and form (Overture height: None). Palette WALL [0.54, 0.32, 0.26, 1],
ROOF [0.36, 0.34, 0.33, 1], ACCENT [0.88, 0.86, 0.82, 1], texture brick.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — alleghany/79001657 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 2.5/3/3/4/4 = 3.3
Verdict: HELD
Largest discrepancy: Tetrastyle portico has columns and entablature slab but no pediment, and the setback attic is an oversized blank box under flat slabs — the Classical Revival silhouette is missing its defining elements.
footprintProblem: none

## Critique
Massing/roof: H-plan wings + connector and setback third story present, but connector front is flush (notch only at rear), roof form undocumented in extract and rendered as flat slabs. Openings: regular two-story rhythm is admitted inference; inner H faces blank, attic windows front only, front upper center window conjectural. Features: four Tuscan columns, white sill/architrave bands, corner pilasters with caps and steps present; bands run as a full rectangle across the H notch, portico pediment absent. Materials: brick with white masonry bands correct and effective. Footprint: score 64.3, name-sim 0.98, H-shaped outline — strong match; portico projects beyond polygon.

## Regression / detail check
Regression/detail: no irregular windows; detail failure is omission (pediment) plus band geometry crossing voids. Fix pediment, break bands at notch, verify roof/attic from a photo or fuller nomination before passing.

## Independent re-judge RJ2 (stage-5; did not sculpt or fix)

Evidence basis: README evidence (NARA text extract, NPS not digitized, no photos), sculpt.py inspection, footprint ring transformed into the sculpt frame (u -11.6..14.4 m, v -18.4..16.3 m; largely solid ~16.5x30.6 m block plus front portico protrusion and side bump, area 607 m2), candidate.gltf identical to rounds/stage-5.gltf, render via pipeline/render_gltf_png.py. Scores: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 2/3.5/3.5/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Model is a 24.0x19.0 m H (420 m2 plan) centred on the anchor, but the footprint spans 26.0x34.7 m in the same frame and is largely solid, not H-notched -- model depth is ~12 m short of the footprint, its rear notch cuts into solid footprint, and the footprint's side bump is omitted; stage-5 pediment/attic fixes do not address this scale/plan mismatch.
footprintProblem: wrong-shape

Critique: Stage-5 improvements verified: triangular pediment (apex 9.7 m) over tetrastyle portico, attic shrunk to 13x9 m and fenestrated on all faces, bands/roof slabs follow the modelled H without crossing the notch, inner-H openings added. Massing still fails on plan scale/shape vs footprint and undocumented flat roof slabs/setback attic proportions. Openings: regular inferred rhythm, attic/inner faces now fenestrated. Features: columns, pediment, white bands, pilasters with caps, steps present. Materials: brick with white masonry bands correct. Footprint: identity strong (score 64.3, name-sim 0.98) but footprint shape/depth contradicts the modelled H and the nomination H description as built.
Regression check: No new regression vs stage-3 -- pediment, per-wing bands and attic fenestration are documented-direction improvements, windows remain regular, no irregular/overlapping openings; the plan-scale defect is pre-existing and unaddressed, not introduced. Silhouette detail (pediment vs flat slab) now correct in kind.
