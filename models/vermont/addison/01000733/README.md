---
nrhp_ref: '01000733'
name: Daniels, Capts. Louis and Philomene, House
state: vermont
county: Addison
city: Vergennes
address: 50 Macdonough Dr.
gers_id: 3c5909cd-0c89-469a-b17d-49e857924572
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Shed porch spanning
  both fronts, enlarged dormers and regularised sash improve stage 3, and main/ell ridge difference is
  kept. Remaining: identity is still weak/assumptive (nearest footprint, score 6.5) so footprint fit cannot
  pass; rear/side elevations carry regularised window grids beyond the distant photo evidence, porch posts/brackets
  are thin, and chimney is a cream stick.'
lon: -73.25892945
lat: 44.169934675
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000733
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Shed porch spanning
    both fronts, enlarged dormers and regularised sash improve stage 3, and main/ell ridge difference
    is kept. Remaining: identity is still weak/assumptive (nearest footprint, score 6.5) so footprint
    fit cannot pass; rear/side elevations carry regularised window grids beyond the distant photo evidence,
    porch posts/brackets are thin, and chimney is a cream stick.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2
footprint_problem: 'weak match: nearest candidate only, identity flagged for judge; footprint rectangle
  merges main+ell+rear shed'
sculpt: sculpt.py
anchor:
  lon: -73.25892945
  lat: 44.169934675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000037177fdb935052c087db46a8be154640682e26ec915052c04cdd3aa4bd154640e62494be905052c0315bb22ac2154640204e16ad925052c0a8154b36c315464037177fdb935052c087db46a8be154640
  bbox:
  - -73.2590245
  - 44.1698499
  - -73.2588345
  - 44.1700199
publishable: false
---

# 01000733 — Daniels, Capts. Louis and Philomene, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Vernacular wood-frame house: 1.5-story gable-front main block, contemporaneous 1.5-story west ell with lower ridge, shed-roof rear appendage/garage (Sec.7).
- Wood/aluminium weatherboard, standing-seam metal roof, stone foundation, shed porch spanning main front and ell front with chamfered posts.
- Mixed 1/1, 2/2, 6/6 sash; two gable dormers on ell front slope; brick chimney at ell rear slope.

## Match decision

assumptive (nearest footprint 33.5m at 50 Macdonough Dr, plan size converges; score 6.5 weak, reassessed). Chosen 3c5909cd-0c89-469a-b17d-49e857924572 score 6.5, dist 33.5m,
area 165.4m2, Overture height 13.4, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.25892945, 44.169934675), never the NRHP point [-73.25942840199997, 44.16995981400004].
Footprint problem: weak match: nearest candidate only, identity flagged for judge; footprint rectangle merges main+ell+rear shed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.9m/ridge 6.6m from 1.5 stories; Overture height 13.4m is ML over-read, not used.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.20/5** (massing_roof 2.5,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 2). Largest discrepancy: Weak/assumptive identity flagged: main block and west ell merge into hip-like masses, shed porch spanning both fronts is a thin slab on stick posts, dormers are boxy, chimney is an oversize black stack, and mixed sash become irregular black X shapes on beige walls.

Stage-5 changes, addressing that discrepancy first: Weak identity retained/flagged. Shed porch given thick roof, fascia, chamfered-scale posts, brackets and deck spanning both fronts; dormers enlarged; sash regularised wider with glass accent; brick chimney smaller/seated; stone foundation bands. Main/ell ridge difference kept.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: assumptive (nearest footprint 33.5m at 50 Macdonough Dr, plan size converges; score 6.5 weak, reassessed); footprint problem: weak match: nearest candidate only, identity flagged for judge; footprint rectangle merges main+ell+rear shed.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 27979bf68f917b1700290f2855adceaa) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
