---
nrhp_ref: 82004993
name: New Hampshire State Union Armory
state: new-hampshire
county: hillsborough
city: Manchester
address: 60 Pleasant St.
gers_id: 7ddf11a4-57b6-4f38-a990-7c21d3228f78
overture_version: 3
status: held
lon: -71.4662096
lat: 42.98843733333333
eave_height_m: 10.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004993
sculpt: sculpt.py
anchor:
  lon: -71.4662096
  lat: 42.98843733333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001000000026d6f37fd8dd51c0e30c0fab897e454025b37a87dbdd51c078cce5ab897e4540ef12e687dbdd51c0f78370bb867e4540d19a7a38dcdd51c0f78370bb867e4540d19a7a38dcdd51c05131cedf847e4540e3f1fe89dbdd51c05131cedf847e4540ad516a8adbdd51c03b71395e817e45404434ba83d8dd51c0a6b1625d817e45404434ba83d8dd51c03b2fba61807e4540b3d716f9d0dd51c012b00c60807e4540b3d716f9d0dd51c06566b0f3807e45403222ac21ccdd51c03be702f2807e4540d3026a20ccdd51c04f39cbd1887e454079e57adbccdd51c08a65e9f9897e454026d6f37fd8dd51c0b3e496fb897e454026d6f37fd8dd51c0e30c0fab897e4540
  bbox:
  - -71.4665662
  - 42.9882927
  - -71.4655839
  - 42.9885859
publishable: false
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-4): assumptive Queen City Center
  identity, score 26.4 dist 13.6m, no name match; mean 3.6 meets numeric bar but identity
  unverified, footprint fit 3 (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-4): assumptive Queen City
    Center identity, score 26.4 dist 13.6m, no name match; mean 3.6 meets numeric
    bar but identity unverified, footprint fit 3 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004993 — New Hampshire State Union Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Brick complex: 2-story head house fronting Pleasant St north, 15 bays wide x 5 deep, massive 2-story central pavilion stepped parapet, granite segmental-arch entrance, water table/sill course, deck roof, corbelled cornice parapet; drill hall east/south 3 stories, green slate gable N-S axis, 11 bays south facade, central pavilion stepped parapet, 3 round-arch gable windows, granite portal, paired slit windows sides. Photos: south/east brick ranges, gabled drill hall south facade.

## Match decision

Chosen GERS `7ddf11a4-57b6-4f38-a990-7c21d3228f78` v3, score 26.4, dist 13.6 m,
area 2354 m², sources OpenStreetMap, Microsoft ML Buildings. score 26.4, dist 13.6m, 2354m2 L-plan (head house+drill hall), named Queen City Center (armory reuse); 5103m2 10-floor DoubleTree candidate at 23.3m rejected by name/height.
Identity: assumptive identity_held: nearest <=25m, size/L-plan/address convergence, no name match.
Anchor = footprint ring vertex-mean (-71.4662096, 42.98843733333333), never the NRHP point
(-71.46541467399999, 42.98837222100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

5. Stage-5 fix (judge 3.40, largest: stepped central pavilions/parapets weak; identity held): north head-house and south drill-hall pavilions project further/taller with three stepped parapet tiers each, regular tier windows, head-house end parapet steps, drill-hall cornice band. Queen City Center identity remains assumptive/held — geometry only.

Heights eave 10.5 m / total 16.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82004993 New Hampshire State Union Armory
Judge agent: separate judge
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Verify assumptive Queen City Center identity and make stepped central pavilions/parapets read on both ranges.
footprintProblem: unsure-match
Head house plus gabled drill hall L-plan present, but pavilions are shallow boxes and ranges merge in render.
15-bay head-house and drill-hall/slit/arch gable windows coded regularly, though small at map scale.
Water-table/cornice bands and granite portals present; stepped parapet detail weak.
Brick/green slate correct. Score26.4/dist13.6m assumptive match: L-plan/reuse name converge, identity still held.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: HELD
Largest discrepancy: Verify assumptive Queen City Center identity; stepped pavilions now read but identity is still held.
footprintProblem: unsure-match
Improvement vs prior 3.40: both central pavilions project further/taller with three stepped parapet tiers, head-house end steps and drill-hall cornice band added.
Regression check vs stage 3: bay/slit/arch window regularity preserved; south pavilion tiers slightly clutter the arched gable windows, a minor silhouette cost.
Mean meets the numeric bar, but the score-26.4/13.6 m assumptive match is unverified, so verdict stays HELD.
