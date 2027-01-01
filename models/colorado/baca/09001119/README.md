---
nrhp_ref: 09001119
name: Two Buttes Gymnasium
state: colorado
county: baca
city: Two Buttes
address: 5th and C Sts.
gers_id: a960ecb2-687a-4638-8760-376005d58556
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.3990271
lat: 37.5601452625
eave_height_m: 6.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001119
sculpt: sculpt.py
anchor:
  lon: -102.3990271
  lat: 37.5601452625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000061794611889959c074ebda83b5c74240e66fe7678f9959c0d9f80269b5c74240e053ef5f8f9959c0d61f6118b0c742405b5d4e09889959c005d20f34b0c74240ba7c900a889959c094a06417b1c7424079909e22879959c0e79ebf1ab1c74240c16d1228879959c021d912a8b4c74240025a0410889959c0cddab7a4b4c7424061794611889959c074ebda83b5c74240
  bbox:
  - -102.3993778
  - 37.5600615
  - -102.398873
  - 37.5602269
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001119 — Two Buttes Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read (64pp photos embedded; Photos placeholder))

Rectangular stone gymnasium 60×130 ft, flat roof parapet with castellated corners, stepped east/west parapets, single story with partial basement/balcony. East vestibule 16×40 ft centred, castellated corners, raised central parapet, segmental-arch entrance oversized keystone shield plaque WPA 1936, wide concrete steps. Segmental-arch window openings enlarged keystones, paired five-over-five sash, balcony rectangular windows above, decorative stone plaques at east cornice.

## Match decision

Point-in + name Two Buttes Gymnasium score 115.0.
Chosen GERS `a960ecb2-687a-4638-8760-376005d58556` v2, score 115.0, dist 0.0 m,
area 771 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.360444068908691.
Anchor = footprint ring vertex-mean (-102.3990271, 37.5601452625), never the NRHP point [-102.39910661799996, 37.56015460400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.6×18.3 m block (u at 0.5°, front E), flat-roof stone gym, castellated parapet, east vestibule.
2. Openings/features: segmental-arch paired windows, balcony row, arched entry.
3. Refinement: castellated corner blocks, plaques, steps.

Heights eave 6.4 m / total 7.4 m — Eave 6.4m/total 7.4m parapet; Overture 5.36m low.
Gaps/inference: South shed extension/chimney simplified; lettering omitted. Mapillary not used.

## Judge reviews

# Independent judge — baca/09001119

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/5 = 3.40
Verdict: HELD
Largest discrepancy: Castellated/stepped parapets and WPA shield/plaques only suggested; segmental-arch paired windows sparse.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
