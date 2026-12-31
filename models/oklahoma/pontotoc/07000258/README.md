---
nrhp_ref: 07000258
name: Meaders, F.W., House
state: oklahoma
county: pontotoc
city: Ada
address: 521 South Broadway
gers_id: 5be003c2-4bdf-42ad-a6fc-8544fee38b80
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest candidate 26.4m, simplified rectangle;
  awaiting independent judge'
lon: -96.67955392
lat: 34.76952515
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000258
sculpt: sculpt.py
anchor:
  lon: -96.67955392
  lat: 34.76952515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043e4f4f57c2b58c0d8eb82667c624140612bb2e77c2b58c040cc142983624140cbaabea97e2b58c03ac7253383624140e30396b77e2b58c0d2e693707c62414043e4f4f57c2b58c0d8eb82667c624140
  bbox:
  - -96.6796092
  - 34.7694214
  - -96.6794986
  - 34.7696289
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest candidate 26.4m, simplified
    rectangle; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000258 — Meaders, F.W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): north porte-cochere, articulated south wing/triple windows, triple divided-light flanks, massive piers with urns, finials, quoins, dark glass (identity held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

Italian Renaissance two-story red-brick house (Ada Brick), T-plan, hipped terra-cotta tile roof with finials, east front deeply recessed arcaded porch (three segmental arches a-b-a, massive brick columns/piers with cast-stone caps/urns, balcony above), porte-cochere north, one-story south wing, triple divided-light windows (4/1,8/1,4/1), cast-stone cornice/quoins, brick chimney. Photos 1-2 viewed (front, garage). Detached garage not modelled.

## Match decision

Chosen 5be003c2 score13.6 dist26.4m area223.7m2, 22.8m N-S x 9.8m E-W rectangle west of point across wide setback from S. Broadway; facade width/depth + orientation fit, next candidate 3792.8m2 institutional block north rejected. ML rectangle simplifies T-plan/porch; identity_held.
Chosen GERS `5be003c2-4bdf-42ad-a6fc-8544fee38b80` v4, score 13.6, dist 26.4 m,
area 223.7 m², Overture height 4.819447994232178, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-96.67955392, 34.76952515), never the NRHP point
(-96.67921229699994, 34.769473222000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -11.5..11.5 m at 90°, v -5.1..5.1 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): north porte-cochere, articulated south wing/triple windows, triple divided-light flanks, massive piers with urns, finials, quoins, dark glass (identity held unchanged).

Heights eave 7.4 m / total 9.8 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 07000258 Meaders, F.W., House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity_held simplified rectangle (26.4 m, score 13.6): T-plan, porte-cochere, south wing and triple divided-light windows collapsed to a hipped block with a thin arcaded porch.
footprintProblem: none
Critique: Hipped terra-cotta roof, chimney, recessed arched porch/balcony and red-brick palette coded; massive brick piers/cast-stone caps/urns and finials underscaled, porch columns too thin vs photo.
Regression/detail check: Arches/windows regular; finial/chimney documented, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held unchanged; porte-cochere/south wing/triple windows now articulated.
footprintProblem: none
