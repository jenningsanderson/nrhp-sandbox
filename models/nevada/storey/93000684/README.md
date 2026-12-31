---
nrhp_ref: 93000684
name: Piper--Beebe House
state: nevada
county: storey
city: Virginia City
address: 2 S. A St.
gers_id: c033e7fa-4e23-4bf1-9a30-87e0470dddf3
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; assumptive match: chosen footprint west across A St, nearest
  defensible <=25m; top candidate was Piper''s Opera House footprint, rejected'
lon: -119.650967825
lat: 39.31099485
eave_height_m: 7.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000684
sculpt: sculpt.py
anchor:
  lon: -119.650967825
  lat: 39.31099485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da9c39daa7e95dc08a75aa7ccfa7434067aa7180aae95dc0e31698bad0a74340d2a2e30fabe95dc0ea831bdfcda743407a354069a8e95dc091e22da1cca74340da9c39daa7e95dc08a75aa7ccfa74340
  bbox:
  - -119.6510658
  - 39.3109323
  - -119.6508699
  - 39.3110574
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; assumptive match: chosen footprint west across A St,
    nearest defensible <=25m; top candidate was Piper''s Opera House footprint, rejected'
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: 0bac3fe3-caab-4311-83b3-87f77c82dec6
  rejudge_agent: da7eafb2-b058-4bc3-8bfe-c4caba2b90d2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000684 — Piper--Beebe House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive reassignment after Opera House footprint rejection; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1876 two-story Italianate shiplap residence, east facing A St small setback, rectangular, two-bay front: square bay window three low-arched 1/1 sash with paired 1/1 above, adjacent front door arched transom recessed paneled vestibule entry canopy brackets single window above, asphalt hipped roof boxed cornice paneled frieze paired brackets, one-story rear shed. Photo 1 viewed (looking west).

## Match decision

Chosen GERS `c033e7fa-4e23-4bf1-9a30-87e0470dddf3` v3, score 30.2, dist 9.8 m,
area 147.5 m², sources OpenStreetMap. REJECTED top candidate c2954d54 Pipers Opera House 795.8m2 score50.1 - that is 97000217, point-in-footprint there; shared-footprint flag resolved by rejection. Rejected d5dfffcc ML fragment SE toward Opera/Courthouse. Chosen c033e7fa 147.5m2 10.1x14.5m dist9.8m west across A St, nearest defensible <=25m assumptive flagged; sister house 88a20162 NW similar size.
Anchor = footprint ring vertex-mean (-119.650967825, 39.31099485), never the NRHP point
(-119.65075677599998, 39.31101142800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.1×14.5 m block on footprint axes
   (u at -107.0°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix round (re-judge pending; front-matter quality unchanged): identity re-checked — 154.1 m2 candidate d5dfffcc is an irregular 8-sided ML fragment abutting Piper's Opera House south edge, east of the A-St house row, while chosen c033e7fa and sister 88a20162 form an aligned pair of rectangular houses west/behind the Opera House as Section 7 states, c033 the southern pair member for 2 S. A St; GERS kept, still assumptive. Bay side verified against Photo 1 (looking west, bay right = north = -u, entry south = +u, as modelled). Bay/canopy and rear shed pulled inside the 10.1x14.5 m footprint (main v -4.65..6.45, bay to v=7.25, rear shed to v=-7.25), pediment hoods, bay cornice/paneled apron, canopy brackets and raised-basement band added. Regression vs stage 3: arched sash remain regular/aligned, low hip + bracket band silhouette unchanged, no chimney/dormer invented.

## Judge reviews

# Judge review — 93000684 Piper--Beebe House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Match is assumptive and unresolved: chosen footprint (147.5 m2, 9.8 m, score 30.2) is third-ranked after rejecting Piper's Opera House, with a similar 154.1 m2 candidate at 9.1 m (score 30.9) not eliminated; model depth/bay placement may belong to the sister house.
footprintProblem: unsure-match

## Assessment
Two-bay Italianate front with square bay (3 arched sash), paired windows above, recessed entry with canopy and white shiplap are present, but bay/entry left-right arrangement and deep rectangular plan are not verified against the single front photo.

## Regression / detail checks
Window regularity: arched sash regular, paired upper bay windows aligned. Silhouette: low hip and bracket band present; no chimney/dormer invented, rear shed plain.

## Fix instructions
Resolve identity first (address/footprint comparison vs 154.1 m2 candidate and sister house), then verify bay side, plan depth and rear shed before re-judging.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared multi-view candidate render vs stage-3, nomination Section 7 and photo sheet (cache-tranche1-2), and sculpt palette/dimensions. Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Identity remains assumptive and unverified: chosen 147.5 m2 footprint is 9.8 m away (score 30.2) after rejecting Piper's Opera House, with a similar sister house adjacent; the stage-5 southern-pair argument is plausible but no address-level proof eliminates the sister, so footprint fit stays below the pass gate despite the model fitting the chosen outline.
footprintProblem: unsure-match

Assessment: Two-story Italianate form with low asphalt hip, boxed/bracketed cornice, square bay right/north in Photo 1 (three low-arched 1/1 sash, paired 1/1 above with pediment hoods, bay cornice and paneled apron), recessed entry left/south with canopy/brackets and single window above, raised-basement band, rear one-story shed and white shiplap all match Section 7/Photo 1. Bay/canopy/rear shed now inside the 10.1x14.5 m outline.
Regression/detail check vs stage-3: arched sash remain regular and aligned on front and sides, low-hip/bracket silhouette unchanged, no chimney/dormer invented; added hoods/apron are photo-evidenced, not unevidenced complexity.
