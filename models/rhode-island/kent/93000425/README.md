---
nrhp_ref: '93000425'
name: West Winds
state: rhode-island
county: Kent
city: West Warwick
address: 300 Wakefield St.
gers_id: e3a07ed7-b154-4c52-b887-a2453f570549
overture_version: 4
status: held
lon: -71.51473295
lat: 41.7314023
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000425
sculpt: sculpt.py
anchor:
  lon: -71.51473295
  lat: 41.7314023
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000adb94846f3e051c008c7d1c19fdd4440bfdf1e3af3e051c02d0549449ddd44408b7ca87eefe051c015f18c6c9ddd44407a56d28aefe051c0f0b215ea9fdd4440adb94846f3e051c008c7d1c19fdd4440
  bbox:
  - -71.5148483
  - 41.7313619
  - -71.5146176
  - 41.7314427
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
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
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: effee8a4-2df9-4189-899c-ff8f512ba226
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 93000425 — West Winds

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- West Winds/Burlingame: main five-by-two-bay 2.5-story center-chimney approx35x26ft end-gable, two-story pedimented portico entire facade dentil/lunette/Tuscan columns, projecting entry balustrade/sidelights, east 3x2-bay 1.5-story wing 21x16ft end-gable/end chimney, west 2-story addition approx10x20ft semicircular bay flat roof first story, rear projecting 2nd-story ell on columns, wood clapboards, granite/brick foundations, 6/6 sash shutters, French doors first facade, rear dormers. Photo ph-01 front: portico 4 columns, wings both sides.

## Match decision

Chosen e3a07ed7 score27.2 dist12.8m area157.7 rectangle 19.4x9.6m converges documented total width 35+21+10ft=20.1m depth 26ft+portico. Nearest <=25m assumptive flagged. Rejected 0f5334e0 (263.6m2 N merged), ef6892c6 (162m2 W neighbour similar rectangle), d157838e (197.7m2 N). Identity: assumptive dimension-convergent.
Chosen GERS e3a07ed7-b154-4c52-b887-a2453f570549 (Overture version 4, score 27.2,
dist 12.8m, area 157.7m2). Anchor = footprint ring vertex-mean
(-71.51473295, 41.73140230), never the NRHP point (-71.51482657999998, 41.731553347000045).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.0m main 2.5 stories; Overture h5.28 under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

5. Stage-5 fix (judge HELD 3.40): semicircular bay glazed (front + angled windows) with balcony balustrade, west addition flat roof/balcony with rails (gable removed) and west first/upper windows; projecting entryway modelled (slab/balcony, pilasters, stained-glass sidelights, side balustrades) and portico dentil brackets; east wing front brought forward to v=-2.2 toward footprint front strip with taller upper windows; rear windows added; accent brick/granite, glass/shutters dark. Regression check: main five-bay facade, two-story portico/columns/lunette, chimneys and dormers unchanged; regular openings kept. Candidate = rounds/stage-5.gltf, rebuilt exit 0 and rendered; awaiting re-judge.

## Judge reviews

# Judge review — 93000425 West Winds

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-kent-6 (ph-01 front; ph-02 caption), README,
`sculpt.py`, and `judge-render.png` rendered from `candidate.gltf`
(= `rounds/stage-3.gltf`, md5 identical) with `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: The west addition's semicircular bay is a blank cylinder and the projecting entryway with balustrade/sidelights is absent, so the photographed facade centre and west wing do not read
footprintProblem: partial

## Per-category justification

- Massing/roof 3.5/5: Main block (u -6.7..4.0, v -3.1..4.8; 10.7 x 7.9 m =
  documented 35 x 26 ft) with end-gable roof, two-story pedimented portico
  across the facade, lower east wing and west addition match ph-01.
  Deductions: east wing front is set back to v -0.1, leaving the footprint's
  front strip empty and weakening the wings-both-sides read; west addition
  gable roof (ridge 7.4 m) does not match its documented flat-roof first
  story with semicircular bay.
- Openings/bays 3/5: Main facade five bays with wide French doors below,
  shuttered windows above, lunette in the pediment, east wing three bays and
  rear dormers. Deductions: semicircular bay has no windows at all; west
  addition has only two upper windows; east wing upper windows are short
  slots; rear elevation is otherwise blank (unseen, labelled inference).
- Features 3.5/5: Four two-story Tuscan columns, pediment with lunette,
  centre and end chimneys, shutters, front rails and rear dormers are
  present. Deductions: projecting entryway with balustrade, paneled pilasters
  and stained-glass sidelights is absent (only an upper rail); dentil course
  under the portico cornice is a plain band; rear second-story ell on columns
  is absent.
- Materials/color 3.5/5: White clapboard, dark roof and black shutters match
  ph-01. Deduction: chimneys and foundation band use near-black accent
  instead of brick/granite.
- Footprint fit 3.5/5: Footprint is a 19.4 x 9.6 m rectangle (u -9.7..9.7,
  v -4.8..4.8, u at -2 deg) whose total width converges with the documented
  35+21+10 ft; model decomposition follows it, with portico projecting
  slightly beyond the front face and the east-wing front strip underfilled.
  Identity is assumptive, dimension-convergent, as flagged.

## Identity assessment

Assumptive nearest-footprint match (score 27.2, 12.8 m) with documented
dimension convergence and rejected neighbours recorded. No evidence of wrong
identity, but not confident; anchor `verified: false` is appropriate.

## Regression/detail check

Stage 1 massing/portico/bay -> stage 2 openings/columns/chimneys -> stage 3
shutters/rails/bands: no regression; windows stay regular, shutters align
with upper windows. Silhouette: pediment/lunette and chimneys correct, no
spire/finial confusion.

## Concrete fix instructions (fix round)

1. Glaze the semicircular bay with its documented windows and give the west
   addition its flat-roof/balcony treatment; add west first-floor windows.
2. Model the projecting entryway (balustrade, pilasters, sidelights) and
   portico dentil course.
3. Bring the east wing front forward toward the footprint front strip or
   document the setback; recolour chimneys/foundation to brick/granite.


## Re-judge — stage-5 (independent, did not sculpt)

Scored against prior JUDGE/README/`sculpt.py`, cache-kent-6 nomination
text/photos (84001880 text-only), `judge-render.png` (stage-3) and
`render.png` (stage-5; candidate.gltf md5 = rounds/stage-5.gltf).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category
order: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Brown portico platform/deck reads too heavy across the facade and the east wing remains set back from the footprint front strip; rear second-story ell on columns absent
footprintProblem: partial

Massing/roof 3.5: west addition flat roof/balcony replaces gable, east wing brought forward; setback remains. Openings 3.5: semicircular bay glazed front/angled, west and rear windows, taller east upper windows. Features 3.5: projecting entryway with pilasters/sidelights/balustrades, bay balcony, dentils, Tuscan portico/lunette; platform above. Materials 3.5: white clapboard/dark roof/shutters, brick/granite accent, but platform colour heavy. Footprint 3.5: decomposition follows rectangle, portico/east strip imperfect, assumptive identity flagged. Regression: no window/massing regression; platform is a minor visual regression offset by bay/entryway gains.
