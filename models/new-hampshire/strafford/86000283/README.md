---
nrhp_ref: 86000283
name: Richard Hayes House
state: new-hampshire
county: strafford
city: Rochester
address: 184 Gonic Rd.
gers_id: 383b48ee-3bc0-478f-8c0c-e24811428de5
overture_version: 2
status: finished
held_reason: null
lon: -70.97873568181818
lat: 43.26083999090909
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000283
sculpt: sculpt.py
anchor:
  lon: -70.97873568181818
  lat: 43.26083999090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000a60bb1faa3be51c0f0694e5e64a14540b8e9cf7ea4be51c00e3b42bc64a14540e1c1058fa5be51c08791b98d61a14540e8b8bf1fa3be51c0cf2f4ad05fa1454012802491a2be51c0e699f27c61a14540c4b12e6ea3be51c09e8bd01962a14540ee8f9cf1a2be51c08010c99063a14540f4948be7a2be51c06e01fcae63a145404762388da3be51c09105f12664a14540065ca159a3be51c0f6f873c064a1454053c83ac1a3be51c020d4450a65a14540a60bb1faa3be51c0f0694e5e64a14540
  bbox:
  - -70.9788549
  - 43.2607365
  - -70.9786723
  - 43.260896
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b6d3818a-330b-4365-82fa-ddf33230c945
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000283 — Richard Hayes House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

1787 vernacular Federal, unusual original L-shape 2.5-story, two nearly identical 5-bay center-entry facades west and south; each wing ~40x20ft gable asphalt roof, ridges intersect SW corner half-hipped look, boxed cornice, large parged fireplace chimney each ridge (west larger tapering), clapboard corner boards, cut granite foundation, 2/2 sash architrave surrounds; west entry sidelights tapering pilasters partial entablature blind fan, granite steps; south entry similar; east gable 2 bays square attic windows, picture window SE; shed-roof single-story rear protrusion c1940; garage/shed minor noncontributing not modelled.

## Match decision

REJECTED top c5076c56 37m2 9.7x3.9m (garage/shed) dist9.3m. Reassigned 383b48ee 139m2 12-vertex L-plan dist16.4m height7.5m matching L-shaped 40x20ft wings; assumptive identity_held (<=25m, size/shape convergence).
Anchor = footprint ring vertex-mean (-70.97873568181818, 43.26083999090909), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

5. Fix round (judge HELD 3.40): west facade regularised from six irregular upper bays to documented five-bay centre-entry facade matching south facade (centre upper windows both); entry surrounds added both entries (sidelights, pilasters, entablature, blind fan); corner boards and granite foundation band added.

Heights eave 5.6 m / total 9.0 m (ridge 8.3, chimneys 9.0).
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 86000283 Richard Hayes House
Judge agent: separate judge
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: West facade has six irregular upper bays vs documented five-bay centre-entry facade; regularise to five and add entry surrounds.
footprintProblem: unsure-match
Unusual L-shaped 2.5-storey clapboard house with intersecting gables and two chimneys matches evidence.
South five-bay facade, east attic/picture windows and rear shed protrusion are present.
Boxed cornice and granite foundation bands are indicated.
Assumptive L-plan size/shape convergence is good, but west opening rhythm is a regression.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: West five-bay rhythm spans the wing junction (centre entry at v=-1.05) and sidelights overlap the door width; verify west-wing facade extent/entry placement against the assumptive L footprint.
footprintProblem: unsure-match
West facade is regularised from six irregular upper bays to the documented five-bay centre-entry rhythm matching the south facade, with pilasters/entablature/blind fan, corner boards and granite foundation added.
L-shaped intersecting-gable massing, two chimneys, east attic/picture windows and rear shed protrusion remain evidence-based; no window-regularity regression.
Improvement vs prior 3.40; identity remains assumptive but shape/size convergence supports footprint fit 3.
