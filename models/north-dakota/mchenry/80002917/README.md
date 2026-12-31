---
nrhp_ref: '80002917'
name: McHenry County Courthouse
state: north-dakota
county: McHenry
city: Towner
address: In Towner
gers_id: 43f0f613-f1d3-4b84-825a-15624a155813
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Side walls near-blank/sparse
  windows; dome/tower improved but cornice frame floats and paired-column pavilion not legible in iso
  view; identity assumptive.
lon: -100.4044582571
lat: 48.3431122762
eave_height_m: 9.5
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002917
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Side walls near-blank/sparse
    windows; dome/tower improved but cornice frame floats and paired-column pavilion not legible in iso
    view; identity assumptive.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.4044582571
  lat: 48.3431122762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000016212baee01959c0c56b031ce72b484016212baee01959c064294822ea2b4840ed174740e01959c064294822ea2b4840ed174740e01959c0b102d770ec2b484016212baee01959c0b102d770ec2b484016212baee01959c06e35eb8cef2b48406f4feb91e11959c06e35eb8cef2b48406f4feb91e11959c06dbf21f9ef2b48401a31b3cfe31959c06dbf21f9ef2b48401a31b3cfe31959c06e35eb8cef2b484020a633e6e41959c06e35eb8cef2b484020a633e6e41959c0b102d770ec2b484055b9f53fe51959c0b102d770ec2b484055b9f53fe51959c064294822ea2b484020a633e6e41959c064294822ea2b484020a633e6e41959c0c56b031ce72b48401a31b3cfe31959c0c56b031ce72b48401a31b3cfe31959c0c0aecb95e62b48406f4feb91e11959c0c0aecb95e62b48406f4feb91e11959c0c56b031ce72b484016212baee01959c0c56b031ce72b4840
  bbox:
  - -100.4046173
  - 48.3429744
  - -100.4043122
  - 48.3432609
publishable: false
---

# 80002917 — McHenry County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Buff-brown brick courthouse over concrete basement, limestone water line, paired sandstone columns supporting entablature/pediment at front pavilion, Corinthian pilasters, pressed-metal frieze/cornice, stubby metal dome with antefixae on short tower with alternating windows; front paired columns, two-story entrance surround, keystone arches. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `43f0f613-f1d3-4b84-825a-15624a155813` v2, score 19.1, dist 20.9m,
area 606.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: held assumptive nearest: 606.7m2, 31.7x22.6m, Overture height 9.4m, 20.9m from NRHP point; courthouse scale/dome form converges.
Status: held pending judge. Held: assumptive nearest <=25m (20.9m, score 19.1 <34).
Anchor = footprint ring vertex-mean (-100.4044582571, 48.3431122762), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.5m, total 16.8m. Eave 9.5m two stories (Overture height 9.41); dome/finial total 16.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Enlarged short tower and stubby dome with antefixae and tower pilasters, entablature + pediment over the paired columns, Corinthian capitals/bases, pilasters, pressed-metal frieze band. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
