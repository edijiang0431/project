# Supplied Streamlit deployment evidence — inspected December 4, 2026

Original owner-supplied [log](streamlit-log-original.txt) and [configuration capture](configuration-original.png) are preserved byte-identically. Original filenames,byte sizes,SHA-256 hashes and comparison details are in [inspection.json](inspection.json). No credentials or unrelated sensitive content was found; no redaction was needed.

The log header identifies project-c2b8ykvnwmkqm8o59iqymy.streamlit.app and explicitly labels UTC. Line4 records repository project,branch feature/mvp-change-requests,entrypoint prof-build-M2/streamlit_app.py at05:32:50UTC December4 (=21:32:50PST December3). The supplied capture shows owner edijiang0431 and the matching repository/branch/entrypoint. It is undated and lacks the publicURL; the log supplies that association.

Line210 is exactly:

```text
RemitRight LA runtime commit: 7dbb3432b7faeff3dd6fd1c89057fd39c1e3a491
```

That line has no timestamp. It follows the05:33:08.564UTC serverstart and precedes the17:54:09.412UTC widgetwarning onDecember4; no exact emissiontime is assigned. No later startup,pull,differentruntimeSHA or deployment entry appears in the supplied240lines. The warning's stack is a session-state/default-value warning,not proof of a crash/deployment. The export filename carries2026-12-04T19:36:45.424Z (=11:36:45.424PST),not a servereventtimestamp or assurance of continuous logcoverage. No state after that export is established.

This closes the previous lack of attributable recordedSHA/watched-source evidence **for the provided context**. It does not establish an indefinitely current deployment,an exact screenshot time,the exacthostPythonpatch or byte-for-byte hostfilesystem/environment inventory. Do not infer a later state from a branch tip. No app/server/settings action was used to obtain evidence in this task.

Git comparison to recorded7dbb343: runtimecode,data,dependency manifests,cases and original-source verification helpers match. The only prof-build-M2 differences are three tests with five authorized explicitUTF8read arguments. They alter neither assertions nor runtime. Documentation/assets/video additions remain separately identifiable; demo bytes are unchanged from the supplied original. Log182confirms uv-sync used prof-build-M2/uv.lock; package/runtime details are supplementary,not a cross-platform binary-environment identity claim. No tests or expensive numerical verification were repeated.


The original log retains seven provider-generated trailing-whitespace lines. The scoped .gitattributes marks this file -text to preserve its exact bytes across checkouts; no evidence normalization/redaction was performed. Document-format diff checks exclude only that immutable raw input.
