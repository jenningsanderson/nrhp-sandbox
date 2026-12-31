---
nrhp_ref: '79000419'
name: Andre Building
state: arizona
county: maricopa
city: Tempe
address: 401--403 S. Mill Ave.
gers_id: e844c9d4-50af-46cd-a574-72699e7ed1d1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9395873
lat: 33.42616531
eave_height_m: 9
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000419
sculpt: sculpt.py
anchor:
  lon: -111.9395873
  lat: 33.42616531
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000001cc0119326fc5bc09b49e53796b6404087e9318026fc5bc093dedc0484b64040f583ba4821fc5bc0ab20ab0084b64040a2855f4521fc5bc0149d1b8986b640401f7931de20fc5bc0d3db9f8b86b640406656a5e320fc5bc0137d3eca88b64040d725f44421fc5bc0ba79f4d088b640409664784721fc5bc0a2934a1d89b64040fab31f2922fc5bc08a517c2189b64040dd55592522fc5bc06028bbf48ab640405447d80121fc5bc0b32616f88ab64040960854ff20fc5bc0ca62ac808cb640408a88ac7f21fc5bc047e0b4858cb640406c41ef8d21fc5bc0abe16c848fb6404078befad321fc5bc051de228b8fb64040606523c621fc5bc0a3128da493b640401252126d22fc5bc0a3128da493b640409bed653623fc5bc084b12a6794b64040b84b2c3a23fc5bc0ad86c43d96b640401cc0119326fc5bc09b49e53796b64040
  bbox:
  - -111.9398544
  - 33.4259034
  - -111.9395061
  - 33.42646
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000419 — Andre Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: two-story brick commercial 75x60ft, west facade 3 bays, cast-iron columns/transomed storefronts, segmental-arch windows (outer bays 2 each, centre 4 between pilasters), terne cornice, parapet central corbelled pediment; north facade similar 3 bays. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `e844c9d4-50af-46cd-a574-72699e7ed1d1` v1, score 90.0, dist 0.0 m,
area 1682.0 m², sources OpenStreetMap, USGS Lidar. score90 point-in but footprint 1682m2 merged row vs documented 418m2; merged-shrink to 22.9x18.3m at west frontage, identity_held.
Anchor = footprint ring vertex-mean (-111.93958730, 33.42616531), never the NRHP
point (-111.93962513699995, 33.426122890000045). Held/identity flags: identity_held merged footprint; documented-dims shrink flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 9 m / total 10.2 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): centre bay 4 upper windows (outer bays paired), party-wall windows removed, pilasters and stepped corbelled pediment. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 79000419 Andre Building

Scores: 3.5/3.0/3.0/3.5/3.0 = 3.20
Verdict: HELD
Largest discrepancy: centre bay has 2 upper windows not documented 4 between pilasters, within merged-row shrink
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 2-storey brick 75x60ft, west 3 bays, cast-iron storefronts, segmental-arch windows outer 2/centre 4, terne cornice, corbelled central pediment; north similar. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: documented-dims block at west frontage, parapet/pediment slab present but pediment reads as roof patch.
- Openings: 3 storefronts and paired upper windows regular; centre-bay count wrong, south/east party elevations given invented arched rhythm.
- Features: thin cast-iron columns, canopy slab, bands; pilasters/corbelling absent.
- Materials: brick TEXTURE correct; flat roof grey behind parapet.
- Footprint: 1682m2 merged row shrunk to documented 418m2, identity_held, capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: merged-row footprint shrink; storefront/cornice/pediment detail weak on modelled frontage
footprintProblem: merged

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Centre bay now has documented 4 upper windows between pilasters with paired outer bays (opposite render), party-wall windows removed, stepped corbelled pediment added. Brick palette correct; cast-iron storefront rhythm and terne cornice remain simplified panels/bands.

Regression/detail check: No regression vs stage 3: bbox unchanged, sparser party walls are a correction, opening rhythm regular; merged identity cap holds footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
