---
nrhp_ref: '100005912'
name: Salisbury Village Blacksmith Shop
state: vermont
county: Addison
city: Salisbury
address: 925 Maple St.
gers_id: c0d4f175-e0aa-480c-b940-9891e0f04757
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Substitute summary
  only, no cache nomination: dominant paired hinged central doors with flanking sash and separated rear
  ell now read. Remaining: evidence is substitute-only so openings/features are unverified against Sec.7/photos;
  side/rear elevations carry regularised window grids, forge chimney is a cream stick, and clapboard/slate
  are flat palette only.'
lon: -73.1011714
lat: 43.89649765
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005912.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005912.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005912
  substitute: 'Wikipedia summary of draft nomination (NPS Text/Photos not digitized): https://en.wikipedia.org/wiki/Salisbury_Village_Blacksmith_Shop'
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Substitute summary
    only, no cache nomination: dominant paired hinged central doors with flanking sash and separated rear
    ell now read. Remaining: evidence is substitute-only so openings/features are unverified against Sec.7/photos;
    side/rear elevations carry regularised window grids, forge chimney is a cream stick, and clapboard/slate
    are flat palette only.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3
footprint_problem: none; footprint merges main block and rear ell
sculpt: sculpt.py
anchor:
  lon: -73.1011714
  lat: 43.89649765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008cfe863f794652c0da4f6b3fbef2454093ef085d784652c0c18b63c9c1f24540a426b0ef794652c019a31a9bc2f245409d352ed27a4652c003e38519bff245408cfe863f794652c0da4f6b3fbef24540
  bbox:
  - -73.1012464
  - 43.8964309
  - -73.1010964
  - 43.8965639
publishable: false
---

# 100005912 — Salisbury Village Blacksmith Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

Materials gap/substitute: Wikipedia summary of draft nomination (NPS Text/Photos not digitized): https://en.wikipedia.org/wiki/Salisbury_Village_Blacksmith_Shop

## Evidence (Section 7 / nomination materials)

- c.1795 Salisbury Village Blacksmith Shop: 2-story wood-frame post-and-beam, gabled slate roof, clapboard exterior (substitute summary of nomination).
- Three-bay front dominated by pair of hinged doors in central bay; 1.5-story 19th-century ell extends to rear.
- Forge area NW section with brick/stone hearth, fireplace, chimney and bellows.

## Match decision

matched (score 38.5, 1.5m). Chosen c0d4f175-e0aa-480c-b940-9891e0f04757 score 38.5, dist 1.5m,
area 104.4m2, Overture height 6.7, name None,
evidence ['dist 1.5m']. Anchor = footprint ring vertex-mean
(-73.1011714, 43.89649765), never the NRHP point [-73.10122999999999, 43.89653000000004].
Footprint problem: none; footprint merges main block and rear ell.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/ridge 8.2m from 2 stories; Overture height 6.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 3,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Substitute summary only, no cache nomination: three-bay front dominated by paired hinged central doors is not readable (house-like irregular windows instead), rear 1.5-story ell is a blank box, forge chimney is an oversize black stack, and clapboard/slate render flat beige/dark.

Stage-5 changes, addressing that discrepancy first: Substitute-summary evidence flagged. Three-bay front rebuilt around dominant paired hinged central doors (3.1 m, entablature cap) with only flanking sash; rear ell given door, foundation and cornice separation; forge chimney brick/stone-toned, narrower, seated; clapboard/slate palette lightened.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: matched (score 38.5, 1.5m); footprint problem: none; footprint merges main block and rear ell.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 f1a5b3d5ecbc56b8fa3f516e415276c6) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
