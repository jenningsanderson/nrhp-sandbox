---
nrhp_ref: '80002918'
name: McIntosh County Courthouse
state: north-dakota
county: McIntosh
city: Ashley
address: In Ashley
gers_id: b9a86c76-e142-4e6d-9450-de4fdcfb911a
status: finished
held_reason: null
lon: -99.37105143333334
lat: 46.03598221904762
eave_height_m: 11.2
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002918
  photos_digitized: true
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
  held_reason: null
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.37105143333334
  lat: 46.03598221904762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001600000098e4db16c0d758c0a920f58d9e04474062444717c0d758c0445b84189e0447401a30ed40c2d758c02c19b61c9e04474043af9a42c2d758c0450598439c044740d2f3b8b9c2d758c0dac46e449c044740c6d2d1bbc2d758c022abb6f699044740378eb344c2d758c08eebdff59904474097adf545c2d758c05f9b8d9598044740dfc14f1cc0d758c00b9d329298044740aa21bb1cc0d758c03b6986f997044740daa8f34dbfd758c0a6a9aff8970447403fd0c07ebed758c07d2a02f7970447407570557ebed758c0b89ed78e9804474046239f57bcd758c065a07c8b98044740e7035d56bcd758c093f0ceeb990447408871edfabbd758c0ff30f8ea990447409492d4f8bbd758c0b64ab0389c044740f3244454bcd758c0b64ab0389c044740c9a59652bcd758c0321ea5129e044740f8f24c79bed758c0851c00169e0447402d93e178bed758c0eae1708b9e04474098e4db16c0d758c0a920f58d9e044740
  bbox:
  - -99.3712606
  - 46.0358876
  - -99.3708479
  - 46.0360887
publishable: true
---

# 80002918 — McIntosh County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

McIntosh County Courthouse Ashley (1919 Buechner & Orth, last in ND).
Section 7 + Photos viewed: light brown brick over dark brown brick basement,
flat facade cornice metal entablature on brick pilasters stone caps, front (E)
pavilion single Doric columns flanked brick pilasters, entrance surround loaf
pattern false keystone, copper-covered frame sidelights transom, large clear
pane + stained transoms second floor; octagonal dome tower three rectangular
windows each face, rib-vaulted dome bull's-eye cardinal windows sphere finial;
rectangular windows glass block/combination frames; rear NW photo central
pavilion, tall chimney. Virtually identical Sargent County exterior.

Chosen GERS `b9a86c76-e142-4e6d-9450-de4fdcfb911a` v2, score 29.7, 10.3m from
NRHP point, 582.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain by form: nearest footprint 10.3m, cruciform pavilion plan 31.9x22.2m matches Buechner & Orth courthouse photos, front E; score 29.7 but no alternative within 290m.
Anchor = footprint ring vertex-mean (-99.37105143333334, 46.03598221904762), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.2m, total 17.4m. Basement+2 stories cornice 11.2m/dome sphere 17.4m from 1980 photos; Overture height 7.89m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

light-brown brick + wall factor (dark basement kept), raised octagonal dome tower (3 windows/face, ribs, 4 bull's-eyes, sphere finial), projected Doric columns + pilasters + entablature, basement window row.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
