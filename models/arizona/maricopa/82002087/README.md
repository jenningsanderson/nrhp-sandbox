---
nrhp_ref: '82002087'
name: Garcia School
state: arizona
county: maricopa
city: Wickenburg
address: Yavapai St. and US 89
gers_id: 4dc2fbe7-6649-444f-b1bc-392806fbbe62
overture_version: 2
status: held
held_reason: identity_held reassignment flagged
lon: -112.7322172
lat: 33.97097957
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002087
sculpt: sculpt.py
anchor:
  lon: -112.7322172
  lat: 33.97097957
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003607639fdb2e5cc03f5d386b4bfc40409b6a7759dd2e5cc0925b936e4bfc40402f2a4e5add2e5cc0751a0ef049fc40402409675cdd2e5cc0177a692f47fc4040b3afe18edc2e5cc094f7713447fc40408a05bea2db2e5cc0c47b0e2c47fc40403607639fdb2e5cc03f5d386b4bfc4040
  bbox:
  - -112.7322608
  - 33.970922
  - -112.7321547
  - 33.971052
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held reassignment flagged
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002087 — Garcia School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: one-story brick single-room school, hip roof ridge N-S wood shakes, south ventilator pyramidal cap, south central double door + transom flanked windows, hip portico posts/4-riser stair, 2/2 windows segmental rowlock arches, string course, 4 windows E/W (west one converted door), no north penetrations, dark red masonry white woodwork, stone foundation. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `4dc2fbe7-6649-444f-b1bc-392806fbbe62` v2, score 25.0, dist 153.0 m,
area 138.9 m², sources OpenStreetMap, Microsoft ML Buildings. exact-name Garcia School candidate 153m from NRHP point score25 - reassignment by name+single-room size convergence, nearest unnamed rejected, identity_held.
Anchor = footprint ring vertex-mean (-112.73221720, 33.97097957), never the NRHP
point (-112.73261383699997, 33.97240398100007). Held/identity flags: identity_held reassignment flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 82002087 Garcia School

Scores: 4.0/4.0/3.5/3.5/3.0 = 3.60
Verdict: PASS
Largest discrepancy: reassigned exact-name footprint 153m from NRHP point caps footprint; portico hip and dark door vs flat portico/white door in photo
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 1-storey brick single-room school, hip roof N-S ridge, south ventilator pyramidal cap, south double door/transom flanked windows, hip portico, 4 windows E/W (west converted door), no north penetrations, dark red masonry/white woodwork. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: single-room hip block, south portico and ventilator correct in both renders; small red roof shard on front slope.
- Openings: south flankers, 4 east, 3 west + converted west door, blank north exactly as documented; regular arched panels.
- Features: portico posts/stair, string course, ventilator cap; louvered ventilator/white trim simplified, door dark accent.
- Materials: dark red brick TEXTURE + dark shake roof correct, white woodwork only as trim bands.
- Footprint: exact-name reassignment by name/size, nearest rejected, identity_held capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.
