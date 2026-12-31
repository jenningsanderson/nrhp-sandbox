---
nrhp_ref: '78000553'
name: Petersen, Niels, House
state: arizona
county: maricopa
city: Tempe
address: Southern Ave. and Priest St.
gers_id: a5779a79-cfdf-4ab5-9998-3fd7da65e019
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.961878
lat: 33.39345133
eave_height_m: 7.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000553
sculpt: sculpt.py
anchor:
  lon: -111.961878
  lat: 33.39345133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b03c484f91fd5bc012876c205db24040b03c484f91fd5bc03108ac1c5ab24040643bdf4f8dfd5bc03108ac1c5ab24040643bdf4f8dfd5bc0b24ae9995eb240405d16139b8ffd5bc0b24ae9995eb240405d16139b8ffd5bc012876c205db24040b03c484f91fd5bc012876c205db24040
  bbox:
  - -111.961994
  - 33.393375
  - -111.96175
  - 33.393512
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000553 — Petersen, Niels, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: two-story Queen Anne brick/frame house facing east, 1-story rear (west) kitchen wing, east+west porches, south bay windows, two small east balconies, high complex attic, concrete front porch with tapered square columns/denticulated cornice, 12ft/10ft ceilings. Photos PDF first pages are interior door (exterior not in first pages); form from Section 7, inference flagged. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `a5779a79-cfdf-4ab5-9998-3fd7da65e019` v3, score 56.6, dist 0.4 m,
area 295.4 m², sources OpenStreetMap, Microsoft ML Buildings. score56.6 dist0.4 name Petersen House Museum margin51.8.
Anchor = footprint ring vertex-mean (-111.96187800, 33.39345133), never the NRHP
point (-111.96174536399997, 33.393438615000036). Held/identity flags: exterior photo not viewed in first pages; Section 7 form, inference flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 7.5 m / total 11.5 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): east porch opened, balconies post-supported with rails, open west porch added inside the footprint bbox. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 78000553 Petersen, Niels, House

Scores: 3.5/3.0/2.5/3.0/4.0 = 3.20
Verdict: HELD
Largest discrepancy: east porch is an enclosed solid block and balconies are unsupported slabs; west porch missing
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 only for exterior (photos first pages interior door): 2-storey Queen Anne brick/frame, rear kitchen wing, east+west porches, south bays, two east balconies, complex attic. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: main hip block, rear 1-storey wing and south bay present; attic/roof far simpler than documented complex form.
- Openings: regular panels all elevations, sparse secondary detail; bay windows not canted/glazed as bays.
- Features: porch columns/rail slab and balcony slabs present but porch solid, balconies floating, tapered columns/dentils/west porch absent; chimneys seated.
- Materials: single brick TEXTURE loses brick/frame mix.
- Footprint: named match excellent; exterior inference caps features.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.0/3.5/3.0/4.0 = 3.40
Verdict: HELD
Largest discrepancy: brick/frame material distinction and complex attic form not modelled; exterior evidence is Section 7 only
footprintProblem: none

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: East porch opened, balconies now post-supported with rails, open west porch added inside bbox — all visible front/opposite. Queen Anne massing, rear kitchen wing, south bays and chimney present, but single brick TEXTURE/palette loses frame upper walls and hip roof simplifies attic; some window panels bowtie/irregular.

Regression/detail check: Improvement vs stage 3 with no bbox growth; porch/balcony complexity is evidence-based, not invented. Window regularity remains the detail weakness. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
