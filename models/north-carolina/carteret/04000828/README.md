---
nrhp_ref: 04000828
name: Morehead City Municipal Building
state: north-carolina
county: carteret
city: Morehead City
address: 202 S. Eighth St.
gers_id: 19e7065a-491f-4600-ba40-b0f08e131d79
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; score<34; nearest<=25m at matching Evans/Eighth corner, identity
  held; footprint may merge main+firehouse
lon: -76.71304415
lat: 34.72020173
eave_height_m: 7.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000828
  nc_hpo_nomination: https://files.nc.gov/ncdcr/nr/CR0845.pdf
sculpt: sculpt.py
anchor:
  lon: -76.71304415
  lat: 34.72020173
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000496ea873a02d53c0a87cbe1c2c5c41406759411da02d53c02e1ad764325c41400bff3394a42d53c06389bd06335c4140ed139beaa42d53c072ab7bbf2c5c4140496ea873a02d53c0a87cbe1c2c5c4140
  bbox:
  - -76.7131907
  - 34.7200962
  - -76.7128976
  - 34.7203072
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; score<34; nearest<=25m at matching Evans/Eighth corner, identity
    held; footprint may merge main+firehouse
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: f822895a-9030-4139-b882-fcada65fef88 F2
  rejudge_agent: 8773f098-1db1-4d51-a71b-31ec149111a8 RJ2 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000828 — Morehead City Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

1926 Florentine Renaissance, two-story stuccoed brick, pale-yellow walls, limestone trim/quoins/beltcourses, five-bay east facade with center three bays as in-antis porch: two full-height engaged Ionic stone columns, entablature frieze inscribed MUNICIPAL BUILDING, upper banks of three 9/9 sash per center bay, quatrefoil blind tracery over outer first-story windows, scrolled broken-arch pediment+cartouche over entrance, wide steps; north (Evans St) and south elevations three bays, central entrances, 8/8+6/6 (N) and 6/6 (S) sash; low hipped roof wide overhanging eaves (tile replaced asphalt, raised full hip); west two-story flat-roof mid-section to contemporary two-story firehouse, garage bay north with NO.1 lintel, five second-story fanlight windows, chimney SE corner of firehouse, one-story south addition. NPS PDFs not digitized; NC HPO nomination PDF (CR0845) Section 7 read.
Evidence quality: NC HPO nomination text (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `19e7065a-491f-4600-ba40-b0f08e131d79` v2, score 26.5, dist 13.5 m,
area 536.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 26.5 (<34), nearest 13.5 m, area 536.3 m2 rectangle 25.1x21.3 m; named neighbours Weichert/Downeast Bound/British Dance Academy at 20-21 m rejected by name/size. Corner of Evans & Eighth matches address 202 S Eighth; rectangle plausibly main block+west firehouse merged.
Anchor = footprint ring vertex-mean (-76.71304415, 34.72020173), never the NRHP point
(-76.71291514799998, 34.72041116400004).
Identity held: score<34; nearest<=25m at matching Evans/Eighth corner, identity held; footprint may merge main+firehouse.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at -4.9°, 25.1×21.3 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.
5. Fix round (stage-5, judge HELD 2.9): single hip split into main block (east, hip roof) + recessed flat-roof connector + separate two-story firehouse (west, flat cap, parapet band) + one-story south addition, all inside the merged footprint; garage bay centred on firehouse north clear of windows with five arched fanlight windows above; belt bands/quoins confined to main block (quoins slimmed); chimney moved to firehouse SE corner.

Heights eave 7.6 m / total 9.8 m inferred from documented storey
count and form (Overture height: 4.931363582611084). Palette WALL [0.88, 0.8, 0.58, 1],
ROOF [0.35, 0.3, 0.27, 1], ACCENT [0.85, 0.83, 0.78, 1], texture stucco.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — carteret/04000828 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 2.5/3/3/4/2 = 2.9
Verdict: HELD
Largest discrepancy: Single hip roof over the whole merged 25.1x21.3 m rectangle erases the documented main block / flat-roof west mid-section / two-story firehouse articulation, on a score-26.5 identity-held match.
footprintProblem: too-big

## Critique
Massing/roof: two-story block and low hip with wide eaves are right in spirit, but one hip spans main+firehouse; no flat west section, no one-story south addition, firehouse not legible as a separate volume. Openings: east five-bay rhythm (outer singles + three wide upper banks), central door and N/S three bays present, but north garage door overlaps the north window rhythm, west elevation is generic 3x2, and five fanlight firehouse windows are absent. Features: two engaged columns, entablature slab, belt bands, quoin blocks, steps and SE chimney present; broken-arch pediment/cartouche, quatrefoil tracery and Ionic detail absent, lettering omitted (acceptable). Materials: pale-yellow stucco + limestone trim + asphalt roof well judged. Footprint: 536 m2 rectangle at Evans/Eighth plausibly merges main+firehouse; identity unproven (score 26.5, 13.5 m).

## Regression / detail check
Regression/detail: stage-3 columns/bands/quoins add documented identity without irregularizing windows; window sizes regular. Silhouette defect is the unbroken hip and oversized quoin pillars at corners; no signage/statue issue. Fix first: split massing into main hip + flat connector + firehouse within the footprint and move garage clear of windows.

## Independent re-judge RJ2 (stage-5; did not sculpt or fix)

Evidence basis: README evidence (NC HPO nomination CR0845 Section 7, NPS not digitized, no photos), sculpt.py inspection, footprint exactly 25.1x21.3 m rectangle in sculpt frame, candidate.gltf identical to rounds/stage-5.gltf, render via pipeline/render_gltf_png.py. Scores: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.5/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Identity/footprint remain unproven -- score 26.5 (<34), 13.5 m, 536 m2 merged rectangle plausibly covering main block plus firehouse -- and the articulated volumes' proportions (incl. flat firehouse cap/parapet) are invented inside that rectangle, so a better-looking split does not verify the match.
footprintProblem: too-big

Critique: Stage-5 fix verified: single hip split into east main block with low hip, recessed flat-roof connector, separate two-story west firehouse, one-story south addition, all inside the footprint; garage centred on firehouse north clear of windows with five arched fanlight windows above; bands/quoins confined to main block and slimmed; chimney at firehouse SE corner. Massing now legible in render. Openings: east five-bay with wide upper banks, north/south three bays, fanlights present; west/connector/south rhythms generic, centre lower east bays blank. Features: engaged columns, entablature, belt courses, quoins, steps; broken-arch pediment/cartouche, quatrefoil tracery, Ionic detail and lettering absent. Materials: pale-yellow stucco, limestone trim, dark asphalt roof well judged. Footprint: merged/oversize and identity-held as above.
Regression check: No regression vs stage-3 -- splitting massing, clearing garage from window rhythm and slimming quoins improve documented articulation without irregularizing windows; fanlights are documented, flat firehouse cap is the one inferred silhouette element to verify. No signage modelled (lettering omission acceptable).
