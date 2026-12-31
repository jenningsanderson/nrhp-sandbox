---
nrhp_ref: '77001034'
name: Mayville Public Library
state: north-dakota
county: Traill
city: Mayville
address: Center Ave., N.
gers_id: b94053b4-739a-4bba-8d6e-1d1388223bb1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Russet brick, quoins
  and blind-arch parapet improved; dark roof slabs still dominate and entrance columns/lettering are shard-like.
lon: -97.3262712
lat: 47.5010493
eave_height_m: 5.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001034
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Russet brick,
    quoins and blind-arch parapet improved; dark roof slabs still dominate and entrance columns/lettering
    are shard-like.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.3262712
  lat: 47.5010493
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e7fb4e38e05458c0ff98316024c0474034c40ce8e05458c0b243a10a24c04740b09d3935e15458c0db32e02c25c04740ebf4cd47e35458c05f73582b24c04740397b0cfbe25458c03684190923c0474062c90b9fe35458c0fa6b68b922c0474015185701e35458c05b947e6720c04740216aec5ce25458c096ac2fb720c047406ff02a10e25458c0027dc7951fc047406a392bfddf5458c07e3c4f9720c04740e712584ae05458c0126cb7b821c047409a4a9a9adf5458c060c1470e22c04740e7fb4e38e05458c0ff98316024c04740
  bbox:
  - -97.3263929
  - 47.5009639
  - -97.3261477
  - 47.5011345
publishable: false
---

# 77001034 — Mayville Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1-story russet brick library, raised basement, cruciform plan, stone water table/sills, round-arch entrance west with fanlight, Composite columns/architrave, bracketed cornice, quoins, parapet of blind arches with half-sphere pilaster caps, LIBRARY lettering + 1900 date blocks; original dome removed 1933, modelled as nomination-era flat roof behind parapet. Original drawing viewed.

Chosen GERS `b94053b4-739a-4bba-8d6e-1d1388223bb1` v2, score 63.3, dist 1.7m,
area 221.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: named footprint, score 63.3.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.3262712, 47.5010493), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.8m, total 6.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): blind-arch parapet arches, corner quoins and the LIBRARY lettering board made legible; russet brick reads via the wall baseColorFactor, roof slabs no longer dominate; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
