---
nrhp_ref: '78001996'
name: Soo Line Passenger Depot
state: north-dakota
county: Ward
city: Minot
address: 11 N. Main St.
gers_id: cf5c8043-e134-4be4-b25d-6ee00158e270
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stepped gable/brick
  added but depot remains far too long/low with green roof over-dominant; tower/portico/dormers weak.
lon: -101.29376013636364
lat: 48.237058272727275
eave_height_m: 5.6
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001996
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stepped gable/brick
    added but depot remains far too long/low with green roof over-dominant; tower/portico/dormers weak.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -101.29376013636364
  lat: 48.237058272727275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000000df5053ed05259c0fc0e8f0e591e484099b1b2c7d55259c06eb603bf571e48406370de49d55259c0c392bc84541e484025517985cf5259c07b3ce3b1551e4840664007a7cf5259c0f23e332d561e4840fdfa7cefca5259c015713ac9561e4840d7d8caf0c45259c045c7c49c561e4840065d67e8c45259c09643e6255a1e4840a52b7d8dc95259c0d22d85515a1e48405d03b6deca5259c08a671a5e5a1e4840fdfa7cefca5259c0d2753cc1591e48400df5053ed05259c0fc0e8f0e591e4840
  bbox:
  - -101.2942981
  - 48.2369543
  - -101.2932683
  - 48.2371328
publishable: false
---

# 78001996 — Soo Line Passenger Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Soo Line Passenger Depot 1912 1.5-story masonry 56ft9in x 92ft10in, brick patternwork banding dentiling paneling herringbone, sandstone cornices coping stepped gable ends battlements abbreviated SE tower, Minot name blocks, brick portico arched stone-trimmed pediment east entrance, steeply pitched standing-seam copper gable roof pair shed dormers transverse gable trackside entrance projecting eaves brackets, arched double windows, freight/baggage annex west hipped roof canopy excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `cf5c8043-e134-4be4-b25d-6ee00158e270` v2, score 28.1, dist 11.9m,
area 854.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest footprint 11.9m score 28.1, outline includes freight annex/platform canopy; principal depot modeled, held.
Status: held pending judge. Held: assumptive nearest, merged depot+annex/platform outline, held.
Anchor = footprint ring vertex-mean (-101.29376013636364, 48.237058272727275), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.6m, total 10.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Depot far too long/low: stepped gable ends/battlements, SE tower, arched portico, dormers and brick patternwork missing; green roof over-dominant. Stage-5 fix: brick via baseColorFactor, stepped gable ends with sandstone coping/battlements, capped SE tower, arched entrance portico with pediment, trackside dormers, patterned brick bands and eave brackets. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
