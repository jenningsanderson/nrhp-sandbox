---
nrhp_ref: '66000798'
name: Willard, Emma, House
state: vermont
county: Addison
city: Middlebury
address: Middlebury College campus
gers_id: 5566b928-ba90-418f-9ec2-c492bd05318d
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Painted-white brick
  palette and taller interior chimneys improve stage 3. Remaining: merged 550m2 campus footprint with
  inferred partition still sprawls as low indistinct masses vs the tall 2.5-story house in photos, fanlights/sidelights
  are invisible at render scale, and window rhythm is regularised across main block, wing and ell.'
lon: -73.1739935388889
lat: 44.00775623333333
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000798
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Painted-white
    brick palette and taller interior chimneys improve stage 3. Remaining: merged 550m2 campus footprint
    with inferred partition still sprawls as low indistinct masses vs the tall 2.5-story house in photos,
    fanlights/sidelights are invisible at render scale, and window rhythm is regularised across main block,
    wing and ell.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3.5
  - 2
footprint_problem: merged/oversize campus footprint 550m2; house masses modelled inside, internal partition
  inferred
sculpt: sculpt.py
anchor:
  lon: -73.1739935388889
  lat: 44.00775623333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000005f1ad01c234b52c0d65240daff004640eee82400244b52c0c485f2f40001464011ed1978244b52c0fa28232e00014640dbd31fab254b52c0e967452ffe004640a61f1ed3244b52c0492eff21fd004640ab387aa1254b52c07f19e7cafb004640293284ad234b52c01bd0775cf9004640952d9276234b52c07a62e7b7f900464072d014f0214b52c06fd40ad3f70046406c89a6fd204b52c0800bb265f90046406b3bb71a234b52c0c63b7606fc0046403dee00f4204b52c0a7727f9aff0046404f006a0f204b52c02480f67efe004640fc3559a31e4b52c05312c8db000146406684b707214b52c03a9677d50301464030b0d870224b52c0f3c1d77c0101464000e72043224b52c06bdecc43010146405a468f84224b52c06b5496d7000146405f1ad01c234b52c0d65240daff004640
  bbox:
  - -73.1741741
  - 44.007563
  - -73.173745
  - 44.0079295
publishable: false
---

# 66000798 — Willard, Emma, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Emma Willard House: main block + rear wing + small ell, main/wing brick 2-story hipped roofs with interior chimneys, frame clapboard ell 1.5-story pitched roof, low stone foundation, painted white (Sec.7).
- Fanlights/sidelights over windows and entrances; full-length front porches removed.
- Middlebury College campus complex; footprint merges house with adjacent campus volumes, modelled as three masses within it.

## Match decision

confident (named Emma Willard House, score 85.4, 2.7m). Chosen 5566b928-ba90-418f-9ec2-c492bd05318d score 85.4, dist 2.7m,
area 550.9m2, Overture height 7.9, name 'Emma Willard House',
evidence ['dist 2.7m', 'polygon-overlap 1.00', "name-sim 0.72 'Emma Willard House'"]. Anchor = footprint ring vertex-mean
(-73.1739935388889, 44.00775623333333), never the NRHP point [-73.17386398367402, 44.007627072442475].
Footprint problem: merged/oversize campus footprint 550m2; house masses modelled inside, internal partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/hip 9.2m from 2 stories; Overture height 7.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.10/5** (massing_roof 2,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 2). Largest discrepancy: Merged/oversize 550m2 campus footprint: main block, rear wing and ell are indistinct beige slabs at complex scale, fanlights/sidelights over windows and entrances are absent, interior chimneys are tiny stubs versus the tall stacks in photos, and painted-white brick has no material read.

Stage-5 changes, addressing that discrepancy first: Merged campus footprint/partition still flagged. Painted-white brick palette+texture; fanlights over front windows and sidelights at entrance (diagonal fanlight row removed); interior chimneys raised to tall stacks; cornice/foundation bands separate main block, rear wing and ell masses.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (named Emma Willard House, score 85.4, 2.7m); footprint problem: merged/oversize campus footprint 550m2; house masses modelled inside, internal partition inferred.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 1fc5ba46e429ecea3e2837602588ac11) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
