---
nrhp_ref: 02000119
name: Atherton Farmstead
state: vermont
county: Windsor
city: Cavendish
address: 31 Greenbush Rd.
gers_id: 5d38ed93-cee9-481e-8721-fd6a663f4086
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
  invented front dormers removed, wide shed dormer on rear slope only, sidelights/head trim legible, connected
  shed roofed. Still held: roof geometry shows notches/holes where shed, dormer and rear projection meet,
  chimney cap reads detached, sash are plain dark 4-pane not 12/12, assumptive polygon identity.'
lon: -72.54722693333333
lat: 43.41271546666667
eave_height_m: 3.0
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000119
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
    invented front dormers removed, wide shed dormer on rear slope only, sidelights/head trim legible,
    connected shed roofed. Still held: roof geometry shows notches/holes where shed, dormer and rear projection
    meet, chimney cap reads detached, sash are plain dark 4-pane not 12/12, assumptive polygon identity.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 2.5
footprint_problem: assumptive within farm polygon; plan/dimensions converge on Cape house, flagged
sculpt: sculpt.py
anchor:
  lon: -72.54722693333333
  lat: 43.41271546666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c7759d57062352c0657fea69d1b4454045e570f7032352c046feaa6dd4b4454069a1aeff042352c069a0432ad6b44540267ed646062352c087ed388fd4b4454003a8f3f2052352c0b1b49d00d4b44540af192a10072352c0b2e8e797d2b44540c7759d57062352c0657fea69d1b44540
  bbox:
  - -72.5473061
  - 43.4126408
  - -72.5471171
  - 43.4127858
publishable: false
---

# 02000119 — Atherton Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- c.1785 symmetrical five-bay 1.5-story timber Cape Cod farmhouse, clapboard, asphalt side-gable boxed-eave roof, large square brick ridge chimney (Section 7).
- Rear two-bay projection under shared roof, shed dormer rear slope, 12/12 windows, centered door with 3/4 sidelights; c.1840 connected shed west.
- Detached carriage shed and Early Barn separate, not modelled. Photos viewed.

## Match decision

weak polygon reassigned: 5d38ed93 (104m2 L-plan) is farmhouse+connected shed; top 28.9m2 candidate is outbuilding, rejected. Chosen 5d38ed93-cee9-481e-8721-fd6a663f4086 score 30.0, dist 203.3m,
area 104.1m2, Overture height 6.6, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.54722693333333, 43.41271546666667), never the NRHP point [-72.5464108008561, 43.414527087434365].
Footprint problem: assumptive within farm polygon; plan/dimensions converge on Cape house, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.0m/ridge 5.6m Cape 1.5 stories; Overture height 6.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 2.5).
Largest discrepancy: Invented pair of front gable dormers (Sec.7: shed dormer on rear slope only) and roof planes show white triangular holes/notches at dormers; connected shed ell and rear projection are muddled, 12/12 sash render as brown 4-pane, sidelights not legible. 5-bay Cape front and central chimney otherwise correct.

Stage-5 changes, addressing that discrepancy first: invented front gable dormers removed; wide shed dormer on rear slope only, door sidelights and head trim, connected shed given a shed roof and eave band. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
