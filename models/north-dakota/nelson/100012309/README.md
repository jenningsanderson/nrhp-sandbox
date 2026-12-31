---
nrhp_ref: '100012309'
name: Petersburg Auditorium
state: north-dakota
county: Nelson
city: Petersburg
address: 116 5th Street
gers_id: b51acd16-562a-4661-954f-6c45f8e60cbc
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stepped central
  bay/pilasters/strips/lanterns remain token on a plain long box; Art Moderne identity still weak, nomination
  not digitized, assumptive identity.
lon: -98.00101299
lat: 48.012314520000004
eave_height_m: 6.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012309
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stepped central
    bay/pilasters/strips/lanterns remain token on a plain long box; Art Moderne identity still weak, nomination
    not digitized, assumptive identity.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.00101299
  lat: 48.012314520000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000311290e5138058c0e371ace694014840a20ff16a148058c0f772446392014840116b96700d8058c0ab3d91cc8f014840a64412bd0c8058c03e4d1c2f93014840c30fcea70e8058c067b224e5930148400a044bbf0e8058c0142a93759301484027cf06aa108058c03d8f9b2b940148409e3017a7108058c01f48de3994014840b59abf53128058c001b969d894014840bbcdc06d128058c0cc77955a94014840311290e5138058c0e371ace694014840
  bbox:
  - -98.0012462
  - 48.0122009
  - -98.0007775
  - 48.0123566
publishable: false
---

# 100012309 — Petersburg Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

Text and Photos PDFs not digitized (labelled); Mapillary 300m none. ND SHPO page/photo viewed 2026-12-30: PWA-funded 1934, Art Moderne; tan/orange/brown brick front, flat roof/parapet, stepped central raised bay/pilasters, vertical recessed brick strips, two dark double windows flanking, central double door with lanterns, roughly two-story auditorium scale. Photo credit Hepper Olson Architects via ND SHPO.

Chosen GERS `b51acd16-562a-4661-954f-6c45f8e60cbc` v4, score 32.1, dist 7.9m,
area 346.9m2, sources ['Microsoft ML Buildings']. Identity: held assumptive nearest: 346.9m2 irregular auditorium footprint 7.9m from NRHP point.
Status: held — held: assumptive nearest <=25m (7.9m, score 32.1 <34); Text/Photos not digitized, form from ND SHPO photo.
Anchor = footprint ring vertex-mean (-98.00101299, 48.012314520000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 7.6m. Eave 6.4m / stepped parapet 7.6m from SHPO photo scale; Overture height 3.804m is a mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs ND SHPO photo summary, nomination not digitized): Art Moderne front strengthened — three-step central parapet, capped pilasters, six vertical recessed brick strips, flanking double windows (pairs), larger lanterns with caps, enlarged sign/date panel. Regression check: side window rows kept regular. Awaiting independent re-judge.
