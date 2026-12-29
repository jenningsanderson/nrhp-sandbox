# JUDGE 70000357 Former Montana Executive Mansion — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 2.5, openingsBays 2.5, features 2, materials 2, footprintFit 1, mean 2.0
- Largest discrepancy: Essentially all architectural detail is inferred placeholder massing (only 3-storey/20-room/address in available evidence); candidate footprint already finished as Kluge House 70000358 and 65 m2 cannot be the mansion. Nomination Section 7/photos not read in tranche evidence.
- Judge fix: No stage-4 fix feasible: adding detail would fabricate unsourced architecture. No iteration-4-judge.png created; candidate left at stage 3.
- Final scores (stage 4 where applied): massingRoof 2.5, openingsBays 2.5, features 2, materials 2, footprintFit 1, mean 2.0
- Verdict: HELD
- Reason: FootprintFit=1.0 and every category <3, mean 2.0. Held; needs true-footprint rematch plus nomination text/photos read before any real sculpt.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
