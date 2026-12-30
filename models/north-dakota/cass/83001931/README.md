---
nrhp_ref: '83001931'
name: Powers Hotel
state: north-dakota
county: Cass
city: Fargo
address: 400 Broadway
gers_id: 613ee531-c972-4600-8c50-d808cae2f40d
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Terra-cotta piers/canopy/transoms
  added but piers cluttered; hotel block/windows otherwise regular.
lon: -96.78818543999999
lat: 46.88024454
eave_height_m: 18.0
total_height_m: 19.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001931.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001931.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001931
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Terra-cotta piers/canopy/transoms
    added but piers cluttered; hotel block/windows otherwise regular.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.78818543999999
  lat: 46.88024454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f80d5d9a6c3258c0724cbb3dad704740f80d5d9a6c3258c00c811255ae704740014576ef723258c077c13b54ae7047402aaa7ea5733258c077c13b54ae7047403c889d29743258c036ec527ead70474071283229743258c02bba9ae1ab70474071283229743258c0d879c0e1aa704740e2845330743258c0279309aea8704740c5e40d30733258c0279309aea87047407ba75da76c3258c0bc52e0aea8704740f80d5d9a6c3258c0724cbb3dad704740
  bbox:
  - -96.7883416
  - 46.8801477
  - -96.7878786
  - 46.8803202
publishable: false
---

# 83001931 — Powers Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Powers Hotel: originally 3, now 5 stories, hard red face brick with cream terra-cotta/white stone trim, symmetrical Broadway facade, toothed window surrounds, entry canopy, stained/beveled glass transoms, coffee-shop storefront; photo viewed.

Chosen GERS `613ee531-c972-4600-8c50-d808cae2f40d` v1, area 669.1m2, sources ['OpenStreetMap'].
Identity: held: reassigned to named The 400 (Powers Hotel) footprint 26.8m N; nearest 2-story footprint rejected. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.78818543999999, 46.88024454), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 18.0m, total 19.6m. Front face: E.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.0: "Cream terra-cotta toothed surrounds, entry canopy and stained/beveled transoms weak/absent." Stage-5 fix in `sculpt.py` `refine()`: cream terra-cotta piers with toothed blocks, projecting entry canopy on columns, stained transom band, six storefront bays and cornice brackets. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
