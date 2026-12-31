---
nrhp_ref: '02000776'
name: Glen Dale
state: vermont
county: Addison
city: Cornwall
address: 1455 Cider Mill Rd.
gers_id: 17d03bb0-6ecf-4904-a8b5-151e8504e0bc
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Glazed three-sided
  bay, ell porch and regular 2/2 sash improve the house+ell read. Remaining: circular gable window and
  triangular vent merge into a figure-8 disc sitting on the roof slope (detail regression), ell porch
  posts/balustrade are thin, raised limestone basement is only a faint band, and English barn remains
  omitted as a separate footprint.'
lon: -73.208936
lat: 44.00300561666666
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000776.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000776.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000776
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Glazed three-sided
    bay, ell porch and regular 2/2 sash improve the house+ell read. Remaining: circular gable window and
    triangular vent merge into a figure-8 disc sitting on the roof slope (detail regression), ell porch
    posts/balustrade are thin, raised limestone basement is only a faint band, and English barn remains
    omitted as a separate footprint.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3.5
  - 3
footprint_problem: 'complex farm: house+ell modelled; English barn separate footprint not modelled'
sculpt: sculpt.py
anchor:
  lon: -73.208936
  lat: 44.00300561666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004db626825d4d52c0396403e96200464029988cbe5d4d52c0d82148ef65004640e00acd1a614d52c0eaa6de646500464058cb9d99604d52c02f2416e75e004640947659025f4d52c0888384285f00464040d422475f4d52c03908dfa0620046404db626825d4d52c0396403e962004640
  bbox:
  - -73.2090518
  - 44.0028962
  - -73.2088323
  - 44.0031108
publishable: false
---

# 02000776 — Glen Dale

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- c.1870 Italianate house 2-story 2x4-bay gable-front frame, ell off south side, central chimney, raised limestone basement, narrow clapboards, slate roofs, 2/2 sash (Sec.7).
- Front left door with small porch paired square columns; right 1-story three-sided bay window; circular gable window and triangular louvered vent.
- 1.5-story ell with four-bay front porch, wall dormer; English barn c.1780 is separate footprint, not modelled.

## Match decision

matched (score 38.1, 1.9m, L footprint = house + ell). Chosen 17d03bb0-6ecf-4904-a8b5-151e8504e0bc score 38.1, dist 1.9m,
area 263.4m2, Overture height 9.1, name None,
evidence ['dist 1.9m']. Anchor = footprint ring vertex-mean
(-73.208936, 44.00300561666666), never the NRHP point [-73.20905872899993, 44.00298428100007].
Footprint problem: complex farm: house+ell modelled; English barn separate footprint not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.8m from 2 stories; Overture height 9.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 2.5,
footprint_fit 3). Largest discrepancy: House+ell massing present but English barn omitted (complex), three-sided bay window is a blank box, ell four-bay porch is a thin slab on sticks, circular gable window/triangular vent float or vanish, 2/2 sash are irregular black shapes, and raised limestone basement is only a dark band.

Stage-5 changes, addressing that discrepancy first: Three-sided bay given glazed front/return faces; ell four-bay porch thickened with fascia, stouter posts, balustrade and brackets; circular gable window enlarged with triangular-vent disc above; raised limestone basement as light band on both masses; brick chimney smaller; English barn still separate/not modelled, flagged.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: matched (score 38.1, 1.9m, L footprint = house + ell); footprint problem: complex farm: house+ell modelled; English barn separate footprint not modelled.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 57544fb052fe2b06e6cc082f9d406383) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
