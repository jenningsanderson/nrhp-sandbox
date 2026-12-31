---
nrhp_ref: '93000085'
name: Lafayette County Courthouse
state: arkansas
county: lafayette
city: Lewisville
address: Bounded by Third, Spruce, Fourth and Maple Sts.
gers_id: 4148c9ea-db89-4bc9-b2e5-059950118476
overture_version: 2
status: finished
held_reason: null
lon: -93.57702803
lat: 33.35748168
eave_height_m: 9.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000085
sculpt: sculpt.py
anchor:
  lon: -93.57702803
  lat: 33.35748168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008ebc62fcea6457c0faab110bc6ad40406e63fdb0ef6457c071523d3ec6ad404044fb58c1ef6457c0496f6e02c2ad4040a3a4d12ef06457c0322da006c2ad4040de605e36f06457c0a41ccc26c0ad404032c115f5ee6457c056236019c0ad40405624cbeeee6457c0ded220bbc1ad4040873e0e39ec6457c085a1c49dc1ad4040f89a2f40ec6457c07a41fadcbfad40406a70b614eb6457c0c20765d0bfad40408ebc62fcea6457c0faab110bc6ad4040
  bbox:
  - -93.5771614
  - 33.3574162
  - -93.5768424
  - 33.3576124
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 256234ff-dccd-4ea5-b50a-2eecf90c43fa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000085 — Lafayette County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; Mapillary none)

Section 7 (continuation pp.1-3) read in full from Text PDF. Photos PDF not digitized (1,924-byte placeholder PNG); Mapillary panorama search within 400 m returned 0. 1940-42 WPA Art Deco two-storey buff-brick courthouse, full basement, ziggurat plan (main 2-storey block, two shorter 2-storey flanks, two 1-storey front projections), flat roofs behind parapets, south front 5 bays (4 lower + 5 long upper windows, outer narrower), central double-leaf entry recessed in monumental concrete surround inscribed 'Lafayette County Court House' with geometric transom screen, 3 concrete step tiers, blank projection fronts with vertical relief bands + square relief + soldier-brick band, inward projection windows, side elevations 4 bays with smaller monumental side entrances (chevron/lozenge/sunburst band) and long stair windows, rear 3 bays with sidelight windows and square exterior brick chimney, basement 1/1 awning windows. Jail/log structure/cemetery on square are noncontributing, not modelled.

## Match decision

Chosen GERS 4148c9ea-db89-4bc9-b2e5-059950118476 v2, score 115.0, dist 0.0 m (point-in-footprint), area 484.0 m2, exact name match 'Lafayette County Courthouse', sources OpenStreetMap + Microsoft ML Buildings; margin 94.9 over next candidate (Lafayette County Sheriff, 37.5 m, explicitly rejected as the jail/sheriff building north of the courthouse). Identity confidence high; no identity_held flag. Footprint decomposition into main/flank/projection rectangles follows the ring's own re-entrant corners; west flank narrower than east in the Overture ring, modelled as-is.
Anchor = footprint ring vertex-mean (-93.57702803, 33.35748168), never the NRHP point
(-93.57691747999996, 33.35747410400006).

## Model / stages / palette / heights

1. Massing: five flat-roofed parapet blocks rooted in footprint (u east at -1.5 deg, v north; main 9.6 m, flanks 8.4 m, projections 4.6 m).
2. Openings: front 5-bay rhythm, side 4-bay elevations with entrances/stair windows, rear 3 bays, basement windows, projection windows.
3. Refinement: concrete entrance surround + inscription band (lettering not modelled), stoop steps, relief bands, centre-bay relief frames, side surrounds, rear chimney, parapet coping.
Palette: buff brick (stated), dark asphalt/tar flat roofs, pale concrete trim, dark metal windows. Heights inferred from 2-storey + basement form; Overture height 6.48 m not used as parapet height. Gaps: no photos, so window proportions, exact step/stoop geometry and relief detailing are text-based inference; interior marble/courtroom not modelled.

## Judge reviews

# Judge review — 93000085 Lafayette County Courthouse

Independent judge (did not sculpt this building). Evidence: nomination Text PDF
Section 7 (continuation pp. 1–3) read in full from cache-ar1-1; Photos PDF is a
1,924-byte not-digitized placeholder, no Mapillary — text-only judging, so
proportions/colours beyond the text are unverifiable. Candidate render viewed
(cache render-93000085.png; the isometric painter-sort partly obscures openings
behind large wall triangles, so opening counts were also checked in sculpt.py).

Scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: The modelled ziggurat is asymmetric — the east two-storey flank's front is flush with the main block (v=-0.90) while the west flank is recessed (v=-0.09), and the west flank (4.7 m) is narrower than the east (6.6 m) — where Section 7 describes a symmetric composition of main block, two shorter two-storey flanks, and two one-storey front projections; the asymmetry is modelled literally from the Overture ring and is more likely ML-footprint error than building form.
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

- Massing/roof 4: Five flat-roofed parapet blocks (main 9.6 m, flanks 8.4 m,
  projections 4.6 m) correctly give the WPA Art Deco ziggurat stepping.
  Heights are inferred with no measured height in the nomination and sit well
  above the Overture height (6.48 m), so absolute scale is unverified; the
  relative stepping is right. Asymmetry above keeps this from 5.
- Openings/bays 4: South front 4 lower + 5 long upper windows with narrower
  outer bays, central double-leaf entry with transom; blank projection fronts
  with inward-facing windows; side elevations 4 bays with smaller monumental
  entrances and long stair windows; rear 3 sidelight bays with upper windows
  on the outer bays only and paired basement windows — all as Section 7.
  Deductions: the southern side bay has a single window and a wider paired
  window drawn at the same position (overlap), the one-storey projections'
  paired basement windows are missing, and the rear narrow projection is only
  a door/window on the flat rear face, not modelled projection geometry.
- Features 4: Monumental concrete entrance surround, 3 step tiers, vertical
  relief bands + square relief + soldier-brick band on the blank projection
  fronts, centre-bay relief bands, side surrounds with accent chevron bands,
  and the square rear brick chimney are all present. Inscription lettering,
  the geometric transom screen pattern, and chevron/lozenge/sunburst motif are
  represented only by plain bands (the dark inscription band also partly
  covers the transom), and relief frames are bands between floors rather than
  full surrounds.
- Materials/color 4: Buff brick walls as stated, dark asphalt flat roofs, pale
  concrete trim. The soldier-brick band and inscription band use a dark grey
  accent not supported by the text.
- Footprint fit 4: Point-in-footprint, exact name match, score 115.0 with a
  94.9 margin and the sheriff/jail candidate explicitly rejected — identity is
  secure and the model is rooted in the ring. Not 5 because of the asymmetric
  decomposition noted above.

## Regression / detail check

Window rhythm is regular and bay counts match Section 7 on every elevation; no
irregular or overlapping window shapes beyond the one duplicated southern
side-bay window. Silhouette details check: square rear chimney present (not a
spire/finial), no invented dormers or signage beyond the documented inscription
band, parapet coping present, no complexity added without evidence. Ship as-is;
a fix round could symmetrise the flanks and remove the duplicated side window.
