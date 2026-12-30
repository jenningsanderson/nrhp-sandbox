---
nrhp_ref: '85002793'
name: Goose River Bank
state: north-dakota
county: Traill
city: Mayville
address: 45 Main St. E
gers_id: 790bb411-c1a7-46ec-958e-6fd5678bf5a0
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Brick/sandstone
  colour corrected, but pediment/entablature and Roman-arch entrance render as shards at the facade end;
  storefront weak.
lon: -97.3249919
lat: 47.5000831
eave_height_m: 7.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002793.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002793.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002793
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Brick/sandstone
    colour corrected, but pediment/entablature and Roman-arch entrance render as shards at the facade
    end; storefront weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.3249919
  lat: 47.5000831
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a9520ec1cc5458c0120fcde1ffbf4740fefd1829ca5458c0536eec2301c0474015c78157cb5458c01b77949405c04740c08ea449ce5458c09f2dd62604c04740baff7ee7cd5458c0cfe5bcb502c04740bb8c518dcd5458c00ad05be102c04740a9520ec1cc5458c0120fcde1ffbf4740
  bbox:
  - -97.3250908
  - 47.4999964
  - -97.3248389
  - 47.5001703
publishable: false
---

# 85002793 — Goose River Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2-story brick + pink cut sandstone bank, 50ft Main facade north, Roman-arch entrance, sandstone ground floor/sills/lintels/pilaster caps, central fluted pilasters + entablature + sandstone pediment with 1898 date/acanthus tympanum over fixed window, brick cornice, 2/1 sash upper, altered storefront. Photo viewed (from north).

Chosen GERS `790bb411-c1a7-46ec-958e-6fd5678bf5a0` v1, score 90.0, dist 0.0m,
area 211.7m2, sources ['OpenStreetMap']. Identity: confident: point-in-footprint, score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.3249919, 47.5000831), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 8.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): sandstone pediment/entablature and pilasters enlarged, Roman-arch entrance restored; ground-floor sandstone band reduced so brick/sandstone facade reads; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
