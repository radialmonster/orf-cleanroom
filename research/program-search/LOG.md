## Log, in order (UTC, 22 to 23 December 2026)

Some times typed in the first run between 19:52 and 20:43 ran up to about 45 minutes ahead. The order is right. The full log is in the archive.

**First run**
- 19:01 Files downloaded, checksums matched.
- 19:03 "recalled: sign plus two low bits, carried values, left / up / up-left gradient predictor." Not used to seed a candidate.
- 19:05–19:12 Unpacked. Search space and scoring fixed before the first run.
- 19:17–20:40 Tree search versions 1 to 5. Each cheated or bloated; each fix was logged and rerun.
- 21:00–21:12 Table stage versions 6 and 7; version 7 failed its control.
- 21:36 Rows stage: `P = W`, 1.3478.
- 21:38–21:02 Expression searches. A carried value is needed.
- 21:17–21:58 Carried-value stages; three cheats fixed; shift form 3.566.
- 22:14–22:16 Wrap stage finds the carried-value rule, 3.267.
- 22:14–22:46 Prediction searches; tree converges at 5.548.
- 22:52 Full decode fails. First report.

**Continuation**
- 23:39 Request to continue received; disclosure logged.
- 23:42 Residual correlations measured.
- 23:45 Stage J fixed; full wrap stage started.
- 23:47 P1010010 and 012 dropped from the flat-field score (they are not flat).
- 23:53 Table reaches the noise floor; it equals the stage I tree.
- 23:50 Failures traced to large opposite differences; stage K fixed.
- 00:11 Stage K finds the `> 32` branch.
- 00:20 All 14 files decode; variant check.
- 00:20–00:59 Stage L fixed and run, with two speed changes.
- 01:02 Stage L finds the same rule; control passes.
- 01:16 Machine restarted and killed the end-to-end run. Restarted from the raw files at 01:17.
- 02:57 End-to-end run finished with identical hashes.

