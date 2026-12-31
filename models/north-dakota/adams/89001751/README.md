---
nrhp_ref: '89001751'
name: US Post Office--Hettinger
state: north-dakota
county: Adams
city: Hettinger
address: Lake St. and Adams Ave.
gers_id: 942e631c-499c-4928-9c18-c1e3b7d61cce
status: held
held_reason: "below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Flat composition\
  \ roof/coping fixed, but dark red wire-faced brick still rendered pale beige \u2014 half the judge discrepancy\
  \ unfixed."
lon: -102.6364121
lat: 46.0014932125
eave_height_m: 5.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001751.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001751.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001751
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.5
  held_reason: "below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Flat composition\
    \ roof/coping fixed, but dark red wire-faced brick still rendered pale beige \u2014 half the judge\
    \ discrepancy unfixed."
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 2
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -102.6364121
  lat: 46.0014932125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000184f4efeb8a859c0cc248f4c2c004740d78dd200b9a859c0a5ac95bf310047409553f135baa859c010edbebe31004740f4723337baa859c0c2d375f233004740be874b8ebba859c02d149ff1330047405f68098dbba859c0e76d11bd31004740ed1cb924bda859c0bdee63bb310047402ede3422bda859c0e3665d482c004740184f4efeb8a859c0cc248f4c2c004740
  bbox:
  - -102.6365444
  - 46.0013514
  - -102.6362911
  - 46.0015853
publishable: false
---

# 89001751 — US Post Office--Hettinger

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 continuation pp.1-2 read; Photos pp.1,3 viewed (front SW, rear))

- Starved Classicism, 1938-39; dark red wire-faced brick American bond, minimal limestone coping, poured-concrete foundation, composition (flat) roof.
- Main building nearly foursquare 60ft front x 58.5ft deep, loading dock extending north; wood double-hung 8/12 windows painted white, gently arched heads, limestone sills.
- Front very plain: fanlight over entry with keystone and header arch; granite entry steps, original light standards (site, not modelled).
- Rear photo: tall brick chimney, dock, tall side windows.

## Match decision

Chosen 942e631c score48, 6.3m, name 'United States Post Office'; footprint 19.5x18.4m main + north dock, matching 60x58.5ft+dock. Anchor = footprint ring vertex-mean (-102.6364121, 46.0014932125), never the
NRHP point (-102.63642877699999, 46.00129475400007). Identity: confident.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m from photo/Overture height 5.65m; parapet 6.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Flat composition roof made explicit (thin slab, limestone coping band, roof panel seams — no pyramidal hip); front windows given gently arched heads and limestone sills; dark red brick deepened. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
