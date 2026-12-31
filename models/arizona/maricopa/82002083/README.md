---
nrhp_ref: '82002083'
name: Kenilworth Elementary School
state: arizona
county: maricopa
city: Phoenix
address: 1210 N. 5th Ave.
gers_id: 5ce6df9c-7245-4601-a9ca-a781660dceca
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08102682
lat: 33.46223975
eave_height_m: 11
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002083
sculpt: sculpt.py
anchor:
  lon: -112.08102682
  lat: 33.46223975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002000000091291f822a055cc08899226530bb404079e750862a055cc039f06ab933bb404000016bd52e055cc0573728ab33bb404000016bd52e055cc09297906a33bb404000016bd52e055cc03938222933bb40401d0071572f055cc010b9742733bb40401d0071572f055cc0219a2fe532bb404051a5660f34055cc016623fd532bb404068e7340b34055cc099b624ac32bb40409dda19a636055cc0c83ac1a332bb4040cc5eb69d36055cc0bf2e1e392dbb40407cbaba6331055cc0f5e5bb4a2dbb404093fc885f31055cc0431372ef2bbb4040465f419a31055cc0ae539bee2bbb40405ea10f9631055cc08d1fcfd325bb4040bd8fa33932055cc064a021d225bb4040bd8fa33932055cc08d052a8826bb4040b41ce8a136055cc0168d107926bb4040cc5eb69d36055cc00768114020bb4040daa84e0732055cc07ee02a4f20bb4040daa84e0732055cc09c0d43f520bb4040774b72c02e055cc0960854ff20bb4040774b72c02e055cc019d3026a20bb40400874266d2a055cc0fb8b457820bb4040f03158712a055cc0a07c8b9823bb4040ea5a7b9f2a055cc00cbdb49723bb4040d218ada32a055cc0febad39d27bb4040a98592c929055cc051b92ea127bb40409143c4cd29055cc096c915832cbb4040bbd6dea72a055cc043cbba7f2cbb4040a39410ac2a055cc0f3d94b6430bb404091291f822a055cc08899226530bb4040
  bbox:
  - -112.0814605
  - 33.4619217
  - -112.0806755
  - 33.462516
publishable: false
footprint_problem: complex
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

# 82002083 — Kenilworth Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: 1918-20 Neoclassical school 128x212ft, buff brick/art-stone trim, raised foundation, low hip roof, monumental pedimented Ionic portico 6 columns 35ft, entablature/pediment, recessed bays clustered windows 5 units wide. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `5ce6df9c-7245-4601-a9ca-a781660dceca` v2, score 108.9, dist 0.0 m,
area 3697.1 m², sources OpenStreetMap, Microsoft ML Buildings. score108.9 point-in name Kenilworth School margin100.8; footprint merged rear additions, main block modelled.
Anchor = footprint ring vertex-mean (-112.08102682, 33.46223975), never the NRHP
point (-112.08087297999998, 33.462266413000066). Held/identity flags: rear additions partial flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 11 m / total 14.5 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): portico opened (6 columns/entablature/pediment), clustered 5-unit bay windows, undocumented chimneys removed. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 82002083 Kenilworth Elementary School

Scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: monumental portico is solid block behind 6 columns; clustered 5-unit windows collapsed to wide panels
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: Neoclassical 128x212ft, buff brick/art-stone, low hip, pedimented Ionic portico 6 columns 35ft, recessed bays clustered windows 5 units wide; rear additions in footprint. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: long hip-roof main block and portico projection correct; rear additions omitted.
- Openings: regular tall panels all elevations; cluster subdivision absent, secondary rhythm generic.
- Features: 6 columns, pediment gable, steps, trim band; entablature/Ionic detail simplified, two small chimneys not documented in summary.
- Materials: buff brick TEXTURE correct; hip roof grey.
- Footprint: named match, merged rear additions/main block only, capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: portico still low/small vs monumental 35ft Ionic portico; rear additions in merged footprint unmodelled
footprintProblem: complex

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Portico opened with 6 columns/entablature/pediment, clustered 5-unit bay windows replace wide panels, undocumented chimneys removed. Buff brick/art-stone palette and low hip correct; hip roof dominates and portico scale underplays photo.

Regression/detail check: No regression vs stage 3: same bbox, clustered windows documented, chimney removal a correction; complex/merged rear additions cap footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
