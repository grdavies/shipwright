# Changelog

## [2.25.0](https://github.com/grdavies/shipwright/compare/v2.24.1...v2.25.0) (2026-12-31)


### Features

* **test:** manage storage for source builds and tests ([#1340](https://github.com/grdavies/shipwright/issues/1340)) ([37701b2](https://github.com/grdavies/shipwright/commit/37701b206bd688f321cc6f714b5a2762171c0be1))


### Bug Fixes

* **packaging:** build wheels from fresh integration and runtime files ([#1342](https://github.com/grdavies/shipwright/issues/1342)) ([c2e7922](https://github.com/grdavies/shipwright/commit/c2e79228fd4750c7d99979e226d3bd17cd4de438))
* **release:** generate configuration before packaging ([#1341](https://github.com/grdavies/shipwright/issues/1341)) ([5ac6ffe](https://github.com/grdavies/shipwright/commit/5ac6ffeb80f4c814370d6636a2f763ed51bd68f0))

## [2.24.1](https://github.com/grdavies/shipwright/compare/v2.24.0...v2.24.1) (2026-12-28)


### Bug Fixes

* **delivery:** verify linked claims and isolate writer execution ([#1337](https://github.com/grdavies/shipwright/issues/1337)) ([31315b7](https://github.com/grdavies/shipwright/commit/31315b75137c9e6e316f63a313f1e3078874e4f6))

## [2.24.0](https://github.com/grdavies/shipwright/compare/v2.23.10...v2.24.0) (2026-12-25)


### Features

* **delivery:** support parent-linked acceptance operations ([#1334](https://github.com/grdavies/shipwright/issues/1334)) ([f6de84a](https://github.com/grdavies/shipwright/commit/f6de84a68164e88ed16f81055c8704c05e98f33d))
* **scanner:** bind reviewed occurrences to an exact outgoing range ([#1332](https://github.com/grdavies/shipwright/issues/1332)) ([8ecfd17](https://github.com/grdavies/shipwright/commit/8ecfd172d34e63c4ef04e2f873338a3d2b598ff2))


### Bug Fixes

* **release:** install the wheel emitted by the current build ([#1335](https://github.com/grdavies/shipwright/issues/1335)) ([504554a](https://github.com/grdavies/shipwright/commit/504554a2b2e969677adac1374e89a80ec3803629))

## [2.23.10](https://github.com/grdavies/shipwright/compare/v2.23.9...v2.23.10) (2026-12-22)


### Bug Fixes

* renew exhausted standalone GitHub planning budgets safely ([#1330](https://github.com/grdavies/shipwright/issues/1330)) ([94b947a](https://github.com/grdavies/shipwright/commit/94b947a04f60969bdf82668d62f785037a57f476))

## [2.23.9](https://github.com/grdavies/shipwright/compare/v2.23.8...v2.23.9) (2026-11-03)


### Bug Fixes

* isolate development fixtures and repair readiness blockers ([#1328](https://github.com/grdavies/shipwright/issues/1328)) ([311ee77](https://github.com/grdavies/shipwright/commit/311ee77c9753e6ab5f654483fef0093833075897))

## [2.23.8](https://github.com/grdavies/shipwright/compare/v2.23.7...v2.23.8) (2026-10-14)


### Bug Fixes

* **codex:** repair packaged hook runtime and native event handling ([#1326](https://github.com/grdavies/shipwright/issues/1326)) ([42156b3](https://github.com/grdavies/shipwright/commit/42156b3a1394440b8686078b0449b0590eb65e7f))

## [2.23.7](https://github.com/grdavies/shipwright/compare/v2.23.6...v2.23.7) (2026-10-10)


### Bug Fixes

* **deliver:** enforce aware timestamp budget boundaries ([#1324](https://github.com/grdavies/shipwright/issues/1324)) ([d89e54d](https://github.com/grdavies/shipwright/commit/d89e54d151ce85fa7e4465e54f05ff1110f69b0e))

## [2.23.6](https://github.com/grdavies/shipwright/compare/v2.23.5...v2.23.6) (2026-10-09)


### Bug Fixes

* **deliver:** preserve runtime task currency and consumer build scope ([#1323](https://github.com/grdavies/shipwright/issues/1323)) ([191c442](https://github.com/grdavies/shipwright/commit/191c442d4a582dd38d1bbcb4b74f660edecab37a))
* **review:** permit authorized scoped repair after P1 refusal ([#1321](https://github.com/grdavies/shipwright/issues/1321)) ([187e373](https://github.com/grdavies/shipwright/commit/187e3734f2468adc59a075e800aa487b0657d747))

## [2.23.5](https://github.com/grdavies/shipwright/compare/v2.23.4...v2.23.5) (2026-10-05)


### Bug Fixes

* **secret-scan:** adopt reviewed exact occurrence filtering ([#1318](https://github.com/grdavies/shipwright/issues/1318)) ([3838729](https://github.com/grdavies/shipwright/commit/3838729ee41fe6320474bb94f571a2f518716b0f))

## [2.23.4](https://github.com/grdavies/shipwright/compare/v2.23.3...v2.23.4) (2026-10-03)


### Bug Fixes

* **planning:** resolve canonical issue-store amendment parents ([#1315](https://github.com/grdavies/shipwright/issues/1315)) ([c34e46c](https://github.com/grdavies/shipwright/commit/c34e46c632b09b512a7905b7ed3000dd7b576243))

## [2.23.3](https://github.com/grdavies/shipwright/compare/v2.23.2...v2.23.3) (2026-10-01)


### Bug Fixes

* **planning:** recover incomplete freezes with retained evidence ([08cad93](https://github.com/grdavies/shipwright/commit/08cad936703395c396521f03430d792b43883b27))

## [2.23.2](https://github.com/grdavies/shipwright/compare/v2.23.1...v2.23.2) (2026-09-27)


### Bug Fixes

* **deliver:** allow cross-turn read-only cursor recovery ([#1305](https://github.com/grdavies/shipwright/issues/1305)) ([feafbae](https://github.com/grdavies/shipwright/commit/feafbae40216f46e08811fadc541102a4f9cfacd))
* **deliver:** execute missing external gates before merge-ready ([#1307](https://github.com/grdavies/shipwright/issues/1307)) ([ef169ac](https://github.com/grdavies/shipwright/commit/ef169acd2e075bc326ff0c0a74959fc5275115dc))

## [2.23.1](https://github.com/grdavies/shipwright/compare/v2.23.0...v2.23.1) (2026-09-24)


### Bug Fixes

* **deliver:** recover consumer post-merge verification ([a6918b1](https://github.com/grdavies/shipwright/commit/a6918b1050e8167241935873db7ff4933be938c9))
* **freeze:** commit without switching occupied worktrees ([#1301](https://github.com/grdavies/shipwright/issues/1301)) ([d487b19](https://github.com/grdavies/shipwright/commit/d487b19b63684f742ad8fb68512fe4cb25fc1b53))
* **gap-check:** bind active-run status to discoverable path ([#1303](https://github.com/grdavies/shipwright/issues/1303)) ([e32d9c8](https://github.com/grdavies/shipwright/commit/e32d9c88a2514e28ae81a5c39aa351e8ee9db6ea))
* **gates:** fail closed when consumer checks lack complete evidence ([#1302](https://github.com/grdavies/shipwright/issues/1302)) ([e4a01ee](https://github.com/grdavies/shipwright/commit/e4a01eeb9cc898f88b500c75497f2a6dba9a93d0))
* **secret-scan:** recognize exact package patch metadata ([#1298](https://github.com/grdavies/shipwright/issues/1298)) ([cc96366](https://github.com/grdavies/shipwright/commit/cc96366e2f99c6cd548ff38aff38c3a1df13d0dc))
* **ship:** bind consumer smoke and status to target repo ([#1304](https://github.com/grdavies/shipwright/issues/1304)) ([cab9568](https://github.com/grdavies/shipwright/commit/cab9568eb85089ee8fb6eb0a4033c7948ac33dcc))

## [2.23.0](https://github.com/grdavies/shipwright/compare/v2.22.0...v2.23.0) (2026-09-21)


### Features

* **dispatch:** consumer runtime roots and Codex reasoning effort ([#1297](https://github.com/grdavies/shipwright/issues/1297)) ([09f4aaf](https://github.com/grdavies/shipwright/commit/09f4aaf3cf0b6a4e7af22079450e44cfc75a8a37))
* **prd-366:** linear markdown equiv 222 ([#1295](https://github.com/grdavies/shipwright/issues/1295)) ([9280e8a](https://github.com/grdavies/shipwright/commit/9280e8a3cc86ed7c9d76641235f7b7c1bc91b220))

## [2.22.0](https://github.com/grdavies/shipwright/compare/v2.21.0...v2.22.0) (2026-09-20)


### Features

* **prd-363:** linear markdown equiv 221 ([#1269](https://github.com/grdavies/shipwright/issues/1269)) ([9ec088f](https://github.com/grdavies/shipwright/commit/9ec088f4edbad56b0a6c53a97f5107c3451992ce))
* **prd-364:** spec rigor punct wrap ([#1277](https://github.com/grdavies/shipwright/issues/1277)) ([a96027c](https://github.com/grdavies/shipwright/commit/a96027ce0b5c4ee28a8dde6e9d3fb3a8981bdd4f))
* **prd-365:** doc review synth order ([#1283](https://github.com/grdavies/shipwright/issues/1283)) ([ceaa369](https://github.com/grdavies/shipwright/commit/ceaa369572332efc3028590701d204380f5da312))

## [2.21.0](https://github.com/grdavies/shipwright/compare/v2.20.0...v2.21.0) (2026-09-19)


### Features

* **prd-359:** linear public markdown remaining ([#1239](https://github.com/grdavies/shipwright/issues/1239)) ([326f6df](https://github.com/grdavies/shipwright/commit/326f6df16c970f6d2c735fb5aa861011ff4814c8))
* **prd-360:** doc review linear remaining ([#1244](https://github.com/grdavies/shipwright/issues/1244)) ([53c7ab3](https://github.com/grdavies/shipwright/commit/53c7ab35b49fbf10565323deabe0978374071415))
* **prd-361:** spec rigor reviewed literal ([#1248](https://github.com/grdavies/shipwright/issues/1248)) ([1cac439](https://github.com/grdavies/shipwright/commit/1cac43969e8c8c567d33cb4ee7575b6b86edf1ce))
* **prd-362:** self host closeout hygiene ([#1259](https://github.com/grdavies/shipwright/issues/1259)) ([ec8d102](https://github.com/grdavies/shipwright/commit/ec8d1020f5e6a2c0ed966d218fb2f627d6727e15))

## [2.20.0](https://github.com/grdavies/shipwright/compare/v2.19.0...v2.20.0) (2026-09-17)


### Features

* **prd-358:** linear issue store fidelity ([#1232](https://github.com/grdavies/shipwright/issues/1232)) ([ea8fb99](https://github.com/grdavies/shipwright/commit/ea8fb990a37b0d4e327f8c04c9950ae85f2a4e63))

## [2.19.0](https://github.com/grdavies/shipwright/compare/v2.18.0...v2.19.0) (2026-09-16)


### Features

* **prd-357:** linear issue-store production readiness ([#1217](https://github.com/grdavies/shipwright/issues/1217)) ([16db721](https://github.com/grdavies/shipwright/commit/16db721a74978d38754aeda7f1ecc57cbac66aca))

## [2.18.0](https://github.com/grdavies/shipwright/compare/v2.17.1...v2.18.0) (2026-09-15)


### Features

* **prd-356:** packaged provider conformance root ([#1209](https://github.com/grdavies/shipwright/issues/1209)) ([1e7b7d3](https://github.com/grdavies/shipwright/commit/1e7b7d3d734bece9fe3d69e747ad279a0c449c58))

## [2.17.1](https://github.com/grdavies/shipwright/compare/v2.17.0...v2.17.1) (2026-09-15)


### Bug Fixes

* **planning:** resolve Linear live evidence outside consumer repos ([#1203](https://github.com/grdavies/shipwright/issues/1203)) ([17f5397](https://github.com/grdavies/shipwright/commit/17f53975cc0b8216d1020258baa2caceb9e262b6))
* **prd-0:** macos keychain reader ([#1201](https://github.com/grdavies/shipwright/issues/1201)) ([55b2ac3](https://github.com/grdavies/shipwright/commit/55b2ac3c0688f039e70a8f16e9460955baab1362))

## [2.17.0](https://github.com/grdavies/shipwright/compare/v2.16.2...v2.17.0) (2026-09-14)


### Features

* **codex:** enable the plugin from shipwright init ([#1198](https://github.com/grdavies/shipwright/issues/1198)) ([fa8c388](https://github.com/grdavies/shipwright/commit/fa8c388c4147912b3a809160e90bb22622bb3920))

## [2.16.2](https://github.com/grdavies/shipwright/compare/v2.16.1...v2.16.2) (2026-09-14)


### Bug Fixes

* **init:** resolve packaged config schema outside consumer repos ([#1196](https://github.com/grdavies/shipwright/issues/1196)) ([18316a2](https://github.com/grdavies/shipwright/commit/18316a2b02d326c934bca947cbf487bd79a3b6fe))

## [2.16.1](https://github.com/grdavies/shipwright/compare/v2.16.0...v2.16.1) (2026-09-14)


### Bug Fixes

* **planning:** reassemble chunked doc-review issue bodies ([#1194](https://github.com/grdavies/shipwright/issues/1194)) ([fcba399](https://github.com/grdavies/shipwright/commit/fcba399b01218989e0b58c9c8096ebca67bc882b))

## [2.16.0](https://github.com/grdavies/shipwright/compare/v2.15.0...v2.16.0) (2026-09-14)


### Features

* **prd-352:** reliable host switching ([#1192](https://github.com/grdavies/shipwright/issues/1192)) ([ea0b236](https://github.com/grdavies/shipwright/commit/ea0b23610964f68d218e8af47a6100268bfad7a5))

## [2.15.0](https://github.com/grdavies/shipwright/compare/v2.14.0...v2.15.0) (2026-09-14)


### Features

* **portability:** platform portability packaging and conformance (prd 352) ([#1183](https://github.com/grdavies/shipwright/issues/1183)) ([c8b0c6c](https://github.com/grdavies/shipwright/commit/c8b0c6c69ffabd5852f6dcecbb6a46f9fcd66d35))

## [2.14.0](https://github.com/grdavies/shipwright/compare/v2.13.0...v2.14.0) (2026-09-13)


### Features

* **attribution:** model attribution stack (prd 351) ([#1175](https://github.com/grdavies/shipwright/issues/1175)) ([1b2673f](https://github.com/grdavies/shipwright/commit/1b2673f658facfa5db9f5d71c496031dfbc2ddb1))
* **capture:** impl capture and gaps stack (prd 350) ([#1174](https://github.com/grdavies/shipwright/issues/1174)) ([dbb4091](https://github.com/grdavies/shipwright/commit/dbb4091a89c77149b3a0f002360f6061452bc19e))
* **portability:** platform portability stack (prd 349) ([#1173](https://github.com/grdavies/shipwright/issues/1173)) ([d112745](https://github.com/grdavies/shipwright/commit/d112745075b952d0206173dcc008a3c754011bf6))

## [2.13.0](https://github.com/grdavies/shipwright/compare/v2.12.0...v2.13.0) (2026-09-13)


### Features

* **prd-347:** init step authority single source ([#1160](https://github.com/grdavies/shipwright/issues/1160)) ([fea5036](https://github.com/grdavies/shipwright/commit/fea5036ea43deda32775b3dc6b0e91f1d59cc049))

## [2.12.0](https://github.com/grdavies/shipwright/compare/v2.11.2...v2.12.0) (2026-09-12)


### Features

* **prd-348:** deliver pipeline ops ([#1157](https://github.com/grdavies/shipwright/issues/1157)) ([09240d3](https://github.com/grdavies/shipwright/commit/09240d30b8d6649842c06c067980e018a86418ca))

## [2.11.2](https://github.com/grdavies/shipwright/compare/v2.11.1...v2.11.2) (2026-09-12)


### Bug Fixes

* **packaging:** single-source version from version.txt + PEP517 bundle sync ([#1150](https://github.com/grdavies/shipwright/issues/1150)) ([b864d77](https://github.com/grdavies/shipwright/commit/b864d7782c193cc4624d09945cf9f4e58a9265fe))

## [2.11.1](https://github.com/grdavies/shipwright/compare/v2.11.0...v2.11.1) (2026-09-12)


### Bug Fixes

* **planning:** recover absorbs from frontmatter-extra for closeout ([#1148](https://github.com/grdavies/shipwright/issues/1148)) ([b8ae3da](https://github.com/grdavies/shipwright/commit/b8ae3da9090ba0b1f7d1b6225decfa91a4ed2a4f))

## [2.11.0](https://github.com/grdavies/shipwright/compare/v2.10.0...v2.11.0) (2026-09-12)


### Features

* **prd-338:** distribution adopter portability docs surface ([#1127](https://github.com/grdavies/shipwright/issues/1127)) ([8dd64dd](https://github.com/grdavies/shipwright/commit/8dd64ddb6f37ec10b1421dd097a24f1ec58e392b))
* **prd-339:** planning store correctness provider expansion ([#1147](https://github.com/grdavies/shipwright/issues/1147)) ([1f00949](https://github.com/grdavies/shipwright/commit/1f0094965acbfd8df87d37da00534c6ced3c7fad))
* **prd-343:** golden manifest automation ([#1131](https://github.com/grdavies/shipwright/issues/1131)) ([d14472e](https://github.com/grdavies/shipwright/commit/d14472ed9626482ffa0338b24c8789988105e7a5))
* **prd-344:** issue store projection performance ([#1135](https://github.com/grdavies/shipwright/issues/1135)) ([9885f3b](https://github.com/grdavies/shipwright/commit/9885f3b841fdf0b9259a80644a12fd326fb22baa))
* **prd-345:** shipwright distribution onboarding ([#1142](https://github.com/grdavies/shipwright/issues/1142)) ([75a1a62](https://github.com/grdavies/shipwright/commit/75a1a62759892401212e096214419305870302f3))


### Bug Fixes

* **install:** handle PEP 668 and correct installation docs ([#1143](https://github.com/grdavies/shipwright/issues/1143)) ([0e68902](https://github.com/grdavies/shipwright/commit/0e689024f2ffec715321f24b0d80e577eac360d3))
* **install:** revert package name to 'shipwright' and use version placeholders ([#1144](https://github.com/grdavies/shipwright/issues/1144)) ([1503ce2](https://github.com/grdavies/shipwright/commit/1503ce2286707b26625fcd5390fad73f4dbe5af3))

## [2.10.0](https://github.com/grdavies/shipwright/compare/v2.9.0...v2.10.0) (2026-09-04)


### Features

* **prd-337:** workflow runtime autonomy lifecycle ([#1100](https://github.com/grdavies/shipwright/issues/1100)) ([a98156c](https://github.com/grdavies/shipwright/commit/a98156c5024aeeeb73914eacd4435ca9ea88fd36))
* spec-kit learnings (PRD 342) ([#1114](https://github.com/grdavies/shipwright/issues/1114)) ([dc166a2](https://github.com/grdavies/shipwright/commit/dc166a2b203c6c4b18df52b9b04a7c438f29d010))


### Bug Fixes

* **planning:** disambiguate doctor catalog and broker store privacy ([#1085](https://github.com/grdavies/shipwright/issues/1085)) ([26800c4](https://github.com/grdavies/shipwright/commit/26800c42bec82f80b3237ce5ef50fd161dff3818))

## [2.9.0](https://github.com/grdavies/shipwright/compare/v2.8.2...v2.9.0) (2026-08-30)


### Features

* **prd-341:** issue store doc review transport ([#1084](https://github.com/grdavies/shipwright/issues/1084)) ([5f4180d](https://github.com/grdavies/shipwright/commit/5f4180ddefa76831f155d5181f593a6098ab9811))


### Bug Fixes

* **planning:** bootstrap issue-store doc review transport ([#1070](https://github.com/grdavies/shipwright/issues/1070)) ([5240c91](https://github.com/grdavies/shipwright/commit/5240c91cc1f9cbdad576859fd4530956e9dc3841))

## [2.8.2](https://github.com/grdavies/shipwright/compare/v2.8.1...v2.8.2) (2026-08-28)


### Bug Fixes

* **doc:** preserve one-stage handoff boundaries ([#1069](https://github.com/grdavies/shipwright/issues/1069)) ([72ba0d3](https://github.com/grdavies/shipwright/commit/72ba0d37c26d9d3ceb70bdc8848d094ae664635d))
* **planning:** bound doctor issue-store searches ([#1067](https://github.com/grdavies/shipwright/issues/1067)) ([4c13c61](https://github.com/grdavies/shipwright/commit/4c13c61904c1a8167ed7979014863589646b7123))

## [2.8.1](https://github.com/grdavies/shipwright/compare/v2.8.0...v2.8.1) (2026-08-28)


### Bug Fixes

* **install:** refuse symlink-escaped plugin scripts roots ([#1065](https://github.com/grdavies/shipwright/issues/1065)) ([30b96b7](https://github.com/grdavies/shipwright/commit/30b96b7c8f1ccedcfdfaedaac9c9039c99ea39cf))

## [2.8.0](https://github.com/grdavies/shipwright/compare/v2.7.0...v2.8.0) (2026-08-28)


### Features

* **prd-332:** project intelligence triage and capability promotion ([#1051](https://github.com/grdavies/shipwright/issues/1051)) ([a8b5d8b](https://github.com/grdavies/shipwright/commit/a8b5d8bff028833fde25e6031f847fd4ac82ee7e))
* **prd-333:** eval corpus handoff and platform providers ([#1064](https://github.com/grdavies/shipwright/issues/1064)) ([615b111](https://github.com/grdavies/shipwright/commit/615b111256567a78d23175ec142d618e6b105c78))

## [2.7.0](https://github.com/grdavies/shipwright/compare/v2.6.0...v2.7.0) (2026-08-26)


### Features

* **prd-330:** truth hygiene and project doctrine ([#1024](https://github.com/grdavies/shipwright/issues/1024)) ([21feb77](https://github.com/grdavies/shipwright/commit/21feb77b0e4689a58369767f85a90d41d4fc3e4d))
* **prd-331:** sw explore first release ([#1039](https://github.com/grdavies/shipwright/issues/1039)) ([4546853](https://github.com/grdavies/shipwright/commit/45468534a505a9ba4b40df0fc112cc242e0d4002))

## [2.6.0](https://github.com/grdavies/shipwright/compare/v2.5.0...v2.6.0) (2026-08-25)


### Features

* **prd-328:** finalize teardown checkpoint hygiene ([#1007](https://github.com/grdavies/shipwright/issues/1007)) ([51fb466](https://github.com/grdavies/shipwright/commit/51fb46674bd7bc1f8a34658de7a5db9877aab5fb))
* **prd-329:** release effective config auto regen ([#1012](https://github.com/grdavies/shipwright/issues/1012)) ([20e9f18](https://github.com/grdavies/shipwright/commit/20e9f18beabc26714ba2e7ec4805441b206ebe8c))


### Bug Fixes

* **release:** stop release-dist-regen generatedAt commit storm ([#1013](https://github.com/grdavies/shipwright/issues/1013)) ([904143f](https://github.com/grdavies/shipwright/commit/904143fddf1631d81223ce3878491c3a68adcf8c))

## [2.5.0](https://github.com/grdavies/shipwright/compare/v2.4.0...v2.5.0) (2026-08-24)


### Features

* **prd-326:** workflow quality platform ([#995](https://github.com/grdavies/shipwright/issues/995)) ([da5f809](https://github.com/grdavies/shipwright/commit/da5f8094451daa62e415782c6a8dcaf28ef79cfe))
* **prd-327:** notion planning store provider ([#1003](https://github.com/grdavies/shipwright/issues/1003)) ([e38ed08](https://github.com/grdavies/shipwright/commit/e38ed0897ff08501c3cc42609dfc9c938d0b17e0))

## [2.4.0](https://github.com/grdavies/shipwright/compare/v2.3.0...v2.4.0) (2026-08-23)


### Features

* **prd-279:** execution platform ([#956](https://github.com/grdavies/shipwright/issues/956)) ([d7cb521](https://github.com/grdavies/shipwright/commit/d7cb521adb02038fc19a4bec1ad63d1fee1d4e50))
* **prd-280:** codebase intelligence ([#933](https://github.com/grdavies/shipwright/issues/933)) ([bbdc4ec](https://github.com/grdavies/shipwright/commit/bbdc4ecb07b74351164e2b78a00c66478ea7ffbe))
* **prd-280:** engineering decision layer ([#925](https://github.com/grdavies/shipwright/issues/925)) ([72384b1](https://github.com/grdavies/shipwright/commit/72384b16ffb3c1a4a28d090b8ea55ce66bab130c))
* **prd-280:** measurement and learning ([#939](https://github.com/grdavies/shipwright/issues/939)) ([d187a32](https://github.com/grdavies/shipwright/commit/d187a3243cc693946288a559aa4dbe9d68fb534d))
* **prd-280:** workflow extensions ([#951](https://github.com/grdavies/shipwright/issues/951)) ([0441049](https://github.com/grdavies/shipwright/commit/0441049d3a9e56af9fd08d1c3909112ed6e0cdf2))
* **prd-323:** debug and resilience ([#945](https://github.com/grdavies/shipwright/issues/945)) ([5bcbc90](https://github.com/grdavies/shipwright/commit/5bcbc9080a7aed690af8ad9666d61a69febe8cc6))
* **prd-324:** greenfield init credentials ci ([#970](https://github.com/grdavies/shipwright/issues/970)) ([a81db18](https://github.com/grdavies/shipwright/commit/a81db18b3b31840668c6843d3f2cc84a91583b87))
* **prd-325:** deliver finalize consumer resilience ([#980](https://github.com/grdavies/shipwright/issues/980)) ([b5121b2](https://github.com/grdavies/shipwright/commit/b5121b2b425d7a0114ebb9ac40894a9120b5e56e))


### Bug Fixes

* **planning:** expand short gap-NNN absorbs in closeout ([#952](https://github.com/grdavies/shipwright/issues/952)) ([380cc1d](https://github.com/grdavies/shipwright/commit/380cc1d5a0697bf035a9a8782724110a4b49dd3e))

## [2.3.0](https://github.com/grdavies/shipwright/compare/v2.2.0...v2.3.0) (2026-08-19)


### Features

* **prd-278:** deliver ship closeout hardening ([#908](https://github.com/grdavies/shipwright/issues/908)) ([e870f11](https://github.com/grdavies/shipwright/commit/e870f110122a8c6ce98a9f32b8be8686e5d0828d))
* **prd-279:** per repo memory write binding ([#918](https://github.com/grdavies/shipwright/issues/918)) ([6b8b5bd](https://github.com/grdavies/shipwright/commit/6b8b5bd6ef95be266b8502e8f70479fd8746dee3))

## [2.2.0](https://github.com/grdavies/shipwright/compare/v2.1.0...v2.2.0) (2026-08-18)


### Features

* **prd-271:** graph execution runtime v2 ([#865](https://github.com/grdavies/shipwright/issues/865)) ([1b6f7f2](https://github.com/grdavies/shipwright/commit/1b6f7f2baf612829d4cc7a48305f0ea76aa325f1))
* **prd-272:** workflow intelligence assurance ([#876](https://github.com/grdavies/shipwright/issues/876)) ([ffbbb96](https://github.com/grdavies/shipwright/commit/ffbbb9662065bc661494b304e75ad82720e4061d))
* **prd-273:** reviewer effectiveness calibration ([#884](https://github.com/grdavies/shipwright/issues/884)) ([8c8775a](https://github.com/grdavies/shipwright/commit/8c8775a41b8381a0ba041bf2feb5eb33fddaf3d0))
* **prd-274:** sync build hygiene ([#889](https://github.com/grdavies/shipwright/issues/889)) ([5314c81](https://github.com/grdavies/shipwright/commit/5314c8104e8eb07162f0a24ee0666f3f4a3e961a))
* **prd-275:** planning closeout hygiene ([#894](https://github.com/grdavies/shipwright/issues/894)) ([712578f](https://github.com/grdavies/shipwright/commit/712578f50c8bba8b99a03158a215ab5539f8b5a6))
* **prd-276:** deliver driver resilience ([#899](https://github.com/grdavies/shipwright/issues/899)) ([e86b4a6](https://github.com/grdavies/shipwright/commit/e86b4a67dadc45db24ed5f6416648f1eaf853e4f))
* **prd-277:** provider aware rule storage ([#903](https://github.com/grdavies/shipwright/issues/903)) ([8513d33](https://github.com/grdavies/shipwright/commit/8513d332c53a6296efefa3105d9b69de9f651525))


### Bug Fixes

* **cleanup:** skip invalid run ids in deliver-run enumeration ([#867](https://github.com/grdavies/shipwright/issues/867)) ([600f698](https://github.com/grdavies/shipwright/commit/600f698ab57f07f82f682111cee30bb2034d54e0))

## [2.1.0](https://github.com/grdavies/shipwright/compare/v2.0.0...v2.1.0) (2026-08-15)


### Features

* **prd-269:** graph execution engine ([#842](https://github.com/grdavies/shipwright/issues/842)) ([620432e](https://github.com/grdavies/shipwright/commit/620432ebbf344c182449336ebca8661977fcf584))
* **prd-270:** workflow intelligence platform ([#856](https://github.com/grdavies/shipwright/issues/856)) ([677045e](https://github.com/grdavies/shipwright/commit/677045ef79ad3bd96f86564b7684edb1daff94b2))

## [2.0.0](https://github.com/grdavies/shipwright/compare/v1.12.0...v2.0.0) (2026-08-14)


### ⚠ BREAKING CHANGES

* force a major version bump for the next release-please cut (post-1.12 planning-store / deliver integrity work).

### Features

* freeze ETag retry and absorb-edge preservation (PRD 093) ([#779](https://github.com/grdavies/shipwright/issues/779)) ([dd8ff88](https://github.com/grdavies/shipwright/commit/dd8ff88cf9311e68d7c2e3668770ee5c57dabcb2))
* prd 089 doc-loop tier correctness and repository context identity ([#786](https://github.com/grdavies/shipwright/issues/786)) ([7c98641](https://github.com/grdavies/shipwright/commit/7c9864165ad5fb8f8451a389caed1b6fa532ccf8))
* **prd-90:** prd doc loop concurrency and coordination hardening ([#792](https://github.com/grdavies/shipwright/issues/792)) ([cd160e1](https://github.com/grdavies/shipwright/commit/cd160e1a426a7e99fc1f920f095d0399749d4237))
* **prd-91:** prd planning cache rename and canonical runtime packaging ([#798](https://github.com/grdavies/shipwright/issues/798)) ([4d06551](https://github.com/grdavies/shipwright/commit/4d065519bea9383d40a15698fbd4eb15606915ee))
* **prd-92:** prd graph engineering runtime first program ([#809](https://github.com/grdavies/shipwright/issues/809)) ([4beb08e](https://github.com/grdavies/shipwright/commit/4beb08ea43b2baa2e4f96a6b9d2159b7b020d944))
* **prd-94:** planning-store absorb hybrid integrity, verify no-baseline follow-up, and cleanup ([#819](https://github.com/grdavies/shipwright/issues/819)) ([b6296a2](https://github.com/grdavies/shipwright/commit/b6296a2a1bbeb1d13d04d465b163aefbe8fac6f8))
* **prd-95:** cleanup orphan husks under `.sw-worktrees` ([#827](https://github.com/grdavies/shipwright/issues/827)) ([92efe19](https://github.com/grdavies/shipwright/commit/92efe191700ad21bd5ce79da7acfcf9a390dfb6b))


### Bug Fixes

* **ci:** allow BREAKING releases at any major X.0.0 ([#829](https://github.com/grdavies/shipwright/issues/829)) ([949de38](https://github.com/grdavies/shipwright/commit/949de3816deeb874f5d67c516b7c8762b4ecd31e))
* **hooks:** import scripts from zipapp in guardrail path ([#799](https://github.com/grdavies/shipwright/issues/799)) ([1ae2b81](https://github.com/grdavies/shipwright/commit/1ae2b81b3849bfbe8dc8413869e4a64d09dba65a))
* **planning:** memoize units_with_derived_status for rate-limit relief ([#793](https://github.com/grdavies/shipwright/issues/793)) ([3d5079a](https://github.com/grdavies/shipwright/commit/3d5079a7ca07b5294ba867d4e2a793f2085de6d4))


### Miscellaneous

* bump next release to 2.0.0 ([#821](https://github.com/grdavies/shipwright/issues/821)) ([29d68b7](https://github.com/grdavies/shipwright/commit/29d68b7c323bb22f8bd0be0e85c0d936ea0d22c0))

## [1.12.0](https://github.com/grdavies/shipwright/compare/v1.11.0...v1.12.0) (2026-08-03)


### Features

* **ci:** restore pytest shard wall-clock and green nightly notify (PRD 088) ([#759](https://github.com/grdavies/shipwright/issues/759)) ([e9b9e5e](https://github.com/grdavies/shipwright/commit/e9b9e5eff24ce5895a354597d6e540311b9198c4))
* documentation and operator UX accuracy (PRD 087) ([#774](https://github.com/grdavies/shipwright/issues/774)) ([b5d4060](https://github.com/grdavies/shipwright/commit/b5d40606e683017c77dea9a6d45d10cbf1a2f1d2))
* **prd-086:** provider finalization — memory and planning store adapters ([#765](https://github.com/grdavies/shipwright/issues/765)) ([c254b19](https://github.com/grdavies/shipwright/commit/c254b19349214bda033dd5100a11adebbfaa261f))
* **prd-83:** ci reliability and runner credential resolution ([#725](https://github.com/grdavies/shipwright/issues/725)) ([dcfa874](https://github.com/grdavies/shipwright/commit/dcfa874b41d317dac895e2d4558cf383b3ea4a0e))
* **prd-84:** credential broker and privacy hardening ([#733](https://github.com/grdavies/shipwright/issues/733)) ([7108270](https://github.com/grdavies/shipwright/commit/7108270d4b1b1e7c75da3f55b073e09d061a8f9f))
* **prd-85:** deliver and doc loop orchestration integrity ([#747](https://github.com/grdavies/shipwright/issues/747)) ([35dbeff](https://github.com/grdavies/shipwright/commit/35dbeff21f5edbde56bb1f6b9b65a7a6ac11245a))


### Bug Fixes

* **credentials:** register backend adapters on demand ([#713](https://github.com/grdavies/shipwright/issues/713)) ([51d9a5b](https://github.com/grdavies/shipwright/commit/51d9a5bb6e20f42666b78f0919c2ba208e9637d8))
* **planning:** close-delivery rate-limit + init credential refs ([#748](https://github.com/grdavies/shipwright/issues/748)) ([f6e9cba](https://github.com/grdavies/shipwright/commit/f6e9cba2cf863663c71ad5b5edc95e87135d2af4))

## [1.11.0](https://github.com/grdavies/shipwright/compare/v1.10.0...v1.11.0) (2026-07-29)


### Features

* **prd-79:** host check evidence validity ([#627](https://github.com/grdavies/shipwright/issues/627)) ([25b5636](https://github.com/grdavies/shipwright/commit/25b563663d0ebf79ae5e73479418ec70de125304))
* **prd-80:** credential repository isolation ([#675](https://github.com/grdavies/shipwright/issues/675)) ([7ba37c7](https://github.com/grdavies/shipwright/commit/7ba37c74345637c8a2c29cd9fe7c0d4d7a128396))
* **prd-81:** workflow state machine hardening ([#648](https://github.com/grdavies/shipwright/issues/648)) ([86a60ee](https://github.com/grdavies/shipwright/commit/86a60eed5130d28a974ea83850929386a7a04705))
* **prd-82:** planning authority memory integrity ([#712](https://github.com/grdavies/shipwright/issues/712)) ([9e2786e](https://github.com/grdavies/shipwright/commit/9e2786ec4e4420e2a25c0e60c733c5d8cdf38353))


### Bug Fixes

* **docs:** skip numeric prd metadata in doc_link checks ([#628](https://github.com/grdavies/shipwright/issues/628)) ([a268253](https://github.com/grdavies/shipwright/commit/a2682531befae001dd7db46c26cd1d9c93fe6ae9))

## [1.10.0](https://github.com/grdavies/shipwright/compare/v1.9.0...v1.10.0) (2026-07-23)


### Features

* **prd-71:** pluggable memory adapter framework ([#556](https://github.com/grdavies/shipwright/issues/556)) ([759ff25](https://github.com/grdavies/shipwright/commit/759ff25abd4991e07760887948ba33af01ed0a2b))
* **prd-73:** plugin consumability and deliver hygiene ([#565](https://github.com/grdavies/shipwright/issues/565)) ([dd926a3](https://github.com/grdavies/shipwright/commit/dd926a399f5954aa281cbf2a65879d689f01a014))
* **prd-74:** mempalace memory provider ([#580](https://github.com/grdavies/shipwright/issues/580)) ([8d09776](https://github.com/grdavies/shipwright/commit/8d09776d8af9a62f0ca6570b008a9b6e379d17e3))
* **prd-75:** basic memory provider ([#590](https://github.com/grdavies/shipwright/issues/590)) ([7b558fe](https://github.com/grdavies/shipwright/commit/7b558fe137bad8955a90322959c1b6313ac57caa))
* **prd-76:** obsidian memory provider ([#601](https://github.com/grdavies/shipwright/issues/601)) ([1712851](https://github.com/grdavies/shipwright/commit/17128511fed4680ddf82abd8d9ca3f6863b89481))
* **prd-77:** add compiled truth and timeline to in-repo memory ([#602](https://github.com/grdavies/shipwright/issues/602)) ([a6c116c](https://github.com/grdavies/shipwright/commit/a6c116c72d9c7934c97ed39290100064dfcfa28f))
* **prd-78:** consumer scripts facade placement ([#614](https://github.com/grdavies/shipwright/issues/614)) ([4fcdbf1](https://github.com/grdavies/shipwright/commit/4fcdbf1d7f8fbbdbd98f88bafb801f8641810297))


### Bug Fixes

* **deliver:** mirror orchestratorWorktree when saving from primary ([#603](https://github.com/grdavies/shipwright/issues/603)) ([b41df4f](https://github.com/grdavies/shipwright/commit/b41df4fb969cd82ff283cd77e0d2fedf7895b4fc))
* **memory:** restore hook trust after plugin install for PRD 071 catalog ([#566](https://github.com/grdavies/shipwright/issues/566)) ([edac5c4](https://github.com/grdavies/shipwright/commit/edac5c410c382526b9dacf6dcf510a4af5f71a4c))

## [1.9.0](https://github.com/grdavies/shipwright/compare/v1.8.0...v1.9.0) (2026-07-17)


### Features

* **prd-70:** automated delivery closeout ([#530](https://github.com/grdavies/shipwright/issues/530)) ([962f2bb](https://github.com/grdavies/shipwright/commit/962f2bb0ac0de284f0265d35dc3611285c65468b))
* **prd-72:** post 070 deliver hygiene ([#543](https://github.com/grdavies/shipwright/issues/543)) ([99b7c5d](https://github.com/grdavies/shipwright/commit/99b7c5dcf385aa5b79a681d59e80e100ab1dd6c0))

## [1.8.0](https://github.com/grdavies/shipwright/compare/v1.7.0...v1.8.0) (2026-07-15)


### Features

* **planning-store:** planning store hardening (PRD 057) ([#401](https://github.com/grdavies/shipwright/issues/401)) ([764c35a](https://github.com/grdavies/shipwright/commit/764c35a5c29da13808cc4cae96bafc0c54d67246))
* **prd-56:** deliver wave ([#382](https://github.com/grdavies/shipwright/issues/382)) ([460f2f6](https://github.com/grdavies/shipwright/commit/460f2f63ab9fb2f42d91e7afe92bffe2b8297b10))
* **prd-58:** dispatch loop hardening ([#416](https://github.com/grdavies/shipwright/issues/416)) ([f1fff69](https://github.com/grdavies/shipwright/commit/f1fff697ddfe91cfaffcd54b789bd454b05b599b))
* **prd-59:** deliver loop planning store closure hardening ([#424](https://github.com/grdavies/shipwright/issues/424)) ([3848a01](https://github.com/grdavies/shipwright/commit/3848a01194431ef67390a35d2cdb5dcd0ea937b2))
* **prd-60:** planning store build verify hygiene ([#431](https://github.com/grdavies/shipwright/issues/431)) ([0e8cf7b](https://github.com/grdavies/shipwright/commit/0e8cf7b9b651f7f075b4b2121544b3e6ed5eb3a1))
* **prd-61:** planning store interface architecture ([#439](https://github.com/grdavies/shipwright/issues/439)) ([dca359f](https://github.com/grdavies/shipwright/commit/dca359f174d6161f2b4337327639ad7d63019cef))
* **prd-62:** deliver issue store hardening and loop perf ([#445](https://github.com/grdavies/shipwright/issues/445)) ([dbbe69b](https://github.com/grdavies/shipwright/commit/dbbe69b8880afda0cf7ff5f4e3561616dcf6e2a9))
* **prd-63:** deliver autonomy and finalize hygiene ([#453](https://github.com/grdavies/shipwright/issues/453)) ([0a0cb69](https://github.com/grdavies/shipwright/commit/0a0cb69ed93d8754ece9b9a16cdcfd29350721bd))
* **prd-64:** agentic quality patterns and standards conformance ([#468](https://github.com/grdavies/shipwright/issues/468)) ([83e2ada](https://github.com/grdavies/shipwright/commit/83e2adadb9a193ddfb1a6049815644ec041d8e58))
* **prd-65:** turn independent ship loop and gate evidence ([#483](https://github.com/grdavies/shipwright/issues/483)) ([c3ce86d](https://github.com/grdavies/shipwright/commit/c3ce86ddc86ee59e6e6e8703a930c5e08cedf611))
* **prd-66:** linear planning store provider and operator projection ([#496](https://github.com/grdavies/shipwright/issues/496)) ([5332cb6](https://github.com/grdavies/shipwright/commit/5332cb623fb174d1dfbc61e1919a3609272e9baf))
* **prd-67:** operator surface reliability craft ux ([#503](https://github.com/grdavies/shipwright/issues/503)) ([c8fb0d7](https://github.com/grdavies/shipwright/commit/c8fb0d74e9fdbee274ba5b04773c1b3979a885cc))
* **prd-68:** post 067 dogfood hardening ([#510](https://github.com/grdavies/shipwright/issues/510)) ([1513ad7](https://github.com/grdavies/shipwright/commit/1513ad746b7bc604fd28ed22bda29dc96089e86c))
* **prd-69:** post 068 surface hygiene deliver ergonomics ([#520](https://github.com/grdavies/shipwright/issues/520)) ([5233119](https://github.com/grdavies/shipwright/commit/5233119f6db6088e79b88d0792253d85db97b5b8))


### Bug Fixes

* **ci:** stop main verify-full reds from ship_loop init and test shadows ([#497](https://github.com/grdavies/shipwright/issues/497)) ([#498](https://github.com/grdavies/shipwright/issues/498)) ([aa1c87a](https://github.com/grdavies/shipwright/commit/aa1c87abe600870f66ed72841089f497107cddeb))
* **dispatch:** harden issue-store labels, dispatch-check fallback tier, and model-tier precedence ([#403](https://github.com/grdavies/shipwright/issues/403)) ([b254148](https://github.com/grdavies/shipwright/commit/b2541485d80e4dd3eb9275a0a642ed3955d8958b))
* **planning-store:** resolve tasks unit id for NNN-prd-slug closure ([#446](https://github.com/grdavies/shipwright/issues/446)) ([5bdb1d5](https://github.com/grdavies/shipwright/commit/5bdb1d5ed22864eb99e50be4560ce01a727af2b4))
* **planning:** accept issue-store frozen hash in deliver plan gate ([#417](https://github.com/grdavies/shipwright/issues/417)) ([0c3b5ef](https://github.com/grdavies/shipwright/commit/0c3b5ef4675bd22e4e758a925502b739563e04ab))
* **planning:** call issue_get when resolving --issue references ([#432](https://github.com/grdavies/shipwright/issues/432)) ([f41d684](https://github.com/grdavies/shipwright/commit/f41d684087ecd2d1f322cb3bf07c6e0e893479ce))
* **planning:** issue-store cutover phase fixes and test corpus ([#380](https://github.com/grdavies/shipwright/issues/380)) ([a55ff95](https://github.com/grdavies/shipwright/commit/a55ff9518af9468c938ff89783fa375fe61bfcbb))
* **planning:** post-057 deliver runtime fixes for issue-store and worktrees ([#402](https://github.com/grdavies/shipwright/issues/402)) ([130ce83](https://github.com/grdavies/shipwright/commit/130ce837e20f38e67637c8024e14b70b64d676c8))
* **tasks-generate:** bound last-phase chunk extraction at trailing level-2 headings ([#440](https://github.com/grdavies/shipwright/issues/440)) ([fb6a0e0](https://github.com/grdavies/shipwright/commit/fb6a0e0602fecb947fc6aaaf0e56edee3e039611))


### Documentation

* **prd-059:** append post-merge COMPLETION-LOG entry ([#425](https://github.com/grdavies/shipwright/issues/425)) ([3c13ddb](https://github.com/grdavies/shipwright/commit/3c13ddbe113cd2dcaec06ba95279d512578e5985))

## [1.7.0](https://github.com/grdavies/shipwright/compare/v1.6.0...v1.7.0) (2026-07-05)


### Features

* **048:** gap-lifecycle flip automation and feedback route guard ([#313](https://github.com/grdavies/shipwright/issues/313)) ([bc5a547](https://github.com/grdavies/shipwright/commit/bc5a5479d9c62496ac8c7205439a54c3bf695b5a))
* **049:** operator worktree contract and in-flight cwd guard ([#321](https://github.com/grdavies/shipwright/issues/321)) ([2a5799f](https://github.com/grdavies/shipwright/commit/2a5799f1f5ce1ae65d651d3968ee4ce328e00e0c))
* **build-chain:** prd 038 build-chain source of truth & parity enforcement ([#217](https://github.com/grdavies/shipwright/issues/217)) ([deeaf63](https://github.com/grdavies/shipwright/commit/deeaf63d7d0fea2a70778e5736d04853a3430378))
* **capability-manifest-and-selector:** deliver wave ([#131](https://github.com/grdavies/shipwright/issues/131)) ([a1e8083](https://github.com/grdavies/shipwright/commit/a1e80830edd8260d798d0334ace31fd71c3e4795))
* **deliver-concurrency-and-freeze-safety:** deliver wave ([#105](https://github.com/grdavies/shipwright/issues/105)) ([96ed639](https://github.com/grdavies/shipwright/commit/96ed63903478ac5f59afee1c28f1473ec21cc653))
* **deliver-plan-policy-pilot:** deliver wave ([#143](https://github.com/grdavies/shipwright/issues/143)) ([7711574](https://github.com/grdavies/shipwright/commit/77115741b53bc9506655ac13bb628573763ec726))
* **deliver-terminal-finalization-robustness:** deliver wave ([#164](https://github.com/grdavies/shipwright/issues/164)) ([9896b90](https://github.com/grdavies/shipwright/commit/9896b9037468cf2f4856440aa85f16c679de0014))
* **deliver:** deliver concurrency, cwd safety and terminal robustness (prd 050) ([#328](https://github.com/grdavies/shipwright/issues/328)) ([87eeb08](https://github.com/grdavies/shipwright/commit/87eeb0822a79294f928474390106d4b84e13a1d6))
* **delivery-conductor-concurrency-and-remediation-robustness:** deliver wave ([#195](https://github.com/grdavies/shipwright/issues/195)) ([9164191](https://github.com/grdavies/shipwright/commit/916419166b510c2d27d50642f0df81193585da01))
* **doc-review:** documentation-impact review persona (PRD 020) ([#92](https://github.com/grdavies/shipwright/issues/92)) ([b79569f](https://github.com/grdavies/shipwright/commit/b79569f80a0d7d469134d2ab1ef8680e82847a60))
* **doc-review:** persona selection heading matcher accuracy (PRD 037) ([#222](https://github.com/grdavies/shipwright/issues/222)) ([8c59369](https://github.com/grdavies/shipwright/commit/8c593691a51d1e642e7cac1e25d5ef3fcc5fdbba))
* **generic-repo-portability:** deliver wave ([#87](https://github.com/grdavies/shipwright/issues/87)) ([2b59e48](https://github.com/grdavies/shipwright/commit/2b59e4854665fbbe35104277870adc16275f2d55))
* **git-host-portability-and-workflow-standardization:** deliver wave ([#151](https://github.com/grdavies/shipwright/issues/151)) ([47451bd](https://github.com/grdavies/shipwright/commit/47451bd5bd035aeed218dc476be790ca98812930))
* **issue-backed-planning-store:** deliver PRD 043 issue-backed planning store ([#268](https://github.com/grdavies/shipwright/issues/268)) ([d9cd427](https://github.com/grdavies/shipwright/commit/d9cd4278fff73858f352a043fc494b92b7a05e3e))
* **kernel-classification-and-plan-validation:** deliver wave ([#139](https://github.com/grdavies/shipwright/issues/139)) ([b5edbda](https://github.com/grdavies/shipwright/commit/b5edbda3f638c2101d79d4a2e77f9aa73b9f8a26))
* **loop-quality-gates:** loop quality gates (PRD 039) ([#272](https://github.com/grdavies/shipwright/issues/272)) ([e876a20](https://github.com/grdavies/shipwright/commit/e876a202e87a5b218072d31edad84b5c9a39a782))
* **memory-source-of-truth:** deliver wave ([#116](https://github.com/grdavies/shipwright/issues/116)) ([bfbf07a](https://github.com/grdavies/shipwright/commit/bfbf07a0cd07240a43b69d837dbf5e79dc498a91))
* **memory:** provider-conditional source of truth for decisions (PRD 015) ([#98](https://github.com/grdavies/shipwright/issues/98)) ([ed0c219](https://github.com/grdavies/shipwright/commit/ed0c219cd5593af46400dbe378c33219e31dd8ef))
* model-tier runtime binding (PRD 012) ([#79](https://github.com/grdavies/shipwright/issues/79)) ([56a1de0](https://github.com/grdavies/shipwright/commit/56a1de0363dad2a1bae0782cf6740ccddfac7f6f))
* orchestrator UX and doc polish (PRD 011) ([#76](https://github.com/grdavies/shipwright/issues/76)) ([392c6a4](https://github.com/grdavies/shipwright/commit/392c6a4641806d0d91e83b4b5acd7d455fda171d))
* **pervasive-subagent-delegation:** deliver wave — PRD 017 ([#110](https://github.com/grdavies/shipwright/issues/110)) ([7faa630](https://github.com/grdavies/shipwright/commit/7faa630859566d552d09fc566cf7d7ba0c7867bd))
* **planning-feedback-lifecycle:** deliver wave ([#174](https://github.com/grdavies/shipwright/issues/174)) ([d5c2faf](https://github.com/grdavies/shipwright/commit/d5c2faf7d9570f490528c8c82af72823f50f4d21))
* **planning-feedback-lifecycle:** deliver wave ([#187](https://github.com/grdavies/shipwright/issues/187)) ([d0c8d11](https://github.com/grdavies/shipwright/commit/d0c8d111b7a6dc369be42827fd1641073d833cb0))
* **planning-feedback-lifecycle:** deliver wave ([#232](https://github.com/grdavies/shipwright/issues/232)) ([139f30b](https://github.com/grdavies/shipwright/commit/139f30b4de3b6cd5fe0d4c5a513c52f5aed45c17))
* **planning:** issue-store migration (PRD 044) ([#365](https://github.com/grdavies/shipwright/issues/365)) ([96d9718](https://github.com/grdavies/shipwright/commit/96d97183d40468325969de92f9b1c8da8d423a4d))
* **planning:** prd 033 lifecycle, dependency graph, and scheduler ([#206](https://github.com/grdavies/shipwright/issues/206)) ([4ae8569](https://github.com/grdavies/shipwright/commit/4ae85694bbc86c08faccd3c8e851ff5d0e9d9f21))
* **pr-test-plan-ci-enforcement:** deliver wave ([#80](https://github.com/grdavies/shipwright/issues/80)) ([dcd696b](https://github.com/grdavies/shipwright/commit/dcd696b3981bdb12861f792c0ff82b5ef0da6a9d))
* **prd-040:** phase granularity and parallelism sizing ([#279](https://github.com/grdavies/shipwright/issues/279)) ([9e25c84](https://github.com/grdavies/shipwright/commit/9e25c84b8f631d5ecdba328b77ba0e98a5b00942))
* **prd-041:** self-improving loop ([#284](https://github.com/grdavies/shipwright/issues/284)) ([8cf2e91](https://github.com/grdavies/shipwright/commit/8cf2e917e81640810ce5e8a66afdcb75f7423b3b))
* **prd-24:** deliver wave ([#251](https://github.com/grdavies/shipwright/issues/251)) ([2b57e56](https://github.com/grdavies/shipwright/commit/2b57e5642fd88dd89500dabc7e9b83d65473b659))
* **prd-35:** deliver wave ([#243](https://github.com/grdavies/shipwright/issues/243)) ([3bea8d8](https://github.com/grdavies/shipwright/commit/3bea8d80df7c35983acbbef709f44c39b1391805))
* **prd-42:** deliver wave ([#256](https://github.com/grdavies/shipwright/issues/256)) ([bd9ab91](https://github.com/grdavies/shipwright/commit/bd9ab91e9bce6de0e94537bcc02842b845a8adc7))
* **prd-45:** deliver wave ([#369](https://github.com/grdavies/shipwright/issues/369)) ([c033b1d](https://github.com/grdavies/shipwright/commit/c033b1defcc5ba730b61844944512480a4c86540))
* **prd-46:** deliver wave ([#373](https://github.com/grdavies/shipwright/issues/373)) ([d97e5ab](https://github.com/grdavies/shipwright/commit/d97e5ab3b1b37aece3ce104dae47af5bdb301564))
* **prd-47:** deliver wave ([#377](https://github.com/grdavies/shipwright/issues/377)) ([50e3b9c](https://github.com/grdavies/shipwright/commit/50e3b9c2b26b0c4e93d889797bf1c4bf32934f4b))
* **prd-52:** deliver wave ([#300](https://github.com/grdavies/shipwright/issues/300)) ([49088f6](https://github.com/grdavies/shipwright/commit/49088f63d0ade7b77210705df127a55bb793fd0a))
* **prd-53:** deliver wave ([#339](https://github.com/grdavies/shipwright/issues/339)) ([d71e071](https://github.com/grdavies/shipwright/commit/d71e0715f3720253012801ab7e0da650229d5762))
* **prd-54:** deliver wave ([#351](https://github.com/grdavies/shipwright/issues/351)) ([c041c86](https://github.com/grdavies/shipwright/commit/c041c8640a2dd6cd3a83e6034f0f2be21456a513))
* **prd-55:** deliver wave ([#360](https://github.com/grdavies/shipwright/issues/360)) ([7406111](https://github.com/grdavies/shipwright/commit/7406111e73ce15c773acb195c2d87bde15beed14))
* **pre-work-memory-search-gate:** deliver wave ([#122](https://github.com/grdavies/shipwright/issues/122)) ([179fd99](https://github.com/grdavies/shipwright/commit/179fd99dfcb15331115260bb1f57523b26f69062))
* **retrospective-command-consolidation:** deliver wave ([#82](https://github.com/grdavies/shipwright/issues/82)) ([25504f5](https://github.com/grdavies/shipwright/commit/25504f590074ca2271e978ef1878a84b686c82d9))
* **spec-rigor:** prd 051 brainstorm profile and stdlib coverage ([#305](https://github.com/grdavies/shipwright/issues/305)) ([a43481f](https://github.com/grdavies/shipwright/commit/a43481f707095b4fafa59d9e4d1c21ab5d8a737a))


### Bug Fixes

* **docs:** restore INDEX and GAP-BACKLOG after legacy projection wipe ([#224](https://github.com/grdavies/shipwright/issues/224)) ([100e0f1](https://github.com/grdavies/shipwright/commit/100e0f18a1aa64aee1ac1dacfed7f0dfe285912d))
* **hooks:** resolve .py provider rule-fetchers + sweep stale .sh refs from PRD-042 port ([#258](https://github.com/grdavies/shipwright/issues/258)) ([8dc7ca8](https://github.com/grdavies/shipwright/commit/8dc7ca8528cb0f15654cd8614e28f283b785c949))
* **host:** report MERGED for squash-merged PRs in pr-list ([#178](https://github.com/grdavies/shipwright/issues/178)) ([8aa8a5c](https://github.com/grdavies/shipwright/commit/8aa8a5c6f22094138f5a5768dda19cceb79339a6))
* **worktree:** restore provision guard and Python-first script invocation ([#261](https://github.com/grdavies/shipwright/issues/261)) ([3af1978](https://github.com/grdavies/shipwright/commit/3af19787e3ef73b8edf99567efb36d5b12c7b0f0))
* **worktree:** tolerate JSONC comments in workflow config without mangling URLs ([#189](https://github.com/grdavies/shipwright/issues/189)) ([0b6cbe2](https://github.com/grdavies/shipwright/commit/0b6cbe24123e7ddac207f25ffce19c8ce4f14b5d))


### Documentation

* build-chain-source-of-truth ([#218](https://github.com/grdavies/shipwright/issues/218)) ([bca5c32](https://github.com/grdavies/shipwright/commit/bca5c329addb4359f7138d526cbbe3c4a2d910d6))
* deliver-concurrency-isolation-gaps ([#264](https://github.com/grdavies/shipwright/issues/264)) ([f9e026f](https://github.com/grdavies/shipwright/commit/f9e026fe74b6f5e43c5efa276cddd7ecc440775f))
* deliver-terminal-finalization-robustness ([#154](https://github.com/grdavies/shipwright/issues/154)) ([58841f1](https://github.com/grdavies/shipwright/commit/58841f1af5682100d5ca0cac41be40fe466bced8))
* delivery-conductor-concurrency-and-remediation-robustness ([#188](https://github.com/grdavies/shipwright/issues/188)) ([da5adfa](https://github.com/grdavies/shipwright/commit/da5adfa63aa5e68c15ea7dbc37de2c45f9948989))
* **feedback-sessions:** gap capture and PRD 046/050 amendments ([#315](https://github.com/grdavies/shipwright/issues/315)) ([f38af1d](https://github.com/grdavies/shipwright/commit/f38af1daad47a6f4740d53a613a42ee1ca9b1ff3))
* freeze PRD 027 task list + A1 decision-id union exclusion ([#159](https://github.com/grdavies/shipwright/issues/159)) ([958cf3c](https://github.com/grdavies/shipwright/commit/958cf3ca39439fdfadbba34b06ac6aa5b7b104d5))
* **gap-backlog:** reconcile GAP-032/047/054/056 status with frozen PRDs ([#211](https://github.com/grdavies/shipwright/issues/211)) ([73d914f](https://github.com/grdavies/shipwright/commit/73d914fcda58de1c79186fd127527ba9f053fcf6))
* **gap-backlog:** schedule PRD 041 retro gaps GAP-081–087 on PRD 050 ([#294](https://github.com/grdavies/shipwright/issues/294)) ([d319e87](https://github.com/grdavies/shipwright/commit/d319e87f2bb94d9c25f0ec794eaa7ec538337e3e))
* index-status-terminal-reconcile ([#274](https://github.com/grdavies/shipwright/issues/274)) ([6e8af39](https://github.com/grdavies/shipwright/commit/6e8af39f5d91f24cf4f360328cf0ce668b3e0840))
* issue-backed-planning-store ([#257](https://github.com/grdavies/shipwright/issues/257)) ([0b134ff](https://github.com/grdavies/shipwright/commit/0b134ffb3e55fe3c2d7ab03582a711750f372a36))
* loop-hardening ([#254](https://github.com/grdavies/shipwright/issues/254)) ([a892768](https://github.com/grdavies/shipwright/commit/a8927686716630c8977fde936ec14ce53c9d5ea1))
* planning-feedback-lifecycle ([#158](https://github.com/grdavies/shipwright/issues/158)) ([c44ef3b](https://github.com/grdavies/shipwright/commit/c44ef3b724b97fae449da98c38fffb5f137343fd))
* **planning:** mark PRD 051 complete after terminal merge ([#306](https://github.com/grdavies/shipwright/issues/306)) ([007b88e](https://github.com/grdavies/shipwright/commit/007b88e6b9ca7db564e62c610212aea9a88d5616))
* post-merge living docs for PRD 023 + dangling-PR GAP item ([#144](https://github.com/grdavies/shipwright/issues/144)) ([6406962](https://github.com/grdavies/shipwright/commit/640696263669954c091fb355dce551f70939b78e))
* post-merge living docs for PRD 026 + deliver gap capture ([#152](https://github.com/grdavies/shipwright/issues/152)) ([efd9992](https://github.com/grdavies/shipwright/commit/efd9992fd1cab66d7cf42d7eb0c040e16855d4a3))
* **prd-027:** mark INDEX status complete after merge to main ([#165](https://github.com/grdavies/shipwright/issues/165)) ([b1f48d0](https://github.com/grdavies/shipwright/commit/b1f48d0b04fd0b675ad35f8578f3a595229cea7e))
* **prd-031:** mark INDEX complete and append post-merge log ([#175](https://github.com/grdavies/shipwright/issues/175)) ([bb338a5](https://github.com/grdavies/shipwright/commit/bb338a5960b7b837d2fe509860692705628c83ff))
* **prd-033:** integrate amendment A1 into task list + sanction amendment-driven frozen refresh ([#197](https://github.com/grdavies/shipwright/issues/197)) ([71fbdd0](https://github.com/grdavies/shipwright/commit/71fbdd0990a069b52d116561f183f14153392dbc))
* **prd-040:** close out INDEX, completion log, and CI fixtures ([#292](https://github.com/grdavies/shipwright/issues/292)) ([56b08ba](https://github.com/grdavies/shipwright/commit/56b08ba8cd5eac03614c8b05930c14ccb7465bd9))
* prd-041-retro-gaps ([#286](https://github.com/grdavies/shipwright/issues/286)) ([79cec98](https://github.com/grdavies/shipwright/commit/79cec988895d61315f1173f66d6480b67a617806))
* **prd-041:** mark self-improving-loop complete in INDEX ([#285](https://github.com/grdavies/shipwright/issues/285)) ([12fe6f2](https://github.com/grdavies/shipwright/commit/12fe6f25e7959ea702532c1bd568f96e211ba5b9))
* **prd-042:** freeze cross-platform Python standardization PRD + tasks ([#255](https://github.com/grdavies/shipwright/issues/255)) ([db8ca15](https://github.com/grdavies/shipwright/commit/db8ca15014aeea0d91f42d95e60fc9e220b37e60))
* prd-046-a2-inflight-commit-guard ([#273](https://github.com/grdavies/shipwright/issues/273)) ([0dd026c](https://github.com/grdavies/shipwright/commit/0dd026c6b6ec2683210fff568766c1e1540ca741))
* **prd-047:** append merged completion log entry ([#378](https://github.com/grdavies/shipwright/issues/378)) ([961022e](https://github.com/grdavies/shipwright/commit/961022e3382525a77c562ccea8b810cdc6ad6186))
* prd-048-terminal ([#314](https://github.com/grdavies/shipwright/issues/314)) ([4721994](https://github.com/grdavies/shipwright/commit/4721994de469ef34040d9728b4e7683c9c77d796))
* prd-049-post-merge ([#322](https://github.com/grdavies/shipwright/issues/322)) ([4d4040c](https://github.com/grdavies/shipwright/commit/4d4040cbf21092164fc886cde29ea52bd8e1e566))
* **prd-049:** freeze operator worktree contract & cwd guard PRD ([#288](https://github.com/grdavies/shipwright/issues/288)) ([d9ef691](https://github.com/grdavies/shipwright/commit/d9ef691954e7fe1ccea9091ca4cc9245cff8fd27))
* **prd-050:** add A1 hook-state worktree alignment amendment and tasks ([#291](https://github.com/grdavies/shipwright/issues/291)) ([94238c7](https://github.com/grdavies/shipwright/commit/94238c701e73605db304b5069c893cbaeb12105a))
* **prd-050:** add A2 amendment for gap-004 dispatch-binding closure ([#295](https://github.com/grdavies/shipwright/issues/295)) ([3dbb347](https://github.com/grdavies/shipwright/commit/3dbb34717d6de704e19ebb060319ac42ed416cb0))
* **prd-050:** freeze deliver concurrency cwd terminal robustness PRD and tasks ([#289](https://github.com/grdavies/shipwright/issues/289)) ([95ffb3f](https://github.com/grdavies/shipwright/commit/95ffb3f13a3fc24785f023c5689f5e04951a3afe))
* **prd-051:** spec-rigor brainstorm profile & stdlib coverage ([#290](https://github.com/grdavies/shipwright/issues/290)) ([1e94e56](https://github.com/grdavies/shipwright/commit/1e94e564c187bab680d64a4ad76a52991ebc430a))
* **prd-052:** freeze test-suite registration single-source PRD and tasks ([#293](https://github.com/grdavies/shipwright/issues/293)) ([e36487c](https://github.com/grdavies/shipwright/commit/e36487c9b0655edc1014ce81907b8c6896674fb8))
* **prd-052:** mark INDEX complete and append terminal merge completion log ([#301](https://github.com/grdavies/shipwright/issues/301)) ([d117d10](https://github.com/grdavies/shipwright/commit/d117d10768f420ed3e61c28a38a7ddcc220ec74e))
* **prd-053:** mark INDEX complete and append terminal merge log ([#340](https://github.com/grdavies/shipwright/issues/340)) ([d062907](https://github.com/grdavies/shipwright/commit/d06290706d7c8215e052e8209fb9575d1ac94185))
* **prd-053:** seed frozen PRD, amendment A1, and tasks ([#331](https://github.com/grdavies/shipwright/issues/331)) ([453371c](https://github.com/grdavies/shipwright/commit/453371c72e3ef06ed44c502fc71b4ed4dc476534))
* **prd-054:** seed frozen PRD, A1 full pytest migration, and tasks ([#335](https://github.com/grdavies/shipwright/issues/335)) ([7327bcc](https://github.com/grdavies/shipwright/commit/7327bcc3d23b101fa0e5a21863e7f6265622a70c))
* **prd-055:** freeze workflow fidelity gap closure PRD and tasks ([#346](https://github.com/grdavies/shipwright/issues/346)) ([7579e1c](https://github.com/grdavies/shipwright/commit/7579e1c8fb65fb0c2e194cdadf72234c620cfddd))
* **prd055:** schedule gap-026/027 from PRD 054 verify feedback ([#352](https://github.com/grdavies/shipwright/issues/352)) ([00c6298](https://github.com/grdavies/shipwright/commit/00c62984a0c82b56707b6323b7cc4d1e02889dbf))
* **prd:** freeze PRD 048 gap-lifecycle flip automation & feedback route guard ([#287](https://github.com/grdavies/shipwright/issues/287)) ([156ea2c](https://github.com/grdavies/shipwright/commit/156ea2c660cb027ece646741f8540a86e6786a2d))
* **prds:** add frozen prd 037 doc-review persona selection accuracy ([#210](https://github.com/grdavies/shipwright/issues/210)) ([facf57c](https://github.com/grdavies/shipwright/commit/facf57cbfe4dc35a5f4360601f3a13ba81301a9d))
* **prds:** add PRD 038, PRD 033 A3, and gap backlog updates ([#209](https://github.com/grdavies/shipwright/issues/209)) ([6dd624d](https://github.com/grdavies/shipwright/commit/6dd624dcfb7fec81b19de2237d02fac4a0914b06))
* **prds:** capture issue-store planning-store gap units and draft amendments ([#265](https://github.com/grdavies/shipwright/issues/265)) ([38c75c2](https://github.com/grdavies/shipwright/commit/38c75c24814e7206fec734099737c16ab2b1c7b0))
* **prds:** correct PRD 044 INDEX status to not-started ([#260](https://github.com/grdavies/shipwright/issues/260)) ([ab796f7](https://github.com/grdavies/shipwright/commit/ab796f72347aa4bec2f55662535c2ef16fef763f))
* **prds:** mark PRD 035 complete after terminal merge ([#243](https://github.com/grdavies/shipwright/issues/243)) ([#244](https://github.com/grdavies/shipwright/issues/244)) ([60d9841](https://github.com/grdavies/shipwright/commit/60d9841da39859d03248e4c08bb7f1b4355744aa))
* **prds:** mark PRDs 034 and 037 complete in living status ([#233](https://github.com/grdavies/shipwright/issues/233)) ([825aefa](https://github.com/grdavies/shipwright/commit/825aefa2cf846bcb155d26470c208f096f0eba55))
* **prds:** prd 035 gap-pull-in amendments and gap backlog reconcile ([#234](https://github.com/grdavies/shipwright/issues/234)) ([6ff538c](https://github.com/grdavies/shipwright/commit/6ff538c565239ff221f2e54c7034ed43ff0939f1))
* **prds:** reconcile INDEX statuses and add implementation queue ([#212](https://github.com/grdavies/shipwright/issues/212)) ([51c1804](https://github.com/grdavies/shipwright/commit/51c1804faba3db6499b005a49327eaabde5ab724))
* **prds:** reconcile PRD 037 trunk indexes post-merge ([#223](https://github.com/grdavies/shipwright/issues/223)) ([975e1e8](https://github.com/grdavies/shipwright/commit/975e1e853ebe4285fee0867d77e88456788f435c))
* **prds:** reconcile PRD 042 completion status and log test-registration gaps ([#259](https://github.com/grdavies/shipwright/issues/259)) ([c4f5a01](https://github.com/grdavies/shipwright/commit/c4f5a01f5adc3a9b4030299c4f5712c95b05cd5b))
* **prds:** restore INDEX and log PRD 024 post-merge status ([#252](https://github.com/grdavies/shipwright/issues/252)) ([9101884](https://github.com/grdavies/shipwright/commit/9101884e31d8a1faa9030b20682e1be74cb117c2))
* **prds:** restore INDEX statuses and reconcile GAP-BACKLOG ([#153](https://github.com/grdavies/shipwright/issues/153)) ([dffbf6c](https://github.com/grdavies/shipwright/commit/dffbf6cd21f56e1d5d7057b8c95b163977c0a044))
* **prds:** restore planning program INDEX supersessions and task links ([#177](https://github.com/grdavies/shipwright/issues/177)) ([355a672](https://github.com/grdavies/shipwright/commit/355a672ad73662459eaf153f6037134c88f755c2))
* seed frozen PRD 025 (in-loop-retrospection-and-adaptive-replanning) onto main ([#145](https://github.com/grdavies/shipwright/issues/145)) ([34bf4fb](https://github.com/grdavies/shipwright/commit/34bf4fb7641f0051a2debcaf859d21efb5ba2fda))
* seed frozen PRD 028 (living-status backlog lifecycle mechanization) ([#155](https://github.com/grdavies/shipwright/issues/155)) ([d4215b3](https://github.com/grdavies/shipwright/commit/d4215b342a7b2fd7d0f6933110a5e6240927bef8))
* seed frozen PRD 029 (doc-format parser robustness and parser unification) ([#156](https://github.com/grdavies/shipwright/issues/156)) ([d0d8759](https://github.com/grdavies/shipwright/commit/d0d87598e51e9c631475094e1e6b2a7caddeeb96))
* seed frozen PRD 030 (spec-mutation safety for in-flight implementation) ([#157](https://github.com/grdavies/shipwright/issues/157)) ([d362199](https://github.com/grdavies/shipwright/commit/d362199f7c48c5f01a5f4f8710bcb9cda90e0972))
* **status:** mark PRD 033 complete after terminal merge ([#207](https://github.com/grdavies/shipwright/issues/207)) ([34a4059](https://github.com/grdavies/shipwright/commit/34a405969d5c098cb8f73a2415f2cc1e37f52d17))
* **status:** mark PRD 036 complete; clean plan-validate fixture ([#196](https://github.com/grdavies/shipwright/issues/196)) ([23d3dbc](https://github.com/grdavies/shipwright/commit/23d3dbc33cff5b33d48bba9ca39072ddc12c4ced))

## [1.6.0](https://github.com/grdavies/shipwright/compare/v1.5.0...v1.6.0) (2026-06-25)


### Features

* **autonomous-orchestration-conductor:** deliver wave ([#73](https://github.com/grdavies/shipwright/issues/73)) ([0ed6e67](https://github.com/grdavies/shipwright/commit/0ed6e671afde2a0da0dd16bd572a64370fd3dd7d))
* **models:** four-tier model tier setup defaults (PRD 008) ([cde20e0](https://github.com/grdavies/shipwright/commit/cde20e0ab8057c8e95bff5b6e152528a05878358))


### Bug Fixes

* **cleanup:** read deliver state from orchestrator worktree ([#75](https://github.com/grdavies/shipwright/issues/75)) ([23f8a9d](https://github.com/grdavies/shipwright/commit/23f8a9dc0486b7e34dd3a702f0ebf95cd5c155b1))
* **cleanup:** skip bogus origin remote ref in enumeration ([#72](https://github.com/grdavies/shipwright/issues/72)) ([7a83a6a](https://github.com/grdavies/shipwright/commit/7a83a6a470b1625a9bb5f658c71f74344afbaf48))
* **deliver:** detect squash-merged terminal PRs; reconcile INDEX ([#74](https://github.com/grdavies/shipwright/issues/74)) ([2d83df8](https://github.com/grdavies/shipwright/commit/2d83df8e1def87d5eb8df82113b72d2b59fe2825))


### Documentation

* post-PRD-007 documentation coverage pass ([#68](https://github.com/grdavies/shipwright/issues/68)) ([07608f8](https://github.com/grdavies/shipwright/commit/07608f8ea2bd9a269856b0f0c0879dbe91951976))
* **prds:** mark PRD 008 complete in index and completion log ([#71](https://github.com/grdavies/shipwright/issues/71)) ([6bcacdb](https://github.com/grdavies/shipwright/commit/6bcacdbbf94efd0c51bb18fd6d983bcdc6bb99ec))

## [Unreleased]


### Features
* merge phase per-orchestrator-audit-adoption-enumeration-s-m into feat/autonomous-orchestration-conductor (08cf681) <!-- sw-deliver:per-orchestrator-audit-adoption-enumeration-s-m -->
* merge phase brainstorm-prd-frontmatter-traceability-s-m into feat/autonomous-orchestration-conductor (84e09d0) <!-- sw-deliver:brainstorm-prd-frontmatter-traceability-s-m -->
* merge phase conductor-contract-config-knobs-m into feat/autonomous-orchestration-conductor (da8d0e5) <!-- sw-deliver:conductor-contract-config-knobs-m -->
* merge phase autonomous-self-continuation-self-wake-m-l into feat/autonomous-orchestration-conductor (240f2fb) <!-- sw-deliver:autonomous-self-continuation-self-wake-m-l -->
* merge phase legitimate-halts-consolidated-reports-liveness-m into feat/autonomous-orchestration-conductor (076397f) <!-- sw-deliver:legitimate-halts-consolidated-reports-liveness-m -->
* merge phase conductor-level-parallel-dispatch-safety-under-concurrency-l into feat/autonomous-orchestration-conductor (9114383) <!-- sw-deliver:conductor-level-parallel-dispatch-safety-under-concurrency-l -->
* merge phase living-doc-currency-hardening-m into feat/autonomous-orchestration-conductor (b830645) <!-- sw-deliver:living-doc-currency-hardening-m -->
* merge phase pilot-validation-surface-docs-emitter-m into feat/autonomous-orchestration-conductor (af575a7) <!-- sw-deliver:pilot-validation-surface-docs-emitter-m -->
* merge phase adopter-facing-readme-user-guide-refresh-s-m into feat/autonomous-orchestration-conductor (e239604) <!-- sw-deliver:adopter-facing-readme-user-guide-refresh-s-m -->
* merge phase sw-doc-post-freeze-command-surface-confirm-prominence-s-m into feat/orchestrator-ux-and-doc-polish (9b1c6a1) <!-- sw-deliver:sw-doc-post-freeze-command-surface-confirm-prominence-s-m -->
* merge phase sw-cleanup-agent-driven-confirm-s into feat/orchestrator-ux-and-doc-polish (8e2e8af) <!-- sw-deliver:sw-cleanup-agent-driven-confirm-s -->
* merge phase optional-repo-link-check-script-wiring-m into feat/orchestrator-ux-and-doc-polish (6756722) <!-- sw-deliver:optional-repo-link-check-script-wiring-m -->
* merge phase config-driven-per-agent-tiers-resolver-agent-m into feat/model-tier-runtime-binding (fe74a29) <!-- sw-deliver:config-driven-per-agent-tiers-resolver-agent-m -->
* merge phase dispatch-preflight-parent-floor-m into feat/model-tier-runtime-binding (c5f13c7) <!-- sw-deliver:dispatch-preflight-parent-floor-m -->
* merge phase rule-skill-rewrite-to-call-the-preflight-s-m into feat/model-tier-runtime-binding (be9f908) <!-- sw-deliver:rule-skill-rewrite-to-call-the-preflight-s-m -->
* merge phase optional-pre-tool-hook-feasibility-gated-m into feat/model-tier-runtime-binding (94778b5) <!-- sw-deliver:optional-pre-tool-hook-feasibility-gated-m -->
* merge phase fixtures-docs-dist-propagation-m into feat/model-tier-runtime-binding (134e59d) <!-- sw-deliver:fixtures-docs-dist-propagation-m -->
* merge phase single-sourced-test-plan-set-classification-s-m into feat/pr-test-plan-ci-enforcement (ffdc2b8) <!-- sw-deliver:single-sourced-test-plan-set-classification-s-m -->
* merge phase ci-workflow-jobs-pr-template-m into feat/pr-test-plan-ci-enforcement (0068d4d) <!-- sw-deliver:ci-workflow-jobs-pr-template-m -->
* merge phase stabilize-gate-integration-s-m into feat/pr-test-plan-ci-enforcement (e47d29f) <!-- sw-deliver:stabilize-gate-integration-s-m -->
* merge phase docs-dist-fixtures-s-m into feat/pr-test-plan-ci-enforcement (a16b106) <!-- sw-deliver:docs-dist-fixtures-s-m -->
* merge phase new-sw-retrospective-command-internal-phase-dispatch-m into feat/retrospective-command-consolidation (90c7566) <!-- sw-deliver:new-sw-retrospective-command-internal-phase-dispatch-m -->
* merge phase deprecated-aliases-rename-propagation-m into feat/retrospective-command-consolidation (7d90846) <!-- sw-deliver:deprecated-aliases-rename-propagation-m -->
* merge phase autonomy-knob-preserved-semantics-conductor-single-source-m into feat/retrospective-command-consolidation (d489c1c) <!-- sw-deliver:autonomy-knob-preserved-semantics-conductor-single-source-m -->
* merge phase docs-dist-fixtures-m into feat/retrospective-command-consolidation (9adda52) <!-- sw-deliver:docs-dist-fixtures-m -->
* merge phase persona-agent-file-taxonomy-s into feat/documentation-impact-review-persona (26fa263) <!-- sw-deliver:persona-agent-file-taxonomy-s -->
* merge phase registry-selection-and-output-contract-m into feat/documentation-impact-review-persona (735ac75) <!-- sw-deliver:registry-selection-and-output-contract-m -->
* merge phase tier-routing-living-doc-complementarity-s into feat/documentation-impact-review-persona (15aa134) <!-- sw-deliver:tier-routing-living-doc-complementarity-s -->
* merge phase docs-dist-fixtures-m into feat/documentation-impact-review-persona (32d6b75) <!-- sw-deliver:docs-dist-fixtures-m -->
* merge phase trust-verify-sw-init-project-type-detection-fixed-presets-setup-write-unconfigured-signal-rename-configurator-version-stamp-l into feat/generic-repo-portability (8492be7) <!-- sw-deliver:trust-verify-sw-init-project-type-detection-fixed-presets-setup-write-unconfigured-signal-rename-configurator-version-stamp-l -->
* merge phase sot-resolver-config-schema-defaults-m into feat/memory-source-of-truth (3493df3) <!-- sw-deliver:sot-resolver-config-schema-defaults-m -->
* merge phase always-committed-redacted-snapshot-offline-safe-freeze-ci-m into feat/memory-source-of-truth (e04c8ef) <!-- sw-deliver:always-committed-redacted-snapshot-offline-safe-freeze-ci-m -->
* merge phase pointer-inversion-supersede-reconcile-m into feat/memory-source-of-truth (076599f) <!-- sw-deliver:pointer-inversion-supersede-reconcile-m -->
* merge phase compound-sot-branch-audit-conflict-migration-m into feat/memory-source-of-truth (3dea6f3) <!-- sw-deliver:compound-sot-branch-audit-conflict-migration-m -->
* merge phase docs-dist-fixtures-m into feat/memory-source-of-truth (e812958) <!-- sw-deliver:docs-dist-fixtures-m -->
* merge phase freeze-time-commit-safety-m into feat/deliver-concurrency-and-freeze-safety (da44ffb) <!-- sw-deliver:freeze-time-commit-safety-m -->
* merge phase scoped-deliver-state-lock-resolver-l into feat/deliver-concurrency-and-freeze-safety (099156f) <!-- sw-deliver:scoped-deliver-state-lock-resolver-l -->
* merge phase concurrent-run-index-enumeration-serialization-m into feat/deliver-concurrency-and-freeze-safety (5f33bee) <!-- sw-deliver:concurrent-run-index-enumeration-serialization-m -->
* merge phase sw-deliver-v1-deferrals-l into feat/deliver-concurrency-and-freeze-safety (9269ef7) <!-- sw-deliver:sw-deliver-v1-deferrals-l -->
* merge phase autonomous-terminal-delivery-amendment-a1-l into feat/deliver-concurrency-and-freeze-safety (eeb784c) <!-- sw-deliver:autonomous-terminal-delivery-amendment-a1-l -->
* merge phase fixtures-docs-dist-propagation-m into feat/deliver-concurrency-and-freeze-safety (9a53494) <!-- sw-deliver:fixtures-docs-dist-propagation-m -->
* merge phase binding-enforcement-foundation-m into feat/pervasive-subagent-delegation (6e97060) <!-- sw-deliver:binding-enforcement-foundation-m -->
* merge phase deliver-reliability-hard-gate-before-phase-3-l into feat/pervasive-subagent-delegation (b3d0c06) <!-- sw-deliver:deliver-reliability-hard-gate-before-phase-3-l -->
* merge phase per-orchestrator-adoption-m into feat/pervasive-subagent-delegation (721319f) <!-- sw-deliver:per-orchestrator-adoption-m -->
* merge phase docs-dist-fixtures-m into feat/pervasive-subagent-delegation (99bb9a7) <!-- sw-deliver:docs-dist-fixtures-m -->
* merge phase sot-resolver-config-schema-defaults-m into feat/memory-source-of-truth (312ee05) <!-- sw-deliver:sot-resolver-config-schema-defaults-m -->
* merge phase always-committed-redacted-snapshot-offline-safe-freeze-ci-m into feat/memory-source-of-truth (89f52ca) <!-- sw-deliver:always-committed-redacted-snapshot-offline-safe-freeze-ci-m -->
* merge phase pointer-inversion-supersede-reconcile-m into feat/memory-source-of-truth (ed509ad) <!-- sw-deliver:pointer-inversion-supersede-reconcile-m -->
* merge phase compound-sot-branch-audit-conflict-migration-m into feat/memory-source-of-truth (c16c11e) <!-- sw-deliver:compound-sot-branch-audit-conflict-migration-m -->
* merge phase docs-dist-fixtures-m into feat/memory-source-of-truth (4db9bef) <!-- sw-deliver:docs-dist-fixtures-m -->
* merge phase memory-preflight-entry-obligation-m into feat/pre-work-memory-search-gate (fd42f46) <!-- sw-deliver:memory-preflight-entry-obligation-m -->
* merge phase search-record-degrade-open-breadcrumb-m into feat/pre-work-memory-search-gate (617b36f) <!-- sw-deliver:search-record-degrade-open-breadcrumb-m -->
* merge phase enforcement-dispatch-inheritance-m into feat/pre-work-memory-search-gate (8b7207a) <!-- sw-deliver:enforcement-dispatch-inheritance-m -->
* merge phase docs-dist-fixtures-m into feat/pre-work-memory-search-gate (635ec0e) <!-- sw-deliver:docs-dist-fixtures-m -->
* merge phase manifest-frontmatter-schema-contract-m into feat/capability-manifest-and-selector (e672065) <!-- sw-deliver:manifest-frontmatter-schema-contract-m -->
* merge phase generated-capability-index-freshness-gates-m into feat/capability-manifest-and-selector (a499a64) <!-- sw-deliver:generated-capability-index-freshness-gates-m -->
* merge phase precedence-policy-author-time-lint-m into feat/capability-manifest-and-selector (74a55cd) <!-- sw-deliver:precedence-policy-author-time-lint-m -->
* merge phase deterministic-selector-signal-context-l into feat/capability-manifest-and-selector (cbe18d5) <!-- sw-deliver:deterministic-selector-signal-context-l -->
* merge phase run-log-surfacing-s into feat/capability-manifest-and-selector (4235f06) <!-- sw-deliver:run-log-surfacing-s -->
* merge phase trust-boundary-execution-chokepoint-kernel-hook-pinning-m into feat/capability-manifest-and-selector (dd8a578) <!-- sw-deliver:trust-boundary-execution-chokepoint-kernel-hook-pinning-m -->
* merge phase migration-with-parity-shadow-cutover-call-site-map-l into feat/capability-manifest-and-selector (412e81d) <!-- sw-deliver:migration-with-parity-shadow-cutover-call-site-map-l -->
* merge phase documentation-emitter-propagation-freshness-m into feat/capability-manifest-and-selector (6dd263b) <!-- sw-deliver:documentation-emitter-propagation-freshness-m -->
* merge phase single-sourced-kernel-classification-canonical-chain-source-l into feat/kernel-classification-and-plan-validation (5b0fa22) <!-- sw-deliver:single-sourced-kernel-classification-canonical-chain-source-l -->
* merge phase guidelines-artifact-floor-harness-reuse-m into feat/kernel-classification-and-plan-validation (ef5794e) <!-- sw-deliver:guidelines-artifact-floor-harness-reuse-m -->
* merge phase plan-validation-gate-schemas-rejection-breaker-l into feat/kernel-classification-and-plan-validation (cb4ab30) <!-- sw-deliver:plan-validation-gate-schemas-rejection-breaker-l -->
* merge phase two-tier-persist-deterministic-step-driver-lifecycle-l into feat/kernel-classification-and-plan-validation (78eb9e0) <!-- sw-deliver:two-tier-persist-deterministic-step-driver-lifecycle-l -->
* merge phase orchestration-planpolicy-flag-definition-resume-semantics-m into feat/kernel-classification-and-plan-validation (ef45df3) <!-- sw-deliver:orchestration-planpolicy-flag-definition-resume-semantics-m -->
* merge phase safety-invariant-parity-fixtures-proposed-cross-cutting-m into feat/kernel-classification-and-plan-validation (d2f4d9e) <!-- sw-deliver:safety-invariant-parity-fixtures-proposed-cross-cutting-m -->
* merge phase docs-emitter-propagation-freshness-call-site-map-m into feat/kernel-classification-and-plan-validation (5151657) <!-- sw-deliver:docs-emitter-propagation-freshness-call-site-map-m -->
* merge phase dependency-gate-deliver-pilot-wiring-wire-only-e2e-m into feat/deliver-plan-policy-pilot (a6c254d) <!-- sw-deliver:dependency-gate-deliver-pilot-wiring-wire-only-e2e-m -->
* merge phase intra-phase-fan-out-no-nesting-decision-logging-m into feat/deliver-plan-policy-pilot (3ce9fd7) <!-- sw-deliver:intra-phase-fan-out-no-nesting-decision-logging-m -->
* merge phase driver-enforced-budgets-clean-halt-integrity-m into feat/deliver-plan-policy-pilot (be5a271) <!-- sw-deliver:driver-enforced-budgets-clean-halt-integrity-m -->
* merge phase benefit-metric-capture-decision-rule-m into feat/deliver-plan-policy-pilot (2ad6637) <!-- sw-deliver:benefit-metric-capture-decision-rule-m -->
* merge phase deliver-scoped-plan-surfacing-s into feat/deliver-plan-policy-pilot (56c64f9) <!-- sw-deliver:deliver-scoped-plan-surfacing-s -->
* merge phase docs-emitter-propagation-freshness-m into feat/deliver-plan-policy-pilot (49523b8) <!-- sw-deliver:docs-emitter-propagation-freshness-m -->
* merge phase host-adapter-rate-limit-foundation-l into feat/git-host-portability-and-workflow-standardization (e2696c2) <!-- sw-deliver:host-adapter-rate-limit-foundation-l -->
* merge phase git-workflow-skill-docs-branch-standardization-l into feat/git-host-portability-and-workflow-standardization (22f8b88) <!-- sw-deliver:git-workflow-skill-docs-branch-standardization-l -->
* merge phase gitlab-bitbucket-adapters-pr-automation-fixes-l into feat/git-host-portability-and-workflow-standardization (71fd1ad) <!-- sw-deliver:gitlab-bitbucket-adapters-pr-automation-fixes-l -->
* merge phase completeness-unification-conductor-terminal-clause-m into feat/deliver-terminal-finalization-robustness (671d2ba) <!-- sw-deliver:completeness-unification-conductor-terminal-clause-m -->
* merge phase phase-status-write-read-path-hardening-m into feat/deliver-terminal-finalization-robustness (9af6c42) <!-- sw-deliver:phase-status-write-read-path-hardening-m -->
* merge phase contributing-factor-resolution-m into feat/deliver-terminal-finalization-robustness (d6fc31e) <!-- sw-deliver:contributing-factor-resolution-m -->
* merge phase planning-unit-schema-validator-stub-enum-l into feat/planning-feedback-lifecycle (3de48dc) <!-- sw-deliver:planning-unit-schema-validator-stub-enum-l -->
* merge phase tokenizer-phase-a-adoption-on-legacy-docs-prds-paths-l into feat/planning-feedback-lifecycle (b7c520a) <!-- sw-deliver:tokenizer-phase-a-adoption-on-legacy-docs-prds-paths-l -->
* merge phase config-driven-path-resolution-helper-m into feat/planning-feedback-lifecycle (bb2d3e4) <!-- sw-deliver:config-driven-path-resolution-helper-m -->
* merge phase deterministic-dual-region-index-generator-region-integrity-hook-l into feat/planning-feedback-lifecycle (a143068) <!-- sw-deliver:deterministic-dual-region-index-generator-region-integrity-hook-l -->
* merge phase migration-tool-held-lock-redirect-map-verification-fixture-l into feat/planning-feedback-lifecycle (4e07f38) <!-- sw-deliver:migration-tool-held-lock-redirect-map-verification-fixture-l -->
* merge phase atomic-cutover-phase-b-relocation-supersession-privacy-projections-kill-criteria-l into feat/planning-feedback-lifecycle (e544b75) <!-- sw-deliver:atomic-cutover-phase-b-relocation-supersession-privacy-projections-kill-criteria-l -->
* merge phase documentation-currency-dist-propagation-no-regression-memory-guardrails-l into feat/planning-feedback-lifecycle (3ea0b85) <!-- sw-deliver:documentation-currency-dist-propagation-no-regression-memory-guardrails-l -->
* merge phase committed-in-flight-signal-writer-l into feat/planning-feedback-lifecycle (e5f9234) <!-- sw-deliver:committed-in-flight-signal-writer-l -->
* merge phase self-heal-staleness-ttl-escape-hatch-m into feat/planning-feedback-lifecycle (19a46ba) <!-- sw-deliver:self-heal-staleness-ttl-escape-hatch-m -->
* merge phase migration-bridge-backfill-s into feat/planning-feedback-lifecycle (c3e7c06) <!-- sw-deliver:migration-bridge-backfill-s -->
* merge phase shared-authoring-guard-preflight-handoff-route-m into feat/planning-feedback-lifecycle (be102df) <!-- sw-deliver:shared-authoring-guard-preflight-handoff-route-m -->
* merge phase completed-unit-immutability-l into feat/planning-feedback-lifecycle (2dc12d2) <!-- sw-deliver:completed-unit-immutability-l -->
* merge phase doc-impact-acceptance-criteria-m into feat/planning-feedback-lifecycle (181a0d1) <!-- sw-deliver:doc-impact-acceptance-criteria-m -->
* merge phase emitter-dist-parity-s into feat/planning-feedback-lifecycle (415a998) <!-- sw-deliver:emitter-dist-parity-s -->
* merge phase ship-single-flight-r1-r5-l into feat/delivery-conductor-concurrency-and-remediation-robustness (7152aa8) <!-- sw-deliver:ship-single-flight-r1-r5-l -->
* merge phase regression-remediation-routing-r6-r8-m into feat/delivery-conductor-concurrency-and-remediation-robustness (86b950f) <!-- sw-deliver:regression-remediation-routing-r6-r8-m -->
* merge phase terminal-status-integrity-recovery-r13-r17-l into feat/delivery-conductor-concurrency-and-remediation-robustness (d98d1da) <!-- sw-deliver:terminal-status-integrity-recovery-r13-r17-l -->
* merge phase parallel-merge-batch-safety-r9-r12-l into feat/delivery-conductor-concurrency-and-remediation-robustness (a7fa461) <!-- sw-deliver:parallel-merge-batch-safety-r9-r12-l -->
* merge phase cross-cutting-invariants-ci-enforcement-dogfood-r18-r22-m into feat/delivery-conductor-concurrency-and-remediation-robustness (c52e97e) <!-- sw-deliver:cross-cutting-invariants-ci-enforcement-dogfood-r18-r22-m -->
* merge phase lifecycle-enum-pure-graph-module-substrate-l into feat/planning-feedback-lifecycle (7f754e8) <!-- sw-deliver:lifecycle-enum-pure-graph-module-substrate-l -->
* merge phase deterministic-maintenance-reconciler-l into feat/planning-feedback-lifecycle (cf7628f) <!-- sw-deliver:deterministic-maintenance-reconciler-l -->
* merge phase scheduler-sw-deliver-dependency-gate-m into feat/planning-feedback-lifecycle (8038e93) <!-- sw-deliver:scheduler-sw-deliver-dependency-gate-m -->
* merge phase supersession-absorption-edge-effects-m into feat/planning-feedback-lifecycle (a1553a9) <!-- sw-deliver:supersession-absorption-edge-effects-m -->
* merge phase atomic-cutover-one-commit-with-031-phase-b-032-m into feat/planning-feedback-lifecycle (6e866b9) <!-- sw-deliver:atomic-cutover-one-commit-with-031-phase-b-032-m -->
* merge phase emitter-dist-parity-s into feat/planning-feedback-lifecycle (27b08e3) <!-- sw-deliver:emitter-dist-parity-s -->
* merge phase operator-doc-acceptance-criteria-033-owned-m into feat/planning-feedback-lifecycle (b1b168e) <!-- sw-deliver:operator-doc-acceptance-criteria-033-owned-m -->
* merge phase post-merge-index-reconcile-safety-completion-finalize-chokepoint-amendment-a1-m into feat/planning-feedback-lifecycle (9f2f1cc) <!-- sw-deliver:post-merge-index-reconcile-safety-completion-finalize-chokepoint-amendment-a1-m -->
* merge phase sot-manifest-copy-to-core-hardening-m into feat/build-chain-source-of-truth (2fcabd4) <!-- sw-deliver:sot-manifest-copy-to-core-hardening-m -->
* merge phase ci-verify-test-wiring-s into feat/build-chain-source-of-truth (f9e9195) <!-- sw-deliver:ci-verify-test-wiring-s -->
* merge phase unified-sync-entrypoint-operator-docs-m into feat/build-chain-source-of-truth (b6f539a) <!-- sw-deliver:unified-sync-entrypoint-operator-docs-m -->
* merge phase one-shot-resync-gap-close-s into feat/build-chain-source-of-truth (3ba0ece) <!-- sw-deliver:one-shot-resync-gap-close-s -->
* merge phase heading-matcher-fix-manifest-audit-s into feat/doc-review-persona-selection-accuracy (a7e42dd) <!-- sw-deliver:heading-matcher-fix-manifest-audit-s -->
* merge phase fixtures-parity-m into feat/doc-review-persona-selection-accuracy (7295de7) <!-- sw-deliver:fixtures-parity-m -->
* merge phase docs-propagate-gap-close-s into feat/doc-review-persona-selection-accuracy (0883bb7) <!-- sw-deliver:docs-propagate-gap-close-s -->
* merge phase docs-propagate-gap-close-s into feat/doc-review-persona-selection-accuracy (6724ea2) <!-- sw-deliver:docs-propagate-gap-close-s -->
* merge phase visibility-field-public-repo-aware-resolver-m into feat/planning-feedback-lifecycle (3b7c2fd) <!-- sw-deliver:visibility-field-public-repo-aware-resolver-m -->
* merge phase emission-point-registry-machine-checked-call-site-map-l into feat/planning-feedback-lifecycle (b920958) <!-- sw-deliver:emission-point-registry-machine-checked-call-site-map-l -->
* merge phase planning-store-interface-backends-l into feat/planning-feedback-lifecycle (e3a6afe) <!-- sw-deliver:planning-store-interface-backends-l -->
* merge phase provision-time-materialization-commit-boundary-barrier-l into feat/planning-feedback-lifecycle (c475abe) <!-- sw-deliver:provision-time-materialization-commit-boundary-barrier-l -->
* merge phase prd-015-reconciliation-gitignore-generation-032-handoff-m into feat/planning-feedback-lifecycle (c892f2c) <!-- sw-deliver:prd-015-reconciliation-gitignore-generation-032-handoff-m -->
* merge phase sw-init-seeding-doctor-checks-m into feat/planning-feedback-lifecycle (8b5884e) <!-- sw-deliver:sw-init-seeding-doctor-checks-m -->
* merge phase emitter-dist-parity-doc-impact-acceptance-m into feat/planning-feedback-lifecycle (c18e9a9) <!-- sw-deliver:emitter-dist-parity-doc-impact-acceptance-m -->
* merge phase related-units-scanner-pull-in-proposal-flow-l into feat/planning-feedback-lifecycle (9e016fb) <!-- sw-deliver:related-units-scanner-pull-in-proposal-flow-l -->
* merge phase two-track-edit-driver-l into feat/planning-feedback-lifecycle (651d1d1) <!-- sw-deliver:two-track-edit-driver-l -->
* merge phase autonomy-posture-bounded-full-conductor-l into feat/planning-feedback-lifecycle (e3ee6c1) <!-- sw-deliver:autonomy-posture-bounded-full-conductor-l -->
* merge phase planning-command-surface-finalization-s into feat/planning-feedback-lifecycle (76635f9) <!-- sw-deliver:planning-command-surface-finalization-s -->
* merge phase emitter-dist-parity-s into feat/planning-feedback-lifecycle (d0c1e33) <!-- sw-deliver:emitter-dist-parity-s -->
* merge phase doc-impact-acceptance-no-regression-m into feat/planning-feedback-lifecycle (18ae610) <!-- sw-deliver:doc-impact-acceptance-no-regression-m -->
* merge phase deliver-conductor-completion-amendment-a1-l into feat/planning-feedback-lifecycle (7672d9e) <!-- sw-deliver:deliver-conductor-completion-amendment-a1-l -->
* merge phase gap-lifecycle-doc-format-amendment-a2-m into feat/planning-feedback-lifecycle (2b72723) <!-- sw-deliver:gap-lifecycle-doc-format-amendment-a2-m -->
* merge phase program-dependency-gate-r31-inconclusive-fail-closed-s into feat/orchestrator-plan-policy-adoption (93fab26) <!-- sw-deliver:program-dependency-gate-r31-inconclusive-fail-closed-s -->
* merge phase orchestrator-step-plan-schema-single-tier-gate-orchestrator-tier-m into feat/orchestrator-plan-policy-adoption (d48349a) <!-- sw-deliver:orchestrator-step-plan-schema-single-tier-gate-orchestrator-tier-m -->
* merge phase guideline-packs-deny-lists-variance-probe-consistency-only-mode-m into feat/orchestrator-plan-policy-adoption (c3fd511) <!-- sw-deliver:guideline-packs-deny-lists-variance-probe-consistency-only-mode-m -->
* merge phase dispatch-binding-scaffolding-parallel-preflight-command-authoritative-tier-a2-m into feat/orchestrator-plan-policy-adoption (ef9423d) <!-- sw-deliver:dispatch-binding-scaffolding-parallel-preflight-command-authoritative-tier-a2-m -->
* merge phase signal-context-capture-state-isolation-episodic-model-m into feat/orchestrator-plan-policy-adoption (9c9dcf5) <!-- sw-deliver:signal-context-capture-state-isolation-episodic-model-m -->
* merge phase signal-context-capture-state-isolation-episodic-model-m into feat/orchestrator-plan-policy-adoption (fa96971) <!-- sw-deliver:signal-context-capture-state-isolation-episodic-model-m -->
* merge phase sw-debug-adoption-wire-only-episodic-m into feat/orchestrator-plan-policy-adoption (1bbd560) <!-- sw-deliver:sw-debug-adoption-wire-only-episodic-m -->
* merge phase sw-doc-adoption-consistency-only-default-m into feat/orchestrator-plan-policy-adoption (3b20260) <!-- sw-deliver:sw-doc-adoption-consistency-only-default-m -->
* merge phase sw-feedback-adoption-untrusted-signal-chokepoint-episodic-m into feat/orchestrator-plan-policy-adoption (7d6ae52) <!-- sw-deliver:sw-feedback-adoption-untrusted-signal-chokepoint-episodic-m -->
* merge phase docs-emitter-propagation-freshness-m into feat/orchestrator-plan-policy-adoption (63a9bff) <!-- sw-deliver:docs-emitter-propagation-freshness-m -->
* merge phase foundation-runtime-library-interpreter-probe-hook-launcher-ledger-guards-l into feat/cross-platform-python-standardization (c5cac21) <!-- sw-deliver:foundation-runtime-library-interpreter-probe-hook-launcher-ledger-guards-l -->
* merge phase host-layer-gh-curl-elimination-l into feat/cross-platform-python-standardization (1cd2b23) <!-- sw-deliver:host-layer-gh-curl-elimination-l -->
* merge phase host-layer-gh-curl-elimination-l into feat/cross-platform-python-standardization (adc7d1b) <!-- sw-deliver:host-layer-gh-curl-elimination-l -->
* merge phase hooks-security-filters-providers-l into feat/cross-platform-python-standardization (86f9471) <!-- sw-deliver:hooks-security-filters-providers-l -->
* merge phase remaining-production-port-consolidations-l into feat/cross-platform-python-standardization (58a4edf) <!-- sw-deliver:remaining-production-port-consolidations-l -->
* merge phase test-harness-build-chain-docs-migration-enforcement-flip-xl into feat/cross-platform-python-standardization (af526c2) <!-- sw-deliver:test-harness-build-chain-docs-migration-enforcement-flip-xl -->
* merge phase review-provenance-blocking-promotion-m-l into feat/loop-quality-gates (bf5a02d) <!-- sw-deliver:review-provenance-blocking-promotion-m-l -->
* merge phase tdd-hardening-m-l-no-silent-skips-tamper-over-mock-detection-zombies-mutation-hook into feat/loop-quality-gates (c402357) <!-- sw-deliver:tdd-hardening-m-l-no-silent-skips-tamper-over-mock-detection-zombies-mutation-hook -->
* merge phase refactor-step-built-in-provider-m-l-enforced-consideration-signal-gated-action into feat/loop-quality-gates (e3ddc8b) <!-- sw-deliver:refactor-step-built-in-provider-m-l-enforced-consideration-signal-gated-action -->
* merge phase freeze-materialization-brainstorm-durability-resilience-l into feat/issue-backed-planning-store (69d2398) <!-- sw-deliver:freeze-materialization-brainstorm-durability-resilience-l -->
* merge phase core-artifact-store-identification-canonical-serialization-l into feat/issue-backed-planning-store (f22277f) <!-- sw-deliver:core-artifact-store-identification-canonical-serialization-l -->
* merge phase foundation-config-provider-abstraction-capability-token-probes-region-disposition-matrix-l into feat/issue-backed-planning-store (9a85522) <!-- sw-deliver:foundation-config-provider-abstraction-capability-token-probes-region-disposition-matrix-l -->
* merge phase quality-harness-contract-s-m-advisory-only-scaffold-no-default-behavior-change into feat/loop-quality-gates (dea7070) <!-- sw-deliver:quality-harness-contract-s-m-advisory-only-scaffold-no-default-behavior-change -->
* merge phase corpus-calibration-read-only-baseline-thresholds into feat/phase-granularity-parallelism (c1a1391) <!-- sw-deliver:corpus-calibration-read-only-baseline-thresholds -->
* merge phase sizing-scorer-schema-read-only into feat/phase-granularity-parallelism (aabec63) <!-- sw-deliver:sizing-scorer-schema-read-only -->
* merge phase split-suggestion-contention-integrity-advisory into feat/phase-granularity-parallelism (c4bf16b) <!-- sw-deliver:split-suggestion-contention-integrity-advisory -->
* merge phase parallelism-objective-preflight-validation into feat/phase-granularity-parallelism (749df69) <!-- sw-deliver:parallelism-objective-preflight-validation -->
* merge phase shared-writer-capture-surfaces into feat/self-improving-loop (864d11b) <!-- sw-deliver:shared-writer-capture-surfaces -->
* merge phase recurrence-escalation-pattern-reuse into feat/self-improving-loop (9d25344) <!-- sw-deliver:recurrence-escalation-pattern-reuse -->
* merge phase inefficiency-scanner-behavioral-anomalies into feat/self-improving-loop (88f429e) <!-- sw-deliver:inefficiency-scanner-behavioral-anomalies -->
* merge phase loop-health-auto-propose-driver-optional-v1-1 into feat/self-improving-loop (2789d94) <!-- sw-deliver:loop-health-auto-propose-driver-optional-v1-1 -->
* merge phase suite-registry-schema-full-classification-medium into feat/test-suite-registration-single-source (ca0d457) <!-- sw-deliver:suite-registry-schema-full-classification-medium -->
* merge phase verify-bundle-derivation-orphan-wiring-medium into feat/test-suite-registration-single-source (defefab) <!-- sw-deliver:verify-bundle-derivation-orphan-wiring-medium -->
* merge phase docs-contributing-drift-guard-gap-close-small into feat/test-suite-registration-single-source (aca0977) <!-- sw-deliver:docs-contributing-drift-guard-gap-close-small -->
* merge phase thread-a-spec-rigor-brainstorm-artifact-profile-s into feat/spec-rigor-brainstorm-profile-and-stdlib-coverage (07d70ef) <!-- sw-deliver:thread-a-spec-rigor-brainstorm-artifact-profile-s -->
* merge phase thread-b-stdlib-only-coverage-tooling-m into feat/spec-rigor-brainstorm-profile-and-stdlib-coverage (feeb211) <!-- sw-deliver:thread-b-stdlib-only-coverage-tooling-m -->
* merge phase manifest-registration-gap-verification-s into feat/spec-rigor-brainstorm-profile-and-stdlib-coverage (b5c4631) <!-- sw-deliver:manifest-registration-gap-verification-s -->
* merge phase in-process-gap-resolve-flip-default-branch-guard-medium into feat/gap-lifecycle-flip-and-feedback-route-guard (2eb688d) <!-- sw-deliver:in-process-gap-resolve-flip-default-branch-guard-medium -->
* merge phase docs-currency-gate-gap-still-open-rewrite-small into feat/gap-lifecycle-flip-and-feedback-route-guard (3eb2166) <!-- sw-deliver:docs-currency-gate-gap-still-open-rewrite-small -->
* merge phase feedback-route-guard-for-complete-units-medium into feat/gap-lifecycle-flip-and-feedback-route-guard (45b2289) <!-- sw-deliver:feedback-route-guard-for-complete-units-medium -->
* merge phase gap-backlog-flip-scope-note-annotation-small into feat/gap-lifecycle-flip-and-feedback-route-guard (1455b42) <!-- sw-deliver:gap-backlog-flip-scope-note-annotation-small -->
* merge phase documentation-surface-updates-small into feat/gap-lifecycle-flip-and-feedback-route-guard (c1ee53a) <!-- sw-deliver:documentation-surface-updates-small -->
* merge phase retroactive-backfill-and-gap-closure-medium into feat/gap-lifecycle-flip-and-feedback-route-guard (f3fc493) <!-- sw-deliver:retroactive-backfill-and-gap-closure-medium -->
* merge phase operator-worktree-contract-documentation-m into feat/operator-worktree-contract-and-cwd-guard (7e3e479) <!-- sw-deliver:operator-worktree-contract-documentation-m -->
* merge phase operator-worktree-contract-documentation-m into feat/operator-worktree-contract-and-cwd-guard (5589e23) <!-- sw-deliver:operator-worktree-contract-documentation-m -->
* merge phase in-flight-cwd-guard-canonical-state-read-l into feat/operator-worktree-contract-and-cwd-guard (be8e780) <!-- sw-deliver:in-flight-cwd-guard-canonical-state-read-l -->
* merge phase end-to-end-operator-contract-fixture-s into feat/operator-worktree-contract-and-cwd-guard (dcb0d9d) <!-- sw-deliver:end-to-end-operator-contract-fixture-s -->
* merge phase thread-a-primary-checkout-cwd-safety-l into feat/deliver-concurrency-cwd-terminal-robustness (39f7858) <!-- sw-deliver:thread-a-primary-checkout-cwd-safety-l -->
* merge phase thread-b-deliver-loop-provisioning-stall-classification-l into feat/deliver-concurrency-cwd-terminal-robustness (7f47787) <!-- sw-deliver:thread-b-deliver-loop-provisioning-stall-classification-l -->
* merge phase thread-c-terminal-finalize-robustness-m into feat/deliver-concurrency-cwd-terminal-robustness (72b4157) <!-- sw-deliver:thread-c-terminal-finalize-robustness-m -->
* merge phase thread-d-adjacent-hygiene-guards-s into feat/deliver-concurrency-cwd-terminal-robustness (bd20d66) <!-- sw-deliver:thread-d-adjacent-hygiene-guards-s -->
* merge phase manifest-registration-gap-verification-s into feat/deliver-concurrency-cwd-terminal-robustness (8647839) <!-- sw-deliver:manifest-registration-gap-verification-s -->
* merge phase execute-plan-schema-kernel-registry-and-shared-git-helper-m into feat/sub-task-execute-orchestration (a2d1980) <!-- sw-deliver:execute-plan-schema-kernel-registry-and-shared-git-helper-m -->
* merge phase execute-plan-builder-validator-and-dependency-rules-l into feat/sub-task-execute-orchestration (dd1e124) <!-- sw-deliver:execute-plan-builder-validator-and-dependency-rules-l -->
* merge phase integration-primitive-and-journal-m into feat/sub-task-execute-orchestration (e1e8e35) <!-- sw-deliver:integration-primitive-and-journal-m -->
* merge phase sub-branch-dispatch-failure-handling-and-r45-carve-out-l into feat/sub-task-execute-orchestration (dde7b18) <!-- sw-deliver:sub-branch-dispatch-failure-handling-and-r45-carve-out-l -->
* merge phase sub-branch-dispatch-failure-handling-and-r45-carve-out-l into feat/sub-task-execute-orchestration (a0bb0c9) <!-- sw-deliver:sub-branch-dispatch-failure-handling-and-r45-carve-out-l -->
* merge phase pytest-foundation-conftest-scaffolding-medium into feat/unit-testing-strategy (be9e331) <!-- sw-deliver:pytest-foundation-conftest-scaffolding-medium -->
* merge phase scope-selection-infrastructure-medium into feat/unit-testing-strategy (5b2d764) <!-- sw-deliver:scope-selection-infrastructure-medium -->
* merge phase migration-wave-w1-pure-logic-suites-30-large into feat/unit-testing-strategy (367c69f) <!-- sw-deliver:migration-wave-w1-pure-logic-suites-30-large -->
* merge phase migration-wave-w1-pure-logic-suites-30-large into feat/unit-testing-strategy (da187a2) <!-- sw-deliver:migration-wave-w1-pure-logic-suites-30-large -->
* merge phase migration-wave-w2-single-repo-git-suites-40-large into feat/unit-testing-strategy (79a7124) <!-- sw-deliver:migration-wave-w2-single-repo-git-suites-40-large -->
* merge phase migration-wave-w3-deliver-multi-worktree-suites-35-large into feat/unit-testing-strategy (fa09bcd) <!-- sw-deliver:migration-wave-w3-deliver-multi-worktree-suites-35-large -->
* merge phase migration-wave-w4-meta-registry-parity-22-medium into feat/unit-testing-strategy (fed8857) <!-- sw-deliver:migration-wave-w4-meta-registry-parity-22-medium -->
* merge phase harness-teardown-loop-wiring-medium into feat/unit-testing-strategy (16cf87b) <!-- sw-deliver:harness-teardown-loop-wiring-medium -->
* merge phase harness-teardown-loop-wiring-medium into feat/unit-testing-strategy (228a9d0) <!-- sw-deliver:harness-teardown-loop-wiring-medium -->
* merge phase ci-shards-operator-docs-small into feat/unit-testing-strategy (d19ef1d) <!-- sw-deliver:ci-shards-operator-docs-small -->
* merge phase mechanical-primitives-build-chain-supersede-reconcile-index-newline-medium into feat/workflow-fidelity-gap-closure (858c999) <!-- sw-deliver:mechanical-primitives-build-chain-supersede-reconcile-index-newline-medium -->
* merge phase index-commit-safety-and-terminal-currency-medium into feat/workflow-fidelity-gap-closure (67d8e6b) <!-- sw-deliver:index-commit-safety-and-terminal-currency-medium -->
* merge phase index-commit-safety-and-terminal-currency-medium into feat/workflow-fidelity-gap-closure (861d9a3) <!-- sw-deliver:index-commit-safety-and-terminal-currency-medium -->
* merge phase verify-performance-parity-compare-and-post-merge-watchdog-medium into feat/workflow-fidelity-gap-closure (4a82693) <!-- sw-deliver:verify-performance-parity-compare-and-post-merge-watchdog-medium -->
* merge phase deliver-phase-acceptance-gates-large into feat/workflow-fidelity-gap-closure (080ac12) <!-- sw-deliver:deliver-phase-acceptance-gates-large -->
* merge phase execute-tier-task-authoring-granularity-medium into feat/workflow-fidelity-gap-closure (584f7c8) <!-- sw-deliver:execute-tier-task-authoring-granularity-medium -->
* merge phase migration-engine-dry-run-default-m into feat/issue-store-migration (c1d5f6f) <!-- sw-deliver:migration-engine-dry-run-default-m -->
* merge phase lifecycle-preservation-both-directions-m into feat/issue-store-migration (6442573) <!-- sw-deliver:lifecycle-preservation-both-directions-m -->
* merge phase lifecycle-preservation-both-directions-m into feat/issue-store-migration (ed2efac) <!-- sw-deliver:lifecycle-preservation-both-directions-m -->
* merge phase resilience-doctor-and-quiesce-m into feat/issue-store-migration (9bcecbc) <!-- sw-deliver:resilience-doctor-and-quiesce-m -->
* merge phase gaps-as-issues-write-through-shim-m into feat/issue-native-dev-tracking (c50901f) <!-- sw-deliver:gaps-as-issues-write-through-shim-m -->
* merge phase linkage-safe-close-and-deliver-annotations-l into feat/issue-native-dev-tracking (92d17cd) <!-- sw-deliver:linkage-safe-close-and-deliver-annotations-l -->
* merge phase comment-doc-review-milestones-m into feat/issue-native-dev-tracking (ec3ab76) <!-- sw-deliver:comment-doc-review-milestones-m -->
* merge phase backend-pluggable-discovery-region-disposition-committed-inflight-l into feat/issue-store-planning-graph (a4236d9) <!-- sw-deliver:backend-pluggable-discovery-region-disposition-committed-inflight-l -->
* merge phase derived-index-redaction-budget-cache-safety-l into feat/issue-store-planning-graph (691c879) <!-- sw-deliver:derived-index-redaction-budget-cache-safety-l -->
* merge phase hierarchy-cross-project-recall-l into feat/issue-store-planning-graph (ff797b9) <!-- sw-deliver:hierarchy-cross-project-recall-l -->
* merge phase jira-cloud-adapter-canonicalization-placement-freeze-decoupling-l into feat/jira-issue-store-adapter (7737da7) <!-- sw-deliver:jira-cloud-adapter-canonicalization-placement-freeze-decoupling-l -->
* merge phase dc-server-variant-auth-visibility-field-budget-lifecycle-probes-l into feat/jira-issue-store-adapter (236035b) <!-- sw-deliver:dc-server-variant-auth-visibility-field-budget-lifecycle-probes-l -->
* merge phase bitbucket-guidance-acceptance-suite-doc-impact-gate-m into feat/jira-issue-store-adapter (41c1e78) <!-- sw-deliver:bitbucket-guidance-acceptance-suite-doc-impact-gate-m -->
* merge phase cross-cutting-invariants-test-scaffolding-wave-1-r22-r23-r24-r32 into feat/planning-store-hardening (71667d6) <!-- sw-deliver:cross-cutting-invariants-test-scaffolding-wave-1-r22-r23-r24-r32 -->
* merge phase run-entry-materialize-small-amendment-a3 into feat/issue-store-deliver-progress-native-links (3e23fb7) <!-- sw-deliver:run-entry-materialize-small-amendment-a3 -->
* merge phase github-native-links-adapter-small into feat/issue-store-deliver-progress-native-links (f8d57b8) <!-- sw-deliver:github-native-links-adapter-small -->
* merge phase github-native-links-adapter-small into feat/issue-store-deliver-progress-native-links (c45fe3b) <!-- sw-deliver:github-native-links-adapter-small -->
* merge phase gitlab-and-jira-native-links-medium into feat/issue-store-deliver-progress-native-links (e74a7fd) <!-- sw-deliver:gitlab-and-jira-native-links-medium -->
* merge phase emit-native-links-on-planning-writes-medium into feat/issue-store-deliver-progress-native-links (a675155) <!-- sw-deliver:emit-native-links-on-planning-writes-medium -->
* merge phase deliver-provision-hierarchy-wiring-medium into feat/issue-store-deliver-progress-native-links (116632d) <!-- sw-deliver:deliver-provision-hierarchy-wiring-medium -->
* merge phase phase-green-progress-sync-medium into feat/issue-store-deliver-progress-native-links (db7b0de) <!-- sw-deliver:phase-green-progress-sync-medium -->
* merge phase living-docs-issue-projection-small into feat/issue-store-deliver-progress-native-links (6d467b4) <!-- sw-deliver:living-docs-issue-projection-small -->
* merge phase doc-currency-and-gap-closure-small into feat/issue-store-deliver-progress-native-links (5ac0135) <!-- sw-deliver:doc-currency-and-gap-closure-small -->
* merge phase issue-store-doc-pipeline-authoring-medium-amendment-a1 into feat/issue-store-deliver-progress-native-links (0d09562) <!-- sw-deliver:issue-store-doc-pipeline-authoring-medium-amendment-a1 -->
* merge phase separate-project-docs-bypass-small-amendment-a2 into feat/issue-store-deliver-progress-native-links (262b879) <!-- sw-deliver:separate-project-docs-bypass-small-amendment-a2 -->
* merge phase scheduler-frontier-skip-park-governance-wave-1-r16-r28 into feat/planning-store-hardening (dcbafd4) <!-- sw-deliver:scheduler-frontier-skip-park-governance-wave-1-r16-r28 -->
* merge phase gitlab-issues-demotion-fail-closed-wave-1-r7 into feat/planning-store-hardening (82bd788) <!-- sw-deliver:gitlab-issues-demotion-fail-closed-wave-1-r7 -->
* merge phase dispatch-preflight-concrete-model-resolution-wave-1-r18 into feat/planning-store-hardening (3228432) <!-- sw-deliver:dispatch-preflight-concrete-model-resolution-wave-1-r18 -->
* merge phase ci-token-absent-degraded-mode-rollback-kill-switch-wave-1-r30-r31 into feat/planning-store-hardening (3a9714d) <!-- sw-deliver:ci-token-absent-degraded-mode-rollback-kill-switch-wave-1-r30-r31 -->
* merge phase shared-predicate-gap-capture-write-through-guard-wave-2-r1 into feat/planning-store-hardening (89632d0) <!-- sw-deliver:shared-predicate-gap-capture-write-through-guard-wave-2-r1 -->
* merge phase spec-seed-reconcile-local-write-guards-wave-2-r2-r3 into feat/planning-store-hardening (11b0dba) <!-- sw-deliver:spec-seed-reconcile-local-write-guards-wave-2-r2-r3 -->
* merge phase gitignore-auto-config-committed-cutover-signal-wave-2-r5 into feat/planning-store-hardening (bfcb705) <!-- sw-deliver:gitignore-auto-config-committed-cutover-signal-wave-2-r5 -->
* merge phase query-cache-revalidation-atomic-gap-allocation-wave-2-r10-r25 into feat/planning-store-hardening (42a27b0) <!-- sw-deliver:query-cache-revalidation-atomic-gap-allocation-wave-2-r10-r25 -->
* merge phase gap-resolution-store-close-label-wave-2-r4 into feat/planning-store-hardening (4ce4f6a) <!-- sw-deliver:gap-resolution-store-close-label-wave-2-r4 -->
* merge phase visibility-axes-alias-precedence-store-host-privacy-privacy-ack-wave-2-r13-r14-r15-r29 into feat/planning-store-hardening (f1089f6) <!-- sw-deliver:visibility-axes-alias-precedence-store-host-privacy-privacy-ack-wave-2-r13-r14-r15-r29 -->
* merge phase product-source-tags-schedule-hint-reconciliation-wave-4-r12-r17 into feat/planning-store-hardening (e611fad) <!-- sw-deliver:product-source-tags-schedule-hint-reconciliation-wave-4-r12-r17 -->
* merge phase memory-backend-local-only-rename-document-21a-wave-2-r21 into feat/planning-store-hardening (4015f5b) <!-- sw-deliver:memory-backend-local-only-rename-document-21a-wave-2-r21 -->
* merge phase terminal-gap-auto-capture-feature-named-titles-wave-5-r19-r20 into feat/planning-store-hardening (6cef4ff) <!-- sw-deliver:terminal-gap-auto-capture-feature-named-titles-wave-5-r19-r20 -->
* merge phase chunk-manifest-id-rewrite-jira-chunking-wave-3-r8-r9 into feat/planning-store-hardening (f243680) <!-- sw-deliver:chunk-manifest-id-rewrite-jira-chunking-wave-3-r8-r9 -->
* merge phase put-journal-concurrent-chunked-put-integrity-wave-3-r26-r27 into feat/planning-store-hardening (d77b74c) <!-- sw-deliver:put-journal-concurrent-chunked-put-integrity-wave-3-r26-r27 -->
* merge phase provider-native-labels-human-readable-titles-wave-4-r11 into feat/planning-store-hardening (78712b6) <!-- sw-deliver:provider-native-labels-human-readable-titles-wave-4-r11 -->
* merge phase memory-backend-provider-round-trip-21b-wave-5-r21 into feat/planning-store-hardening (82e0752) <!-- sw-deliver:memory-backend-provider-round-trip-21b-wave-5-r21 -->
* merge phase deliver-chain-parity-audit-published-matrix-wave-5-r6 into feat/planning-store-hardening (c6aebbc) <!-- sw-deliver:deliver-chain-parity-audit-published-matrix-wave-5-r6 -->
* merge phase gap-051-dependency-gate-unit-id-derivation-regression-coverage-r1-r6 into feat/dispatch-loop-hardening (719bd36) <!-- sw-deliver:gap-051-dependency-gate-unit-id-derivation-regression-coverage-r1-r6 -->
* merge phase gap-082-shared-intensity-directive-helper-module-r7-r8-r12 into feat/dispatch-loop-hardening (e4fc664) <!-- sw-deliver:gap-082-shared-intensity-directive-helper-module-r7-r8-r12 -->
* merge phase gap-083-native-compression-module-core-r18-r27 into feat/dispatch-loop-hardening (8f612e8) <!-- sw-deliver:gap-083-native-compression-module-core-r18-r27 -->
* merge phase gap-082-hook-fail-closed-enforcement-scope-r9-r10-r11-r13 into feat/dispatch-loop-hardening (39b803f) <!-- sw-deliver:gap-082-hook-fail-closed-enforcement-scope-r9-r10-r11-r13 -->
* merge phase gap-082-dispatch-check-py-prompt-validation-surface-r15 into feat/dispatch-loop-hardening (989ad61) <!-- sw-deliver:gap-082-dispatch-check-py-prompt-validation-surface-r15 -->
* merge phase gap-082-embedder-call-site-updates-r14 into feat/dispatch-loop-hardening (507792e) <!-- sw-deliver:gap-082-embedder-call-site-updates-r14 -->
* merge phase gap-082-tests-resolve-r16-r17 into feat/dispatch-loop-hardening (409da3e) <!-- sw-deliver:gap-082-tests-resolve-r16-r17 -->
* merge phase gap-083-reversible-cache-compress-retrieve-ccr-with-redaction-collision-safety-r20-r21-r22-r23 into feat/dispatch-loop-hardening (f5b5a71) <!-- sw-deliver:gap-083-reversible-cache-compress-retrieve-ccr-with-redaction-collision-safety-r20-r21-r22-r23 -->
* merge phase gap-083-shared-prompt-construction-module-config-schema-recoverable-path-r19-r24-r25-r26 into feat/dispatch-loop-hardening (ba06dde) <!-- sw-deliver:gap-083-shared-prompt-construction-module-config-schema-recoverable-path-r19-r24-r25-r26 -->
* merge phase gap-083-telemetry-default-off-gating-r28-r29 into feat/dispatch-loop-hardening (87a2f75) <!-- sw-deliver:gap-083-telemetry-default-off-gating-r28-r29 -->
* merge phase gap-083-tests-resolve-r31-r32 into feat/dispatch-loop-hardening (29ecc59) <!-- sw-deliver:gap-083-tests-resolve-r31-r32 -->
* merge phase gap-083-default-flip-quality-parity-milestone-r30 into feat/dispatch-loop-hardening (f148e87) <!-- sw-deliver:gap-083-default-flip-quality-parity-milestone-r30 -->
* merge phase gap-089-direct-planning-store-entry-point-and-unified-status-surface into feat/deliver-loop-planning-store-closure-hardening (c4524a7) <!-- sw-deliver:gap-089-direct-planning-store-entry-point-and-unified-status-surface -->
* merge phase gap-097-gap-101-merge-loop-discovery-and-sha-validation into feat/deliver-loop-planning-store-closure-hardening (db7b32e) <!-- sw-deliver:gap-097-gap-101-merge-loop-discovery-and-sha-validation -->
* merge phase gap-098-rematerialize-with-resync into feat/deliver-loop-planning-store-closure-hardening (606cebf) <!-- sw-deliver:gap-098-rematerialize-with-resync -->
* merge phase gap-102-terminal-pr-branch-validation into feat/deliver-loop-planning-store-closure-hardening (ddbbc0b) <!-- sw-deliver:gap-102-terminal-pr-branch-validation -->
* merge phase gap-103-retrospective-closes-planning-store-units into feat/deliver-loop-planning-store-closure-hardening (4fc1775) <!-- sw-deliver:gap-103-retrospective-closes-planning-store-units -->
* merge phase regression-coverage-and-documentation-impact into feat/deliver-loop-planning-store-closure-hardening (b1642fe) <!-- sw-deliver:regression-coverage-and-documentation-impact -->
* merge phase gap-105-opaque-locator-type-hygiene-r1-r3 into feat/planning-store-build-verify-hygiene (99ba9f1) <!-- sw-deliver:gap-105-opaque-locator-type-hygiene-r1-r3 -->
* merge phase gap-112-post-deliver-post-merge-closure-completeness-r4-r7 into feat/planning-store-build-verify-hygiene (49e65e0) <!-- sw-deliver:gap-112-post-deliver-post-merge-closure-completeness-r4-r7 -->
* merge phase gap-096-gap-100-build-chain-sot-sync-and-freshness-r11-r13 into feat/planning-store-build-verify-hygiene (8b5f91f) <!-- sw-deliver:gap-096-gap-100-build-chain-sot-sync-and-freshness-r11-r13 -->
* merge phase gap-081-gap-099-verify-override-follow-up-and-harness-isolation-r8-r10-r14-r15 into feat/planning-store-build-verify-hygiene (54c98db) <!-- sw-deliver:gap-081-gap-099-verify-override-follow-up-and-harness-isolation-r8-r10-r14-r15 -->
* merge phase docs-skill-remediation-and-gap-resolve-wiring-r16-r17 into feat/planning-store-build-verify-hygiene (9fd9eb8) <!-- sw-deliver:docs-skill-remediation-and-gap-resolve-wiring-r16-r17 -->
* merge phase facade-living-doc-ban-facade-living-doc-write-ban-mvp-r1-r5-r2a-r3a into feat/planning-store-interface-architecture (03c0de8) <!-- sw-deliver:facade-living-doc-ban-facade-living-doc-write-ban-mvp-r1-r5-r2a-r3a -->
* merge phase progress-no-phase-mint-progress-model-no-phase-mint-mvp-r6-r9-r8a-r24 into feat/planning-store-interface-architecture (1180319) <!-- sw-deliver:progress-no-phase-mint-progress-model-no-phase-mint-mvp-r6-r9-r8a-r24 -->
* merge phase gap-enrichment-frontmatter-gap-enrichment-frontmatter-hybrid-r17-r22-r17a into feat/planning-store-interface-architecture (434e5a6) <!-- sw-deliver:gap-enrichment-frontmatter-gap-enrichment-frontmatter-hybrid-r17-r22-r17a -->
* merge phase github-projects-matrix-github-projects-v2-matrix-r10-r15-r11a-r11b-r29a into feat/planning-store-interface-architecture (5f02895) <!-- sw-deliver:github-projects-matrix-github-projects-v2-matrix-r10-r15-r11a-r11b-r29a -->
* merge phase inbound-comments-native-ids-inbound-comments-native-ids-r18-r19 into feat/planning-store-interface-architecture (19f35ed) <!-- sw-deliver:inbound-comments-native-ids-inbound-comments-native-ids-r18-r19 -->
* merge phase amend-docs-gap-prereq-amend-decisions-docs-gap-pre-req-write-back-r16-r23-r26-r29 into feat/planning-store-interface-architecture (d7b57d5) <!-- sw-deliver:amend-docs-gap-prereq-amend-decisions-docs-gap-pre-req-write-back-r16-r23-r26-r29 -->
* merge phase correctness-issue-store-deliver-entry-r1-r3-small into feat/deliver-issue-store-hardening-and-loop-perf (0f7be8a) <!-- sw-deliver:correctness-issue-store-deliver-entry-r1-r3-small -->
* merge phase terminal-docs-currency-and-prepare-degrade-r4-r5-small into feat/deliver-issue-store-hardening-and-loop-perf (be2561f) <!-- sw-deliver:terminal-docs-currency-and-prepare-degrade-r4-r5-small -->
* merge phase perf-base-capture-drain-slim-status-timing-r6-r9-medium into feat/deliver-issue-store-hardening-and-loop-perf (0db7e96) <!-- sw-deliver:perf-base-capture-drain-slim-status-timing-r6-r9-medium -->
* merge phase ops-contract-cleanup-budget-isolation-status-vocab-facade-r10-r13-r16-medium into feat/deliver-issue-store-hardening-and-loop-perf (9f07f10) <!-- sw-deliver:ops-contract-cleanup-budget-isolation-status-vocab-facade-r10-r13-r16-medium -->
* merge phase docs-merge-policy-metrics-release-completeness-r17-r20-r19-small into feat/deliver-issue-store-hardening-and-loop-perf (def9578) <!-- sw-deliver:docs-merge-policy-metrics-release-completeness-r17-r20-r19-small -->
* merge phase consumability-and-cursor-r1-r2-r16-medium into feat/deliver-autonomy-and-finalize-hygiene (c972b0d) <!-- sw-deliver:consumability-and-cursor-r1-r2-r16-medium -->
* merge phase dispatch-lease-and-inline-enforcement-r7-r9-medium into feat/deliver-autonomy-and-finalize-hygiene (f021301) <!-- sw-deliver:dispatch-lease-and-inline-enforcement-r7-r9-medium -->
* merge phase resume-ci-self-wake-hang-takeover-r3-r5-r6-r8-r12-precedence-large into feat/deliver-autonomy-and-finalize-hygiene (265ed6d) <!-- sw-deliver:resume-ci-self-wake-hang-takeover-r3-r5-r6-r8-r12-precedence-large -->
* merge phase resume-ci-self-wake-hang-takeover-r3-r5-r6-r8-r12-precedence-large into feat/deliver-autonomy-and-finalize-hygiene (7619ba1) <!-- sw-deliver:resume-ci-self-wake-hang-takeover-r3-r5-r6-r8-r12-precedence-large -->
* merge phase pre-pr-targeted-pytest-smoke-r4-small into feat/deliver-autonomy-and-finalize-hygiene (0862727) <!-- sw-deliver:pre-pr-targeted-pytest-smoke-r4-small -->
* merge phase finalize-hygiene-r11-r13-medium into feat/deliver-autonomy-and-finalize-hygiene (f4e553d) <!-- sw-deliver:finalize-hygiene-r11-r13-medium -->
* merge phase harness-pollution-guard-docs-currency-r10-r17-medium into feat/deliver-autonomy-and-finalize-hygiene (d50daa9) <!-- sw-deliver:harness-pollution-guard-docs-currency-r10-r17-medium -->
* merge phase skill-identity-name-alignment-and-capability-relocation-workstream-b into feat/agentic-quality-patterns-and-standards-conformance (a07213a) <!-- sw-deliver:skill-identity-name-alignment-and-capability-relocation-workstream-b -->
* merge phase progressive-disclosure-budgets-and-forward-standard-adr-workstream-b into feat/agentic-quality-patterns-and-standards-conformance (8533a33) <!-- sw-deliver:progressive-disclosure-budgets-and-forward-standard-adr-workstream-b -->
* merge phase skills-spec-validation-gate-and-description-contract-workstream-b into feat/agentic-quality-patterns-and-standards-conformance (813cdad) <!-- sw-deliver:skills-spec-validation-gate-and-description-contract-workstream-b -->
* merge phase okf-memory-export-import-and-deterministic-index-log-workstream-c into feat/agentic-quality-patterns-and-standards-conformance (69caa99) <!-- sw-deliver:okf-memory-export-import-and-deterministic-index-log-workstream-c -->
* merge phase memory-link-traversal-consumers-and-richer-frontmatter-workstream-c into feat/agentic-quality-patterns-and-standards-conformance (5e0433d) <!-- sw-deliver:memory-link-traversal-consumers-and-richer-frontmatter-workstream-c -->
* merge phase adversarial-completion-claims-audit-workstream-a into feat/agentic-quality-patterns-and-standards-conformance (4786783) <!-- sw-deliver:adversarial-completion-claims-audit-workstream-a -->
* merge phase multi-hypothesis-rca-fan-out-workstream-a into feat/agentic-quality-patterns-and-standards-conformance (11caf29) <!-- sw-deliver:multi-hypothesis-rca-fan-out-workstream-a -->
* merge phase confidence-scored-primary-injected-playbooks-workstream-d into feat/agentic-quality-patterns-and-standards-conformance (16b9b3a) <!-- sw-deliver:confidence-scored-primary-injected-playbooks-workstream-d -->
* merge phase tournament-primitive-and-adversarial-rule-mining-workstream-a into feat/agentic-quality-patterns-and-standards-conformance (94e1ef3) <!-- sw-deliver:tournament-primitive-and-adversarial-rule-mining-workstream-a -->
* merge phase reader-actor-split-complexity-routing-and-token-budget-workstream-a into feat/agentic-quality-patterns-and-standards-conformance (dd90603) <!-- sw-deliver:reader-actor-split-complexity-routing-and-token-budget-workstream-a -->
* merge phase semantic-near-duplicate-detection-workstream-d into feat/agentic-quality-patterns-and-standards-conformance (6a29092) <!-- sw-deliver:semantic-near-duplicate-detection-workstream-d -->
* merge phase same-stage-escalation-and-staleness-classifier-workstream-d into feat/agentic-quality-patterns-and-standards-conformance (fd057d8) <!-- sw-deliver:same-stage-escalation-and-staleness-classifier-workstream-d -->
* merge phase telemetry-driven-task-prompt-improvement-workstream-d into feat/agentic-quality-patterns-and-standards-conformance (c7cd542) <!-- sw-deliver:telemetry-driven-task-prompt-improvement-workstream-d -->
* merge phase gate-manifest-lineage-validator-and-gate-taxonomy-r5-r6-r20-r29 into feat/turn-independent-ship-loop-and-gate-evidence (eb27f8d) <!-- sw-deliver:gate-manifest-lineage-validator-and-gate-taxonomy-r5-r6-r20-r29 -->
* merge phase run-entry-hardening-and-prd-064-depends-on-edge-r11-r12-r13-r18 into feat/turn-independent-ship-loop-and-gate-evidence (72e99ae) <!-- sw-deliver:run-entry-hardening-and-prd-064-depends-on-edge-r11-r12-r13-r18 -->
* merge phase phase-sizing-blocking-freeze-gate-r16 into feat/turn-independent-ship-loop-and-gate-evidence (1c56573) <!-- sw-deliver:phase-sizing-blocking-freeze-gate-r16 -->
* merge phase evidence-record-schema-resolver-and-binding-modes-r7-r21-r22 into feat/turn-independent-ship-loop-and-gate-evidence (a9a3727) <!-- sw-deliver:evidence-record-schema-resolver-and-binding-modes-r7-r21-r22 -->
* merge phase ship-loop-driver-core-step-classification-and-durable-resume-r1-r2-r23 into feat/turn-independent-ship-loop-and-gate-evidence (5f68ccc) <!-- sw-deliver:ship-loop-driver-core-step-classification-and-durable-resume-r1-r2-r23 -->
* merge phase mechanical-gate-handlers-and-evidence-writers-r9 into feat/turn-independent-ship-loop-and-gate-evidence (9b47a30) <!-- sw-deliver:mechanical-gate-handlers-and-evidence-writers-r9 -->
* merge phase terminal-enforcement-and-bypass-flag-constraint-r8-r10 into feat/turn-independent-ship-loop-and-gate-evidence (539c641) <!-- sw-deliver:terminal-enforcement-and-bypass-flag-constraint-r8-r10 -->
* merge phase deliver-integration-dispatch-interactive-parity-watchdog-and-lease-liveness-r3-r4-r26-r27-r28 into feat/turn-independent-ship-loop-and-gate-evidence (799a2ba) <!-- sw-deliver:deliver-integration-dispatch-interactive-parity-watchdog-and-lease-liveness-r3-r4-r26-r27-r28 -->
* merge phase terminal-acceptance-record-validator-and-halt-resume-r14-r15-r24-r25-r30 into feat/turn-independent-ship-loop-and-gate-evidence (e448d95) <!-- sw-deliver:terminal-acceptance-record-validator-and-halt-resume-r14-r15-r24-r25-r30 -->
* merge phase documentation-surfaces-a-commands-and-tasks-skill-r31 into feat/turn-independent-ship-loop-and-gate-evidence (63b7a41) <!-- sw-deliver:documentation-surfaces-a-commands-and-tasks-skill-r31 -->
* merge phase documentation-surfaces-b-skills-and-dispatch-rules-r31 into feat/turn-independent-ship-loop-and-gate-evidence (0948ad6) <!-- sw-deliver:documentation-surfaces-b-skills-and-dispatch-rules-r31 -->
* merge phase documentation-surfaces-c-reference-notes-and-attestation-boundary-r31-r32 into feat/turn-independent-ship-loop-and-gate-evidence (08ba761) <!-- sw-deliver:documentation-surfaces-c-reference-notes-and-attestation-boundary-r31-r32 -->
* merge phase zero-interaction-fixture-staged-rollout-and-regression-r17-r19 into feat/turn-independent-ship-loop-and-gate-evidence (cad7c21) <!-- sw-deliver:zero-interaction-fixture-staged-rollout-and-regression-r17-r19 -->
* merge phase op-contract-browse-status-shared-operator-contract-r1-browse-status-taxonomy-r1-r3-r4-r31-r32 into feat/linear-planning-store-provider-and-operator-projection (aafc879) <!-- sw-deliver:op-contract-browse-status-shared-operator-contract-r1-browse-status-taxonomy-r1-r3-r4-r31-r32 -->
* merge phase identity-ledger-drift-dirty-identity-ledger-typed-drift-dirty-resume-r2-r5-r27-r28 into feat/linear-planning-store-provider-and-operator-projection (2223b04) <!-- sw-deliver:identity-ledger-drift-dirty-identity-ledger-typed-drift-dirty-resume-r2-r5-r27-r28 -->
* merge phase linear-client-auth-budget-thin-linear-graphql-client-team-auth-dual-budgets-r9-r11-r14-r23 into feat/linear-planning-store-provider-and-operator-projection (a49b38a) <!-- sw-deliver:linear-client-auth-budget-thin-linear-graphql-client-team-auth-dual-budgets-r9-r11-r14-r23 -->
* merge phase projects-parity-github-projects-r18-parity-degradations-r18-r19 into feat/linear-planning-store-provider-and-operator-projection (62526df) <!-- sw-deliver:projects-parity-github-projects-r18-parity-degradations-r18-r19 -->
* merge phase linear-lcd-verbs-lcd-fixtureissuesstore-verb-parity-lock-overflow-r10 into feat/linear-planning-store-provider-and-operator-projection (499b4b2) <!-- sw-deliver:linear-lcd-verbs-lcd-fixtureissuesstore-verb-parity-lock-overflow-r10 -->
* merge phase linear-projection-schema-linear-operator-schema-initiative-cycles-typed-edges-r6-r8-r29 into feat/linear-planning-store-provider-and-operator-projection (92f3a69) <!-- sw-deliver:linear-projection-schema-linear-operator-schema-initiative-cycles-typed-edges-r6-r8-r29 -->
* merge phase linear-canonical-markdown-public-markdown-fidelity-suite-r15 into feat/linear-planning-store-provider-and-operator-projection (a2d0a6f) <!-- sw-deliver:linear-canonical-markdown-public-markdown-fidelity-suite-r15 -->
* merge phase dual-write-body-canonical-body-dual-write-vs-projection-r26 into feat/linear-planning-store-provider-and-operator-projection (6008539) <!-- sw-deliver:dual-write-body-canonical-body-dual-write-vs-projection-r26 -->
* merge phase comments-relations-facade-threaded-comments-typed-relations-schemas-r17-r24 into feat/linear-planning-store-provider-and-operator-projection (ae0c0dd) <!-- sw-deliver:comments-relations-facade-threaded-comments-typed-relations-schemas-r17-r24 -->
* merge phase registration-nonregression-adapter-footprint-registration-non-regression-r16-r20-r21 into feat/linear-planning-store-provider-and-operator-projection (ac4c5c4) <!-- sw-deliver:registration-nonregression-adapter-footprint-registration-non-regression-r16-r20-r21 -->
* merge phase dogfood-docs-oauth-dogfood-acceptance-docs-currency-oauth-docs-gate-r25-r30-r23 into feat/linear-planning-store-provider-and-operator-projection (6bd4f92) <!-- sw-deliver:dogfood-docs-oauth-dogfood-acceptance-docs-currency-oauth-docs-gate-r25-r30-r23 -->
* merge phase gap-close-absorb-close-gap-079-absorb-linkage-r22 into feat/linear-planning-store-provider-and-operator-projection (a54ce6d) <!-- sw-deliver:gap-close-absorb-close-gap-079-absorb-linkage-r22 -->
* merge phase wave-a-deliver-reliability-deliver-loop-reliability-r1-r9 into feat/operator-surface-reliability-craft-ux (c34da5b) <!-- sw-deliver:wave-a-deliver-reliability-deliver-loop-reliability-r1-r9 -->
* merge phase wave-a-deliver-reliability-deliver-loop-reliability-r1-r9 into feat/operator-surface-reliability-craft-ux (39a1fd7) <!-- sw-deliver:wave-a-deliver-reliability-deliver-loop-reliability-r1-r9 -->
* merge phase wave-a-resume-cwd-resume-short-circuit-and-orchestrator-adopt-r1-r2-medium into feat/post-067-dogfood-hardening (a6f991e) <!-- sw-deliver:wave-a-resume-cwd-resume-short-circuit-and-orchestrator-adopt-r1-r2-medium -->
* merge phase wave-a-paths-state-absolute-paths-and-primary-first-heartbeat-r3-r4-medium into feat/post-067-dogfood-hardening (2bbee86) <!-- sw-deliver:wave-a-paths-state-absolute-paths-and-primary-first-heartbeat-r3-r4-medium -->
* merge phase wave-c-docs-craft-badge-token-strip-operator-docs-r10-r12-small into feat/post-067-dogfood-hardening (4377e4a) <!-- sw-deliver:wave-c-docs-craft-badge-token-strip-operator-docs-r10-r12-small -->
* merge phase wave-a-merge-timeout-merge-run-next-timeout-and-recovery-r5-medium into feat/post-067-dogfood-hardening (d07a2c1) <!-- sw-deliver:wave-a-merge-timeout-merge-run-next-timeout-and-recovery-r5-medium -->
* merge phase wave-b-absorb-closure-absorb-linkage-close-audit-r6-r9-large into feat/post-067-dogfood-hardening (eabeb03) <!-- sw-deliver:wave-b-absorb-closure-absorb-linkage-close-audit-r6-r9-large -->
* merge phase wave-a-ship-run-chain-terminal-ship-run-non-exiting-prepare-watch-ci-r1-medium into feat/post-068-surface-hygiene-deliver-ergonomics (2358dc8) <!-- sw-deliver:wave-a-ship-run-chain-terminal-ship-run-non-exiting-prepare-watch-ci-r1-medium -->
* merge phase wave-c-github-release-badge-shields-io-github-release-badge-sot-r7-small into feat/post-068-surface-hygiene-deliver-ergonomics (cd0ed24) <!-- sw-deliver:wave-c-github-release-badge-shields-io-github-release-badge-sot-r7-small -->
* merge phase wave-a-absorb-doctor-scope-scope-absorb-pollution-doctor-r2-small into feat/post-068-surface-hygiene-deliver-ergonomics (5af3622) <!-- sw-deliver:wave-a-absorb-doctor-scope-scope-absorb-pollution-doctor-r2-small -->
* merge phase wave-a-gate-ergonomics-status-writes-and-orch-primary-skew-repair-r3-medium into feat/post-068-surface-hygiene-deliver-ergonomics (729b09e) <!-- sw-deliver:wave-a-gate-ergonomics-status-writes-and-orch-primary-skew-repair-r3-medium -->
* merge phase wave-b-local-only-docs-stop-publishing-learnings-decision-bodies-r4-small into feat/post-068-surface-hygiene-deliver-ergonomics (0949663) <!-- sw-deliver:wave-b-local-only-docs-stop-publishing-learnings-decision-bodies-r4-small -->
* merge phase wave-c-linear-sw-note-docs-document-linear-and-sw-note-r8-r9-small into feat/post-068-surface-hygiene-deliver-ergonomics (15718d1) <!-- sw-deliver:wave-c-linear-sw-note-docs-document-linear-and-sw-note-r8-r9-small -->
* merge phase wave-b-remove-docs-prds-drop-public-docs-prds-materialize-fail-closed-r5-medium into feat/post-068-surface-hygiene-deliver-ergonomics (a792e58) <!-- sw-deliver:wave-b-remove-docs-prds-drop-public-docs-prds-materialize-fail-closed-r5-medium -->
* merge phase wave-b-publish-surface-audit-verified-closed-publish-surface-checklist-r6-medium into feat/post-068-surface-hygiene-deliver-ergonomics (153d9f5) <!-- sw-deliver:wave-b-publish-surface-audit-verified-closed-publish-surface-checklist-r6-medium -->
* merge phase wave-c-init-defaults-docs-init-posture-seeds-r12-docs-r10-r12-medium into feat/post-068-surface-hygiene-deliver-ergonomics (6a62137) <!-- sw-deliver:wave-c-init-defaults-docs-init-posture-seeds-r12-docs-r10-r12-medium -->
* merge phase anchored-discovery-fail-closed-audit-small into feat/automated-delivery-closeout (8e5d1c8) <!-- sw-deliver:anchored-discovery-fail-closed-audit-small -->
* merge phase merge-to-delivery-correlation-closure-manifest-small into feat/automated-delivery-closeout (a15b898) <!-- sw-deliver:merge-to-delivery-correlation-closure-manifest-small -->
* merge phase cross-repo-credential-contract-small into feat/automated-delivery-closeout (b6fee3e) <!-- sw-deliver:cross-repo-credential-contract-small -->
* merge phase closure-correctness-hardening-regression-suite-small into feat/automated-delivery-closeout (ea4c5bb) <!-- sw-deliver:closure-correctness-hardening-regression-suite-small -->
* merge phase in-session-self-wake-fast-path-small into feat/automated-delivery-closeout (04836c6) <!-- sw-deliver:in-session-self-wake-fast-path-small -->
* merge phase merge-event-ci-workflow-observe-only-gate-small into feat/automated-delivery-closeout (4056e89) <!-- sw-deliver:merge-event-ci-workflow-observe-only-gate-small -->
* merge phase ci-close-out-driver-no-op-n-per-wave-surfacing-slo-small into feat/automated-delivery-closeout (52e2f2d) <!-- sw-deliver:ci-close-out-driver-no-op-n-per-wave-surfacing-slo-small -->
* merge phase revert-safety-reconciliation-small into feat/automated-delivery-closeout (4af9ba5) <!-- sw-deliver:revert-safety-reconciliation-small -->
* merge phase narrow-widen-globs-small into feat/post-070-deliver-hygiene (067e1aa) <!-- sw-deliver:narrow-widen-globs-small -->
* merge phase narrow-widen-globs-small into feat/post-070-deliver-hygiene (ebe3576) <!-- sw-deliver:narrow-widen-globs-small -->
* merge phase watchdog-classification-solely-semantics-small into feat/post-070-deliver-hygiene (4a172a4) <!-- sw-deliver:watchdog-classification-solely-semantics-small -->
* merge phase shared-harness-skew-skip-small into feat/post-070-deliver-hygiene (3c67f3a) <!-- sw-deliver:shared-harness-skew-skip-small -->
* merge phase version-txt-follows-release-please-manifest-small into feat/post-070-deliver-hygiene (4a7933d) <!-- sw-deliver:version-txt-follows-release-please-manifest-small -->
* merge phase migrate-docs-decisions-to-planning-store-home-medium into feat/post-070-deliver-hygiene (0fe1315) <!-- sw-deliver:migrate-docs-decisions-to-planning-store-home-medium -->
* merge phase standing-guidance-sweep-thin-agents-md-medium into feat/post-070-deliver-hygiene (f659bfc) <!-- sw-deliver:standing-guidance-sweep-thin-agents-md-medium -->
* merge phase merge-queue-liveness-drain-decoupling-medium into feat/post-070-deliver-hygiene (013d23d) <!-- sw-deliver:merge-queue-liveness-drain-decoupling-medium -->
* merge phase trusted-mutation-wrapper-medium into feat/post-070-deliver-hygiene (3b95f13) <!-- sw-deliver:trusted-mutation-wrapper-medium -->
* merge phase conductor-skill-headroom-soft-advisory-small into feat/post-070-deliver-hygiene (482817a) <!-- sw-deliver:conductor-skill-headroom-soft-advisory-small -->
* merge phase absorb-close-out-packaging-parity-small into feat/post-070-deliver-hygiene (623f767) <!-- sw-deliver:absorb-close-out-packaging-parity-small -->
* merge phase catalog-source-artifact-small into feat/pluggable-memory-adapter-framework (cf6a0ea) <!-- sw-deliver:catalog-source-artifact-small -->
* merge phase cancel-prd-010-planning-lifecycle-small into feat/pluggable-memory-adapter-framework (1276a97) <!-- sw-deliver:cancel-prd-010-planning-lifecycle-small -->
* merge phase catalog-emit-layout-inventory-small into feat/pluggable-memory-adapter-framework (2fa8cd1) <!-- sw-deliver:catalog-emit-layout-inventory-small -->
* merge phase open-memory-provider-schema-small into feat/pluggable-memory-adapter-framework (935cc4f) <!-- sw-deliver:open-memory-provider-schema-small -->
* merge phase registration-validator-small into feat/pluggable-memory-adapter-framework (1eb93aa) <!-- sw-deliver:registration-validator-small -->
* merge phase fail-closed-hook-trust-wiring-small into feat/pluggable-memory-adapter-framework (3385165) <!-- sw-deliver:fail-closed-hook-trust-wiring-small -->
* merge phase migrate-hard-coded-provider-consumers-small into feat/pluggable-memory-adapter-framework (4ec6ef9) <!-- sw-deliver:migrate-hard-coded-provider-consumers-small -->
* merge phase adapter-checklist-ssrf-credentials-small into feat/pluggable-memory-adapter-framework (3881c92) <!-- sw-deliver:adapter-checklist-ssrf-credentials-small -->
* merge phase provider-switch-operator-flow-small into feat/pluggable-memory-adapter-framework (b12f557) <!-- sw-deliver:provider-switch-operator-flow-small -->
* merge phase recallium-conformance-review-artifact-small into feat/pluggable-memory-adapter-framework (7315157) <!-- sw-deliver:recallium-conformance-review-artifact-small -->
* merge phase hermetic-third-provider-fixture-suite-small into feat/pluggable-memory-adapter-framework (156f604) <!-- sw-deliver:hermetic-third-provider-fixture-suite-small -->
* merge phase operator-author-documentation-small into feat/pluggable-memory-adapter-framework (2cc6af5) <!-- sw-deliver:operator-author-documentation-small -->
* merge phase fix-merge-enqueue-queue-wipe-small into feat/plugin-consumability-and-deliver-hygiene (48cbaa4) <!-- sw-deliver:fix-merge-enqueue-queue-wipe-small -->
* merge phase fix-phase-provision-stdout-json-parse-small into feat/plugin-consumability-and-deliver-hygiene (e2363c4) <!-- sw-deliver:fix-phase-provision-stdout-json-parse-small -->
* merge phase forward-manifest-entry-args-in-local-verify-medium into feat/plugin-consumability-and-deliver-hygiene (657deb3) <!-- sw-deliver:forward-manifest-entry-args-in-local-verify-medium -->
* merge phase task-model-allowlist-enforcement-medium into feat/plugin-consumability-and-deliver-hygiene (0c218cc) <!-- sw-deliver:task-model-allowlist-enforcement-medium -->
* merge phase shared-script-path-resolver-medium into feat/plugin-consumability-and-deliver-hygiene (ae12c17) <!-- sw-deliver:shared-script-path-resolver-medium -->
* merge phase init-owned-fa-ade-forwarders-medium into feat/plugin-consumability-and-deliver-hygiene (7e2fbe0) <!-- sw-deliver:init-owned-fa-ade-forwarders-medium -->
* merge phase docs-currency-absorb-close-out-small into feat/plugin-consumability-and-deliver-hygiene (3108e88) <!-- sw-deliver:docs-currency-absorb-close-out-small -->
* merge phase catalog-row-capability-flags into feat/mempalace-memory-provider (c19c09f) <!-- sw-deliver:catalog-row-capability-flags -->
* merge phase config-schema-provider-string into feat/mempalace-memory-provider (3829848) <!-- sw-deliver:config-schema-provider-string -->
* merge phase adapter-op-map-taxonomy into feat/mempalace-memory-provider (7d1cb01) <!-- sw-deliver:adapter-op-map-taxonomy -->
* merge phase edges-acceptance-register into feat/mempalace-memory-provider (3d024fb) <!-- sw-deliver:edges-acceptance-register -->
* merge phase rules-script-transport into feat/mempalace-memory-provider (5b665d7) <!-- sw-deliver:rules-script-transport -->
* merge phase interchange-memory-switch into feat/mempalace-memory-provider (05d4314) <!-- sw-deliver:interchange-memory-switch -->
* merge phase cache-integrity-hook-trust into feat/mempalace-memory-provider (d75ec5a) <!-- sw-deliver:cache-integrity-hook-trust -->
* merge phase operator-docs-sw-init into feat/mempalace-memory-provider (275bd9c) <!-- sw-deliver:operator-docs-sw-init -->
* merge phase search-exclusions-load-search into feat/mempalace-memory-provider (fc074e3) <!-- sw-deliver:search-exclusions-load-search -->
* merge phase emit-dist-lineage into feat/mempalace-memory-provider (dfe386a) <!-- sw-deliver:emit-dist-lineage -->
* merge phase store-expand-inactivate-purge into feat/mempalace-memory-provider (a2f32d3) <!-- sw-deliver:store-expand-inactivate-purge -->
* merge phase hermetic-fixtures-compatibility into feat/mempalace-memory-provider (5ee9bbc) <!-- sw-deliver:hermetic-fixtures-compatibility -->
* merge phase catalog-row-dual-mode-hooktransport into feat/basic-memory-provider (5ee3fee) <!-- sw-deliver:catalog-row-dual-mode-hooktransport -->
* merge phase config-schema-open-provider-string into feat/basic-memory-provider (f1f1ec0) <!-- sw-deliver:config-schema-open-provider-string -->
* merge phase config-schema-open-provider-string into feat/basic-memory-provider (a6869e2) <!-- sw-deliver:config-schema-open-provider-string -->
* merge phase catalog-row-loopback-hooktransport into feat/obsidian-memory-provider (27a507b) <!-- sw-deliver:catalog-row-loopback-hooktransport -->
* merge phase config-schema-open-provider-string into feat/obsidian-memory-provider (051987c) <!-- sw-deliver:config-schema-open-provider-string -->
* merge phase adapter-op-map-category-project-mapping into feat/obsidian-memory-provider (66368e5) <!-- sw-deliver:adapter-op-map-category-project-mapping -->
* merge phase loopback-transport-agent-ops-checklist into feat/obsidian-memory-provider (4c1d3ae) <!-- sw-deliver:loopback-transport-agent-ops-checklist -->
* merge phase rules-script-transport into feat/obsidian-memory-provider (bd60e44) <!-- sw-deliver:rules-script-transport -->
* merge phase interchange-memory-switch into feat/obsidian-memory-provider (9e3a75b) <!-- sw-deliver:interchange-memory-switch -->
* merge phase cache-hook-trust into feat/obsidian-memory-provider (e58a65a) <!-- sw-deliver:cache-hook-trust -->
* merge phase operator-docs-sw-init into feat/obsidian-memory-provider (f291124) <!-- sw-deliver:operator-docs-sw-init -->
* merge phase hermetic-fixtures-compatibility into feat/obsidian-memory-provider (2ffe2e4) <!-- sw-deliver:hermetic-fixtures-compatibility -->
* merge phase emit-dist-lineage into feat/obsidian-memory-provider (186edb6) <!-- sw-deliver:emit-dist-lineage -->
* merge phase call-site-inventory-unclassified-literal-guard-medium into feat/consumer-scripts-facade-placement (d935915) <!-- sw-deliver:call-site-inventory-unclassified-literal-guard-medium -->
* merge phase multi-root-plugin-probe-consumer-fail-closed-medium into feat/consumer-scripts-facade-placement (35f0303) <!-- sw-deliver:multi-root-plugin-probe-consumer-fail-closed-medium -->
* merge phase canonical-bootstrap-cli-medium into feat/consumer-scripts-facade-placement (9cb9618) <!-- sw-deliver:canonical-bootstrap-cli-medium -->
* merge phase retire-consumer-fa-ade-emit-medium into feat/consumer-scripts-facade-placement (ac0b76c) <!-- sw-deliver:retire-consumer-fa-ade-emit-medium -->
* merge phase legacy-fa-ade-removal-clobber-detection-medium into feat/consumer-scripts-facade-placement (ad59caf) <!-- sw-deliver:legacy-fa-ade-removal-clobber-detection-medium -->
* merge phase zero-footprint-probe-replacing-fa-ade-present-small into feat/consumer-scripts-facade-placement (630c28b) <!-- sw-deliver:zero-footprint-probe-replacing-fa-ade-present-small -->
* merge phase migrate-commands-to-bootstrap-form-medium into feat/consumer-scripts-facade-placement (4dfa615) <!-- sw-deliver:migrate-commands-to-bootstrap-form-medium -->
* merge phase migrate-skills-references-hooks-ci-templates-medium into feat/consumer-scripts-facade-placement (86b061a) <!-- sw-deliver:migrate-skills-references-hooks-ci-templates-medium -->
* merge phase operator-docs-layout-boundaries-small into feat/consumer-scripts-facade-placement (399a05b) <!-- sw-deliver:operator-docs-layout-boundaries-small -->
* merge phase integration-smokes-suite-green-medium into feat/consumer-scripts-facade-placement (be8d09e) <!-- sw-deliver:integration-smokes-suite-green-medium -->
* merge phase statuscode-normalizer into feat/host-check-evidence-validity (6af0107) <!-- sw-deliver:statuscode-normalizer -->
* merge phase shared-transport-classifier into feat/host-check-evidence-validity (0dc12e0) <!-- sw-deliver:shared-transport-classifier -->
* merge phase fixture-realism-and-secret-patterns into feat/host-check-evidence-validity (359b39a) <!-- sw-deliver:fixture-realism-and-secret-patterns -->
* merge phase checks-verb-migration-github-gitlab-bitbucket into feat/host-check-evidence-validity (955ae60) <!-- sw-deliver:checks-verb-migration-github-gitlab-bitbucket -->
* merge phase github-non-checks-verb-audit into feat/host-check-evidence-validity (ae49e2a) <!-- sw-deliver:github-non-checks-verb-audit -->
* merge phase gate-evidence-envelope-and-host-data-replacement into feat/host-check-evidence-validity (1321c7f) <!-- sw-deliver:gate-evidence-envelope-and-host-data-replacement -->
* merge phase validity-matrix-and-host-auth-required-short-circuit into feat/host-check-evidence-validity (4b9bc7c) <!-- sw-deliver:validity-matrix-and-host-auth-required-short-circuit -->
* merge phase capability-probe into feat/host-check-evidence-validity (2e2fe58) <!-- sw-deliver:capability-probe -->
* merge phase no-secondary-evidence-fallback-on-denied-checks into feat/host-check-evidence-validity (4849d87) <!-- sw-deliver:no-secondary-evidence-fallback-on-denied-checks -->
* merge phase remediation-fragment-and-consumer-halt into feat/host-check-evidence-validity (dbe766a) <!-- sw-deliver:remediation-fragment-and-consumer-halt -->
* merge phase emit-time-redaction-and-build-chain into feat/host-check-evidence-validity (4ace223) <!-- sw-deliver:emit-time-redaction-and-build-chain -->
* merge phase documentation-surfaces into feat/host-check-evidence-validity (53ccb0d) <!-- sw-deliver:documentation-surfaces -->
* merge phase target-lock-primitive-heartbeat-and-takeover-medium into feat/workflow-state-machine-hardening (58b9634) <!-- sw-deliver:target-lock-primitive-heartbeat-and-takeover-medium -->
* merge phase deliver-run-identity-and-run-scoped-layout-helper-medium into feat/workflow-state-machine-hardening (178036c) <!-- sw-deliver:deliver-run-identity-and-run-scoped-layout-helper-medium -->
* merge phase run-scoped-plan-persistence-and-hash-verification-medium into feat/workflow-state-machine-hardening (27dbde5) <!-- sw-deliver:run-scoped-plan-persistence-and-hash-verification-medium -->
* merge phase run-namespaced-status-discovery-and-glob-removal-small into feat/workflow-state-machine-hardening (6e08797) <!-- sw-deliver:run-namespaced-status-discovery-and-glob-removal-small -->
* merge phase reader-migration-deliver-core-readers-medium into feat/workflow-state-machine-hardening (fa58093) <!-- sw-deliver:reader-migration-deliver-core-readers-medium -->
* merge phase reader-migration-auxiliary-readers-medium into feat/workflow-state-machine-hardening (4463a5d) <!-- sw-deliver:reader-migration-auxiliary-readers-medium -->
* merge phase precedence-classes-and-lock-before-mutation-ordering-medium into feat/workflow-state-machine-hardening (7a0a3d6) <!-- sw-deliver:precedence-classes-and-lock-before-mutation-ordering-medium -->
* merge phase global-plan-literal-lint-and-currency-gate-reader-small into feat/workflow-state-machine-hardening (e22a28a) <!-- sw-deliver:global-plan-literal-lint-and-currency-gate-reader-small -->
* merge phase drain-budget-continuation-and-transition-receipts-medium into feat/workflow-state-machine-hardening (24cfa80) <!-- sw-deliver:drain-budget-continuation-and-transition-receipts-medium -->
* merge phase global-plan-literal-lint-and-currency-gate-reader-small into feat/workflow-state-machine-hardening (8a0fd79) <!-- sw-deliver:global-plan-literal-lint-and-currency-gate-reader-small -->
* merge phase doc-driver-state-machine-and-doc-run-lock-medium into feat/workflow-state-machine-hardening (03f625e) <!-- sw-deliver:doc-driver-state-machine-and-doc-run-lock-medium -->
* merge phase freeze-ownership-durability-and-related-work-stage-medium into feat/workflow-state-machine-hardening (e2c211a) <!-- sw-deliver:freeze-ownership-durability-and-related-work-stage-medium -->
* merge phase brainstorm-reference-resolution-and-publication-cutover-medium into feat/workflow-state-machine-hardening (e4b5b53) <!-- sw-deliver:brainstorm-reference-resolution-and-publication-cutover-medium -->
* merge phase number-reservation-and-final-triage-rescore-medium into feat/workflow-state-machine-hardening (9cbdbaa) <!-- sw-deliver:number-reservation-and-final-triage-rescore-medium -->
* merge phase frozen-specification-versus-progress-ledger-medium into feat/workflow-state-machine-hardening (6c337a7) <!-- sw-deliver:frozen-specification-versus-progress-ledger-medium -->
* merge phase operator-surface-list-resume-and-legacy-adoption-medium into feat/workflow-state-machine-hardening (fb51db5) <!-- sw-deliver:operator-surface-list-resume-and-legacy-adoption-medium -->
* merge phase run-finalization-and-terminal-receipt-medium into feat/workflow-state-machine-hardening (5ab9e40) <!-- sw-deliver:run-finalization-and-terminal-receipt-medium -->
* merge phase command-documentation-currency-medium into feat/workflow-state-machine-hardening (79d6e1d) <!-- sw-deliver:command-documentation-currency-medium -->
* merge phase command-documentation-currency-medium into feat/workflow-state-machine-hardening (deae4c0) <!-- sw-deliver:command-documentation-currency-medium -->
* merge phase layout-and-operator-guide-currency-medium into feat/workflow-state-machine-hardening (ed65f1b) <!-- sw-deliver:layout-and-operator-guide-currency-medium -->
* merge phase conductor-contract-and-generated-surfaces-medium into feat/workflow-state-machine-hardening (43093aa) <!-- sw-deliver:conductor-contract-and-generated-surfaces-medium -->
* merge phase credential-model-secret-wrapper-tri-state-result-medium into feat/credential-repository-isolation (42e5fc4) <!-- sw-deliver:credential-model-secret-wrapper-tri-state-result-medium -->
* merge phase machine-local-selector-file-schema-scope-integrity-medium into feat/credential-repository-isolation (9256e65) <!-- sw-deliver:machine-local-selector-file-schema-scope-integrity-medium -->
* merge phase endpoint-guard-and-broker-owned-send-path-medium into feat/credential-repository-isolation (4b3a5c4) <!-- sw-deliver:endpoint-guard-and-broker-owned-send-path-medium -->
* merge phase trust-on-first-use-pairing-and-provenance-journal-medium into feat/credential-repository-isolation (602fec5) <!-- sw-deliver:trust-on-first-use-pairing-and-provenance-journal-medium -->
* merge phase default-deny-child-environment-constructors-medium into feat/credential-repository-isolation (20826b6) <!-- sw-deliver:default-deny-child-environment-constructors-medium -->
* merge phase resolver-precedence-scope-tri-state-timeouts-medium into feat/credential-repository-isolation (a97f529) <!-- sw-deliver:resolver-precedence-scope-tri-state-timeouts-medium -->
* merge phase hook-and-adapter-subprocess-adoption-medium into feat/credential-repository-isolation (494c2d2) <!-- sw-deliver:hook-and-adapter-subprocess-adoption-medium -->
* merge phase native-keystore-backend-and-platform-matrix-medium into feat/credential-repository-isolation (e689099) <!-- sw-deliver:native-keystore-backend-and-platform-matrix-medium -->
* merge phase hardened-git-credential-backend-small into feat/credential-repository-isolation (c1a52f1) <!-- sw-deliver:hardened-git-credential-backend-small -->
* merge phase ast-environment-read-lint-and-exemption-manifest-medium into feat/credential-repository-isolation (45df208) <!-- sw-deliver:ast-environment-read-lint-and-exemption-manifest-medium -->
* merge phase github-cli-backend-with-gh-config-dir-isolation-small into feat/credential-repository-isolation (f0a588d) <!-- sw-deliver:github-cli-backend-with-gh-config-dir-isolation-small -->
* merge phase repositorycontext-factory-and-context-envelope-medium into feat/credential-repository-isolation (f14f4f2) <!-- sw-deliver:repositorycontext-factory-and-context-envelope-medium -->
* merge phase explicit-env-backend-and-ci-declaration-path-medium into feat/credential-repository-isolation (a418e3f) <!-- sw-deliver:explicit-env-backend-and-ci-declaration-path-medium -->
* merge phase durable-disable-record-and-backend-control-resolver-medium into feat/credential-repository-isolation (173182b) <!-- sw-deliver:durable-disable-record-and-backend-control-resolver-medium -->
* merge phase run-bound-identity-probe-small into feat/credential-repository-isolation (48d8088) <!-- sw-deliver:run-bound-identity-probe-small -->
* merge phase phase-mode-context-and-harness-predicate-medium into feat/credential-repository-isolation (3a36d7d) <!-- sw-deliver:phase-mode-context-and-harness-predicate-medium -->
* merge phase committed-config-surface-and-deprecation-precedence-medium into feat/credential-repository-isolation (0a96f49) <!-- sw-deliver:committed-config-surface-and-deprecation-precedence-medium -->
* merge phase host-transport-migration-medium into feat/credential-repository-isolation (f04212b) <!-- sw-deliver:host-transport-migration-medium -->
* merge phase planning-issue-store-client-migration-medium into feat/credential-repository-isolation (c17c1d8) <!-- sw-deliver:planning-issue-store-client-migration-medium -->
* merge phase remaining-enumerated-transports-medium into feat/credential-repository-isolation (9276bd2) <!-- sw-deliver:remaining-enumerated-transports-medium -->
* merge phase memory-adapters-and-hook-spawned-providers-small into feat/credential-repository-isolation (8f5ca30) <!-- sw-deliver:memory-adapters-and-hook-spawned-providers-small -->
* merge phase identity-aware-authentication-doctor-medium into feat/credential-repository-isolation (d6c121e) <!-- sw-deliver:identity-aware-authentication-doctor-medium -->
* merge phase init-migration-and-progressive-disclosure-medium into feat/credential-repository-isolation (3264548) <!-- sw-deliver:init-migration-and-progressive-disclosure-medium -->
* merge phase operator-documentation-currency-medium into feat/credential-repository-isolation (3bf234b) <!-- sw-deliver:operator-documentation-currency-medium -->
* merge phase provider-and-workflow-documentation-currency-medium into feat/credential-repository-isolation (a3e1b05) <!-- sw-deliver:provider-and-workflow-documentation-currency-medium -->
* merge phase rollout-alias-removal-preflight-dist-regeneration-medium into feat/credential-repository-isolation (ab6cf39) <!-- sw-deliver:rollout-alias-removal-preflight-dist-regeneration-medium -->
* merge phase transaction-coordinator-durable-journal-medium into feat/planning-authority-memory-integrity (993ac25) <!-- sw-deliver:transaction-coordinator-durable-journal-medium -->
* merge phase memory-envelope-v2-codec-and-v1-upgrader-medium into feat/planning-authority-memory-integrity (2a8f1a5) <!-- sw-deliver:memory-envelope-v2-codec-and-v1-upgrader-medium -->
* merge phase sourceoftruth-default-flip-behind-a-fail-closed-gate-small into feat/planning-authority-memory-integrity (703da01) <!-- sw-deliver:sourceoftruth-default-flip-behind-a-fail-closed-gate-small -->
* merge phase hermetic-memory-eval-harness-medium into feat/planning-authority-memory-integrity (66b9adc) <!-- sw-deliver:hermetic-memory-eval-harness-medium -->
* merge phase authority-decision-object-fallback-reason-mapping-medium into feat/planning-authority-memory-integrity (c3fca5b) <!-- sw-deliver:authority-decision-object-fallback-reason-mapping-medium -->
* merge phase import-and-cli-inventory-plus-generated-shims-small into feat/planning-authority-memory-integrity (c700c71) <!-- sw-deliver:import-and-cli-inventory-plus-generated-shims-small -->
* merge phase store-atomic-write-and-interchange-adopt-the-coordinator-medium into feat/planning-authority-memory-integrity (7865f4b) <!-- sw-deliver:store-atomic-write-and-interchange-adopt-the-coordinator-medium -->
* merge phase domain-package-model-repository-identity-migrations-medium into feat/planning-authority-memory-integrity (778c8f0) <!-- sw-deliver:domain-package-model-repository-identity-migrations-medium -->
* merge phase deduplication-fingerprint-allowlist-small into feat/planning-authority-memory-integrity (b8e3966) <!-- sw-deliver:deduplication-fingerprint-allowlist-small -->
* merge phase sensitivity-tiers-and-monotonic-declassification-small into feat/planning-authority-memory-integrity (7c3b638) <!-- sw-deliver:sensitivity-tiers-and-monotonic-declassification-small -->
* merge phase destination-binding-and-emission-point-registry-medium into feat/planning-authority-memory-integrity (0e32761) <!-- sw-deliver:destination-binding-and-emission-point-registry-medium -->
* merge phase resolve-backend-cutover-write-lint-and-the-prd-080-boundary-medium into feat/planning-authority-memory-integrity (cda108c) <!-- sw-deliver:resolve-backend-cutover-write-lint-and-the-prd-080-boundary-medium -->
* merge phase authority-hysteresis-and-per-operation-pinning-small into feat/planning-authority-memory-integrity (3f9cde8) <!-- sw-deliver:authority-hysteresis-and-per-operation-pinning-small -->
* merge phase windows-safe-selector-integrity-check-r4 into feat/ci-reliability-and-runner-credential-resolution (f0519af) <!-- sw-deliver:windows-safe-selector-integrity-check-r4 -->
* merge phase repin-deliver-closeout-workflow-action-refs-r9 into feat/ci-reliability-and-runner-credential-resolution (00497e0) <!-- sw-deliver:repin-deliver-closeout-workflow-action-refs-r9 -->
* merge phase disjoint-pytest-shard-partitioning-r1 into feat/ci-reliability-and-runner-credential-resolution (0890cf6) <!-- sw-deliver:disjoint-pytest-shard-partitioning-r1 -->
* merge phase resolver-consults-committed-ci-selector-before-failing-closed-r3 into feat/ci-reliability-and-runner-credential-resolution (d062adb) <!-- sw-deliver:resolver-consults-committed-ci-selector-before-failing-closed-r3 -->
* merge phase auto-scaling-required-shard-count-r2 into feat/ci-reliability-and-runner-credential-resolution (de3dee8) <!-- sw-deliver:auto-scaling-required-shard-count-r2 -->
* merge phase fix-the-nightly-scheduled-full-plus-integration-lane-r7 into feat/ci-reliability-and-runner-credential-resolution (0917e5a) <!-- sw-deliver:fix-the-nightly-scheduled-full-plus-integration-lane-r7 -->
* merge phase pin-validity-ci-check-r10 into feat/ci-reliability-and-runner-credential-resolution (57a66cd) <!-- sw-deliver:pin-validity-ci-check-r10 -->
* merge phase triage-and-fix-hermetic-credential-test-failures-r5 into feat/ci-reliability-and-runner-credential-resolution (d366c5e) <!-- sw-deliver:triage-and-fix-hermetic-credential-test-failures-r5 -->
* merge phase triage-owner-notification-path-for-a-red-nightly-lane-r8 into feat/ci-reliability-and-runner-credential-resolution (789c679) <!-- sw-deliver:triage-owner-notification-path-for-a-red-nightly-lane-r8 -->
* merge phase register-credentials-tree-in-a-required-pr-ci-shard-r6 into feat/ci-reliability-and-runner-credential-resolution (e948f5a) <!-- sw-deliver:register-credentials-tree-in-a-required-pr-ci-shard-r6 -->
* merge phase selector-schema-parser-resolver-gains-per-entry-tokenenv-small into feat/credential-broker-and-privacy-hardening (18cb4be) <!-- sw-deliver:selector-schema-parser-resolver-gains-per-entry-tokenenv-small -->
* merge phase doctor-resolves-the-memory-surface-accurately-and-never-crashes-small into feat/credential-broker-and-privacy-hardening (7e8a08b) <!-- sw-deliver:doctor-resolves-the-memory-surface-accurately-and-never-crashes-small -->
* merge phase hermetic-credential-test-fixture-small into feat/credential-broker-and-privacy-hardening (aa98f63) <!-- sw-deliver:hermetic-credential-test-fixture-small -->
* merge phase privacy-tier-resolver-fails-closed-on-an-inconclusive-probe-small into feat/credential-broker-and-privacy-hardening (1eb439f) <!-- sw-deliver:privacy-tier-resolver-fails-closed-on-an-inconclusive-probe-small -->
* merge phase suppress-mismatched-provider-selector-writes-in-guided-sw-init-small into feat/credential-broker-and-privacy-hardening (0734aa3) <!-- sw-deliver:suppress-mismatched-provider-selector-writes-in-guided-sw-init-small -->
* merge phase recallium-rules-py-reports-the-real-broker-refusal-code-small into feat/credential-broker-and-privacy-hardening (1eeb12d) <!-- sw-deliver:recallium-rules-py-reports-the-real-broker-refusal-code-small -->
* merge phase guardrail-hook-surfaces-the-distinguishing-code-not-a-generic-unreachable-message-small into feat/credential-broker-and-privacy-hardening (7d6154c) <!-- sw-deliver:guardrail-hook-surfaces-the-distinguishing-code-not-a-generic-unreachable-message-small -->
* merge phase freeze-integrity-split-recursive-freeze-path-and-harden-idempotency-r5-r6 into feat/deliver-and-doc-loop-orchestration-integrity (2c5841a) <!-- sw-deliver:freeze-integrity-split-recursive-freeze-path-and-harden-idempotency-r5-r6 -->
* merge phase run-identity-locking-fail-closed-plan-adoption-r1-r2 into feat/deliver-and-doc-loop-orchestration-integrity (1e7a3f3) <!-- sw-deliver:run-identity-locking-fail-closed-plan-adoption-r1-r2 -->
* merge phase freeze-integrity-split-recursive-freeze-path-and-harden-idempotency-r5-r6 into feat/deliver-and-doc-loop-orchestration-integrity (9038a3e) <!-- sw-deliver:freeze-integrity-split-recursive-freeze-path-and-harden-idempotency-r5-r6 -->
* merge phase doc-loop-robustness-run-id-validation-and-canonical-anchoring-r7-r8 into feat/deliver-and-doc-loop-orchestration-integrity (4610270) <!-- sw-deliver:doc-loop-robustness-run-id-validation-and-canonical-anchoring-r7-r8 -->
* merge phase doc-behavior-drift-and-compliance-cli-docs-conductor-docs-missing-config-key-r12-r13-r19 into feat/deliver-and-doc-loop-orchestration-integrity (8adc7b7) <!-- sw-deliver:doc-behavior-drift-and-compliance-cli-docs-conductor-docs-missing-config-key-r12-r13-r19 -->
* merge phase wiring-proof-task-row-schema-field-and-reachability-check-r15-r16 into feat/deliver-and-doc-loop-orchestration-integrity (34222ab) <!-- sw-deliver:wiring-proof-task-row-schema-field-and-reachability-check-r15-r16 -->
* merge phase wiring-proof-deferred-placeholder-lint-r17 into feat/deliver-and-doc-loop-orchestration-integrity (d1659ed) <!-- sw-deliver:wiring-proof-deferred-placeholder-lint-r17 -->
* merge phase wiring-proof-live-probe-producers-for-the-operator-projection-adapter-complete-claim-r18 into feat/deliver-and-doc-loop-orchestration-integrity (f13ced7) <!-- sw-deliver:wiring-proof-live-probe-producers-for-the-operator-projection-adapter-complete-claim-r18 -->
* merge phase path-anchoring-complete-r28-canonical-root-resolution-r4 into feat/deliver-and-doc-loop-orchestration-integrity (74e5eb1) <!-- sw-deliver:path-anchoring-complete-r28-canonical-root-resolution-r4 -->
* merge phase doc-loop-robustness-release-the-doc-run-lock-on-terminal-completion-r9 into feat/deliver-and-doc-loop-orchestration-integrity (5217b63) <!-- sw-deliver:doc-loop-robustness-release-the-doc-run-lock-on-terminal-completion-r9 -->
* merge phase doc-loop-robustness-scope-the-doc-driver-environment-signal-r10 into feat/deliver-and-doc-loop-orchestration-integrity (1870707) <!-- sw-deliver:doc-loop-robustness-scope-the-doc-driver-environment-signal-r10 -->
* merge phase doc-loop-robustness-single-related-work-checkpoint-r11 into feat/deliver-and-doc-loop-orchestration-integrity (9be106b) <!-- sw-deliver:doc-loop-robustness-single-related-work-checkpoint-r11 -->
* merge phase feature-seed-contract-doc-to-feature-handoff-lock-seed-verify-release-r14 into feat/deliver-and-doc-loop-orchestration-integrity (f5ef8e6) <!-- sw-deliver:feature-seed-contract-doc-to-feature-handoff-lock-seed-verify-release-r14 -->
* merge phase stable-exhaustive-partition-library-small into feat/ci-test-plan-wall-clock-and-nightly (b68b1d6) <!-- sw-deliver:stable-exhaustive-partition-library-small -->
* merge phase stable-exhaustive-partition-library-small into feat/ci-test-plan-wall-clock-and-nightly (8f1e260) <!-- sw-deliver:stable-exhaustive-partition-library-small -->
* merge phase real-retrieval-in-hermetic-memory-eval-r1 into feat/prd-provider-finalization-memory-and-planning-store-adapters (5d437c7) <!-- sw-deliver:real-retrieval-in-hermetic-memory-eval-r1 -->
* merge phase linear-stage-1-promotion-r2 into feat/prd-provider-finalization-memory-and-planning-store-adapters (0a73484) <!-- sw-deliver:linear-stage-1-promotion-r2 -->
* merge phase memory-provider-catalog-supportstatus-mechanism-mempalace-finalize-r3 into feat/prd-provider-finalization-memory-and-planning-store-adapters (8bc6c87) <!-- sw-deliver:memory-provider-catalog-supportstatus-mechanism-mempalace-finalize-r3 -->
* merge phase basic-memory-finalize-r4 into feat/prd-provider-finalization-memory-and-planning-store-adapters (d1c065b) <!-- sw-deliver:basic-memory-finalize-r4 -->
* merge phase obsidian-finalize-r5 into feat/prd-provider-finalization-memory-and-planning-store-adapters (383a728) <!-- sw-deliver:obsidian-finalize-r5 -->
* merge phase surface-tokenenv-deprecation-notices-in-the-credential-doctor-r1 into feat/prd-documentation-and-operator-ux-accuracy (63ec63c) <!-- sw-deliver:surface-tokenenv-deprecation-notices-in-the-credential-doctor-r1 -->
* merge phase correct-recallium-md-s-brainstorm-distillation-storage-path-r3 into feat/prd-documentation-and-operator-ux-accuracy (e7a36f5) <!-- sw-deliver:correct-recallium-md-s-brainstorm-distillation-storage-path-r3 -->
* merge phase surface-tokenenv-deprecation-in-the-default-repo-wide-doctor-r2 into feat/prd-documentation-and-operator-ux-accuracy (ebf5c8f) <!-- sw-deliver:surface-tokenenv-deprecation-in-the-default-repo-wide-doctor-r2 -->
* merge phase correct-issue-store-md-s-freeze-procedure-step-5-r4 into feat/prd-documentation-and-operator-ux-accuracy (b62e9a6) <!-- sw-deliver:correct-issue-store-md-s-freeze-procedure-step-5-r4 -->
* merge phase retarget-sw-amend-md-and-sw-retrospective-md-from-reconcile-status-py-r5 into feat/prd-documentation-and-operator-ux-accuracy (bc3604e) <!-- sw-deliver:retarget-sw-amend-md-and-sw-retrospective-md-from-reconcile-status-py-r5 -->
* merge phase retarget-sw-status-md-and-living-status-skill-md-from-reconcile-status-py-r5 into feat/prd-documentation-and-operator-ux-accuracy (34f2543) <!-- sw-deliver:retarget-sw-status-md-and-living-status-skill-md-from-reconcile-status-py-r5 -->
* merge phase retarget-sw-status-md-and-living-status-skill-md-from-reconcile-status-py-r5 into feat/prd-documentation-and-operator-ux-accuracy (018bcbd) <!-- sw-deliver:retarget-sw-status-md-and-living-status-skill-md-from-reconcile-status-py-r5 -->
* merge phase retarget-memory-skill-md-and-terminal-lifecycle-md-verify-corpus-wide-r5 into feat/prd-documentation-and-operator-ux-accuracy (174780e) <!-- sw-deliver:retarget-memory-skill-md-and-terminal-lifecycle-md-verify-corpus-wide-r5 -->
* merge phase retarget-memory-skill-md-and-terminal-lifecycle-md-verify-corpus-wide-r5 into feat/prd-documentation-and-operator-ux-accuracy (e48a5dd) <!-- sw-deliver:retarget-memory-skill-md-and-terminal-lifecycle-md-verify-corpus-wide-r5 -->
* merge phase regenerate-dist-mirrors-for-the-r3-r5-fix-set-r6 into feat/prd-documentation-and-operator-ux-accuracy (e0f628d) <!-- sw-deliver:regenerate-dist-mirrors-for-the-r3-r5-fix-set-r6 -->
* merge phase lock-etag-re-fetch-fix-r1-r2-r6 into feat/prd-freeze-etag-retry-and-absorb-edge-preservation (3354ce6) <!-- sw-deliver:lock-etag-re-fetch-fix-r1-r2-r6 -->
* merge phase freeze-first-attempt-convergence-smoke-r2 into feat/prd-freeze-etag-retry-and-absorb-edge-preservation (41ed336) <!-- sw-deliver:freeze-first-attempt-convergence-smoke-r2 -->
* merge phase end-to-end-absorb-linkage-regression-suite-registration-r5-r6 into feat/prd-freeze-etag-retry-and-absorb-edge-preservation (b104161) <!-- sw-deliver:end-to-end-absorb-linkage-regression-suite-registration-r5-r6 -->
* merge phase tier-aware-brainstorm-gate-in-doc-link-r1 into feat/prd-doc-loop-tier-correctness-and-repository-context-identity (c529f24) <!-- sw-deliver:tier-aware-brainstorm-gate-in-doc-link-r1 -->
* merge phase repositorycontext-identity-and-credential-scoping-r4-r5 into feat/prd-doc-loop-tier-correctness-and-repository-context-identity (01f2018) <!-- sw-deliver:repositorycontext-identity-and-credential-scoping-r4-r5 -->
* merge phase durable-pending-transition-receipts-in-doc-loop-r2 into feat/prd-doc-loop-tier-correctness-and-repository-context-identity (c8c37db) <!-- sw-deliver:durable-pending-transition-receipts-in-doc-loop-r2 -->
* merge phase feature-seed-completion-requires-verified-commit-outcome-r6 into feat/prd-doc-loop-tier-correctness-and-repository-context-identity (17c1c61) <!-- sw-deliver:feature-seed-completion-requires-verified-commit-outcome-r6 -->
* merge phase lease-validation-on-every-mutating-doc-loop-resume-r3 into feat/prd-doc-loop-tier-correctness-and-repository-context-identity (3551a42) <!-- sw-deliver:lease-validation-on-every-mutating-doc-loop-resume-r3 -->
* merge phase lock-the-shared-doc-run-index-r1 into feat/prd-doc-loop-concurrency-and-coordination-hardening (fdf3087) <!-- sw-deliver:lock-the-shared-doc-run-index-r1 -->
* merge phase cross-clone-remote-lease-r2 into feat/prd-doc-loop-concurrency-and-coordination-hardening (cd88632) <!-- sw-deliver:cross-clone-remote-lease-r2 -->
* merge phase evidence-backed-provider-conformance-r3 into feat/prd-doc-loop-concurrency-and-coordination-hardening (6eef5f1) <!-- sw-deliver:evidence-backed-provider-conformance-r3 -->
* merge phase generate-workflow-docs-from-executable-schema-r4 into feat/prd-doc-loop-concurrency-and-coordination-hardening (2dc7dc5) <!-- sw-deliver:generate-workflow-docs-from-executable-schema-r4 -->
* merge phase durable-projection-outbox-r5 into feat/prd-doc-loop-concurrency-and-coordination-hardening (1ab501a) <!-- sw-deliver:durable-projection-outbox-r5 -->
* merge phase rename-the-planning-cache-backend-r1 into feat/prd-planning-cache-rename-and-canonical-runtime-packaging (622718c) <!-- sw-deliver:rename-the-planning-cache-backend-r1 -->
* merge phase zipapp-packaging-of-scripts-r3 into feat/prd-planning-cache-rename-and-canonical-runtime-packaging (528b8cb) <!-- sw-deliver:zipapp-packaging-of-scripts-r3 -->
* merge phase fail-closed-remote-sync-failure-mode-r2 into feat/prd-planning-cache-rename-and-canonical-runtime-packaging (2fd22ec) <!-- sw-deliver:fail-closed-remote-sync-failure-mode-r2 -->
* merge phase build-manifest-completeness-check-r4 into feat/prd-planning-cache-rename-and-canonical-runtime-packaging (05ba79b) <!-- sw-deliver:build-manifest-completeness-check-r4 -->
* merge phase wave-a-foundations-terminology-pools-fan-in-isolation-r1-r6-r7-r8 into feat/prd-graph-engineering-runtime-first-program (ac8c804) <!-- sw-deliver:wave-a-foundations-terminology-pools-fan-in-isolation-r1-r6-r7-r8 -->
* merge phase wave-b-runtime-ir-r2 into feat/prd-graph-engineering-runtime-first-program (57b38e5) <!-- sw-deliver:wave-b-runtime-ir-r2 -->
* merge phase wave-c-core-substrate-kernel-compiler-artifact-registry-receipts-r3-r4-r5 into feat/prd-graph-engineering-runtime-first-program (7a4d647) <!-- sw-deliver:wave-c-core-substrate-kernel-compiler-artifact-registry-receipts-r3-r4-r5 -->
* merge phase wave-d-authoritative-scheduler-r9 into feat/prd-graph-engineering-runtime-first-program (1e6a251) <!-- sw-deliver:wave-d-authoritative-scheduler-r9 -->
* merge phase wave-e-scheduler-dependent-capabilities-r10-r11-r13-r15-r16-r17 into feat/prd-graph-engineering-runtime-first-program (dc74120) <!-- sw-deliver:wave-e-scheduler-dependent-capabilities-r10-r11-r13-r15-r16-r17 -->
* merge phase wave-f-second-order-capabilities-r12-r14-r21 into feat/prd-graph-engineering-runtime-first-program (3f55c4a) <!-- sw-deliver:wave-f-second-order-capabilities-r12-r14-r21 -->
* merge phase wave-g-cutover-r18 into feat/prd-graph-engineering-runtime-first-program (638e5c3) <!-- sw-deliver:wave-g-cutover-r18 -->
* merge phase wave-h-post-cutover-capabilities-r19-r22-r23 into feat/prd-graph-engineering-runtime-first-program (8747c14) <!-- sw-deliver:wave-h-post-cutover-capabilities-r19-r22-r23 -->
* merge phase wave-i-saved-workflow-template-library-r20 into feat/prd-graph-engineering-runtime-first-program (186f5d2) <!-- sw-deliver:wave-i-saved-workflow-template-library-r20 -->
* merge phase absorbs-write-path-merge-into-sw-edges-r1-r13 into feat/planning-store-absorb-cleanup-verify-gaps (04eed5e) <!-- sw-deliver:absorbs-write-path-merge-into-sw-edges-r1-r13 -->
* merge phase cleanup-fail-closed-target-shapes-r10-r11-r12-r15 into feat/planning-store-absorb-cleanup-verify-gaps (7c2b865) <!-- sw-deliver:cleanup-fail-closed-target-shapes-r10-r11-r12-r15 -->
* merge phase absorbs-read-path-edges-authoritative-r2-r14 into feat/planning-store-absorb-cleanup-verify-gaps (20f984e) <!-- sw-deliver:absorbs-read-path-edges-authoritative-r2-r14 -->
* merge phase verify-no-baseline-baseline-runtime-refuse-r7-r8-r9-r12-r17 into feat/planning-store-absorb-cleanup-verify-gaps (7a7509e) <!-- sw-deliver:verify-no-baseline-baseline-runtime-refuse-r7-r8-r9-r12-r17 -->
* merge phase absorbs-merge-linkage-r3-r4-r5-r6 into feat/planning-store-absorb-cleanup-verify-gaps (c3bceca) <!-- sw-deliver:absorbs-merge-linkage-r3-r4-r5-r6 -->
* merge phase absorbs-regression-fixtures-r12 into feat/planning-store-absorb-cleanup-verify-gaps (de5eef9) <!-- sw-deliver:absorbs-regression-fixtures-r12 -->
* merge phase docs-currency-layout-core-refs-r16 into feat/planning-store-absorb-cleanup-verify-gaps (21979af) <!-- sw-deliver:docs-currency-layout-core-refs-r16 -->
* merge phase doctor-absorb-asymmetry-r18 into feat/planning-store-absorb-cleanup-verify-gaps (51337d7) <!-- sw-deliver:doctor-absorb-asymmetry-r18 -->
* merge phase docs-currency-verification-workflows-r16 into feat/planning-store-absorb-cleanup-verify-gaps (52122b0) <!-- sw-deliver:docs-currency-verification-workflows-r16 -->
* merge phase setup-and-audit into feat/tasks-095 (e7668ff) <!-- sw-deliver:setup-and-audit -->
* merge phase core-implementation into feat/tasks-095 (df1bdbb) <!-- sw-deliver:core-implementation -->
* merge phase safety-gate-verification into feat/tasks-095 (bb6bc4d) <!-- sw-deliver:safety-gate-verification -->
* merge phase testing into feat/tasks-095 (31e28bf) <!-- sw-deliver:testing -->
* merge phase docs-and-polish into feat/tasks-095 (744497e) <!-- sw-deliver:docs-and-polish -->
* merge phase debug-fix-fix-release-please-pr-780-ci-regen-dist-1-0-0-only-assert-dist-regen into feat/release-780-regen-dist-major (5ffc279) <!-- sw-deliver:debug-fix-fix-release-please-pr-780-ci-regen-dist-1-0-0-only-assert-dist-regen -->
* merge phase owner-token-leases-for-concurrent-dispatch-r5 into feat/graph-execution-engine (9253f7b) <!-- sw-deliver:owner-token-leases-for-concurrent-dispatch-r5 -->
* merge phase ready-set-scheduler-fan-in-settle-before-fire-and-pool-liveness-r1-r2 into feat/graph-execution-engine (e8adbab) <!-- sw-deliver:ready-set-scheduler-fan-in-settle-before-fire-and-pool-liveness-r1-r2 -->
* merge phase write-path-contention-as-a-dispatch-gate-r14 into feat/graph-execution-engine (f9a25b5) <!-- sw-deliver:write-path-contention-as-a-dispatch-gate-r14 -->
* merge phase purity-cache-key-lineage-and-trust-r6-r7-r15 into feat/graph-execution-engine (481e408) <!-- sw-deliver:purity-cache-key-lineage-and-trust-r6-r7-r15 -->
* merge phase cancel-compensation-and-durable-in-flight-journal-r13-r16 into feat/graph-execution-engine (06cf7d4) <!-- sw-deliver:cancel-compensation-and-durable-in-flight-journal-r13-r16 -->
* merge phase single-modelpolicy-including-mid-and-escalation-floors-r8-r9 into feat/graph-execution-engine (e6ace92) <!-- sw-deliver:single-modelpolicy-including-mid-and-escalation-floors-r8-r9 -->
* merge phase graph-status-explain-and-estimated-critical-path-r10-r11-r12 into feat/graph-execution-engine (2833a73) <!-- sw-deliver:graph-status-explain-and-estimated-critical-path-r10-r11-r12 -->
* merge phase graph-status-explain-and-estimated-critical-path-r10-r11-r12 into feat/graph-execution-engine (66e3569) <!-- sw-deliver:graph-status-explain-and-estimated-critical-path-r10-r11-r12 -->
* merge phase orchestrator-compilation-onto-workflowgraph-with-generic-runid-r3 into feat/graph-execution-engine (b7419fa) <!-- sw-deliver:orchestrator-compilation-onto-workflowgraph-with-generic-runid-r3 -->
* merge phase orchestrator-compilation-onto-workflowgraph-with-generic-runid-r3 into feat/graph-execution-engine (38d560b) <!-- sw-deliver:orchestrator-compilation-onto-workflowgraph-with-generic-runid-r3 -->
* merge phase cutover-evidence-serial-equivalent-mode-and-full-ownership-gate-r4 into feat/graph-execution-engine (7234cb8) <!-- sw-deliver:cutover-evidence-serial-equivalent-mode-and-full-ownership-gate-r4 -->
* merge phase operator-command-documentation-r17 into feat/graph-execution-engine (b6f865f) <!-- sw-deliver:operator-command-documentation-r17 -->
* merge phase guide-and-layout-documentation-r17 into feat/graph-execution-engine (97c980c) <!-- sw-deliver:guide-and-layout-documentation-r17 -->
* merge phase configuration-schema-skills-and-rules-documentation-r17 into feat/graph-execution-engine (1df7979) <!-- sw-deliver:configuration-schema-skills-and-rules-documentation-r17 -->
* merge phase immutable-versus-optimizable-policy-and-required-capability-invariant-r1 into feat/workflow-intelligence-platform (fc0bf15) <!-- sw-deliver:immutable-versus-optimizable-policy-and-required-capability-invariant-r1 -->
* merge phase shadow-evaluation-without-mutating-dispatch-r2 into feat/workflow-intelligence-platform (60fee7c) <!-- sw-deliver:shadow-evaluation-without-mutating-dispatch-r2 -->
* merge phase capability-registry-and-generated-documentation-r8 into feat/workflow-intelligence-platform (9b70de3) <!-- sw-deliver:capability-registry-and-generated-documentation-r8 -->
* merge phase promotion-demotion-and-in-run-kill-switch-r2 into feat/workflow-intelligence-platform (576a165) <!-- sw-deliver:promotion-demotion-and-in-run-kill-switch-r2 -->
* merge phase extra-capability-families-and-in-place-ci-regenerate-r8 into feat/workflow-intelligence-platform (ac4db53) <!-- sw-deliver:extra-capability-families-and-in-place-ci-regenerate-r8 -->
* merge phase typed-subgraph-composition-with-pinned-fragments-r3 into feat/workflow-intelligence-platform (02dbee8) <!-- sw-deliver:typed-subgraph-composition-with-pinned-fragments-r3 -->
* merge phase adaptive-convergence-with-round-health-attestation-r7 into feat/workflow-intelligence-platform (9ed04c7) <!-- sw-deliver:adaptive-convergence-with-round-health-attestation-r7 -->
* merge phase dispatcher-recorded-judgment-independence-r4 into feat/workflow-intelligence-platform (5a43908) <!-- sw-deliver:dispatcher-recorded-judgment-independence-r4 -->
* merge phase versioned-artifact-schemas-in-the-cache-key-r6 into feat/workflow-intelligence-platform (2db45fc) <!-- sw-deliver:versioned-artifact-schemas-in-the-cache-key-r6 -->
* merge phase guide-documentation-for-optimizer-and-capability-docs-r8 into feat/workflow-intelligence-platform (116670d) <!-- sw-deliver:guide-documentation-for-optimizer-and-capability-docs-r8 -->
* merge phase routing-regret-calibrated-to-ready-without-rework-r5 into feat/workflow-intelligence-platform (af90e94) <!-- sw-deliver:routing-regret-calibrated-to-ready-without-rework-r5 -->
* merge phase command-documentation-for-shadow-reason-codes-and-confirmation-r8 into feat/workflow-intelligence-platform (2b1cd1a) <!-- sw-deliver:command-documentation-for-shadow-reason-codes-and-confirmation-r8 -->
* merge phase executionbackend-minimal-contract-size-medium into feat/graph-execution-runtime-v2 (e52c9d7) <!-- sw-deliver:executionbackend-minimal-contract-size-medium -->
* merge phase executionbackend-minimal-contract-size-medium into feat/graph-execution-runtime-v2 (5325ea1) <!-- sw-deliver:executionbackend-minimal-contract-size-medium -->
* merge phase single-owning-loop-async-scheduler-size-large into feat/graph-execution-runtime-v2 (91f31ca) <!-- sw-deliver:single-owning-loop-async-scheduler-size-large -->
* merge phase authenticated-canonical-cache-store-size-large into feat/graph-execution-runtime-v2 (9e123ab) <!-- sw-deliver:authenticated-canonical-cache-store-size-large -->
* merge phase worktree-integration-barrier-size-medium into feat/graph-execution-runtime-v2 (c958a46) <!-- sw-deliver:worktree-integration-barrier-size-medium -->
* merge phase quick-sw-ship-graph-parity-size-large into feat/graph-execution-runtime-v2 (f2b5a1d) <!-- sw-deliver:quick-sw-ship-graph-parity-size-large -->
* merge phase measured-critical-path-attribution-size-medium into feat/graph-execution-runtime-v2 (9d264cc) <!-- sw-deliver:measured-critical-path-attribution-size-medium -->
* merge phase docs-currency-pack-size-medium into feat/graph-execution-runtime-v2 (bf72cb2) <!-- sw-deliver:docs-currency-pack-size-medium -->
* merge phase cutover-evidence-per-gap-closeout-size-small into feat/graph-execution-runtime-v2 (ed68b94) <!-- sw-deliver:cutover-evidence-per-gap-closeout-size-small -->
* merge phase detector-contracts-and-required-capability-injection-size-large into feat/workflow-intelligence-assurance (39a7d7b) <!-- sw-deliver:detector-contracts-and-required-capability-injection-size-large -->
* merge phase topology-re-detect-reduction-auth-nonskip-size-large into feat/workflow-intelligence-assurance (a652577) <!-- sw-deliver:topology-re-detect-reduction-auth-nonskip-size-large -->
* merge phase learning-store-admission-exogenous-routing-size-large into feat/workflow-intelligence-assurance (bab9635) <!-- sw-deliver:learning-store-admission-exogenous-routing-size-large -->
* merge phase absolute-floor-and-anti-ratchet-size-medium into feat/workflow-intelligence-assurance (66fab6b) <!-- sw-deliver:absolute-floor-and-anti-ratchet-size-medium -->
* merge phase benchmark-harness-size-large into feat/workflow-intelligence-assurance (db2c31f) <!-- sw-deliver:benchmark-harness-size-large -->
* merge phase packages-trust-approval-tuple-size-large into feat/workflow-intelligence-assurance (b84ac4c) <!-- sw-deliver:packages-trust-approval-tuple-size-large -->
* merge phase promotion-policy-and-coverage-semantics-size-large into feat/workflow-intelligence-assurance (2ff558b) <!-- sw-deliver:promotion-policy-and-coverage-semantics-size-large -->
* merge phase profiles-budgets-traceability-triage-docs-size-large into feat/workflow-intelligence-assurance (43a7d6c) <!-- sw-deliver:profiles-budgets-traceability-triage-docs-size-large -->
* merge phase label-schema-and-provenance-size-medium into feat/reviewer-effectiveness-calibration (9fce129) <!-- sw-deliver:label-schema-and-provenance-size-medium -->
* merge phase learning-store-adapter-and-metadata-persistence-size-medium into feat/reviewer-effectiveness-calibration (f876136) <!-- sw-deliver:learning-store-adapter-and-metadata-persistence-size-medium -->
* merge phase calibration-cost-and-offline-eval-size-medium into feat/reviewer-effectiveness-calibration (b1128c8) <!-- sw-deliver:calibration-cost-and-offline-eval-size-medium -->
* merge phase independence-scoring-size-small into feat/reviewer-effectiveness-calibration (2425f8b) <!-- sw-deliver:independence-scoring-size-small -->
* merge phase elo-ladder-size-medium into feat/reviewer-effectiveness-calibration (3e773a6) <!-- sw-deliver:elo-ladder-size-medium -->
* merge phase cli-ingest-and-export-size-medium into feat/reviewer-effectiveness-calibration (a888a22) <!-- sw-deliver:cli-ingest-and-export-size-medium -->
* merge phase docs-np-boundaries-decision-ack-size-small into feat/reviewer-effectiveness-calibration (d35b908) <!-- sw-deliver:docs-np-boundaries-decision-ack-size-small -->
* merge phase denylist-and-ignore-size-small into feat/sync-build-hygiene (0237bab) <!-- sw-deliver:denylist-and-ignore-size-small -->
* merge phase dist-freshness-size-medium into feat/sync-build-hygiene (2ac293f) <!-- sw-deliver:dist-freshness-size-medium -->
* merge phase purge-targets-size-medium into feat/sync-build-hygiene (433f613) <!-- sw-deliver:purge-targets-size-medium -->
* merge phase docs-and-decisions-size-small into feat/sync-build-hygiene (f6dce65) <!-- sw-deliver:docs-and-decisions-size-small -->
* merge phase gap-only-resolver-size-medium into feat/planning-closeout-hygiene (2898813) <!-- sw-deliver:gap-only-resolver-size-medium -->
* merge phase retro-painful-gap-capture-size-medium into feat/planning-closeout-hygiene (45800fa) <!-- sw-deliver:retro-painful-gap-capture-size-medium -->
* merge phase freeze-re-pin-on-close-size-medium into feat/planning-closeout-hygiene (a27d2c3) <!-- sw-deliver:freeze-re-pin-on-close-size-medium -->
* merge phase docs-and-decisions-size-small into feat/planning-closeout-hygiene (7942396) <!-- sw-deliver:docs-and-decisions-size-small -->
* merge phase finalize-mirror-and-checkpoint-size-medium into feat/deliver-driver-resilience (5bd23df) <!-- sw-deliver:finalize-mirror-and-checkpoint-size-medium -->
* merge phase orch-cwd-adopt-size-medium into feat/deliver-driver-resilience (cb46458) <!-- sw-deliver:orch-cwd-adopt-size-medium -->
* merge phase exclusive-run-lease-size-medium into feat/deliver-driver-resilience (de7db08) <!-- sw-deliver:exclusive-run-lease-size-medium -->
* merge phase docs-and-decisions-size-small into feat/deliver-driver-resilience (e1636e5) <!-- sw-deliver:docs-and-decisions-size-small -->
* merge phase promote-and-load-contracts-size-medium into feat/provider-aware-rule-storage (92d9692) <!-- sw-deliver:promote-and-load-contracts-size-medium -->
* merge phase dual-home-integrity-revoke-size-medium into feat/provider-aware-rule-storage (6916e40) <!-- sw-deliver:dual-home-integrity-revoke-size-medium -->
* merge phase interchangeability-docs-decisions-size-small into feat/provider-aware-rule-storage (0da7b5d) <!-- sw-deliver:interchangeability-docs-decisions-size-small -->
* merge phase numeric-absorb-closeout-exactly-one-gap-map into feat/deliver-ship-closeout-hardening (50d305e) <!-- sw-deliver:numeric-absorb-closeout-exactly-one-gap-map -->
* merge phase prefer-run-scoped-adopt-lock-cas-content-hash into feat/deliver-ship-closeout-hardening (b179c8d) <!-- sw-deliver:prefer-run-scoped-adopt-lock-cas-content-hash -->
* merge phase phase-ship-hygiene-safe-auto-repair into feat/deliver-ship-closeout-hardening (542d480) <!-- sw-deliver:phase-ship-hygiene-safe-auto-repair -->
* merge phase docs-parity-absorb-acceptance-map into feat/deliver-ship-closeout-hardening (cb92603) <!-- sw-deliver:docs-parity-absorb-acceptance-map -->
* merge phase assert-helper-audit-sanitize into feat/per-repo-memory-write-binding (b4a4552) <!-- sw-deliver:assert-helper-audit-sanitize -->
* merge phase write-binding-regression-suite into feat/per-repo-memory-write-binding (fb156c9) <!-- sw-deliver:write-binding-regression-suite -->
* merge phase unbound-fallback-alignment-hard-cut into feat/per-repo-memory-write-binding (a3a8724) <!-- sw-deliver:unbound-fallback-alignment-hard-cut -->
* merge phase memory-skill-docs into feat/per-repo-memory-write-binding (362e4c3) <!-- sw-deliver:memory-skill-docs -->
* merge phase sync-command-configuration-guide into feat/codebase-intelligence (a4290b9) <!-- sw-deliver:sync-command-configuration-guide -->
* merge phase schemas-guardrails-adapter-docs into feat/codebase-intelligence (5514456) <!-- sw-deliver:schemas-guardrails-adapter-docs -->
* merge phase doctor-init-absorb-acceptance into feat/codebase-intelligence (74252e1) <!-- sw-deliver:doctor-init-absorb-acceptance -->
* merge phase decisiongraph-schema-and-validation-small into feat/engineering-decision-layer (53d8066) <!-- sw-deliver:decisiongraph-schema-and-validation-small -->
* merge phase frontier-scheduler-small into feat/engineering-decision-layer (dcf19f5) <!-- sw-deliver:frontier-scheduler-small -->
* merge phase kernel-guards-and-prototype-isolation-medium into feat/engineering-decision-layer (745bee7) <!-- sw-deliver:kernel-guards-and-prototype-isolation-medium -->
* merge phase human-action-receipts-medium into feat/engineering-decision-layer (df0ef6c) <!-- sw-deliver:human-action-receipts-medium -->
* merge phase issue-store-and-pipeline-integration-medium into feat/engineering-decision-layer (de3edb8) <!-- sw-deliver:issue-store-and-pipeline-integration-medium -->
* merge phase observability-and-operator-surfaces-small into feat/engineering-decision-layer (a856a94) <!-- sw-deliver:observability-and-operator-surfaces-small -->
* merge phase config-schema-shared-signal-collectors into feat/codebase-intelligence (62f0651) <!-- sw-deliver:config-schema-shared-signal-collectors -->
* merge phase domain-vocabulary-store-divergence-cli into feat/codebase-intelligence (6f7152d) <!-- sw-deliver:domain-vocabulary-store-divergence-cli -->
* merge phase architecture-radar-core into feat/codebase-intelligence (747561a) <!-- sw-deliver:architecture-radar-core -->
* merge phase prd-doc-review-integration-hooks into feat/codebase-intelligence (6f52383) <!-- sw-deliver:prd-doc-review-integration-hooks -->
* merge phase retro-status-surfaces into feat/codebase-intelligence (fdcf6a5) <!-- sw-deliver:retro-status-surfaces -->
* merge phase docs-layout-absorb-closure into feat/codebase-intelligence (de75519) <!-- sw-deliver:docs-layout-absorb-closure -->
* merge phase rule-effectiveness-events into feat/measurement-and-learning (0f5c90f) <!-- sw-deliver:rule-effectiveness-events -->
* merge phase workflow-intelligence-cohort-store into feat/measurement-and-learning (fd2c14d) <!-- sw-deliver:workflow-intelligence-cohort-store -->
* merge phase rule-recommendations-and-safety-exception into feat/measurement-and-learning (42ada3b) <!-- sw-deliver:rule-recommendations-and-safety-exception -->
* merge phase analysis-cli-and-status-surfaces into feat/measurement-and-learning (84c3f18) <!-- sw-deliver:analysis-cli-and-status-surfaces -->
* merge phase shadow-feed-gates-and-dogfood into feat/measurement-and-learning (3ee5b5f) <!-- sw-deliver:shadow-feed-gates-and-dogfood -->
* merge phase repro-first-debug-gate-medium into feat/debug-and-resilience (409f6d2) <!-- sw-deliver:repro-first-debug-gate-medium -->
* merge phase provenance-infrastructure-medium into feat/debug-and-resilience (f1490c0) <!-- sw-deliver:provenance-infrastructure-medium -->
* merge phase intent-aware-merge-resolution-large into feat/debug-and-resilience (dc459c8) <!-- sw-deliver:intent-aware-merge-resolution-large -->
* merge phase fault-injection-harness-large into feat/debug-and-resilience (902f1d0) <!-- sw-deliver:fault-injection-harness-large -->
* merge phase state-machine-property-suite-large into feat/debug-and-resilience (c499ad2) <!-- sw-deliver:state-machine-property-suite-large -->
* merge phase external-issue-triage-lifecycle-gap-323 into feat/workflow-extensions (cf619c1) <!-- sw-deliver:external-issue-triage-lifecycle-gap-323 -->
* merge phase portable-cross-harness-handoff-bundle-gap-324 into feat/workflow-extensions (88731ab) <!-- sw-deliver:portable-cross-harness-handoff-bundle-gap-324 -->
* merge phase workflow-package-authoring-sdk-gap-326 into feat/workflow-extensions (fa25703) <!-- sw-deliver:workflow-package-authoring-sdk-gap-326 -->
* merge phase cross-cutting-integration-and-rollout into feat/workflow-extensions (df666ac) <!-- sw-deliver:cross-cutting-integration-and-rollout -->
* merge phase container-executionbackend-and-conformance-suite-l into feat/execution-platform (76dd480) <!-- sw-deliver:container-executionbackend-and-conformance-suite-l -->
* merge phase remote-execution-ownership-cas-leases-m into feat/execution-platform (3963b0d) <!-- sw-deliver:remote-execution-ownership-cas-leases-m -->
* merge phase effective-config-and-upgrade-manifest-generation-m into feat/execution-platform (ddc08c0) <!-- sw-deliver:effective-config-and-upgrade-manifest-generation-m -->
* merge phase credential-checklist-model-m into feat/greenfield-init-credentials-ci (b0c48c8) <!-- sw-deliver:credential-checklist-model-m -->
* merge phase credential-verification-in-doctor-s into feat/greenfield-init-credentials-ci (623e23f) <!-- sw-deliver:credential-verification-in-doctor-s -->
* merge phase ci-stub-golden-template-s into feat/greenfield-init-credentials-ci (642aaf2) <!-- sw-deliver:ci-stub-golden-template-s -->
* merge phase preflight-ci-presence-surface-s into feat/greenfield-init-credentials-ci (cf8db27) <!-- sw-deliver:preflight-ci-presence-surface-s -->
* merge phase curated-greenfield-profile-module-m into feat/greenfield-init-credentials-ci (ba161d1) <!-- sw-deliver:curated-greenfield-profile-module-m -->
* merge phase credential-docs-and-fine-grained-pat-wording-s into feat/greenfield-init-credentials-ci (abd3b96) <!-- sw-deliver:credential-docs-and-fine-grained-pat-wording-s -->
* merge phase ci-stub-plan-apply-module-m into feat/greenfield-init-credentials-ci (4ed57a0) <!-- sw-deliver:ci-stub-plan-apply-module-m -->
* merge phase posture-defaults-wiring-to-curated-profile-s into feat/greenfield-init-credentials-ci (61f7643) <!-- sw-deliver:posture-defaults-wiring-to-curated-profile-s -->
* merge phase profile-completeness-check-in-doctor-s into feat/greenfield-init-credentials-ci (11dfe50) <!-- sw-deliver:profile-completeness-check-in-doctor-s -->
* merge phase sw-configure-ci-stub-subcommand-s into feat/greenfield-init-credentials-ci (7038b5b) <!-- sw-deliver:sw-configure-ci-stub-subcommand-s -->
* merge phase write-draft-schema-fidelity-and-findings-report-wiring-m into feat/greenfield-init-credentials-ci (101a876) <!-- sw-deliver:write-draft-schema-fidelity-and-findings-report-wiring-m -->
* merge phase unit-and-integration-tests-l into feat/greenfield-init-credentials-ci (bddd35d) <!-- sw-deliver:unit-and-integration-tests-l -->
* merge phase absorb-closeout-and-configuration-docs-s into feat/greenfield-init-credentials-ci (934fc72) <!-- sw-deliver:absorb-closeout-and-configuration-docs-s -->
* merge phase merge-detection-finalize-completion-under-pr-number-slug-drift-m into feat/deliver-finalize-consumer-resilience (ec52b6e) <!-- sw-deliver:merge-detection-finalize-completion-under-pr-number-slug-drift-m -->
* merge phase blast-radius-clear-on-green-merged-phases-m into feat/deliver-finalize-consumer-resilience (32ceb3c) <!-- sw-deliver:blast-radius-clear-on-green-merged-phases-m -->
* merge phase publish-surface-audit-under-in-repo-public-m into feat/deliver-finalize-consumer-resilience (6ce7c40) <!-- sw-deliver:publish-surface-audit-under-in-repo-public-m -->
* merge phase ship-loop-resolution-and-provisioning-in-consumer-repos-m into feat/deliver-finalize-consumer-resilience (07669db) <!-- sw-deliver:ship-loop-resolution-and-provisioning-in-consumer-repos-m -->
* merge phase docs-currency-gate-soft-skip-in-consumer-repos-m into feat/deliver-finalize-consumer-resilience (b01d26d) <!-- sw-deliver:docs-currency-gate-soft-skip-in-consumer-repos-m -->
* merge phase docs-worktree-bases-on-the-fetched-remote-default-tip-s into feat/deliver-finalize-consumer-resilience (0e65521) <!-- sw-deliver:docs-worktree-bases-on-the-fetched-remote-default-tip-s -->
* merge phase closeout-prefers-run-scoped-state-s into feat/deliver-finalize-consumer-resilience (0886c4c) <!-- sw-deliver:closeout-prefers-run-scoped-state-s -->
* merge phase orchestrator-primary-scripts-hash-divergence-halt-and-rebind-s into feat/deliver-finalize-consumer-resilience (50e9d2a) <!-- sw-deliver:orchestrator-primary-scripts-hash-divergence-halt-and-rebind-s -->
* merge phase regression-suite-absorb-closeout-for-331-338-l into feat/deliver-finalize-consumer-resilience (bd21e8c) <!-- sw-deliver:regression-suite-absorb-closeout-for-331-338-l -->
* merge phase prd-323-surface-verification-on-main-read-only-s into feat/workflow-quality-platform (e8fe227) <!-- sw-deliver:prd-323-surface-verification-on-main-read-only-s -->
* merge phase residual-hardening-repro-first-debug-gate-gap-322-m into feat/workflow-quality-platform (de7ba4c) <!-- sw-deliver:residual-hardening-repro-first-debug-gate-gap-322-m -->
* merge phase residual-hardening-merge-provenance-intent-resolve-gap-320-m into feat/workflow-quality-platform (2f7f45f) <!-- sw-deliver:residual-hardening-merge-provenance-intent-resolve-gap-320-m -->
* merge phase residual-hardening-deliver-resilience-property-suite-gap-319-m into feat/workflow-quality-platform (42c1a7e) <!-- sw-deliver:residual-hardening-deliver-resilience-property-suite-gap-319-m -->
* merge phase agent-instruction-compiler-m into feat/workflow-quality-platform (64d4d85) <!-- sw-deliver:agent-instruction-compiler-m -->
* merge phase researchevidence-schema-canonical-serialization-s into feat/workflow-quality-platform (269fe81) <!-- sw-deliver:researchevidence-schema-canonical-serialization-s -->
* merge phase pack-sdk-wire-skills-spec-guard-conformance-m into feat/workflow-quality-platform (a16829a) <!-- sw-deliver:pack-sdk-wire-skills-spec-guard-conformance-m -->
* merge phase researchevidence-record-lifecycle-m into feat/workflow-quality-platform (0b0e001) <!-- sw-deliver:researchevidence-record-lifecycle-m -->
* merge phase architecture-doctrine-artifact-assessment-yaml-opt-in-l into feat/workflow-quality-platform (364a07e) <!-- sw-deliver:architecture-doctrine-artifact-assessment-yaml-opt-in-l -->
* merge phase requiresevidence-node-flag-fail-closed-guard-m into feat/workflow-quality-platform (5db298f) <!-- sw-deliver:requiresevidence-node-flag-fail-closed-guard-m -->
* merge phase reviewer-harvest-bounded-selection-l into feat/workflow-quality-platform (a57d63d) <!-- sw-deliver:reviewer-harvest-bounded-selection-l -->
* merge phase prototype-evidence-contract-closure-m into feat/workflow-quality-platform (a6c7905) <!-- sw-deliver:prototype-evidence-contract-closure-m -->
* merge phase absorb-closeout-delivery-order-note-s into feat/workflow-quality-platform (a45785b) <!-- sw-deliver:absorb-closeout-delivery-order-note-s -->
* merge phase notion-client-canonicalization-probe-fixtures-l into feat/notion-planning-store-provider (4dc537e) <!-- sw-deliver:notion-client-canonicalization-probe-fixtures-l -->
* merge phase provider-module-registration-issues-lib-schema-m into feat/notion-planning-store-provider (f372381) <!-- sw-deliver:provider-module-registration-issues-lib-schema-m -->
* merge phase operator-projection-m into feat/notion-planning-store-provider (543d993) <!-- sw-deliver:operator-projection-m -->
* merge phase labels-hierarchy-and-comments-capability-gates-m into feat/notion-planning-store-provider (2518235) <!-- sw-deliver:labels-hierarchy-and-comments-capability-gates-m -->
* merge phase docs-conformance-record-and-shipped-gate-s into feat/notion-planning-store-provider (10a6d59) <!-- sw-deliver:docs-conformance-record-and-shipped-gate-s -->
* merge phase tests-gap-078-absorb-closeout-s into feat/notion-planning-store-provider (a303dcc) <!-- sw-deliver:tests-gap-078-absorb-closeout-s -->
* merge phase finalize-import-bootstrap-for-planning-txn-s into feat/finalize-teardown-checkpoint-hygiene (8783014) <!-- sw-deliver:finalize-import-bootstrap-for-planning-txn-s -->
* merge phase finalize-import-bootstrap-for-planning-txn-s into feat/finalize-teardown-checkpoint-hygiene (e5c938e) <!-- sw-deliver:finalize-import-bootstrap-for-planning-txn-s -->
* merge phase finalize-import-bootstrap-for-planning-txn-s into feat/finalize-teardown-checkpoint-hygiene (9adc99e) <!-- sw-deliver:finalize-import-bootstrap-for-planning-txn-s -->
* merge phase phase-before-orch-worktree-teardown-s into feat/finalize-teardown-checkpoint-hygiene (8188eab) <!-- sw-deliver:phase-before-orch-worktree-teardown-s -->
* merge phase regressions-and-docs-s into feat/finalize-teardown-checkpoint-hygiene (5617cd7) <!-- sw-deliver:regressions-and-docs-s -->
* merge phase extend-release-dist-regen-workflow-s into feat/release-effective-config-auto-regen (6f0c617) <!-- sw-deliver:extend-release-dist-regen-workflow-s -->
* merge phase workflow-fixture-operator-docs-s into feat/release-effective-config-auto-regen (afea4ae) <!-- sw-deliver:workflow-fixture-operator-docs-s -->
* merge phase post-regen-check-acceptance-s into feat/release-effective-config-auto-regen (685c29c) <!-- sw-deliver:post-regen-check-acceptance-s -->
* merge phase default-truth-contract-and-drift-gate into feat/truth-hygiene-and-project-doctrine (47f5fcd) <!-- sw-deliver:default-truth-contract-and-drift-gate -->
* merge phase projectdoctrine-and-projectbaseline-schemas into feat/truth-hygiene-and-project-doctrine (f6fc733) <!-- sw-deliver:projectdoctrine-and-projectbaseline-schemas -->
* merge phase repo-local-consumer-doctrine-lifecycle into feat/truth-hygiene-and-project-doctrine (e0c9ae0) <!-- sw-deliver:repo-local-consumer-doctrine-lifecycle -->
* merge phase shipwright-self-leakage-detection-and-migration into feat/truth-hygiene-and-project-doctrine (724773f) <!-- sw-deliver:shipwright-self-leakage-detection-and-migration -->
* merge phase brownfield-baseline-synthesis-interface into feat/truth-hygiene-and-project-doctrine (65271ae) <!-- sw-deliver:brownfield-baseline-synthesis-interface -->
* merge phase consent-gated-sw-init-adoption-flow into feat/truth-hygiene-and-project-doctrine (5d0cfc2) <!-- sw-deliver:consent-gated-sw-init-adoption-flow -->
* merge phase consumer-architecture-doctrine-and-codebase-design-boundary into feat/truth-hygiene-and-project-doctrine (10b970f) <!-- sw-deliver:consumer-architecture-doctrine-and-codebase-design-boundary -->
* merge phase consumer-architecture-doctrine-and-codebase-design-boundary into feat/truth-hygiene-and-project-doctrine (22a8857) <!-- sw-deliver:consumer-architecture-doctrine-and-codebase-design-boundary -->
* merge phase consumer-architecture-doctrine-and-codebase-design-boundary into feat/truth-hygiene-and-project-doctrine (ea09524) <!-- sw-deliver:consumer-architecture-doctrine-and-codebase-design-boundary -->
* merge phase operator-documentation-and-routing into feat/truth-hygiene-and-project-doctrine (d10154c) <!-- sw-deliver:operator-documentation-and-routing -->
* merge phase build-chain-parity-and-integrated-acceptance into feat/truth-hygiene-and-project-doctrine (23bc997) <!-- sw-deliver:build-chain-parity-and-integrated-acceptance -->
* merge phase absorb-linkage-and-release-closeout into feat/truth-hygiene-and-project-doctrine (aaa7a19) <!-- sw-deliver:absorb-linkage-and-release-closeout -->
* merge phase exploration-artifact-schemas-and-validation-ownership into feat/sw-explore-first-release (bbe2b57) <!-- sw-deliver:exploration-artifact-schemas-and-validation-ownership -->
* merge phase exploration-storage-lifecycle-and-optimistic-revision into feat/sw-explore-first-release (0549593) <!-- sw-deliver:exploration-storage-lifecycle-and-optimistic-revision -->
* merge phase destination-first-structured-exploration-engine into feat/sw-explore-first-release (a2d022f) <!-- sw-deliver:destination-first-structured-exploration-engine -->
* merge phase evidence-reuse-trust-and-prototype-boundaries into feat/sw-explore-first-release (0b43685) <!-- sw-deliver:evidence-reuse-trust-and-prototype-boundaries -->
* merge phase explore-command-and-entry-paths into feat/sw-explore-first-release (f5356c5) <!-- sw-deliver:explore-command-and-entry-paths -->
* merge phase optional-project-intelligence-integrations into feat/sw-explore-first-release (c390300) <!-- sw-deliver:optional-project-intelligence-integrations -->
* merge phase readiness-and-planning-unit-candidate-derivation into feat/sw-explore-first-release (3386909) <!-- sw-deliver:readiness-and-planning-unit-candidate-derivation -->
* merge phase exploration-brief-handoff-bundle-and-resume into feat/sw-explore-first-release (c510ba0) <!-- sw-deliver:exploration-brief-handoff-bundle-and-resume -->
* merge phase visualization-and-status-projections into feat/sw-explore-first-release (2f2e166) <!-- sw-deliver:visualization-and-status-projections -->
* merge phase bare-sw-route-selection-and-operator-controls into feat/sw-explore-first-release (495f4f6) <!-- sw-deliver:bare-sw-route-selection-and-operator-controls -->
* merge phase explore-and-doc-bidirectional-handoff into feat/sw-explore-first-release (6d68a3c) <!-- sw-deliver:explore-and-doc-bidirectional-handoff -->
* merge phase quality-metrics-and-atomic-acceptance-gate into feat/sw-explore-first-release (168209e) <!-- sw-deliver:quality-metrics-and-atomic-acceptance-gate -->
* merge phase workflow-contracts-taxonomy-and-adopter-documentation into feat/sw-explore-first-release (9ccf570) <!-- sw-deliver:workflow-contracts-taxonomy-and-adopter-documentation -->
* merge phase define-evidence-and-freshness-contracts-medium into feat/project-intelligence-triage-and-capability-promotion (4ac82be) <!-- sw-deliver:define-evidence-and-freshness-contracts-medium -->
* merge phase build-the-capabilitypromotion-registry-medium into feat/project-intelligence-triage-and-capability-promotion (aca4faa) <!-- sw-deliver:build-the-capabilitypromotion-registry-medium -->
* merge phase aggregate-project-intelligence-for-triage-medium into feat/project-intelligence-triage-and-capability-promotion (ab3af0b) <!-- sw-deliver:aggregate-project-intelligence-for-triage-medium -->
* merge phase wire-triage-and-planning-entry-with-veto-first-semantics-medium into feat/project-intelligence-triage-and-capability-promotion (e8fc1b0) <!-- sw-deliver:wire-triage-and-planning-entry-with-veto-first-semantics-medium -->
* merge phase register-first-promotion-consumers-medium into feat/project-intelligence-triage-and-capability-promotion (feae799) <!-- sw-deliver:register-first-promotion-consumers-medium -->
* merge phase expose-explainability-and-configuration-medium into feat/project-intelligence-triage-and-capability-promotion (8129363) <!-- sw-deliver:expose-explainability-and-configuration-medium -->
* merge phase document-operator-contracts-and-storage-medium into feat/project-intelligence-triage-and-capability-promotion (8997da1) <!-- sw-deliver:document-operator-contracts-and-storage-medium -->
* merge phase generate-mirrors-and-verify-durable-closeout-small into feat/project-intelligence-triage-and-capability-promotion (b046d5a) <!-- sw-deliver:generate-mirrors-and-verify-durable-closeout-small -->
* merge phase generate-mirrors-and-verify-durable-closeout-small into feat/project-intelligence-triage-and-capability-promotion (b1d6955) <!-- sw-deliver:generate-mirrors-and-verify-durable-closeout-small -->
* merge phase external-consumer-evaluation-corpus into feat/eval-corpus-handoff-and-platform-providers (14ddf67) <!-- sw-deliver:external-consumer-evaluation-corpus -->
* merge phase authoritative-enhancement-ranking-and-release-sequence into feat/eval-corpus-handoff-and-platform-providers (66b4445) <!-- sw-deliver:authoritative-enhancement-ranking-and-release-sequence -->
* merge phase corpus-metrics-cadence-and-release-gate into feat/eval-corpus-handoff-and-platform-providers (85fabaf) <!-- sw-deliver:corpus-metrics-cadence-and-release-gate -->
* merge phase handoffbundle-cross-harness-runtime-completion into feat/eval-corpus-handoff-and-platform-providers (e2caa61) <!-- sw-deliver:handoffbundle-cross-harness-runtime-completion -->
* merge phase context-switch-hook-replacement into feat/eval-corpus-handoff-and-platform-providers (5fdf094) <!-- sw-deliver:context-switch-hook-replacement -->
* merge phase planning-store-semantic-parity-harness into feat/eval-corpus-handoff-and-platform-providers (007a3fb) <!-- sw-deliver:planning-store-semantic-parity-harness -->
* merge phase p2-gitlab-planning-store-specification-and-conformance-stub into feat/eval-corpus-handoff-and-platform-providers (08d0504) <!-- sw-deliver:p2-gitlab-planning-store-specification-and-conformance-stub -->
* merge phase p2-remote-execution-trust-specification-and-stub into feat/eval-corpus-handoff-and-platform-providers (242d976) <!-- sw-deliver:p2-remote-execution-trust-specification-and-stub -->
* merge phase p2-upstream-provenance-specification-and-stub into feat/eval-corpus-handoff-and-platform-providers (6617f9d) <!-- sw-deliver:p2-upstream-provenance-specification-and-stub -->
* merge phase p3-workflowpackage-marketplace-specification-and-stub into feat/eval-corpus-handoff-and-platform-providers (5c05ba2) <!-- sw-deliver:p3-workflowpackage-marketplace-specification-and-stub -->
* merge phase adopter-documentation-and-absorbed-gap-closeout into feat/eval-corpus-handoff-and-platform-providers (420a31c) <!-- sw-deliver:adopter-documentation-and-absorbed-gap-closeout -->
* merge phase facade-only-review-surface into feat/issue-store-doc-review-transport (0e35125) <!-- sw-deliver:facade-only-review-surface -->
* merge phase post-then-open-and-occ-versus-hash into feat/issue-store-doc-review-transport (97d99f3) <!-- sw-deliver:post-then-open-and-occ-versus-hash -->
* merge phase verify-and-drift into feat/issue-store-doc-review-transport (7438ee3) <!-- sw-deliver:verify-and-drift -->
* merge phase complete-and-receipt into feat/issue-store-doc-review-transport (475d9df) <!-- sw-deliver:complete-and-receipt -->
* merge phase freeze-hash-exclusion-and-channel-isolation into feat/issue-store-doc-review-transport (c2bcf84) <!-- sw-deliver:freeze-hash-exclusion-and-channel-isolation -->
* merge phase capabilities-credentials-and-budget into feat/issue-store-doc-review-transport (98fc779) <!-- sw-deliver:capabilities-credentials-and-budget -->
* merge phase bootstrap-compatibility-and-round-identity into feat/issue-store-doc-review-transport (e6ef2b3) <!-- sw-deliver:bootstrap-compatibility-and-round-identity -->
* merge phase file-store-byte-identical-path into feat/issue-store-doc-review-transport (bdfd1a5) <!-- sw-deliver:file-store-byte-identical-path -->
* merge phase docs-currency-and-end-to-end-conformance into feat/issue-store-doc-review-transport (bd3d6bc) <!-- sw-deliver:docs-currency-and-end-to-end-conformance -->
* merge phase harden-deliver-run-entry-small into feat/workflow-runtime-autonomy-lifecycle (1965640) <!-- sw-deliver:harden-deliver-run-entry-small -->
* merge phase make-inline-ship-turn-independent-small into feat/workflow-runtime-autonomy-lifecycle (01e2019) <!-- sw-deliver:make-inline-ship-turn-independent-small -->
* merge phase protect-authored-distribution-files-small into feat/workflow-runtime-autonomy-lifecycle (c5d7f84) <!-- sw-deliver:protect-authored-distribution-files-small -->
* merge phase publish-terminal-acceptance-and-halt-contracts-medium into feat/workflow-runtime-autonomy-lifecycle (0f940a3) <!-- sw-deliver:publish-terminal-acceptance-and-halt-contracts-medium -->
* merge phase bound-living-doc-gap-closeout-small into feat/workflow-runtime-autonomy-lifecycle (8d323b2) <!-- sw-deliver:bound-living-doc-gap-closeout-small -->
* merge phase ship-the-complete-explore-workstream-medium into feat/workflow-runtime-autonomy-lifecycle (f468193) <!-- sw-deliver:ship-the-complete-explore-workstream-medium -->
* merge phase align-docs-currency-terminal-state-small into feat/workflow-runtime-autonomy-lifecycle (55016d1) <!-- sw-deliver:align-docs-currency-terminal-state-small -->
* merge phase retain-terminal-pr-delivery-maps-small into feat/workflow-runtime-autonomy-lifecycle (160eb21) <!-- sw-deliver:retain-terminal-pr-delivery-maps-small -->
* merge phase make-resume-remediation-actionable-small into feat/workflow-runtime-autonomy-lifecycle (13791ac) <!-- sw-deliver:make-resume-remediation-actionable-small -->
* merge phase automate-post-merge-retrospective-small into feat/workflow-runtime-autonomy-lifecycle (4432822) <!-- sw-deliver:automate-post-merge-retrospective-small -->
* merge phase route-redacted-retro-gap-capture-medium into feat/workflow-runtime-autonomy-lifecycle (c99dd6a) <!-- sw-deliver:route-redacted-retro-gap-capture-medium -->
* merge phase gate-bundle-closeout-and-absorb-audit-small into feat/workflow-runtime-autonomy-lifecycle (7c0d167) <!-- sw-deliver:gate-bundle-closeout-and-absorb-audit-small -->
* merge phase path-resolution-authority-and-state-root-inventory-unit-1-medium into feat/spec-kit-learnings (212c32f) <!-- sw-deliver:path-resolution-authority-and-state-root-inventory-unit-1-medium -->
* merge phase path-drift-regression-guard-unit-1-medium into feat/spec-kit-learnings (1c147ac) <!-- sw-deliver:path-drift-regression-guard-unit-1-medium -->
* merge phase redirect-map-and-gated-state-root-migration-unit-1-medium into feat/spec-kit-learnings (396cc8b) <!-- sw-deliver:redirect-map-and-gated-state-root-migration-unit-1-medium -->
* merge phase unify-self-repository-detection-small into feat/distribution-adopter-portability-docs-surface (10e9f77) <!-- sw-deliver:unify-self-repository-detection-small -->
* merge phase emit-pure-install-version-metadata-small into feat/distribution-adopter-portability-docs-surface (4117b33) <!-- sw-deliver:emit-pure-install-version-metadata-small -->
* merge phase emit-pure-install-version-metadata-small into feat/distribution-adopter-portability-docs-surface (1ded316) <!-- sw-deliver:emit-pure-install-version-metadata-small -->
* merge phase establish-fail-closed-dist-trust-anchors-medium into feat/distribution-adopter-portability-docs-surface (de3bc5a) <!-- sw-deliver:establish-fail-closed-dist-trust-anchors-medium -->
* merge phase add-claude-code-installer-parity-medium into feat/distribution-adopter-portability-docs-surface (2d950ad) <!-- sw-deliver:add-claude-code-installer-parity-medium -->
* merge phase introduce-repository-aware-docs-currency-profiles-medium into feat/distribution-adopter-portability-docs-surface (4ebe1b0) <!-- sw-deliver:introduce-repository-aware-docs-currency-profiles-medium -->
* merge phase establish-canonical-install-root-documentation-small into feat/distribution-adopter-portability-docs-surface (f71ab73) <!-- sw-deliver:establish-canonical-install-root-documentation-small -->
* merge phase emit-documentation-in-platform-distributions-small into feat/distribution-adopter-portability-docs-surface (b27fd1d) <!-- sw-deliver:emit-documentation-in-platform-distributions-small -->
* merge phase publish-durable-public-redirects-medium into feat/distribution-adopter-portability-docs-surface (ed08d4c) <!-- sw-deliver:publish-durable-public-redirects-medium -->
* merge phase correct-consumer-entrypoints-and-portability-claims-medium into feat/distribution-adopter-portability-docs-surface (92f779b) <!-- sw-deliver:correct-consumer-entrypoints-and-portability-claims-medium -->
* merge phase align-sw-init-curated-seeds-medium into feat/distribution-adopter-portability-docs-surface (b98e235) <!-- sw-deliver:align-sw-init-curated-seeds-medium -->
* merge phase implement-manifest-generation-script-small into feat/golden-manifest-automation (00f3709) <!-- sw-deliver:implement-manifest-generation-script-small -->
* merge phase integrate-staleness-check-into-gate-small into feat/golden-manifest-automation (3735b51) <!-- sw-deliver:integrate-staleness-check-into-gate-small -->
* merge phase add-timeout-and-retry-wrappers-small into feat/issue-store-projection-performance (89c261a) <!-- sw-deliver:add-timeout-and-retry-wrappers-small -->
* merge phase add-resumable-state-persistence-medium into feat/issue-store-projection-performance (ceac94d) <!-- sw-deliver:add-resumable-state-persistence-medium -->
* merge phase validate-and-enable-small into feat/issue-store-projection-performance (a33eb58) <!-- sw-deliver:validate-and-enable-small -->
* merge phase single-source-version-metadata-small into feat/shipwright-distribution-onboarding (442c193) <!-- sw-deliver:single-source-version-metadata-small -->
* merge phase fix-helper-examples-small into feat/shipwright-distribution-onboarding (e71b67d) <!-- sw-deliver:fix-helper-examples-small -->
* merge phase distribution-channel-medium into feat/shipwright-distribution-onboarding (5ae2c62) <!-- sw-deliver:distribution-channel-medium -->
* merge phase release-assets-medium into feat/shipwright-distribution-onboarding (b9218c2) <!-- sw-deliver:release-assets-medium -->
* merge phase adopter-contributor-paths-small into feat/shipwright-distribution-onboarding (7bb2a26) <!-- sw-deliver:adopter-contributor-paths-small -->
* merge phase accept-amendments-on-frozen-open-parents-small into feat/planning-store-correctness-provider-expansion (2f35e2d) <!-- sw-deliver:accept-amendments-on-frozen-open-parents-small -->
* merge phase refine-email-secret-detection-small into feat/planning-store-correctness-provider-expansion (59e15ec) <!-- sw-deliver:refine-email-secret-detection-small -->
* merge phase preserve-list-form-absorbs-projection-small into feat/planning-store-correctness-provider-expansion (fbce4b4) <!-- sw-deliver:preserve-list-form-absorbs-projection-small -->
* merge phase disambiguate-deliver-issue-sources-medium into feat/planning-store-correctness-provider-expansion (a45d058) <!-- sw-deliver:disambiguate-deliver-issue-sources-medium -->
* merge phase refuse-marker-reuse-and-self-heal-indexes-medium into feat/planning-store-correctness-provider-expansion (513e035) <!-- sw-deliver:refuse-marker-reuse-and-self-heal-indexes-medium -->
* merge phase accept-the-independent-correctness-release-small into feat/planning-store-correctness-provider-expansion (4d423fa) <!-- sw-deliver:accept-the-independent-correctness-release-small -->
* merge phase clarify-planning-visibility-nomenclature-small into feat/planning-store-correctness-provider-expansion (be90e65) <!-- sw-deliver:clarify-planning-visibility-nomenclature-small -->
* merge phase gate-linear-work-on-prd-061-small into feat/planning-store-correctness-provider-expansion (f1dc73e) <!-- sw-deliver:gate-linear-work-on-prd-061-small -->
* merge phase implement-linear-graphql-semantics-medium into feat/planning-store-correctness-provider-expansion (36bb10d) <!-- sw-deliver:implement-linear-graphql-semantics-medium -->
* merge phase project-prds-brainstorms-and-gaps-medium into feat/planning-store-correctness-provider-expansion (a02db52) <!-- sw-deliver:project-prds-brainstorms-and-gaps-medium -->
* merge phase project-phases-and-task-hierarchy-medium into feat/planning-store-correctness-provider-expansion (90d2041) <!-- sw-deliver:project-phases-and-task-hierarchy-medium -->
* merge phase document-and-verify-linear-operator-browsing-medium into feat/planning-store-correctness-provider-expansion (20fc5de) <!-- sw-deliver:document-and-verify-linear-operator-browsing-medium -->
* merge phase close-the-planning-store-bundle-small into feat/planning-store-correctness-provider-expansion (406d446) <!-- sw-deliver:close-the-planning-store-bundle-small -->
* merge phase postmerge-verify-argv into feat/deliver-pipeline-ops (8d8c206) <!-- sw-deliver:postmerge-verify-argv -->
* merge phase finalize-hash-recovery into feat/deliver-pipeline-ops (858ea90) <!-- sw-deliver:finalize-hash-recovery -->
* merge phase user-guide-provenance into feat/deliver-pipeline-ops (c800aca) <!-- sw-deliver:user-guide-provenance -->
* merge phase finalize-stall-recovery into feat/deliver-pipeline-ops (885f4f4) <!-- sw-deliver:finalize-stall-recovery -->
* merge phase layout-dual-home-sync into feat/deliver-pipeline-ops (9664441) <!-- sw-deliver:layout-dual-home-sync -->
* merge phase implement-test-document into feat/init-step-authority-single-source (07b9be6) <!-- sw-deliver:implement-test-document -->
* merge phase connect-import-to-executable-resume-slice-1 into feat/reliable-host-switching (285b22a) <!-- sw-deliver:connect-import-to-executable-resume-slice-1 -->
* merge phase execution-ownership-and-lease-fencing-slice-2 into feat/reliable-host-switching (557602c) <!-- sw-deliver:execution-ownership-and-lease-fencing-slice-2 -->
* merge phase package-completeness-and-durable-checkpoint-slice-1 into feat/reliable-host-switching (bdc7a82) <!-- sw-deliver:package-completeness-and-durable-checkpoint-slice-1 -->
* merge phase host-resolution-and-qualification-slice-2 into feat/reliable-host-switching (8c5385f) <!-- sw-deliver:host-resolution-and-qualification-slice-2 -->
* merge phase evidence-and-reconciliation-slice-2 into feat/reliable-host-switching (4d72eca) <!-- sw-deliver:evidence-and-reconciliation-slice-2 -->
* merge phase spending-and-retry-boundaries-slice-3 into feat/reliable-host-switching (2f02db1) <!-- sw-deliver:spending-and-retry-boundaries-slice-3 -->
* merge phase test-harness-and-acceptance-slice-1-3 into feat/reliable-host-switching (487df41) <!-- sw-deliver:test-harness-and-acceptance-slice-1-3 -->
* merge phase multi-root-conformance-resolution-p0 into feat/packaged-provider-conformance-root (842ad6d) <!-- sw-deliver:multi-root-conformance-resolution-p0 -->
* merge phase config-preserve-spike-p1-co-ship-or-defer into feat/packaged-provider-conformance-root (625fb5b) <!-- sw-deliver:config-preserve-spike-p1-co-ship-or-defer -->
* merge phase live-gating-without-import-time-freeze-p0 into feat/packaged-provider-conformance-root (9e609cb) <!-- sw-deliver:live-gating-without-import-time-freeze-p0 -->
* merge phase packaged-consumer-fixture-and-ci-test-p0 into feat/packaged-provider-conformance-root (c5f6675) <!-- sw-deliver:packaged-consumer-fixture-and-ci-test-p0 -->
* merge phase documentation-and-signal-closeout into feat/packaged-provider-conformance-root (78ae2c0) <!-- sw-deliver:documentation-and-signal-closeout -->
* merge phase packaged-linear-discovery-and-r10-limit-pin into feat/linear-issue-store-production-readiness (3343812) <!-- sw-deliver:packaged-linear-discovery-and-r10-limit-pin -->
* merge phase linear-aware-chunker-and-sanitized-fixtures into feat/linear-issue-store-production-readiness (f69b5fe) <!-- sw-deliver:linear-aware-chunker-and-sanitized-fixtures -->
* merge phase documentation-and-gap-close-out into feat/linear-issue-store-production-readiness (5214a35) <!-- sw-deliver:documentation-and-gap-close-out -->
* merge phase live-linear-facade-pilot-phase-1-merge-gate into feat/linear-issue-store-production-readiness (d81848a) <!-- sw-deliver:live-linear-facade-pilot-phase-1-merge-gate -->
* merge phase linear-document-review-341-floor into feat/linear-issue-store-production-readiness (69a7cca) <!-- sw-deliver:linear-document-review-341-floor -->
* merge phase jira-and-notion-document-review-enablement into feat/linear-issue-store-production-readiness (8e9f706) <!-- sw-deliver:jira-and-notion-document-review-enablement -->
* merge phase asterisk-rid-extraction into feat/linear-issue-store-fidelity (f67a8dc) <!-- sw-deliver:asterisk-rid-extraction -->
* merge phase installed-capability-index-freshness into feat/linear-issue-store-fidelity (7dff10a) <!-- sw-deliver:installed-capability-index-freshness -->
* merge phase decision-log-guards into feat/linear-issue-store-fidelity (eb217f3) <!-- sw-deliver:decision-log-guards -->
* merge phase facade-skip-on-manifest into feat/linear-issue-store-fidelity (c41824b) <!-- sw-deliver:facade-skip-on-manifest -->
* merge phase installed-spec-rigor-consumer-root into feat/linear-issue-store-fidelity (65bbc90) <!-- sw-deliver:installed-spec-rigor-consumer-root -->
* merge phase reconstruct-before-ok into feat/linear-issue-store-fidelity (b5a14b0) <!-- sw-deliver:reconstruct-before-ok -->
* merge phase overflow-secret-scan-and-brokered-tokens into feat/linear-issue-store-fidelity (1efa330) <!-- sw-deliver:overflow-secret-scan-and-brokered-tokens -->
* merge phase overflow-authorship-bind into feat/linear-issue-store-fidelity (ea9fb79) <!-- sw-deliver:overflow-authorship-bind -->
* merge phase freeze-refuse-truncated-reconstruct into feat/linear-issue-store-fidelity (1f81cdc) <!-- sw-deliver:freeze-refuse-truncated-reconstruct -->
* merge phase uuid-minting-issuestorebackend-double into feat/linear-issue-store-fidelity (2fb5977) <!-- sw-deliver:uuid-minting-issuestorebackend-double -->
* merge phase canonical-markdown-equality-without-weakening into feat/linear-issue-store-fidelity (30c6472) <!-- sw-deliver:canonical-markdown-equality-without-weakening -->
* merge phase provider-and-skill-documentation into feat/linear-issue-store-fidelity (42f9508) <!-- sw-deliver:provider-and-skill-documentation -->
* merge phase markdown-aware-splitter-and-oversized-fail-closed into feat/linear-public-markdown-remaining (57a240b) <!-- sw-deliver:markdown-aware-splitter-and-oversized-fail-closed -->
* merge phase reconstruct-and-freeze-use-equivalent into feat/linear-public-markdown-remaining (a2a2692) <!-- sw-deliver:reconstruct-and-freeze-use-equivalent -->
* merge phase named-rewrite-families-after-split-first-re-measure into feat/linear-public-markdown-remaining (d641d2f) <!-- sw-deliver:named-rewrite-families-after-split-first-re-measure -->
* merge phase provider-no-op-and-tie-7-journal into feat/linear-public-markdown-remaining (d565680) <!-- sw-deliver:provider-no-op-and-tie-7-journal -->
* merge phase operator-docs-for-equivalent-and-markdown-aware-splits into feat/linear-public-markdown-remaining (4a9638d) <!-- sw-deliver:operator-docs-for-equivalent-and-markdown-aware-splits -->
* merge phase verify-honors-exhaustive-permutation-vs-chronology into feat/doc-review-linear-remaining (b08ee6b) <!-- sw-deliver:verify-honors-exhaustive-permutation-vs-chronology -->
* merge phase complete-after-r3-recovery-and-same-key-replay into feat/doc-review-linear-remaining (3b2f085) <!-- sw-deliver:complete-after-r3-recovery-and-same-key-replay -->
* merge phase closed-allowlist-linear-docs into feat/doc-review-linear-remaining (68cbc9b) <!-- sw-deliver:closed-allowlist-linear-docs -->
* merge phase layered-matcher-helper-at-every-ambiguity-call-site into feat/spec-rigor-reviewed-literal (06b70db) <!-- sw-deliver:layered-matcher-helper-at-every-ambiguity-call-site -->
* merge phase list-capable-reviewedliterals-extra into feat/spec-rigor-reviewed-literal (8bff650) <!-- sw-deliver:list-capable-reviewedliterals-extra -->
* merge phase goldens-and-skill-text into feat/spec-rigor-reviewed-literal (f3c5ec1) <!-- sw-deliver:goldens-and-skill-text -->
* merge phase restore-dist-claude-code-after-failed-wipe-r2-small into feat/self-host-closeout-hygiene (8299700) <!-- sw-deliver:restore-dist-claude-code-after-failed-wipe-r2-small -->
* merge phase clear-idle-batchintegrationhead-r7-r8-r9-small into feat/self-host-closeout-hygiene (ddff236) <!-- sw-deliver:clear-idle-batchintegrationhead-r7-r8-r9-small -->
* merge phase finalize-primary-rebind-r10-r11-r13-small into feat/self-host-closeout-hygiene (a6bfbef) <!-- sw-deliver:finalize-primary-rebind-r10-r11-r13-small -->
* merge phase refuse-orchestrator-generate-all-r1-r3-r6-small into feat/self-host-closeout-hygiene (0c061ab) <!-- sw-deliver:refuse-orchestrator-generate-all-r1-r3-r6-small -->
* merge phase mcp-path-predicate-and-terminal-prepare-r1-r4-small into feat/self-host-closeout-hygiene (24015bb) <!-- sw-deliver:mcp-path-predicate-and-terminal-prepare-r1-r4-small -->
* merge phase finalize-post-release-tests-r11-r12-r13-small into feat/self-host-closeout-hygiene (2139807) <!-- sw-deliver:finalize-post-release-tests-r11-r12-r13-small -->
* merge phase command-doc-regen-prose-r3-r5-small into feat/self-host-closeout-hygiene (5b4d400) <!-- sw-deliver:command-doc-regen-prose-r3-r5-small -->
* merge phase stamp-chain-remaining-tests-r5-r14-small into feat/self-host-closeout-hygiene (7d3a057) <!-- sw-deliver:stamp-chain-remaining-tests-r5-r14-small -->
* merge phase docs-currency-stale-downstream-gate-r15-r16-r17-small into feat/self-host-closeout-hygiene (3a554f6) <!-- sw-deliver:docs-currency-stale-downstream-gate-r15-r16-r17-small -->
* merge phase probe-table-and-representative-fixture into feat/spec-rigor-punct-wrap (987d90a) <!-- sw-deliver:probe-table-and-representative-fixture -->
* merge phase narrow-wrap-regex-and-keep-361-precedence into feat/spec-rigor-punct-wrap (eab9716) <!-- sw-deliver:narrow-wrap-regex-and-keep-361-precedence -->
* merge phase markdown-link-exemption-is-wrapper-only into feat/spec-rigor-punct-wrap (ce19b44) <!-- sw-deliver:markdown-link-exemption-is-wrapper-only -->
* merge phase retarget-361-wrap-goldens into feat/spec-rigor-punct-wrap (3ded055) <!-- sw-deliver:retarget-361-wrap-goldens -->
* merge phase title-case-taxonomy-and-fail-closed-markers into feat/spec-rigor-punct-wrap (b8e636c) <!-- sw-deliver:title-case-taxonomy-and-fail-closed-markers -->
* merge phase skill-text-and-emit into feat/spec-rigor-punct-wrap (d4d45bb) <!-- sw-deliver:skill-text-and-emit -->
* merge phase align-skill-and-synthesis-reference-to-one-sequence into feat/doc-review-synth-order (31600b8) <!-- sw-deliver:align-skill-and-synthesis-reference-to-one-sequence -->
* merge phase file-store-transport-stays-apply-after-synthesis into feat/doc-review-synth-order (390457f) <!-- sw-deliver:file-store-transport-stays-apply-after-synthesis -->
* merge phase post-complete-apply-write-path into feat/doc-review-synth-order (c3ac155) <!-- sw-deliver:post-complete-apply-write-path -->
* merge phase fixtures-for-body-drift-and-finding-text-non-persistence into feat/doc-review-synth-order (42e13bf) <!-- sw-deliver:fixtures-for-body-drift-and-finding-text-non-persistence -->
* merge phase dist-emit-and-linear-wording into feat/doc-review-synth-order (ca35c98) <!-- sw-deliver:dist-emit-and-linear-wording -->
* merge phase classify-leftover-2-22-regions-and-witness-policy into feat/linear-markdown-equiv-222 (dfb6c81) <!-- sw-deliver:classify-leftover-2-22-regions-and-witness-policy -->
* merge phase extending-unit-stance-and-363-immutability into feat/linear-markdown-equiv-222 (c106c5d) <!-- sw-deliver:extending-unit-stance-and-363-immutability -->
* merge phase version-and-section-tokens-are-not-domains into feat/linear-markdown-equiv-222 (fdd1137) <!-- sw-deliver:version-and-section-tokens-are-not-domains -->
* merge phase unify-implicit-autolink-identity-and-comparison into feat/linear-markdown-equiv-222 (5b58136) <!-- sw-deliver:unify-implicit-autolink-identity-and-comparison -->
* merge phase mixed-bold-and-inline-code-both-sides-unwrap into feat/linear-markdown-equiv-222 (9812b47) <!-- sw-deliver:mixed-bold-and-inline-code-both-sides-unwrap -->
* merge phase full-acceptance-criteria-underscore-line into feat/linear-markdown-equiv-222 (b5f8c9e) <!-- sw-deliver:full-acceptance-criteria-underscore-line -->
* merge phase dual-gate-named-family-registry-and-original-bytes-hash into feat/linear-markdown-equiv-222 (6c6c549) <!-- sw-deliver:dual-gate-named-family-registry-and-original-bytes-hash -->
* merge phase preserve-363-greens-and-identity-dropping-negatives into feat/linear-markdown-equiv-222 (8487508) <!-- sw-deliver:preserve-363-greens-and-identity-dropping-negatives -->
* merge phase emit-named-family-documentation into feat/linear-markdown-equiv-222 (930058f) <!-- sw-deliver:emit-named-family-documentation -->
* merge phase full-fixture-on-the-wheel-installed-runtime into feat/linear-markdown-equiv-222 (db9490c) <!-- sw-deliver:full-fixture-on-the-wheel-installed-runtime -->
* merge phase live-facade-write-read-materialize-and-update into feat/linear-markdown-equiv-222 (ce06bfe) <!-- sw-deliver:live-facade-write-read-materialize-and-update -->
### Bug Fixes
* merge phase debug-fix-fix-macos-keychain-ctypes-reader into fix/macos-keychain-reader (d64aa4a) <!-- sw-deliver:debug-fix-fix-macos-keychain-ctypes-reader -->
* merge phase preserve-baseline-selection-and-bound-acquisition into fix/secret-scan-exact-occurrences (774eece) <!-- sw-deliver:preserve-baseline-selection-and-bound-acquisition -->
* merge phase match-exact-occurrences-against-a-strict-empty-catalog into fix/secret-scan-exact-occurrences (d26760c) <!-- sw-deliver:match-exact-occurrences-against-a-strict-empty-catalog -->
* merge phase validate-operator-trust-and-repository-lifecycle-without-scan-writes into fix/secret-scan-exact-occurrences (2b7f09c) <!-- sw-deliver:validate-operator-trust-and-repository-lifecycle-without-scan-writes -->
* merge phase enforce-release-integrity-and-explicit-enrollment-through-actual-entries into fix/secret-scan-exact-occurrences (d521486) <!-- sw-deliver:enforce-release-integrity-and-explicit-enrollment-through-actual-entries -->
* merge phase verify-packaging-document-adoption-and-complete-the-empty-release-gate into fix/secret-scan-exact-occurrences (b0a3d44) <!-- sw-deliver:verify-packaging-document-adoption-and-complete-the-empty-release-gate -->
## [1.5.0](https://github.com/grdavies/shipwright/compare/v1.4.0...v1.5.0) (2026-06-25)


### Features

* caveman command loading (PRD 006) ([#65](https://github.com/grdavies/shipwright/issues/65)) ([b8145b2](https://github.com/grdavies/shipwright/commit/b8145b262eb523e20045706b8c8737d51269ac3f))
* prd 007 deliver autonomy hardening ([#67](https://github.com/grdavies/shipwright/issues/67)) ([e18ec99](https://github.com/grdavies/shipwright/commit/e18ec99c325f26972c156cbff0183c9577e60e49))

## [1.4.0](https://github.com/grdavies/shipwright/compare/v1.3.1...v1.4.0) (2026-06-25)


### Features

* native local review panel (PRD 005) ([#61](https://github.com/grdavies/shipwright/issues/61)) ([d986c3a](https://github.com/grdavies/shipwright/commit/d986c3a25b96eccf480f23aae98bba98b79605e2))


### Documentation

* reconcile PRD status and log PRD 005 completion ([#63](https://github.com/grdavies/shipwright/issues/63)) ([8d437c7](https://github.com/grdavies/shipwright/commit/8d437c79032d109975c9e60142dc5324dbadf68f))

## [1.3.1](https://github.com/grdavies/shipwright/compare/v1.3.0...v1.3.1) (2026-06-25)


### Documentation

* restructure README and migrate guides to docs/guides/ ([1297dc9](https://github.com/grdavies/shipwright/commit/1297dc9a8b36420145e2e37f02f280767a51ee2b))

## [1.3.0](https://github.com/grdavies/shipwright/compare/v1.2.2...v1.3.0) (2026-06-25)


### Features

* **wave-phase-orchestrator:** deliver phase-mode orchestrator (PRD 004) ([#57](https://github.com/grdavies/shipwright/issues/57)) ([87ba358](https://github.com/grdavies/shipwright/commit/87ba358b63af9bd6a184bad987a7779e1deb4715))

## [1.2.2](https://github.com/grdavies/shipwright/compare/v1.2.1...v1.2.2) (2026-06-25)


### Documentation

* freeze PRD 004, reconcile INDEX status, fix reconcile-status ([#41](https://github.com/grdavies/shipwright/issues/41)) ([07d853e](https://github.com/grdavies/shipwright/commit/07d853e6fba362a35e117622b55a95c48c3ead04))

## [1.2.1](https://github.com/grdavies/shipwright/compare/v1.2.0...v1.2.1) (2026-06-25)


### Documentation

* track PRDs in git and document /sw-deliver in README ([#39](https://github.com/grdavies/shipwright/issues/39)) ([addc08f](https://github.com/grdavies/shipwright/commit/addc08ffe3bb738c59ce228a6877dc6083ae6970))

## [1.2.0](https://github.com/grdavies/shipwright/compare/v1.1.0...v1.2.0) (2026-06-24)


### Features

* **onboarding:** first-run onboarding UX (PRD 002) ([ad196d7](https://github.com/grdavies/shipwright/commit/ad196d72b43f0538d61bb629cf7682b33b488b45))


### Documentation

* add user-facing README and documentation guides ([#28](https://github.com/grdavies/shipwright/issues/28)) ([f2d7bd0](https://github.com/grdavies/shipwright/commit/f2d7bd0a8433c491c514037f2ac2e9fb0761426f))

## [1.1.0](https://github.com/grdavies/shipwright/compare/v1.0.0...v1.1.0) (2026-06-24)


### Features

* rename install script and harden install experience ([#22](https://github.com/grdavies/shipwright/issues/22)) ([8e518da](https://github.com/grdavies/shipwright/commit/8e518dab9a791823ea3125dfdaf9ba3ade4a86d6))


### Bug Fixes

* **ci:** match BREAKING CHANGES section header only ([#26](https://github.com/grdavies/shipwright/issues/26)) ([1d656e3](https://github.com/grdavies/shipwright/commit/1d656e39242371ed56edb527c2d7c55ac6c80405))
* **ci:** scope breaking-release check to current changelog section ([#24](https://github.com/grdavies/shipwright/issues/24)) ([99b80ef](https://github.com/grdavies/shipwright/commit/99b80ef19489f801c7ab1e8b01909f365be2d335))

## [1.0.0](https://github.com/grdavies/shipwright/compare/v0.1.0...v1.0.0) (2026-06-24)


### ⚠ BREAKING CHANGES

* complete deferred internal rename to Shipwright conventions ([#20](https://github.com/grdavies/shipwright/issues/20))
* rename user surface from pf- to sw- ([#18](https://github.com/grdavies/shipwright/issues/18))

### Features

* complete deferred internal rename to Shipwright conventions ([#20](https://github.com/grdavies/shipwright/issues/20)) ([5e1d4b0](https://github.com/grdavies/shipwright/commit/5e1d4b0366cf9da5de0943ee7a6a40f7f00dbe50))
* rename user surface from pf- to sw- ([#18](https://github.com/grdavies/shipwright/issues/18)) ([6fbba47](https://github.com/grdavies/shipwright/commit/6fbba47640f452335fd5274a233269ad2b932d7d))

## [0.1.0](https://github.com/grdavies/shipwright/compare/v0.1.0...v0.1.0) (2026-06-24)

### Features

* initial shipwright plugin scaffold and multi-platform emitters
* Phase retarget-361-wrap-goldens: PRD 364 R9 361 wrap goldens use Todo colliders ([grdavies/planning#1071](https://github.com/grdavies/planning/issues/1071))
