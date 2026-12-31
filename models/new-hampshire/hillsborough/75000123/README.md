---
nrhp_ref: 75000123
name: Athens Building
state: new-hampshire
county: hillsborough
city: Manchester
address: 76-96 Hanover St.
gers_id: 14bebb19-d914-4dd3-8e36-a926c2d4862a
overture_version: 1
status: held
lon: -71.46149796
lat: 42.99122933
eave_height_m: 8.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000123
sculpt: sculpt.py
anchor:
  lon: -71.46149796
  lat: 42.99122933
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000538e6e298cdd51c0e46d0091d97e4540fde71f3386dd51c0a3ac8493d97e454092a7f63386dd51c0d685c4e2dc7e45405c07623486dd51c0ff9cddb5df7e4540f1c6383586dd51c0f56569a7e67e45407ee5417a8add51c0cbe6bba5e67e4540b385d6798add51c086ea419ce27e45404ed4d2dc8add51c0f12a6b9be27e4540837467dc8add51c00987dee2e17e454012cdf22b8cdd51c075c707e2e17e4540538e6e298cdd51c0e46d0091d97e4540
  bbox:
  - -71.4616804
  - 42.9910146
  - -71.4613159
  - 42.991414
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-2): assumptive L match score 38.1
  dist 1.9m margin 2.2, shared GERS 14bebb19 with 86003364 Old Post Office Block (confident
  owner, score 90 point-in-footprint); Athens subdivision of merged polygon unconfirmed,
  footprint area must not be double-counted, footprint fit 3 (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-2): assumptive L match
    score 38.1 dist 1.9m margin 2.2, shared GERS 14bebb19 with 86003364 Old Post Office
    Block (confident owner, score 90 point-in-footprint); Athens subdivision of merged
    polygon unconfirmed, footprint area must not be double-counted, footprint fit
    3 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000123 — Athens Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 3/3/3/3/3 = 3.0 HELD, unsure-match; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two parts: 2-story brick/stone pressed-metal front, 5 bays Hanover St, center bay wider, end bays pilasters + stepped pressed-metal rosette pavilions, 4 store units, western bay Palace Theatre entrance 3 double doors recessed ~8ft, black granite pilaster bases; 2nd floor near-continuous window band, stone lintels, ATHENS BUILDING plaque center, pressed metal panels below, end bays 3 windows; auditorium behind via 1-story connector western bay, red brick plain, rises several stories, interior 72.5x59.8ft. Photo Hanover facade viewed.

## Match decision

assumptive identity_held: top score38.1 dist1.9 but margin2.2; chosen L footprint = 2-story Hanover front + deep auditorium block behind, name Red Oak Coworking in Athens/Palace complex; rejected Manchester Courthouse candidate north across Hanover (name) and unnamed 698m2 rectangle east (adjacent block, no auditorium depth). Chosen GERS `14bebb19-d914-4dd3-8e36-a926c2d4862a` v1, score 38.1,
dist 1.9 m, area 1163.4 m². Anchor = footprint ring vertex-mean
(-71.461497960, 42.991229330), never the NRHP point [-71.46136657699998, 42.99143090000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (frame u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, steps, finials/clocks as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Western Palace Theatre entrance recessed ~8 ft (2.4 m) into Hanover front with three double doors on recessed back wall, lintel over recess; four store units retained east of it with awnings and black-granite pilaster bases; upper end bays regrouped as three windows each; auditorium de-regularised to sparse high plain windows, trim band removed, connector reduced to single door. Identity still assumptive (margin 2.2), not independently confirmed.

Heights eave 8.0 m / total 14.5 m from nomination
form/story count and photo proportion (documented tower heights where stated).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Shared-GERS footprint split (stage-5 note; claim kept)

GERS `14bebb19-d914-4dd3-8e36-a926c2d4862a` is also claimed by 86003364 Old Post Office Block (54--72 Hanover St.). The claim here is kept, not dropped: this model subdivides the merged L polygon as Athens Building = 2-story Hanover front block (u-6.4..14.8, v4.3..20.4, western Palace entrance recessed in it) + 1-story western connector (u-14.8..-6.4, v4.3..12) + plain auditorium behind (u-14.8..14.8, v-23.7..4.3). That subdivision is assumptive — the same polygon cannot be wholly both buildings, so footprint area must not be double-counted across 75000123/86003364, and independent confirmation of which portion (if any) is Athens vs Old Post Office Block is still owed. Geometry fix above addresses the judge's entrance/window/auditorium discrepancies within that claimed split.

## Judge reviews

# Judge review — 75000123 Athens Building
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Verify the assumptive L match (margin 2.2) and recess the western Palace Theatre entrance with three double doors instead of flat storefront windows.
footprintProblem: unsure-match

Front block, end pavilions with rosette discs, pilasters, plaque box and upper window band read against the Hanover St photo, but end bays are not grouped as three windows and storefronts/awnings/black-granite bases are generic.
Auditorium is a 14 m slab wider than the 2-story front in the same tan wall material, not differentiated plain red brick behind a 1-story western connector; its side/rear windows are invented regularity.
Identity is plausible (L plan, deep auditorium, 1.9 m) but identity_held with a near courthouse candidate, so footprint fit cannot exceed 3 without independent confirmation.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Fourth storefront window (t=0.92) floats in the Palace entrance recess opening, and the auditorium remains tan front-block material instead of plain red brick; shared-GERS identity still unconfirmed.
footprintProblem: unsure-match
Recessed western entrance with three double doors, regrouped three-window end bays, black-granite bases and de-regularised auditorium windows are real gains vs stage 3.
Those gains are offset by the floating storefront in the recess and undifferentiated auditorium material/massing.
Assumptive match (margin 2.2) now also documented as shared with 86003364, so footprint fit stays 3. No net improvement vs prior 3.00.
