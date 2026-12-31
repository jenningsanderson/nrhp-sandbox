---
nrhp_ref: '74000202'
name: Wilcox-Cutts House
state: vermont
county: Addison
city: Orwell
address: 2 mi. S of Orwell on VT 22A
gers_id: dd963446-e62b-47bd-bb03-5e942f635846
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Temple-front entablature/pediment
  and flanking portico are now present. Remaining: five fluted Ionic columns do not read as the tall dominant
  colonnade in the photo (sparse thin posts, blank projecting bay behind), flanking single-story wings
  are asymmetric/merged, and merged complex footprint partition remains inferred.'
lon: -73.30600940000001
lat: 43.783257500000005
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000202
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Temple-front
    entablature/pediment and flanking portico are now present. Remaining: five fluted Ionic columns do
    not read as the tall dominant colonnade in the photo (sparse thin posts, blank projecting bay behind),
    flanking single-story wings are asymmetric/merged, and merged complex footprint partition remains
    inferred.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 2.5
footprint_problem: merged complex footprint; internal partition inferred, outbuildings not separate
sculpt: sculpt.py
anchor:
  lon: -73.30600940000001
  lat: 43.783257500000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009e899fb5915352c07938263042e445402d16759c915352c0cb2a114d45e44540e3998697965352c01e85909845e4454083914da8965352c07804dc9843e44540b2e19f08985352c019fca2a943e445400b13fc25985352c0805df2e43fe44540c580dbc9965352c0df652bd43fe445406578a2da965352c0c9714cbb3de44540fb0f9f2a955352c058fe21a23de44540d262df04955352c05b1f7b6242e445409e899fb5915352c07938263042e44540
  bbox:
  - -73.3061614
  - 43.7831309
  - -73.3057624
  - 43.7833739
publishable: false
---

# 74000202 — Wilcox-Cutts House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Wilcox-Cutts House: 18th-century farmhouse + much larger 2.5-story Greek Revival addition, frame clapboard, medium-pitch slate gable roofs, temple-style addition (Sec.7).
- Central projecting two-story bay on five fluted Ionic columns, flanked by single-story three-bay wings with porticos on four smaller columns.
- Rear ell, chicken house, carriage shed, stable, granary and barns in complex; footprint merges house volumes, partition inferred.

## Match decision

reassigned within NRHP polygon: dd963446 merged complex is house+addition+ell; smaller rectangles are outbuildings. Chosen dd963446-e62b-47bd-bb03-5e942f635846 score 30.0, dist 206.3m,
area 478.3m2, Overture height 10.8, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-73.30600940000001, 43.783257500000005), never the NRHP point [-73.30748369002565, 43.7849216766536].
Footprint problem: merged complex footprint; internal partition inferred, outbuildings not separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.2m from 2.5 stories; Overture height 10.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5,
openings_bays 2.5, features 2, materials_color 2.5,
footprint_fit 2.5). Largest discrepancy: Merged complex footprint, partition inferred: temple front's five fluted Ionic columns are thin sticks, central projecting two-story bay and flanking single-story three-bay portico wings are not readable, masses look disjoint, and windows are irregular black shapes.

Stage-5 changes, addressing that discrepancy first: Merged complex/partition flagged. Temple front rebuilt: five stouter Ionic-scale columns, deep entablature, pediment, projecting two-story bay with door+upper windows behind columns; flanking wing portico given four columns, entablature and pediment roof; masses separated by foundation bands; brick chimney smaller.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: reassigned within NRHP polygon: dd963446 merged complex is house+addition+ell; smaller rectangles are outbuildings; footprint problem: merged complex footprint; internal partition inferred, outbuildings not separate.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 fbd8c70cc47dd247c24250e2ffb22795) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
