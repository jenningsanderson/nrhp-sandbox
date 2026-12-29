# JUDGE 02000048 Montana State Arsenal, Armory and Drill Hall — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3, features 3.5, materials 3.5, footprintFit 3, mean 3.3
- Largest discrepancy: 7-bay Art Moderne front and east flank rhythm unreadable in iteration-3 (one door, fragmentary bands); stepped/asymmetric footprint front vs symmetric facade; vault extent inferred.
- Judge fix: Stage 4: front bay-division pilaster strips, extra east-flank window bays (within documented counts), east blue/parapet bands continued. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 4, materials 3.5, footprintFit 3, mean 3.5
- Verdict: PASS
- Reason: FootprintFit=3.0 (assumptive match, front asymmetry labelled), no category <3, mean 3.5. Borderline pass.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
