---
nrhp_ref: '76000143'
name: Haskell Free Library and Opera House
state: vermont
county: Orleans
city: Derby Line
address: Caswell Ave.
gers_id: 5073c16d-8364-4bc7-bb3e-ebc28501c64d
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; West 7-bay facade
  with projecting central pavilion, four-column second-story porch/balustrade and pedimented gable with
  round window, rear gable, three tower windows per story, three round-arch dormer windows, granite first
  story all round and opened porches fix the stage-3 largest discrepancy with no south-facade regression;
  still held because the rear elevation is essentially blank (blind arcade, Palladian window with round
  window above and narrow first-story windows absent), east opera-house wing is a blank hip-roofed mass
  without its three tiers of small windows, and granite reads as plain cream trim with lettering/paterae/keystones
  absent.
lon: -72.09772754583334
lat: 45.005764329166674
eave_height_m: 9.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000143
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; West 7-bay facade
    with projecting central pavilion, four-column second-story porch/balustrade and pedimented gable with
    round window, rear gable, three tower windows per story, three round-arch dormer windows, granite
    first story all round and opened porches fix the stage-3 largest discrepancy with no south-facade
    regression; still held because the rear elevation is essentially blank (blind arcade, Palladian window
    with round window above and narrow first-story windows absent), east opera-house wing is a blank hip-roofed
    mass without its three tiers of small windows, and granite reads as plain cream trim with lettering/paterae/keystones
    absent.
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: 'complex: footprint includes main block, SW tower, entrance porches and east opera-house
  wing; modelled as documented complex'
sculpt: sculpt.py
anchor:
  lon: -72.09772754583334
  lat: 45.005764329166674
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001900000045d5af743e0652c05bac4d08c2804640516628933f0652c05b1cdf28c3804640d3551575410652c092f9916cbf8046402ccc8cc8410652c0b6cf74c0bf8046402be0f9a0420652c00aa6f512be804640dea1725d420652c0f20703cfbd804640d221cbdd420652c03487ffcfbc804640d294f837430652c0171230babc80464013b2987d430652c07cc33357bc8046409c508880430652c0535e2ba1bb8046404ffbf72a430652c0be141e34bb80464025db0aab420652c0d051fd39bb80464067cd3406420652c006f52d73ba8046408b30eaff410652c03c50a73cba804640148abecc410652c09b2ace07ba804640d3832799410652c0fa04f5d2b980464050bc1468410652c05f402fdcb98046402ce9cd4d400652c0c50bd8c4b880464009b7c6b13f0652c06018552bb88046405da1b4dc3e0652c0a101abd9b980464046f2f0f93c0652c0f2d9f0aabd8046401bf4a5b73f0652c0c1bfad60c0804640c29437763f0652c09dfd37e5c080464051aedf023f0652c0033972eec080464045d5af743e0652c05bac4d08c2804640
  bbox:
  - -72.09787
  - 45.0056204
  - -72.0974717
  - 45.0059558
publishable: false
---

# 76000143 — Haskell Free Library and Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30, and
rendered with `pipeline/render_gltf_png.py` for a regression check against
the stage-3 render. Independent stage-3 judge: HELD, mean 2.90 (full
review in `JUDGE.md`). **Stage-5 awaiting independent re-judge — quality
verdict PENDING, no score claimed for stage 5.**

## Evidence (Section 7 read; nomination photos viewed)

- 2.5-story granite/brick library-opera house on international boundary: cut granite first story, yellow brick second, granite foundation, denticulated cornice, hipped main roof.
- 3-story polygonal SW tower dominates south facade: 12/1 stained-glass windows, round-arch third-story windows with granite keystones, tall octagonal roof with finial.
- Granite balustraded porches centre (library, entablature lettered Haskell Free Library) and east (opera house, bay above); bay dormer breaks cornice in axis with centre porch; west 7-bay facade with central pavilion and pedimented porch. Photo 1 south facade.

## Match decision

Chosen 5073c16d score105.1 point-in-footprint name Haskell Free Library & Opera House; neighbours >33m rejected. Anchor = footprint ring vertex-mean (-72.09772754583334, 45.005764329166674), never the
NRHP point (-72.09771637799997, 45.005773529000066). Identity: confident (point-in-footprint, name match).
Footprint problem: complex: footprint includes main block, SW tower, entrance porches and east opera-house wing; modelled as documented complex.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.5m, tower cone to 17.5m from 2.5-story + 3-story tower photos; Overture height 16.5m corroborates.
5. Fix round (stage 5, addressing the stage-3 judge's largest discrepancy): west facade rebuilt as seven bays with a projecting central three-bay pavilion, second-story porch on four turned granite columns with balustrade and entablature, and pedimented gable with round window; roof rebuilt hipped on the south facade and gabled at the rear; tower given three windows per story and the bay dormer three round-arch windows; cut-granite first story carried on all elevations; centre and east porches opened up as piers + entablature + balustrade instead of solid boxes.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
