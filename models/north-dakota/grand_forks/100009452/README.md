---
nrhp_ref: '100009452'
name: Chester Fritz Auditorium
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 3475 University Ave.
gers_id: 4ac1d82f-da62-4da9-a7c5-46e74d481be8
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Curtain wall/fins
  added on short ends while long elevations stay near-blank brick with tiny windows; portico not legible
  in renders.
lon: -97.078833944
lat: 47.92160216
eave_height_m: 20.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009452
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Curtain wall/fins
    added on short ends while long elevations stay near-blank brick with tiny windows; portico not legible
    in renders.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.078833944
  lat: 47.92160216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a0000006401b8fe024558c08187b36cf7f547401b351598044558c0141b3dc8fcf54740f7555e97064558c0a99894ccfbf54740c7a01342074558c08474c295fdf547401ae1ed41084558c02bb92f0cfdf54740f57a9c0e094558c0eff66a91fef5474024dcbf0d0c4558c0963bd807fef547401d7810960c4558c06627cd30fff547409f9273620f4558c048707e1efef5474050622184114558c048707e1efef54740e50aef72114558c067bd7383fcf54740384bc972124558c01af2199afcf54740cdf39661124558c0eff32911f2f547403ef49320124558c0eff32911f2f54740030d912e114558c0eff32911f2f54740030d912e114558c0c075c58cf0f54740cf47beb70e4558c0ba9ee8baf0f547407cf376df0c4558c04ae93ea5eff547401d7810960c4558c0a3be767aeff54740b8848dfc0b4558c02bf86d88f1f547409cd61297084558c07f9aa443f1f54740bad8b452084558c0fbe362b1f2f54740bb511a20074558c0eff32911f2f5474062ad90a8064558c07d04fef0f3f547404586b075044558c048afbc9af2f547406401b8fe024558c08187b36cf7f54740
  bbox:
  - -97.079251
  - 47.9213708
  - -97.0783078
  - 47.9218503
publishable: false
---

# 100009452 — Chester Fritz Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Chester Fritz Auditorium (1972), late-Modernist, 85ft/26m high, orange Hebron rockface brick + precast concrete double-tee panels, glazed curtain walls inset between brick planes, front portico with slight arches (nomination via GF Preservation PDF in search; NPS PDFs placeholders, labelled).

Chosen GERS `4ac1d82f-da62-4da9-a7c5-46e74d481be8` v3, area 2750.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in named Chester Fritz Performing Arts Center footprint, score 104.2, 2750.7m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0788339440, 47.9216021600), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 20.0m, total 26.0m. Principal footprint frame -89.5 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 3.1: "Glazed curtain walls, arched front portico and precast double-tee panel rhythm absent; tiny punched windows instead." Stage-5 fix in `sculpt.py` `refine()`: full-height glazed curtain walls with precast double-tee fins and floor bands on S/N, and a 7-column arched front portico (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
