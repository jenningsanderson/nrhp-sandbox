---
nrhp_ref: '100005432'
name: Perley, Moses P., House
state: vermont
county: Franklin
city: Enosburg Falls
address: 527 Main St.
gers_id: c38ca35c-00f2-48c2-b9b4-0d9d65f576dc
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: facade/carriage
  porches with decks, rails and columns, canted bay, stringcourse. Remaining/regression: hipped dormer
  caps float detached above the roof in az135/225, Palladian centre window unreadable, rear ell oversize
  and blank, clapboard/shingle flare uniform beige. Substitute text only.'
lon: -72.804133625
lat: 44.910201074999996
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005432.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005432.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005432
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: facade/carriage
    porches with decks, rails and columns, canted bay, stringcourse. Remaining/regression: hipped dormer
    caps float detached above the roof in az135/225, Palladian centre window unreadable, rear ell oversize
    and blank, clapboard/shingle flare uniform beige. Substitute text only.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3
footprint_problem: merged house/ell/porch footprint; separate carriage barn not modelled
materials_note: 'Substitute: DocsLib nomination text + Wikipedia summary; NPS PDFs are placeholders.'
sculpt: sculpt.py
anchor:
  lon: -72.804133625
  lat: 44.910201074999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003d60c378723352c06a93799a8274464029a44632753352c0632c2ee98374464011ecaea2753352c03a5794128274464088eb62e4763352c0340aeeac82744640c3bef8fd763352c03480b740827446408d8b59e5783352c06a4bc22a83744640aa735655793352c0ffb4ac5681744640bce1e3b8783352c0411a040c81744640a4b61ecf783352c0234910ae807446406326512f783352c03b2fba61807446407b96314f783352c05ff12fdd7f744640480845a9733352c0724eeca17d7446403d60c378723352c06a93799a82744640
  bbox:
  - -72.8042806
  - 44.910084
  - -72.8038618
  - 44.9102756
publishable: false
---

# 100005432 — Perley, Moses P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.60); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Substitute nomination text via DocsLib/Wikipedia: 1903 Shingle + Colonial Revival house, 2.5-story wood frame, granite foundation, main block 51x35.5ft + rear ell 42ft.
- First story clapboard, second square-butt shingles flared over stringcourse; full-width facade porch, carriage/side porches, tapered Doric columns.
- Intersecting hipped asphalt roofs, hipped dormers all elevations, Palladian centre window, curved/canted bays; carriage house separate SW.

## Match decision

confident: point-in footprint; house + ell in plan. Chosen c38ca35c-00f2-48c2-b9b4-0d9d65f576dc score 90.0, dist 0.0m,
area 396.7m2, Overture height 8.5, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.804133625, 44.910201074999996), never the NRHP point [-72.80401999999998, 44.91017000000005].
Footprint problem: merged house/ell/porch footprint; separate carriage barn not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.2m; Overture height 8.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Full-width facade and carriage/side porches are thin slabs on sticks, Palladian centre window and curved/canted bays are absent, hipped dormers are tiny, clapboard/shingle flare and stringcourse render uniform beige, and the rear ell is oversize; substitute text only, no NPS photo.

Fix applied: porches with decks/rails/tapered columns, Palladian centre window, canted bay, hipped dormers, shingle flare over stringcourse. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
