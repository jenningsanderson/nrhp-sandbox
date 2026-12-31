---
nrhp_ref: '85003190'
name: Braunstein's Building
state: delaware
county: new_castle
city: Wilmington
address: 704-706 N. Market St.
gers_id: 405e012d-56ca-46de-afbb-8b7c7e534752
overture_version: 1
status: finished
lon: -75.549345825
lat: 39.742767175
eave_height_m: 14.4
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003190
anchor:
  lon: -75.549345825
  lat: 39.742767175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003e59d6a22ae352c0fa62efc517df4340906802452ce352c079c48d0013df4340e0be695526e352c0707033260edf434005114eb024e352c0c7bdf90d13df43403e59d6a22ae352c0fa62efc517df4340
  bbox:
  - -75.549577
  - 39.7426193
  - -75.5491143
  - 39.742913
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003190 — Braunstein's Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 byte-equal to candidate (`cmp` verified), pending judge. Status held.

## Evidence (Section 7, quoted)

"consists of two commercial buildings both built circa 1900, which were merged into a single unit... in 1924 by the addition of a common storefront... two symmetrical recessed entrances, the three large display windows... A large pressed metal elliptical arch with a band and bull's-eye design passes over the center display window... 704, the southern half... four-story, two bay, brick... decorative panel shutters... pressed metal cornice with brick dentils. 706, the northern half... four-story, three bay... ornate Beaux-Art central bay... heavy cornice supported by six large modillion blocks... upper facades on both units have been painted white".

Braunstein's Building (704-706 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos pp.1,3,5 viewed. Two c.1900 four-story brick commercial buildings merged 1924 by common pressed-metal storefront: two symmetrical recessed entrances, three large display windows (ends + freestanding centre capped with ornate pressed metal + five finials), stained-glass transoms over side windows, large elliptical arch with bull's-eye over centre linking ends, polished-metal sign band above. 704 southern half: two-bay, 1/1 windows, lug sills, decorative panel shutters, flat roof, pressed-metal cornice with brick dentils. 706 northern half: three-bay, ornate Beaux-Arts central bay floors 2-3 with chain-link relief sides + box cornice on brackets, 4th floor two windows joined by continuous sill, flat roof, heavy cornice on six modillions. Upper facades painted white.
MATCH: top candidate 405e012d named 'Braunstein's Building', point-in-footprint, score 115.0, dist 0.0 m, 652.5 m2 - the merged pair itself (18.3 m frontage x 35 m depth, east side). This footprint was also the (wrong) top candidate for west-side 703 Reynold's and 709 Townsend across Market St.; those reassign to their own west-side footprints - see their READMEs. Subdivision here: 704 south half u 0..9.2, 706 north half u -9.2..0, common 1924 storefront across both. Frame u N->S (242 deg), v east into building; facade v=-17.5, rear v=+17.5. Anchor = footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above.

Identity confidence: confident (exact name, point-in-footprint). Chosen GERS 405e012d-56ca-46de-afbb-8b7c7e534752 v1,
score 115.0, dist 0.0 m, area 652.5 m2,
Overture height None, name "Braunstein's Building", evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Braunstein's Building'"].
NRHP point [-75.54947079299995, 39.74285781300006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.549345825, 39.742767175), unverified.
No Mapillary used; NPS photos sufficient. Render checked vs nomination photo(s).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/canopy/bay/chimneys/dormers as documented; lettering not modelled.

Heights: eave 14.4 m, total 15.0 m. Two 4-story c.1900 brick buildings, upper facades painted white; eave 14.4/cornice 15.0 m from Photo p.1; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

704/706 split at footprint midline (equal halves assumed); elliptical arch approximated as band + disc bull's-eye; rear openings inferred; anchor unverified. Note 700 Max Keil (85000153) also claimed this footprint in matching - its own footprint is the southern neighbour 9a95758d; not touched here.

## Stage-5 fix (fixer NF38, after judge NJ36 HELD 3.70, openings 2.5)

Largest discrepancy fixed: the six 706 floor 2–3 bay windows were placed on
the facade plane (v=-17.5) behind the projecting Beaux-Arts bay box
(front v=-17.85), so the box buried them and the bay read blank. The windows
now sit on the bay front face (segment v=-17.85, panels at v≈-17.92) and are
regrouped narrow-wide-narrow (0.9/1.6/0.9 m at u=-6.15/-4.6/-3.05, per
Photo p.1) so the group fits inside the bay's u -6.9..-2.3 span instead of
spilling past its sides under the chain-link relief strips. No other
geometry changed; silhouette and bay rhythm unchanged. Verified: accent
vertices on the bay front (u -6.9..-2.3, v<-17.8, floors 2–3) 0 in stage-3 →
72 in stage-5; render checked (standard view faces rear, so the numeric
check is the facade evidence). `rounds/stage-5.gltf` saved byte-equal to
`candidate.gltf` (`cmp` verified). Awaiting re-judge.

## Judge reviews

# Judge NJ36 (independent; did not sculpt) — 85003190 Braunstein's Building

Final scores: 4.0/2.5/3.5/4.0/4.5 = 3.70
Verdict: HELD
Largest discrepancy: The projecting 706 Beaux-Arts bay box (front at v=-17.85) is placed in front of the facade plane (v=-17.5), burying all six of its floor 2-3 windows and leaving a blank bay.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Massing correctly reads as two 4-story flat-roof halves (704 south, 706 north) behind the common 1924 storefront, per Section 7 and Photos pp.1,3. Openings are otherwise right — three display windows with two recessed entrances, 704 two-bay shuttered windows floors 2-4, 706 two joined 4th-floor windows — but the 706 central bay, the northern half's defining feature, has no visible windows because the bay box occludes the window panels behind it; that alone puts openings below the bar despite the passing mean. Features present: five finials on the centre display cap, stained-glass transom boxes, straight band approximating the elliptical arch with bull's-eye disc, panel shutters, chain-link relief strips, bay box cornice, six modillions and dentil brackets. Materials scored from sculpt.py/glTF palette, not the flat render: brick texture with wall [0.85,0.82,0.76] suits the white-painted upper facades, dark accent suits storefront metal and shutters. Footprint fit is excellent: exact-name, point-in-footprint, 18.4 x 35 m against the 652.5 m2 footprint. Fix for next round: put the 706 windows on the bay front face (or recess the bay box behind them).
Identity: confident — exact name match, point-in-footprint, 704-706 N. Market St. merged pair itself.

## Re-judge NR31 (independent; did not sculpt or fix) — stage-5

Re-judge scores: 4.0/4.0/3.5/4.0/4.5 = 4.00
Verdict: PASS
Largest discrepancy: The pressed-metal elliptical arch over the centre display window is still a straight trim band with a small disc, not a true elliptical arch with bull's-eye.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: candidate.gltf verified byte-identical to rounds/stage-5.gltf (cmp) before judging; candidate rendered with pipeline/render_gltf_png.py (standard view faces the rear, so the facade fix was also checked numerically). The stage-5 fix works: the six 706 floor 2-3 windows now sit on the projecting bay front face (segment v=-17.85, in front of the bay box front) regrouped narrow-wide-narrow (0.9/1.6/0.9 m, spans u -6.60..-5.70 / -5.40..-3.80 / -3.50..-2.60, inside the bay's u -6.9..-2.3 span), matching Photo p.1 and Section 7's ornate Beaux-Arts central bay; the blank-bay defect that held openings at 2.5 is gone. Regression check vs stage-3: vertex diff is confined to the relocated bay windows (accent/trim window geometry only), no other geometry changed, bay rhythm and silhouette unchanged, no regularity loss. Rest of openings remain right: three display windows, two entrances, 704 two-bay shuttered windows floors 2-4, 706 two joined 4th-floor windows with continuous sill; entrances are flat rather than recessed/arched and rear bays are inferred, keeping openings at 4.0 not higher. Massing: two 4-story flat-roof halves behind the common 1924 storefront, as documented. Features: five finials, transom boxes, chain-link relief strips, bay box cornice, six modillions, dentil brackets, panel shutters all present; arch approximation and solid (non-glazed) transoms cap features at 3.5. Materials scored from sculpt.py palette/texture, not the flat render: brick texture with wall [0.85,0.82,0.76] suits the white-painted upper facades, dark accent [0.22,0.18,0.15] suits storefront metal/shutters, light trim and dark roof plausible. Footprint fit excellent: exact-name, point-in-footprint, 18.4 x 35 m merged pair.
Identity: confident — exact name match 'Braunstein's Building', point-in-footprint, 704-706 N. Market St. merged pair itself.
