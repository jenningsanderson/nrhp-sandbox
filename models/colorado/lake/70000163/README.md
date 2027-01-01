---
nrhp_ref: 70000163
name: Dexter Cabin
state: colorado
county: lake
city: Leadville
address: 912 Harrison Ave.
gers_id: fbeb133a-6d22-43db-a0d9-50a1e6edb720
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.28870437500001
lat: 39.2518745
eave_height_m: 3.0
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000163
sculpt: sculpt.py
anchor:
  lon: -106.28870437500001
  lat: 39.2518745
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d6743dd175925ac05f99b7ea3aa0434076525f9676925ac0333674b33fa04340bc96900f7a925ac0d461855b3ea0434056b77a4e7a925ac0151dc9e53fa04340568330b77b925ac00f60915f3fa04340ebe6e26f7b925ac01c42959a3da04340736891ed7c925ac04609fa0b3da043408bc404357c925ac025cff57d38a04340d6743dd175925ac05f99b7ea3aa04340
  bbox:
  - -106.288875
  - 39.251724
  - -106.288441
  - 39.25195
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 1.5
  - 2.0
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000163 — Dexter Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged footprint identity held. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1879 hunting-lodge cabin square-hewn logs chinked plaster, exterior severe/ordinary, relocated to Healy House property E10th/Harrison. Photo 1 viewed: one-story front-gable log cabin, tall brick chimney near ridge, front door+ tall window white trim, side windows, small rear/side shed addition, picket fence (not modelled).

## Match decision

Chosen GERS `fbeb133a-6d22-43db-a0d9-50a1e6edb720` v2, score 38.6, dist 1.4 m,
area 611 m², sources OpenStreetMap, Microsoft ML Buildings. score38.6 dist1.4m but footprint 611m2 34.7x21.9m is merged museum-complex footprint, far larger than cabin; cabin modelled as small block at footprint center, remainder not modelled, flagged held-identity/footprint.
Anchor = footprint ring vertex-mean (-106.28870437500001, 39.2518745), never the NRHP point
(-106.28864496299997, 39.251926972000035).

## Model / stages / palette / heights

1 small log front-gable cabin within merged footprint; 2 front door/window side windows; 3 tall chimney, side shed. Palette dark logs white trim.

Heights eave 3.0 m / total 4.8 m: Eave 3.0/total 4.8m one-story cabin photo; chimney 6.4m.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 70000163 Dexter Cabin (lake, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/1.5/2/3.5/1.5 = 2.30
Verdict: HELD
Largest discrepancy: Log cabin form present but tiny within merged museum-complex footprint, several windows float detached far from walls, and tall brick chimney is short/crude vs photo.
footprintProblem: merged

Footprint 611m2 merged complex, cabin placement approximate. Dark log/white trim palette correct.
