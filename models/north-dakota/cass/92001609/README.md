---
nrhp_ref: '92001609'
name: St. Stephen's Episcopal Church
state: north-dakota
county: Cass
city: Casselton
address: Jct. of 3rd Ave. and 5th St., SE corner
gers_id: 96b4773c-603e-44e0-9516-15a64eb43f4b
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Steep nave/spire,
  buttresses, cresting and darker stone read; pointed windows oversized/clustered X forms, openings below
  bar.
lon: -97.20981236666667
lat: 46.90274815
eave_height_m: 5.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001609.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001609.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001609
quality:
  verdict: HELD
  score: 3.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Steep nave/spire,
    buttresses, cresting and darker stone read; pointed windows oversized/clustered X forms, openings
    below bar.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.20981236666667
  lat: 46.90274815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004bdea5796c4d58c09fc321c08e7347406861aaf46e4d58c05e5eca0a8f734740f749a4236f4d58c0d61066248c734740e688c6246d4d58c0fa2e00e88b734740a4b041156d4d58c0beb4f2dc8c73474099ee1a996c4d58c0473cd9cd8c7347404bdea5796c4d58c09fc321c08e734740
  bbox:
  - -97.2099084
  - 46.9027071
  - -97.2097458
  - 46.9028028
publishable: false
---

# 92001609 — St. Stephen's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

St Stephen Episcopal: one-story local split-fieldstone Gothic Revival, steep gabled nave/transept, remarkable stone entry tower with hipped roof and soaring detached turret/spire, pointed-arch entries/windows, round windows, buttresses, iron cross/cresting; photo viewed.

Chosen GERS `96b4773c-603e-44e0-9516-15a64eb43f4b` v2, area 107.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in footprint, score 90. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.20981236666667, 46.90274815), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.0m, total 14.5m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.4: "Split-fieldstone texture, buttresses and iron cross/cresting not legible; pointed windows oversized X forms." Stage-5 fix in `sculpt.py` `refine()`: darker split-fieldstone wall tone, stepped buttresses on both nave sides, ridge cresting with gable cross, and regular pointed-arch S windows. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
