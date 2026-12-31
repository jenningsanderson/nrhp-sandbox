---
nrhp_ref: '82001336'
name: Roller Office Supply
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 7 N. 3rd St.
gers_id: 7890fe1b-a1ad-48f8-89a5-02c24f90305c
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Merged-block footprint
  still makes a huge long block, not the narrow 2-story Roller storefront; shopfront/awning only at the
  end edge, invented arched grid on long walls.
lon: -97.03170807
lat: 47.92542756
eave_height_m: 10.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001336
quality:
  verdict: HELD
  score: 2.3
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted; Merged-block footprint
    still makes a huge long block, not the narrow 2-story Roller storefront; shopfront/awning only at
    the end edge, invented arched grid on long walls.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2
  - 2.5
  - 2
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.03170807
  lat: 47.92542756
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000d6146c2084258c029aa23ec80f647405814c0de0e4258c0f387b02b77f64740caaa63f00b4258c07dedf4de73f647409b406c440b4258c09aa443f174f64740602b572e0a4258c0bf805eb873f64740a8af4225094258c0c4ad275f75f6474032265877074258c0e39ef87b73f6474026a94c31074258c036278aeb73f6474009b07e22054258c0964fa09971f647402d6f5864054258c0eac3c43071f64740fff9c78c014258c07bec78dd6cf6474084ea8b29fd4158c0546e47dd73f647400d6146c2084258c029aa23ec80f64740
  bbox:
  - -97.0321576
  - 47.9251973
  - -97.0310768
  - 47.9258094
publishable: false
---

# 82001336 — Roller Office Supply

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Roller Office Supply narrow brick storefront, sandstone trim, flat roof, classical cornice, striped awning and sign band, large shop windows; photo viewed. Footprint is merged downtown block, narrow strip interpreted.

Chosen GERS `7890fe1b-a1ad-48f8-89a5-02c24f90305c` v2, area 2382.3m2, score 90.0, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: held: point-in merged 2382m2 block footprint, narrow storefront strip interpreted. Status: held.
Anchor = footprint ring vertex-mean (-97.03170807, 47.92542756), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 11.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.1: "Merged 2382m2 downtown-block footprint makes a huge long block, not the narrow Roller storefront; awning, sign band and shop windows absent." Stage-5 fix in `sculpt.py` `refine()`: massing strip narrowed within the merged block footprint to the Roller storefront width, with sandstone piers, large shop windows and central door, striped awning, sign band, three regular upper windows per floor and classical cornice (merged-footprint identity unchanged, still flagged; accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
