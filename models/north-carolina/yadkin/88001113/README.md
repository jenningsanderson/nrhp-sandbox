---
nrhp_ref: '88001113'
name: Second Yadkin County Jail
state: north-carolina
county: yadkin
city: Yadkinville
address: 241 E. Hemlock St.
gers_id: 212a698f-6b74-4b6f-be16-e159869a3e9a
overture_version: 4
status: finished
held_reason: null
lon: -80.65645903
lat: 36.13596885
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001113
  nara_nomination: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/88001113.pdf
sculpt: sculpt.py
anchor:
  lon: -80.65645903
  lat: 36.13596885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aaaae16c042a54c0835f347568114240f85e3244042a54c04390831266114240706a566c022a54c0d2a68f6566114240ed157195022a54c0127640c868114240aaaae16c042a54c0835f347568114240
  bbox:
  - -80.6565201
  - 36.1359275
  - -80.6563979
  - 36.1360102
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8243f029-3be0-44d7-8209-f03ef0cb9e83 S1
  judge_agent: f952a8a4-8230-4f17-b189-5644d676edf5 J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001113 — Second Yadkin County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS Text/Photos PDFs are not-digitized placeholders. Substitute: NARA nomination text read. Ca.1892 one-story hip-roofed brick jail, 22x36 ft, two bays wide/four deep, west front door+window, four north windows, two south windows+door, east blank, 2/2 sash in segmental-arched openings, brick water table, asphalt shingles. No photos viewed; Mapillary not used.

## Match decision

Chosen GERS score 34.1, dist 5.9 m, area 82.7 m2, margin 16.8. ML footprint slightly larger than documented 73.6 m2 but long axis east-west and west-front orientation fit; identity accepted.
Anchor = footprint ring vertex-mean (-80.65645903, 36.13596885), never the NRHP point [-80.65635759099996, 36.13589497500004].

## Model / stages / palette / heights

1. Massing: 10.6x7.8 m one-story block (u 6deg), hip roof. 2. Openings: documented west/north/south arched sash and doors, east blank. 3. Refinement: water-table and eave bands, west steps. Palette brick, dark asphalt. Heights inferred.

Gaps/inference are flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 88001113 Second Yadkin County Jail (independent judge J1, NC tranche-3)

Scores: 3.5/4/3/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: Model/footprint width 7.8 m vs documented 22 ft (6.71 m) — about 16% too wide, so the 22x36 ft proportions read squarer than the jail; length 10.6 m is close to 36 ft (10.97 m).
footprintProblem: too-big

Evidence: NPS Text/Photos are not-digitized placeholders (22,151-byte PDFs in cache-t3-s1); judged against the sculptor's substitute NARA nomination text, Section 7, no photos. That text is unusually specific on plan/openings, so openings can be scored firmly; heights, roof pitch and colours cannot — inference penalised in massing/materials.

Critique (massing/roof, openings/bays, features, materials/color, footprint fit):
- Massing/roof 3.5: one-story rectangular block, hip roof, east-west long axis and west front all correct. Eave 3.6 m / total 5.4 m are inferred with no photo or Overture height cited; hip pitch is plausible but unverified. Width error above is the main massing fault.
- Openings/bays 4: counts and elevations match Section 7 exactly — west door+window, four symmetrically placed north windows, two south windows + south door, east blank, segmental-arched 2/2 sash. Deductions: the west window was brick-infilled at nomination (to be reopened later) yet is modelled open, and south door/window positions are assumed symmetric, not documented.
- Features 3: brick water table present as documented; no chimney, correctly (none documented). The pale eave band and west steps are undocumented additions; no other identity features exist to model.
- Materials/color 3.5: brick walls and dark asphalt shingles match the nomination materials; generic brick tone and pale trim bands are unverified without photos.
- Footprint fit 3: model fills the ML footprint (score 34.1, dist 5.9 m, margin 16.8) but that footprint is 82.7 m2 vs documented 73.6 m2, almost entirely in width — hence too-big, not wrong-building.

Regression/detail check: stage-3 vs stage-2 adds only water-table/eave bands and steps — no complexity without evidence beyond those small items. Windows are regular, equal-sized arched sash with even bay rhythm, no irregular/overlapping openings. Silhouette: hip roof with no spire/statue/signage/dormers/chimney invented — correct for this utilitarian jail. Render viewed (pipeline/render_gltf_png.py); render palette is washed out, colours judged from sculpt.py.
