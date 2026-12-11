## [1.7.0](https://github.com/Disane87/spoolman-homeassistant/compare/v1.6.0...v1.7.0) (2026-12-11)

### 🧹 Other

* **deps:** update aioresponses requirement from >=0.7.6 to >=0.7.9 ([17f4452](https://github.com/Disane87/spoolman-homeassistant/commit/17f445242abd42c06b6e46d3af6a9cafd48d0fb2))

### 🚀 Features

* translatable entity and device names ([#930](https://github.com/Disane87/spoolman-homeassistant/issues/930)) ([aadb3ac](https://github.com/Disane87/spoolman-homeassistant/commit/aadb3ac0e4d6e36c85c7fc804f80f14fb692dd0c))

## [1.6.0](https://github.com/Disane87/spoolman-homeassistant/compare/v1.5.2...v1.6.0) (2026-12-11)

### 📔 Docs

* remove outdated 1.2 upgrade notice from README ([ed6ffa0](https://github.com/Disane87/spoolman-homeassistant/commit/ed6ffa03b554636d916fa73b4313fead0dc9b9c2))

### 🦊 CI/CD

* credit commit author when the owner opened the PR ([519296a](https://github.com/Disane87/spoolman-homeassistant/commit/519296a9e997341b635e5e7a88d2abef51e4a842))
* credit PR authors in release notes automatically ([6b9ed89](https://github.com/Disane87/spoolman-homeassistant/commit/6b9ed89636bbf42ec02b959c500f3df837b3e465))

### 🚀 Features

* add Dutch (nl) translation ([8d6205e](https://github.com/Disane87/spoolman-homeassistant/commit/8d6205eead177f798dbd2b01491b95ece04a5709)), closes [#923](https://github.com/Disane87/spoolman-homeassistant/issues/923), references [#923](https://github.com/Disane87/spoolman-homeassistant/issues/923)

### 🛠️ Fixes

* show empty Spoolman locations stored in dashboard_groups ([#854](https://github.com/Disane87/spoolman-homeassistant/issues/854)) ([64d7907](https://github.com/Disane87/spoolman-homeassistant/commit/64d79071cc23d9270c4c4460051e5536ee8e9fe7)), closes [#922](https://github.com/Disane87/spoolman-homeassistant/issues/922)

## [1.5.2](https://github.com/Disane87/spoolman-homeassistant/compare/v1.5.1...v1.5.2) (2026-12-11)

### 🧹 Other

* **deps:** update dependency ruff to v0.17.7 ([0c35363](https://github.com/Disane87/spoolman-homeassistant/commit/0c353630fa69d5af6b678f5adf5d1e1e19946933))
* **deps:** update dependency ruff to v0.17.7 ([#924](https://github.com/Disane87/spoolman-homeassistant/issues/924)) ([b4eb7fe](https://github.com/Disane87/spoolman-homeassistant/commit/b4eb7fe2a150edbbb4b708f71649eb8b34cdacf7))

### 🛠️ Fixes

* embed entity pictures as inline SVG instead of writing them to www ([cbe1e33](https://github.com/Disane87/spoolman-homeassistant/commit/cbe1e33bee1c0eade0fefdac68c8cee68a3c4a99))
* make estimated run out timestamp timezone-aware ([550d608](https://github.com/Disane87/spoolman-homeassistant/commit/550d608df779766ea0aff815159db0e21c27425e))
* read low filament warning threshold as percent used ([#920](https://github.com/Disane87/spoolman-homeassistant/issues/920)) ([7bdeba0](https://github.com/Disane87/spoolman-homeassistant/commit/7bdeba072c125cc83e00e01b91c6c33122202ce1))
* satisfy mypy float types in SVG swatch builder ([323d65b](https://github.com/Disane87/spoolman-homeassistant/commit/323d65ba260099de4768b9573762a477a39a1c1f))

## [1.5.1](https://github.com/Disane87/spoolman-homeassistant/compare/v1.5.0...v1.5.1) (2026-11-25)

### 🦊 CI/CD

* drop dev branch, develop and release from main only ([2e62182](https://github.com/Disane87/spoolman-homeassistant/commit/2e62182851ae41d476b2466775718e2b6a27ca8a))
* push release commits with GH_TOKEN instead of the Actions token ([9297f6a](https://github.com/Disane87/spoolman-homeassistant/commit/9297f6a3a08036f6b0a21c07836ed6dc56da22d5))

### 🧪 Tests

* pin HA snapshot extension to fix CI-only snapshot failures ([68412ad](https://github.com/Disane87/spoolman-homeassistant/commit/68412adc9949324c202b83b8951d948b3f8a0781))

### 🛠️ Fixes

* stop unpacking DeviceInfo for HA 2026.12 dataclass change ([2bb05d2](https://github.com/Disane87/spoolman-homeassistant/commit/2bb05d23ea176bf250f465ef5b01d5ecc382d1f7)), closes [#912](https://github.com/Disane87/spoolman-homeassistant/issues/912)

## [1.5.0](https://github.com/Disane87/spoolman-homeassistant/compare/v1.4.0...v1.5.0) (2026-11-25)

### ♻️ Refactor

* inject HA-shared aiohttp session into SpoolmanAPI (Platinum: inject-websession) ([acb1969](https://github.com/Disane87/spoolman-homeassistant/commit/acb19692a812fae3c403f4ef89f1a170c36b9370))
* **phase 3.1:** add TypedDict models for SpoolData / FilamentData / CoordinatorData ([147839a](https://github.com/Disane87/spoolman-homeassistant/commit/147839a0eb02fc30ac75fa31e32f24e722455e34))
* **phase 3.2-3.3:** add SpoolmanEntity base + SpoolmanSensorEntityDescription registry ([9243be3](https://github.com/Disane87/spoolman-homeassistant/commit/9243be340d7c0da8f420cecdb52c1e4e6ac0d90e))
* **phase 3.4-3.5:** description-driven SpoolmanSensor + delete 20 legacy sensor files ([883307e](https://github.com/Disane87/spoolman-homeassistant/commit/883307ecf18cb0f1601a660b1827dd56835e5f0c))

### 📔 Docs

* add platinum refactor implementation plan ([938e6e6](https://github.com/Disane87/spoolman-homeassistant/commit/938e6e66b2d76d5e62f971d92ef0b4bc41b472f6))
* add Subthiel sponsor branding to README ([d6d2575](https://github.com/Disane87/spoolman-homeassistant/commit/d6d257586da5fff506ed72517cac927c988b7f08))
* add Subthiel sponsor branding to README ([03191fa](https://github.com/Disane87/spoolman-homeassistant/commit/03191fa8bc07814e8c183bb25f7ad75501656744))
* deprecate built-in Klipper integration in README ([#843](https://github.com/Disane87/spoolman-homeassistant/issues/843)) ([4de52ba](https://github.com/Disane87/spoolman-homeassistant/commit/4de52baf4008d42465c4096eb8f90b0dc955a995))
* **readme:** deprecate built-in Klipper integration ([8415179](https://github.com/Disane87/spoolman-homeassistant/commit/841517988067ed610f266c9bc36cb3873c3dfada)), references [#100](https://github.com/Disane87/spoolman-homeassistant/issues/100) [#105](https://github.com/Disane87/spoolman-homeassistant/issues/105) [#312](https://github.com/Disane87/spoolman-homeassistant/issues/312)
* rephrase Subthiel note in English, drop product references ([3d89f70](https://github.com/Disane87/spoolman-homeassistant/commit/3d89f7053956430884b320876ed815475032772b))
* rephrase Subthiel note in English, drop product references ([35814e5](https://github.com/Disane87/spoolman-homeassistant/commit/35814e52661d0a486f591f0b6bea1df3addd8ad0))

### 🦊 CI/CD

* pin phacc to stable HA and restore publish.sh exec bit ([b7058f8](https://github.com/Disane87/spoolman-homeassistant/commit/b7058f8850e4d0181bbbced7d6525094c6687c9c))
* pin Python back to 3.14 (no Pillow wheel for 3.15 yet) ([234e55c](https://github.com/Disane87/spoolman-homeassistant/commit/234e55cf8d96608cbade053b28eb29c663230b63))
* revert Python 3.15 bump ([#903](https://github.com/Disane87/spoolman-homeassistant/issues/903)), deps don't install on 3.15 yet ([d15e8ee](https://github.com/Disane87/spoolman-homeassistant/commit/d15e8ee3802357cd04cca6c631c15feb57e9fe37))
* revert Python 3.15 bump ([#907](https://github.com/Disane87/spoolman-homeassistant/issues/907)), deps don't install on 3.15 yet ([eaed916](https://github.com/Disane87/spoolman-homeassistant/commit/eaed916297c5401c31f5cf79e77795a664d27020))
* revert Python 3.15 bump ([#909](https://github.com/Disane87/spoolman-homeassistant/issues/909)) until release brings the Renovate rule to main ([eefbe6c](https://github.com/Disane87/spoolman-homeassistant/commit/eefbe6c757cde4097f28033fea3f95da107397ce))

### 🧪 Tests

* 91% coverage achieved — test-coverage rule done in quality_scale.yaml ([ec3de06](https://github.com/Disane87/spoolman-homeassistant/commit/ec3de0654c02db064dd55a9d0a91e89d5092f2b4))
* add characterization snapshot pinning all 47 entities (regression contract) ([193e66a](https://github.com/Disane87/spoolman-homeassistant/commit/193e66a1da447719baffb98f494753f65886325d))
* add diagnostics, API client, select, binary_sensor tests (35 tests, 79% coverage) ([b122c1f](https://github.com/Disane87/spoolman-homeassistant/commit/b122c1fbac88404b39fe3d7cfe30e451749d7334))
* add integration setup/unload sanity test ([824ab32](https://github.com/Disane87/spoolman-homeassistant/commit/824ab32053b5e5a2dfa4900839111e8e7a6f40e5))
* add pytest, coverage, mypy tooling configuration ([22c28fc](https://github.com/Disane87/spoolman-homeassistant/commit/22c28fcec5e7bfea47a6b1e5bd5b12e07cabae6b))
* add Spoolman API fixture data covering the spool variation matrix ([f6b6175](https://github.com/Disane87/spoolman-homeassistant/commit/f6b6175e968edbae5b6fe010c1d95c9fc403758d))
* add Spoolman conftest with API mock and end-to-end fixtures ([c366e15](https://github.com/Disane87/spoolman-homeassistant/commit/c366e152552b0846892d3e2b04334c5c0cae6d70))
* add tests for add_trailing_slash helper ([#289](https://github.com/Disane87/spoolman-homeassistant/issues/289)) ([4a4b325](https://github.com/Disane87/spoolman-homeassistant/commit/4a4b32590f7e217090381bc8abe2474eef172a19))
* make characterization snapshot deterministic across machines ([7a366a2](https://github.com/Disane87/spoolman-homeassistant/commit/7a366a2f43f9deadffd5adb37f63e4576815edcf))
* phase 2 complete - service, config flow, options flow, coordinator tests ([06721ae](https://github.com/Disane87/spoolman-homeassistant/commit/06721ae42609f1a1c248e75552c67d6b63624064))

### 🧹 Other

* **deps:** support Home Assistant 2026.10 test stack ([ab31e3f](https://github.com/Disane87/spoolman-homeassistant/commit/ab31e3f45aa24b83a41c5ce3fba03e6cdeb99586)), closes [#871](https://github.com/Disane87/spoolman-homeassistant/issues/871) [#860](https://github.com/Disane87/spoolman-homeassistant/issues/860) [#865](https://github.com/Disane87/spoolman-homeassistant/issues/865)
* **deps:** update actions/checkout action to v7 ([f7a8202](https://github.com/Disane87/spoolman-homeassistant/commit/f7a82026603db24e328949be1dea9d891fe53521))
* **deps:** update actions/setup-node action to v7 ([ffa1f7f](https://github.com/Disane87/spoolman-homeassistant/commit/ffa1f7f5c5a0bd613a58c42b500b7a8b4105f741))
* **deps:** update actions/setup-python action to v6.3.0 ([3a8afb6](https://github.com/Disane87/spoolman-homeassistant/commit/3a8afb6936bc1f0ebfadfdf7160d60452a1f2d9e))
* **deps:** update actions/setup-python action to v7 ([81261f7](https://github.com/Disane87/spoolman-homeassistant/commit/81261f7ed68446d872c560401417d5a245366221))
* **deps:** update actions/setup-python action to v7.1.0 ([a1fd2a5](https://github.com/Disane87/spoolman-homeassistant/commit/a1fd2a517a5433873f071eb14a997ac386364b00))
* **deps:** update actions/stale action to v11 ([998e62f](https://github.com/Disane87/spoolman-homeassistant/commit/998e62fe7f3ef647e68d6ec27c23c06e0eaeeb95))
* **deps:** update actions/upload-artifact action to v7 ([caf2ade](https://github.com/Disane87/spoolman-homeassistant/commit/caf2ade49d5b3841902b938ea886d5d76cd3a568))
* **deps:** update dependency colorlog to v6.12.0 ([a0112f1](https://github.com/Disane87/spoolman-homeassistant/commit/a0112f1c96d689e46018f8c71567b8c7aa75cf3d))
* **deps:** update dependency node to v26 ([602097d](https://github.com/Disane87/spoolman-homeassistant/commit/602097df8ac73c2dc107e406ff6a535cb594fa08))
* **deps:** update dependency pytest-homeassistant-custom-component to v0.13.339 ([03d3284](https://github.com/Disane87/spoolman-homeassistant/commit/03d328438c8bd4deddfebcc835209a0bd769ee92))
* **deps:** update dependency pytest-homeassistant-custom-component to v0.13.340 ([7e399d3](https://github.com/Disane87/spoolman-homeassistant/commit/7e399d38f6c1dd05d3339de31fd9762922d64fd5))
* **deps:** update dependency python ([a5a25dd](https://github.com/Disane87/spoolman-homeassistant/commit/a5a25dd19919cd3659acb12d1742a038264e1504))
* **deps:** update dependency python ([0a7abbe](https://github.com/Disane87/spoolman-homeassistant/commit/0a7abbedd2ef87f55bf338be915990f7b4e83a72))
* **deps:** update dependency python ([c9b3d35](https://github.com/Disane87/spoolman-homeassistant/commit/c9b3d35d556f2f37cbb86db3584d7c9dfd39891f))
* **deps:** update dependency python to 3.15 ([8060fbc](https://github.com/Disane87/spoolman-homeassistant/commit/8060fbc2eb7a896a27813ce109902bb7763016ca))
* **deps:** update dependency ruff to v0.15.13 ([2db8188](https://github.com/Disane87/spoolman-homeassistant/commit/2db8188125427f8f2b1530a457e2e549f5c23f51))
* **deps:** update dependency ruff to v0.15.14 ([50544f7](https://github.com/Disane87/spoolman-homeassistant/commit/50544f70bba82f0979037c2a0573e9215a3594f6))
* **deps:** update dependency ruff to v0.15.15 ([53a6575](https://github.com/Disane87/spoolman-homeassistant/commit/53a6575f6c64bd92c316c25143aecb2abc38ddaa))
* **deps:** update dependency ruff to v0.15.16 ([b24004d](https://github.com/Disane87/spoolman-homeassistant/commit/b24004de870a6fe6cd6a00987498b4a120f9fdb7))
* **deps:** update dependency ruff to v0.15.17 ([b77a13b](https://github.com/Disane87/spoolman-homeassistant/commit/b77a13b01b4427a174dbd84e6e5ad53c53e45af4))
* **deps:** update dependency ruff to v0.15.18 ([fc365ac](https://github.com/Disane87/spoolman-homeassistant/commit/fc365acbde69fba0a0fe40513a6bdfd059aa7424))
* **deps:** update dependency ruff to v0.15.19 ([81c113d](https://github.com/Disane87/spoolman-homeassistant/commit/81c113d4a77d964490a5da6764d3b3dc9b403741))
* **deps:** update dependency ruff to v0.15.20 ([6404e6d](https://github.com/Disane87/spoolman-homeassistant/commit/6404e6de6e50bcfa5247615fa284406836f402c6))
* **deps:** update dependency ruff to v0.15.21 ([db8bb03](https://github.com/Disane87/spoolman-homeassistant/commit/db8bb03cbd1dfe05c42e68aee1d1a503adf6e5b5))
* **deps:** update dependency ruff to v0.16.0 ([343d6ae](https://github.com/Disane87/spoolman-homeassistant/commit/343d6ae9a103e07b1d09fab5cbda47f41f649c71))
* **deps:** update dependency ruff to v0.16.1 ([ac08b8f](https://github.com/Disane87/spoolman-homeassistant/commit/ac08b8fa80dfc309d120ea38d7ec55c12e84c7fd))
* **deps:** update dependency ruff to v0.16.10 ([284c48b](https://github.com/Disane87/spoolman-homeassistant/commit/284c48bd8607dca65460835d8bd3a1c467be6459))
* **deps:** update dependency ruff to v0.16.2 ([fa9a0fb](https://github.com/Disane87/spoolman-homeassistant/commit/fa9a0fb32a4abab3cfc946ae813dd08ce2219cbd))
* **deps:** update dependency ruff to v0.16.7 ([23cc3a7](https://github.com/Disane87/spoolman-homeassistant/commit/23cc3a713ed7f986bfc1ade48b3955a0cbf498a0))
* **deps:** update dependency ruff to v0.16.8 ([e3057ed](https://github.com/Disane87/spoolman-homeassistant/commit/e3057ed9668058618d4d8e0b549399a4885a894a))
* **deps:** update dependency ruff to v0.16.9 ([f91341a](https://github.com/Disane87/spoolman-homeassistant/commit/f91341abb0c0f394a27f932421235435a1a15dad))
* **deps:** update dependency ruff to v0.17.0 ([ea66fa9](https://github.com/Disane87/spoolman-homeassistant/commit/ea66fa9c1565fa73a94d689c6502e0a9facb4ba2))
* **deps:** update python docker tag to v3.15 ([1520201](https://github.com/Disane87/spoolman-homeassistant/commit/15202015e6b83cc395da56b2509f7bea97696ff4))
* **deps:** update ruff to 0.17.6, pip, mypy >=2.1.0, pytest-cov >=7.1.0 ([918886e](https://github.com/Disane87/spoolman-homeassistant/commit/918886ef97169e037711ac045ecb83ae8c4612cb)), closes [#897](https://github.com/Disane87/spoolman-homeassistant/issues/897) [#855](https://github.com/Disane87/spoolman-homeassistant/issues/855) [#864](https://github.com/Disane87/spoolman-homeassistant/issues/864) [#862](https://github.com/Disane87/spoolman-homeassistant/issues/862)
* **deps:** upgrade dev/test stack to Python 3.14 + Home Assistant 2026.5.4 ([f7c9556](https://github.com/Disane87/spoolman-homeassistant/commit/f7c9556154399e4263c8284f13cf1ebc9eeac160))
* merge main into dev to prepare release ([b0065f9](https://github.com/Disane87/spoolman-homeassistant/commit/b0065f9e91d6823ef9f6e728fd14b2c3038d2f3d)), references [#847](https://github.com/Disane87/spoolman-homeassistant/issues/847)
* **release:** 📢 1.4.0-dev.3 ([a3d2233](https://github.com/Disane87/spoolman-homeassistant/commit/a3d223347d3e433a33dcd4aad3822e5adc9fc0e5))
* **release:** 📢 1.4.0-dev.4 ([51cec72](https://github.com/Disane87/spoolman-homeassistant/commit/51cec72cc7bce3f16ed6990f555884f7e523ba9a))
* **release:** 📢 1.4.0-dev.5 ([d7c2824](https://github.com/Disane87/spoolman-homeassistant/commit/d7c2824305fa02158d34aa66b2f97d9150e62c0d))
* **release:** 📢 1.4.0-dev.6 ([ab71df6](https://github.com/Disane87/spoolman-homeassistant/commit/ab71df6bf294a5895ecd28f2efe3d5c42552f443))
* untrack tests/ directory so test suite can be versioned ([bcaffe1](https://github.com/Disane87/spoolman-homeassistant/commit/bcaffe11c97434380b6f192fb73e0b8b52f4442e))

### 🚀 Features

* **devx:** non-root vscode user for Dev Container ([d777365](https://github.com/Disane87/spoolman-homeassistant/commit/d7773652c6574be00068593819a78ba7c9cb2ed5))
* **devx:** VS Code Dev Container for Test Explorer integration ([22b997a](https://github.com/Disane87/spoolman-homeassistant/commit/22b997a080541af3cd06ae1bf53e7fb313320933))
* **i18n:** add Swedish translation ([#882](https://github.com/Disane87/spoolman-homeassistant/issues/882)) ([8e7676f](https://github.com/Disane87/spoolman-homeassistant/commit/8e7676fa85a8f236e68236b4c7f2313e0cf8e59a))
* **phase 4.4-4.5:** translations + per-module strict typing ([d63594b](https://github.com/Disane87/spoolman-homeassistant/commit/d63594bf5e0e57db721d5767fa5975a94e209e9e))
* **phase 4:** platinum compliance — first_refresh, parallel_updates, diagnostics, options reload, manifest, quality_scale.yaml ([6aae130](https://github.com/Disane87/spoolman-homeassistant/commit/6aae1305087775c8d27bf203914faeeb56bfea57))
* **phase 5:** platinum badge in README, ruff scope to integration paths ([26f3827](https://github.com/Disane87/spoolman-homeassistant/commit/26f3827b4d907dbf502a792d8423ace1dc0feefa))
* **platinum:** migrate to ConfigEntry.runtime_data (typed SpoolmanRuntimeData) ([7c5564e](https://github.com/Disane87/spoolman-homeassistant/commit/7c5564eb6b8e4a1e7f2792e9cade5af6068da46b))
* **platinum:** mypy --strict clean across the entire integration (28 files) ([112cabb](https://github.com/Disane87/spoolman-homeassistant/commit/112cabbde88ae5ecc0c34b3e40257db1bced2089))
* **platinum:** mypy --strict clean on the integration core ([1117e49](https://github.com/Disane87/spoolman-homeassistant/commit/1117e49f8302577eddf3e66e0a1031bb157da6d0))
* **platinum:** strict typing on filament_color_hex, spool_location, spool_used_percentage; remove unused base.py ([79650a7](https://github.com/Disane87/spoolman-homeassistant/commit/79650a73d1e05e18ba2bf06cb5642e7837e23df2))

### 🛠️ Fixes

* **coordinator:** satisfy mypy strict for spool_count map ([39f3696](https://github.com/Disane87/spoolman-homeassistant/commit/39f36964feb3eb2c6565f76cfc128587a418ea39))
* **image:** accept alpha-enabled RRGGBBAA multi-color hex values ([#852](https://github.com/Disane87/spoolman-homeassistant/issues/852)) ([bfa7aa5](https://github.com/Disane87/spoolman-homeassistant/commit/bfa7aa5594edc938598c99bba46cffac34fc6f69))
* **locations:** include empty Locations-page entries ([#854](https://github.com/Disane87/spoolman-homeassistant/issues/854)) ([897b0fe](https://github.com/Disane87/spoolman-homeassistant/commit/897b0fe15d0e3477e0d4bd31d33ad92a2c4e01c1)), closes [#839](https://github.com/Disane87/spoolman-homeassistant/issues/839)
* **naming:** avoid doubled spool name on HA 2026.10 for low-filament and location entities ([033bd72](https://github.com/Disane87/spoolman-homeassistant/commit/033bd72a181ab9f2219ad22c01b96495edfb0770))
* **release:** stamp manifest.json version so HA shows the real version ([c82e805](https://github.com/Disane87/spoolman-homeassistant/commit/c82e805011a3604e59c2a720f2c87851679f34aa)), closes [#854](https://github.com/Disane87/spoolman-homeassistant/issues/854)
* resolve open issues [#850](https://github.com/Disane87/spoolman-homeassistant/issues/850) [#851](https://github.com/Disane87/spoolman-homeassistant/issues/851) [#887](https://github.com/Disane87/spoolman-homeassistant/issues/887) [#888](https://github.com/Disane87/spoolman-homeassistant/issues/888) [#898](https://github.com/Disane87/spoolman-homeassistant/issues/898) [#901](https://github.com/Disane87/spoolman-homeassistant/issues/901) ([fea7006](https://github.com/Disane87/spoolman-homeassistant/commit/fea70066131be2028e66031cb7427ede9a4f3b61))
* restore scripts/, ignore .claude/ ([12ea0a0](https://github.com/Disane87/spoolman-homeassistant/commit/12ea0a04db8e0b18e4d44fde1172159f276073f3))

## [1.4.0-dev.6](https://github.com/Disane87/spoolman-homeassistant/compare/v1.4.0-dev.5...v1.4.0-dev.6) (2026-11-25)

### 🧪 Tests

* add tests for add_trailing_slash helper ([#289](https://github.com/Disane87/spoolman-homeassistant/issues/289)) ([4a4b325](https://github.com/Disane87/spoolman-homeassistant/commit/4a4b32590f7e217090381bc8abe2474eef172a19))

### 🧹 Other

* **deps:** update ruff to 0.17.6, pip, mypy >=2.1.0, pytest-cov >=7.1.0 ([918886e](https://github.com/Disane87/spoolman-homeassistant/commit/918886ef97169e037711ac045ecb83ae8c4612cb)), closes [#897](https://github.com/Disane87/spoolman-homeassistant/issues/897) [#855](https://github.com/Disane87/spoolman-homeassistant/issues/855) [#864](https://github.com/Disane87/spoolman-homeassistant/issues/864) [#862](https://github.com/Disane87/spoolman-homeassistant/issues/862)

### 🚀 Features

* **i18n:** add Swedish translation ([#882](https://github.com/Disane87/spoolman-homeassistant/issues/882)) ([8e7676f](https://github.com/Disane87/spoolman-homeassistant/commit/8e7676fa85a8f236e68236b4c7f2313e0cf8e59a))

### 🛠️ Fixes

* **image:** accept alpha-enabled RRGGBBAA multi-color hex values ([#852](https://github.com/Disane87/spoolman-homeassistant/issues/852)) ([bfa7aa5](https://github.com/Disane87/spoolman-homeassistant/commit/bfa7aa5594edc938598c99bba46cffac34fc6f69))

## [1.4.0-dev.5](https://github.com/Disane87/spoolman-homeassistant/compare/v1.4.0-dev.4...v1.4.0-dev.5) (2026-11-25)

### 📔 Docs

* add Subthiel sponsor branding to README ([03191fa](https://github.com/Disane87/spoolman-homeassistant/commit/03191fa8bc07814e8c183bb25f7ad75501656744))
* rephrase Subthiel note in English, drop product references ([35814e5](https://github.com/Disane87/spoolman-homeassistant/commit/35814e52661d0a486f591f0b6bea1df3addd8ad0))

### 🦊 CI/CD

* pin Python back to 3.14 (no Pillow wheel for 3.15 yet) ([234e55c](https://github.com/Disane87/spoolman-homeassistant/commit/234e55cf8d96608cbade053b28eb29c663230b63))

### 🧹 Other

* **deps:** update actions/checkout action to v7 ([f7a8202](https://github.com/Disane87/spoolman-homeassistant/commit/f7a82026603db24e328949be1dea9d891fe53521))
* **deps:** update actions/setup-node action to v7 ([ffa1f7f](https://github.com/Disane87/spoolman-homeassistant/commit/ffa1f7f5c5a0bd613a58c42b500b7a8b4105f741))
* **deps:** update actions/setup-python action to v6.3.0 ([3a8afb6](https://github.com/Disane87/spoolman-homeassistant/commit/3a8afb6936bc1f0ebfadfdf7160d60452a1f2d9e))
* **deps:** update actions/setup-python action to v7 ([81261f7](https://github.com/Disane87/spoolman-homeassistant/commit/81261f7ed68446d872c560401417d5a245366221))
* **deps:** update actions/setup-python action to v7.1.0 ([a1fd2a5](https://github.com/Disane87/spoolman-homeassistant/commit/a1fd2a517a5433873f071eb14a997ac386364b00))
* **deps:** update actions/stale action to v11 ([998e62f](https://github.com/Disane87/spoolman-homeassistant/commit/998e62fe7f3ef647e68d6ec27c23c06e0eaeeb95))
* **deps:** update actions/upload-artifact action to v7 ([caf2ade](https://github.com/Disane87/spoolman-homeassistant/commit/caf2ade49d5b3841902b938ea886d5d76cd3a568))
* **deps:** update dependency colorlog to v6.12.0 ([a0112f1](https://github.com/Disane87/spoolman-homeassistant/commit/a0112f1c96d689e46018f8c71567b8c7aa75cf3d))
* **deps:** update dependency node to v26 ([602097d](https://github.com/Disane87/spoolman-homeassistant/commit/602097df8ac73c2dc107e406ff6a535cb594fa08))
* **deps:** update dependency pytest-homeassistant-custom-component to v0.13.339 ([03d3284](https://github.com/Disane87/spoolman-homeassistant/commit/03d328438c8bd4deddfebcc835209a0bd769ee92))
* **deps:** update dependency pytest-homeassistant-custom-component to v0.13.340 ([7e399d3](https://github.com/Disane87/spoolman-homeassistant/commit/7e399d38f6c1dd05d3339de31fd9762922d64fd5))
* **deps:** update dependency python to 3.15 ([8060fbc](https://github.com/Disane87/spoolman-homeassistant/commit/8060fbc2eb7a896a27813ce109902bb7763016ca))
* **deps:** update dependency ruff to v0.15.16 ([b24004d](https://github.com/Disane87/spoolman-homeassistant/commit/b24004de870a6fe6cd6a00987498b4a120f9fdb7))
* **deps:** update dependency ruff to v0.15.17 ([b77a13b](https://github.com/Disane87/spoolman-homeassistant/commit/b77a13b01b4427a174dbd84e6e5ad53c53e45af4))
* **deps:** update dependency ruff to v0.15.18 ([fc365ac](https://github.com/Disane87/spoolman-homeassistant/commit/fc365acbde69fba0a0fe40513a6bdfd059aa7424))
* **deps:** update dependency ruff to v0.15.19 ([81c113d](https://github.com/Disane87/spoolman-homeassistant/commit/81c113d4a77d964490a5da6764d3b3dc9b403741))
* **deps:** update dependency ruff to v0.15.20 ([6404e6d](https://github.com/Disane87/spoolman-homeassistant/commit/6404e6de6e50bcfa5247615fa284406836f402c6))
* **deps:** update dependency ruff to v0.15.21 ([db8bb03](https://github.com/Disane87/spoolman-homeassistant/commit/db8bb03cbd1dfe05c42e68aee1d1a503adf6e5b5))
* **deps:** update dependency ruff to v0.16.0 ([343d6ae](https://github.com/Disane87/spoolman-homeassistant/commit/343d6ae9a103e07b1d09fab5cbda47f41f649c71))
* **deps:** update dependency ruff to v0.16.1 ([ac08b8f](https://github.com/Disane87/spoolman-homeassistant/commit/ac08b8fa80dfc309d120ea38d7ec55c12e84c7fd))
* **deps:** update dependency ruff to v0.16.10 ([284c48b](https://github.com/Disane87/spoolman-homeassistant/commit/284c48bd8607dca65460835d8bd3a1c467be6459))
* **deps:** update dependency ruff to v0.16.2 ([fa9a0fb](https://github.com/Disane87/spoolman-homeassistant/commit/fa9a0fb32a4abab3cfc946ae813dd08ce2219cbd))
* **deps:** update dependency ruff to v0.16.7 ([23cc3a7](https://github.com/Disane87/spoolman-homeassistant/commit/23cc3a713ed7f986bfc1ade48b3955a0cbf498a0))
* **deps:** update dependency ruff to v0.16.8 ([e3057ed](https://github.com/Disane87/spoolman-homeassistant/commit/e3057ed9668058618d4d8e0b549399a4885a894a))
* **deps:** update dependency ruff to v0.16.9 ([f91341a](https://github.com/Disane87/spoolman-homeassistant/commit/f91341abb0c0f394a27f932421235435a1a15dad))
* **deps:** update dependency ruff to v0.17.0 ([ea66fa9](https://github.com/Disane87/spoolman-homeassistant/commit/ea66fa9c1565fa73a94d689c6502e0a9facb4ba2))
* **deps:** update python docker tag to v3.15 ([1520201](https://github.com/Disane87/spoolman-homeassistant/commit/15202015e6b83cc395da56b2509f7bea97696ff4))

### 🛠️ Fixes

* **coordinator:** satisfy mypy strict for spool_count map ([39f3696](https://github.com/Disane87/spoolman-homeassistant/commit/39f36964feb3eb2c6565f76cfc128587a418ea39))
* resolve open issues [#850](https://github.com/Disane87/spoolman-homeassistant/issues/850) [#851](https://github.com/Disane87/spoolman-homeassistant/issues/851) [#887](https://github.com/Disane87/spoolman-homeassistant/issues/887) [#888](https://github.com/Disane87/spoolman-homeassistant/issues/888) [#898](https://github.com/Disane87/spoolman-homeassistant/issues/898) [#901](https://github.com/Disane87/spoolman-homeassistant/issues/901) ([fea7006](https://github.com/Disane87/spoolman-homeassistant/commit/fea70066131be2028e66031cb7427ede9a4f3b61))

## [1.4.0-dev.4](https://github.com/Disane87/spoolman-homeassistant/compare/v1.4.0-dev.3...v1.4.0-dev.4) (2026-06-02)

### 🛠️ Fixes

* **release:** stamp manifest.json version so HA shows the real version ([c82e805](https://github.com/Disane87/spoolman-homeassistant/commit/c82e805011a3604e59c2a720f2c87851679f34aa)), closes [#854](https://github.com/Disane87/spoolman-homeassistant/issues/854)

## [1.4.0-dev.3](https://github.com/Disane87/spoolman-homeassistant/compare/v1.4.0-dev.2...v1.4.0-dev.3) (2026-06-02)

### 📔 Docs

* add platinum refactor implementation plan ([938e6e6](https://github.com/Disane87/spoolman-homeassistant/commit/938e6e66b2d76d5e62f971d92ef0b4bc41b472f6))
* **readme:** deprecate built-in Klipper integration ([8415179](https://github.com/Disane87/spoolman-homeassistant/commit/841517988067ed610f266c9bc36cb3873c3dfada)), closes [#100](https://github.com/Disane87/spoolman-homeassistant/issues/100) [#105](https://github.com/Disane87/spoolman-homeassistant/issues/105) [#312](https://github.com/Disane87/spoolman-homeassistant/issues/312)

### 🚀 Features

* **devx:** non-root vscode user for Dev Container ([d777365](https://github.com/Disane87/spoolman-homeassistant/commit/d7773652c6574be00068593819a78ba7c9cb2ed5))
* **devx:** VS Code Dev Container for Test Explorer integration ([22b997a](https://github.com/Disane87/spoolman-homeassistant/commit/22b997a080541af3cd06ae1bf53e7fb313320933))
* **phase 4.4-4.5:** translations + per-module strict typing ([d63594b](https://github.com/Disane87/spoolman-homeassistant/commit/d63594bf5e0e57db721d5767fa5975a94e209e9e))
* **phase 4:** platinum compliance — first_refresh, parallel_updates, diagnostics, options reload, manifest, quality_scale.yaml ([6aae130](https://github.com/Disane87/spoolman-homeassistant/commit/6aae1305087775c8d27bf203914faeeb56bfea57))
* **phase 5:** platinum badge in README, ruff scope to integration paths ([26f3827](https://github.com/Disane87/spoolman-homeassistant/commit/26f3827b4d907dbf502a792d8423ace1dc0feefa))
* **platinum:** migrate to ConfigEntry.runtime_data (typed SpoolmanRuntimeData) ([7c5564e](https://github.com/Disane87/spoolman-homeassistant/commit/7c5564eb6b8e4a1e7f2792e9cade5af6068da46b))
* **platinum:** mypy --strict clean across the entire integration (28 files) ([112cabb](https://github.com/Disane87/spoolman-homeassistant/commit/112cabbde88ae5ecc0c34b3e40257db1bced2089))
* **platinum:** mypy --strict clean on the integration core ([1117e49](https://github.com/Disane87/spoolman-homeassistant/commit/1117e49f8302577eddf3e66e0a1031bb157da6d0))
* **platinum:** strict typing on filament_color_hex, spool_location, spool_used_percentage; remove unused base.py ([79650a7](https://github.com/Disane87/spoolman-homeassistant/commit/79650a73d1e05e18ba2bf06cb5642e7837e23df2))

### 🛠️ Fixes

* **locations:** include empty Locations-page entries ([#854](https://github.com/Disane87/spoolman-homeassistant/issues/854)) ([897b0fe](https://github.com/Disane87/spoolman-homeassistant/commit/897b0fe15d0e3477e0d4bd31d33ad92a2c4e01c1)), closes [#839](https://github.com/Disane87/spoolman-homeassistant/issues/839)
* restore scripts/, ignore .claude/ ([12ea0a0](https://github.com/Disane87/spoolman-homeassistant/commit/12ea0a04db8e0b18e4d44fde1172159f276073f3))

## [1.4.0](https://github.com/Disane87/spoolman-homeassistant/compare/v1.3.0...v1.4.0) (2026-05-10)

### 📔 Docs

* add related Spoolman ecosystem projects section ([f96b14a](https://github.com/Disane87/spoolman-homeassistant/commit/f96b14af330040c39bbe426e666a5e169a16ed7e))

### 🚀 Features

* **sensors:** expose Spoolman extra-field metadata on HA sensors ([12a4dec](https://github.com/Disane87/spoolman-homeassistant/commit/12a4dec7e2a1073848a7cf8bf871045f026b198c)), closes [#837](https://github.com/Disane87/spoolman-homeassistant/issues/837)

### 🛠️ Fixes

* always set klipper_active_spool on spools ([5576017](https://github.com/Disane87/spoolman-homeassistant/commit/5576017147a8fde8a2ab76db5f0acd225ddd790c))
* dynamically add new spools and expose empty Spoolman locations ([5db99d1](https://github.com/Disane87/spoolman-homeassistant/commit/5db99d1c7fffeb42b7c27c57b9afd0851cf797b2)), closes [#327](https://github.com/Disane87/spoolman-homeassistant/issues/327) [#327](https://github.com/Disane87/spoolman-homeassistant/issues/327) [#835](https://github.com/Disane87/spoolman-homeassistant/issues/835)
* **sensor:** resolve unawaited coroutine and duplicate entity ID errors ([ab3f582](https://github.com/Disane87/spoolman-homeassistant/commit/ab3f582ac9e1f8ec98613a2735432ceb5e593855))

## [1.4.0-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v1.4.0-dev.1...v1.4.0-dev.2) (2026-05-10)

### 🛠️ Fixes

* dynamically add new spools and expose empty Spoolman locations ([5db99d1](https://github.com/Disane87/spoolman-homeassistant/commit/5db99d1c7fffeb42b7c27c57b9afd0851cf797b2)), closes [#327](https://github.com/Disane87/spoolman-homeassistant/issues/327) [#327](https://github.com/Disane87/spoolman-homeassistant/issues/327) [#835](https://github.com/Disane87/spoolman-homeassistant/issues/835)

## [1.4.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v1.3.1-dev.2...v1.4.0-dev.1) (2026-05-10)

### 🚀 Features

* **sensors:** expose Spoolman extra-field metadata on HA sensors ([12a4dec](https://github.com/Disane87/spoolman-homeassistant/commit/12a4dec7e2a1073848a7cf8bf871045f026b198c)), closes [#837](https://github.com/Disane87/spoolman-homeassistant/issues/837)

## [1.3.1-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v1.3.1-dev.1...v1.3.1-dev.2) (2026-05-10)

### 📔 Docs

* add related Spoolman ecosystem projects section ([f96b14a](https://github.com/Disane87/spoolman-homeassistant/commit/f96b14af330040c39bbe426e666a5e169a16ed7e))

### 🛠️ Fixes

* always set klipper_active_spool on spools ([5576017](https://github.com/Disane87/spoolman-homeassistant/commit/5576017147a8fde8a2ab76db5f0acd225ddd790c))

## [1.3.1-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v1.3.0...v1.3.1-dev.1) (2026-02-18)

### 🛠️ Fixes

* **sensor:** resolve unawaited coroutine and duplicate entity ID errors ([ab3f582](https://github.com/Disane87/spoolman-homeassistant/commit/ab3f582ac9e1f8ec98613a2735432ceb5e593855))

## [1.3.0](https://github.com/Disane87/spoolman-homeassistant/compare/v1.2.1...v1.3.0) (2025-12-29)

### 🚀 Features

* add automated draft PR workflow for dev to main merges ([7bcbf2f](https://github.com/Disane87/spoolman-homeassistant/commit/7bcbf2fc66b2c69a3555109c957d8845812d8e55))
* add dynamic extra field sensors ([fec33fd](https://github.com/Disane87/spoolman-homeassistant/commit/fec33fda8f16a4a5fa4e267b234cc3d7fe3e62bb)), closes [#297](https://github.com/Disane87/spoolman-homeassistant/issues/297)

### 🛠️ Fixes

* correct parameter names in welcome workflow ([bef9b09](https://github.com/Disane87/spoolman-homeassistant/commit/bef9b0971b8d937a974f548c76255a1f9823ed0d))
* remove orphaned spool devices when deleted from Spoolman ([444f2cf](https://github.com/Disane87/spoolman-homeassistant/commit/444f2cf45ba9fb9864b7ef8dbac852ac51e58e57)), closes [#292](https://github.com/Disane87/spoolman-homeassistant/issues/292)
* update ruff configuration to new lint.* syntax ([505ec46](https://github.com/Disane87/spoolman-homeassistant/commit/505ec469f32e1797c6cdce0ec97abf108713981d))

## [1.3.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v1.2.0...v1.3.0-dev.1) (2025-12-29)

### 🚀 Features

* add automated draft PR workflow for dev to main merges ([7bcbf2f](https://github.com/Disane87/spoolman-homeassistant/commit/7bcbf2fc66b2c69a3555109c957d8845812d8e55))
* add dynamic extra field sensors ([fec33fd](https://github.com/Disane87/spoolman-homeassistant/commit/fec33fda8f16a4a5fa4e267b234cc3d7fe3e62bb)), closes [#297](https://github.com/Disane87/spoolman-homeassistant/issues/297)

### 🛠️ Fixes

* correct parameter names in welcome workflow ([bef9b09](https://github.com/Disane87/spoolman-homeassistant/commit/bef9b0971b8d937a974f548c76255a1f9823ed0d))
* fix config entry with HA 2025.12 ([9cd0073](https://github.com/Disane87/spoolman-homeassistant/commit/9cd007339fc0356f809c29ddb2a65bd77a589c06))
* remove orphaned spool devices when deleted from Spoolman ([444f2cf](https://github.com/Disane87/spoolman-homeassistant/commit/444f2cf45ba9fb9864b7ef8dbac852ac51e58e57)), closes [#292](https://github.com/Disane87/spoolman-homeassistant/issues/292)
* update ruff configuration to new lint.* syntax ([505ec46](https://github.com/Disane87/spoolman-homeassistant/commit/505ec469f32e1797c6cdce0ec97abf108713981d))

## [1.2.1](https://github.com/Disane87/spoolman-homeassistant/compare/v1.2.0...v1.2.1) (2025-12-08)

### 🛠️ Fixes

* fix config entry with HA 2025.12 ([9cd0073](https://github.com/Disane87/spoolman-homeassistant/commit/9cd007339fc0356f809c29ddb2a65bd77a589c06))


## [1.2.0](https://github.com/Disane87/spoolman-homeassistant/compare/v1.1.0...v1.2.0) (2025-11-27)

### ⚠ BREAKING CHANGES

* Device structure improved - each spool is now its own device

See README for more information about this.

- Split all 27 sensor classes into individual files for better maintainability
- Fixed device identifier from 2-tuple to 3-tuple format (DOMAIN, URL, ID)
  to ensure all sensors belong to the same device
- Added color visualization to FilamentColorHex sensor with entity_picture
- Improved code organization following Python best practices
- All sensors now properly grouped under their parent spool device

Technical changes:
- Refactored sensors/__init__.py to import from individual files
- Created dedicated files for each sensor class (27 files total)
- Updated DeviceInfo identifiers across all sensors:
  * Before: (DOMAIN, f"spool_{id}")
  * After: (DOMAIN, self.config[CONF_URL], f"spool_{id}")
- Enhanced FilamentColorHex with PIL image generation support
- Added base sensor class for shared functionality

This ensures proper device grouping in Home Assistant UI and resolves
issues where sensors created separate devices instead of grouping together.

### ♻️ Refactor

* split sensors into individual files and fix device registration ([#71](https://github.com/Disane87/spoolman-homeassistant/issues/71)) ([03015b2](https://github.com/Disane87/spoolman-homeassistant/commit/03015b227cd1e39c609be8ec54fb7d376db03ae2))

### 📔 Docs

* add flow rate automation examples ([b9edfda](https://github.com/Disane87/spoolman-homeassistant/commit/b9edfda34794b1806c54745d93d38b1561de9d06))
* document the `spoolman.use_spool_filament` service ([e6c4b13](https://github.com/Disane87/spoolman-homeassistant/commit/e6c4b13fe2b4fea8f1e1500f0c380d3534eba18e))
* enhance module docstring with more detail ([35dd4b4](https://github.com/Disane87/spoolman-homeassistant/commit/35dd4b4431eabfc923375d29b74ca7a858ce1bfa))
* improve binary sensor docstring ([fd2e8ef](https://github.com/Disane87/spoolman-homeassistant/commit/fd2e8efe14d6eddf5b1e1429edae6010839f0c0d))
* improve icon property documentation ([76ad704](https://github.com/Disane87/spoolman-homeassistant/commit/76ad704c4500c2299e2d4cbc96fdaf82a21951a9))
* update README and add filament-auto-entities image ([6f5d492](https://github.com/Disane87/spoolman-homeassistant/commit/6f5d49247878f7584618a623b662a46de6f52e0e))

### 🚀 Features

* add commit authors and new contributor highlighting to changelog ([a836b0f](https://github.com/Disane87/spoolman-homeassistant/commit/a836b0fe746099f08d8bb8c7753b32d270e5e280))
* add contributors section to README and implement automated update workflow ([c77b902](https://github.com/Disane87/spoolman-homeassistant/commit/c77b902fe0fcd4c87588de3ddd3abeff06e75a2e))
* add low filament binary sensor and update README with usage examples ([18af4a2](https://github.com/Disane87/spoolman-homeassistant/commit/18af4a2d72e558e997cee9d7e7be5fd4baa4a66c))
* auto-cleanup old location devices on upgrade ([566692b](https://github.com/Disane87/spoolman-homeassistant/commit/566692beaacfd9a704682d4d7ff94cc471cfdb7b))
* **sensor:** add estimated run out prediction sensor ([5a84fb7](https://github.com/Disane87/spoolman-homeassistant/commit/5a84fb7d25c19eae1e107e227f1dcb94e330d48f)), closes [#36](https://github.com/Disane87/spoolman-homeassistant/issues/36)
* **sensor:** add flow rate tracking and improve entity management ([7a41302](https://github.com/Disane87/spoolman-homeassistant/commit/7a41302f6978c5e1e0cd7814c722dd56049d643e)), closes [#35](https://github.com/Disane87/spoolman-homeassistant/issues/35) [#141](https://github.com/Disane87/spoolman-homeassistant/issues/141)
* **sensor:** add Spool Flow Rate sensor and integrate into setup ([e6f6636](https://github.com/Disane87/spoolman-homeassistant/commit/e6f66361962b63fbad06f99d14d9015d493ef8a2)), closes [#35](https://github.com/Disane87/spoolman-homeassistant/issues/35)

### 🛠️ Fixes

* clone commit object to avoid immutability error ([99168ff](https://github.com/Disane87/spoolman-homeassistant/commit/99168ff0c4dc83fd724ca234b2e7b86f16e479ea))
* clone commit object to avoid immutability errors in semantic release ([3b1e6d4](https://github.com/Disane87/spoolman-homeassistant/commit/3b1e6d46df05d1e1ff578e39fad8be819eb60f4e))
* correct formatting and alignment in .ruff.toml configuration ([97f58db](https://github.com/Disane87/spoolman-homeassistant/commit/97f58db6f03b4ce2f92ace1269ecdcbfffed47d5))
* fix config entry with HA 2025.12 ([9cd0073](https://github.com/Disane87/spoolman-homeassistant/commit/9cd007339fc0356f809c29ddb2a65bd77a589c06))
* improve changelog format with proper username links and emoji sections ([a8933ca](https://github.com/Disane87/spoolman-homeassistant/commit/a8933ca22a5eca692314ba0f17fcb6fccdcedd62))
* remove transform function to fix changelog grouping ([775ef0f](https://github.com/Disane87/spoolman-homeassistant/commit/775ef0fa7c18ab278474e9f459a1bd1381eab336))
* resolve IndexError on auto-update and add immediate refresh after service calls ([de0f831](https://github.com/Disane87/spoolman-homeassistant/commit/de0f831221132473478cdf01e61a58ede2cf2924)), closes [#198](https://github.com/Disane87/spoolman-homeassistant/issues/198) [#125](https://github.com/Disane87/spoolman-homeassistant/issues/125)
* restore linkCompare and linkReferences for proper changelog formatting ([3a7997b](https://github.com/Disane87/spoolman-homeassistant/commit/3a7997b9687f2868db58efa84c1994002ea78ffe))
* **sensor:** prevent IndexError and improve coordinator refresh behavior ([a079ae0](https://github.com/Disane87/spoolman-homeassistant/commit/a079ae0ff39afd57df557c350bf8bfdf5bce409d)), closes [#198](https://github.com/Disane87/spoolman-homeassistant/issues/198) [#125](https://github.com/Disane87/spoolman-homeassistant/issues/125) [#203](https://github.com/Disane87/spoolman-homeassistant/issues/203) [#141](https://github.com/Disane87/spoolman-homeassistant/issues/141)
* simplify changelog template to use defaults for proper formatting ([b941bef](https://github.com/Disane87/spoolman-homeassistant/commit/b941bef9da17b14c0ec8d440b28f6dd36817794b))
* update README and binary sensor docstring for clarity ([576a2a8](https://github.com/Disane87/spoolman-homeassistant/commit/576a2a8f40572e97a99934e84e1944429b14bde6))
* use committerLogin instead of author name for GitHub usernames ([aa9654c](https://github.com/Disane87/spoolman-homeassistant/commit/aa9654c173e2dc95cd1fc3481df0e1666ecc6c58))

## [2.0.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v1.1.0-dev.4...v2.0.0-dev.1) (2025-11-26)

### ⚠ BREAKING CHANGES

* Device structure improved - each spool is now its own device

See README for more information about this.

- Split all 27 sensor classes into individual files for better maintainability
- Fixed device identifier from 2-tuple to 3-tuple format (DOMAIN, URL, ID)
  to ensure all sensors belong to the same device
- Added color visualization to FilamentColorHex sensor with entity_picture
- Improved code organization following Python best practices
- All sensors now properly grouped under their parent spool device

Technical changes:
- Refactored sensors/__init__.py to import from individual files
- Created dedicated files for each sensor class (27 files total)
- Updated DeviceInfo identifiers across all sensors:
  * Before: (DOMAIN, f"spool_{id}")
  * After: (DOMAIN, self.config[CONF_URL], f"spool_{id}")
- Enhanced FilamentColorHex with PIL image generation support
- Added base sensor class for shared functionality

This ensures proper device grouping in Home Assistant UI and resolves
issues where sensors created separate devices instead of grouping together.

### 🛠️ Fixes

* correct formatting and alignment in .ruff.toml configuration ([97f58db](https://github.com/Disane87/spoolman-homeassistant/commit/97f58db6f03b4ce2f92ace1269ecdcbfffed47d5))

### :scissors: Refactor

* split sensors into individual files and fix device registration ([#71](https://github.com/Disane87/spoolman-homeassistant/issues/71)) ([03015b2](https://github.com/Disane87/spoolman-homeassistant/commit/03015b227cd1e39c609be8ec54fb7d376db03ae2))

## [1.1.0-dev.4](https://github.com/Disane87/spoolman-homeassistant/compare/v1.1.0-dev.3...v1.1.0-dev.4) (2025-11-26)

### 🚀 Features

* **sensor:** add estimated run out prediction sensor ([5a84fb7](https://github.com/Disane87/spoolman-homeassistant/commit/5a84fb7d25c19eae1e107e227f1dcb94e330d48f)), closes [#36](https://github.com/Disane87/spoolman-homeassistant/issues/36)
* **sensor:** add flow rate tracking and improve entity management ([7a41302](https://github.com/Disane87/spoolman-homeassistant/commit/7a41302f6978c5e1e0cd7814c722dd56049d643e)), closes [#35](https://github.com/Disane87/spoolman-homeassistant/issues/35) [#141](https://github.com/Disane87/spoolman-homeassistant/issues/141)

## [1.1.0-dev.3](https://github.com/Disane87/spoolman-homeassistant/compare/v1.1.0-dev.2...v1.1.0-dev.3) (2025-11-26)

### 🚀 Features

* **sensor:** add Spool Flow Rate sensor and integrate into setup ([e6f6636](https://github.com/Disane87/spoolman-homeassistant/commit/e6f66361962b63fbad06f99d14d9015d493ef8a2)), closes [#35](https://github.com/Disane87/spoolman-homeassistant/issues/35)

## [1.1.0-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v1.1.0-dev.1...v1.1.0-dev.2) (2025-11-26)

### 🛠️ Fixes

* **sensor:** prevent IndexError and improve coordinator refresh behavior ([a079ae0](https://github.com/Disane87/spoolman-homeassistant/commit/a079ae0ff39afd57df557c350bf8bfdf5bce409d)), closes [#198](https://github.com/Disane87/spoolman-homeassistant/issues/198) [#125](https://github.com/Disane87/spoolman-homeassistant/issues/125) [#203](https://github.com/Disane87/spoolman-homeassistant/issues/203) [#141](https://github.com/Disane87/spoolman-homeassistant/issues/141)

## [1.1.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v1.0.0...v1.1.0-dev.1) (2025-11-26)

### 🛠️ Fixes

* resolve IndexError on auto-update and add immediate refresh after service calls ([de0f831](https://github.com/Disane87/spoolman-homeassistant/commit/de0f831221132473478cdf01e61a58ede2cf2924)), closes [#198](https://github.com/Disane87/spoolman-homeassistant/issues/198) [#125](https://github.com/Disane87/spoolman-homeassistant/issues/125)
* **api:** remove timeout parameter to match existing API patterns ([b3e0015](https://github.com/Disane87/spoolman-homeassistant/commit/b3e001585b17745da93a9a0f81de82fbf7ccdafb))
* **sensor:** update spool entity data access for new coordinator structure ([f26a202](https://github.com/Disane87/spoolman-homeassistant/commit/f26a202ddd6a3edd4aa7ff02069d260ed9a1e8a6))

### 📔 Docs

* document the `spoolman.use_spool_filament` service ([e6c4b13](https://github.com/Disane87/spoolman-homeassistant/commit/e6c4b13fe2b4fea8f1e1500f0c380d3534eba18e))
* document the `spoolman.use_spool_filament` service ([1401cf0](https://github.com/Disane87/spoolman-homeassistant/commit/1401cf0a5986b830a4e92a11d37ae7a7058a4186)), closes [#261](https://github.com/Disane87/spoolman-homeassistant/issues/261)
* document the `spoolman.use_spool_filament` service ([45821e3](https://github.com/Disane87/spoolman-homeassistant/commit/45821e371d41b152ed3a2fbc4312cf3d81423c51))


## [1.1.0](https://github.com/Disane87/spoolman-homeassistant/compare/v1.0.0...v1.1.0) (2025-11-26)

### 📔 Docs

* document the `spoolman.use_spool_filament` service ([1401cf0](https://github.com/Disane87/spoolman-homeassistant/commit/1401cf0a5986b830a4e92a11d37ae7a7058a4186)), closes [#261](https://github.com/Disane87/spoolman-homeassistant/issues/261)
* document the `spoolman.use_spool_filament` service ([45821e3](https://github.com/Disane87/spoolman-homeassistant/commit/45821e371d41b152ed3a2fbc4312cf3d81423c51))

### 🛠️ Fixes

* **api:** remove timeout parameter to match existing API patterns ([b3e0015](https://github.com/Disane87/spoolman-homeassistant/commit/b3e001585b17745da93a9a0f81de82fbf7ccdafb))
* **sensor:** update spool entity data access for new coordinator structure ([f26a202](https://github.com/Disane87/spoolman-homeassistant/commit/f26a202ddd6a3edd4aa7ff02069d260ed9a1e8a6))


### 🚀 Features

* **api:** add get_filaments method to SpoolmanAPI ([e162c1a](https://github.com/Disane87/spoolman-homeassistant/commit/e162c1a340c2a1a29d2ba2f5569c2f05694521e8))
* **coordinator:** add filament data processing and aggregation ([758c608](https://github.com/Disane87/spoolman-homeassistant/commit/758c60810408341e8dbdd617b52f9d648ae22aa5))
* **sensor:** add Filament sensor class and image generation ([1b6fd6e](https://github.com/Disane87/spoolman-homeassistant/commit/1b6fd6ec5307a7a35c701ac04f2e3b37a9636f6c))
* **sensor:** integrate filament entities in async_setup_entry ([d1ad539](https://github.com/Disane87/spoolman-homeassistant/commit/d1ad5394948343eb6d078f303877c5f3c6899d53))

## [1.0.0-dev.3](https://github.com/Disane87/spoolman-homeassistant/compare/v1.0.0-dev.2...v1.0.0-dev.3) (2025-11-26)

### 🛠️ Fixes

* **api:** remove timeout parameter to match existing API patterns ([b3e0015](https://github.com/Disane87/spoolman-homeassistant/commit/b3e001585b17745da93a9a0f81de82fbf7ccdafb))
* **sensor:** update spool entity data access for new coordinator structure ([f26a202](https://github.com/Disane87/spoolman-homeassistant/commit/f26a202ddd6a3edd4aa7ff02069d260ed9a1e8a6))

### 🚀 Features

* **api:** add get_filaments method to SpoolmanAPI ([e162c1a](https://github.com/Disane87/spoolman-homeassistant/commit/e162c1a340c2a1a29d2ba2f5569c2f05694521e8))
* **coordinator:** add filament data processing and aggregation ([758c608](https://github.com/Disane87/spoolman-homeassistant/commit/758c60810408341e8dbdd617b52f9d648ae22aa5))
* **sensor:** add Filament sensor class and image generation ([1b6fd6e](https://github.com/Disane87/spoolman-homeassistant/commit/1b6fd6ec5307a7a35c701ac04f2e3b37a9636f6c))
* **sensor:** integrate filament entities in async_setup_entry ([d1ad539](https://github.com/Disane87/spoolman-homeassistant/commit/d1ad5394948343eb6d078f303877c5f3c6899d53))

## [1.0.0](https://github.com/Disane87/spoolman-homeassistant/compare/v0.7.0...v1.0.0) (2025-03-09)

### ⚠ BREAKING CHANGES

* Generation of spoolnames was fixed. It now has a preffix "spoolman_*" to avoid conflicts with other spoolnames and only tthe ID of the spool is used as a suffix. This means that the spoolname is now unique and can be used to identify the spool in the spoolman. This needs a reconfiguration of the integration and adjustsments in automation when spools are used.

### 🛠️ Fixes

* Added paragraph about naming of the entity ids in the README ([0b9fc06](https://github.com/Disane87/spoolman-homeassistant/commit/0b9fc0637f74de9af022350ba7a700c6d46de38a)), closes [#170](https://github.com/Disane87/spoolman-homeassistant/issues/170)
* Iimproved logging for missing attributes ([dc05936](https://github.com/Disane87/spoolman-homeassistant/commit/dc0593651606d55081555553faa9b39b99e02d1e)), closes [#192](https://github.com/Disane87/spoolman-homeassistant/issues/192) [#170](https://github.com/Disane87/spoolman-homeassistant/issues/170)
* improve error handling in SpoolManCoordinator for API calls ([efeebea](https://github.com/Disane87/spoolman-homeassistant/commit/efeebeaa823046d013ca44b7b5c6f701e38557de)), closes [#177](https://github.com/Disane87/spoolman-homeassistant/issues/177)

### 🚀 Features

* Adds ability to change extra fields in spoolman ([007fda0](https://github.com/Disane87/spoolman-homeassistant/commit/007fda0ab38327ea1c8875cc2bbb63867cff4ae7))

## [1.0.0-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v1.0.0-dev.1...v1.0.0-dev.2) (2025-03-09)

### 🛠️ Fixes

* Added paragraph about naming of the entity ids in the README ([0b9fc06](https://github.com/Disane87/spoolman-homeassistant/commit/0b9fc0637f74de9af022350ba7a700c6d46de38a)), closes [#170](https://github.com/Disane87/spoolman-homeassistant/issues/170)

## [1.0.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.8.0-dev.1...v1.0.0-dev.1) (2025-03-09)

### ⚠ BREAKING CHANGES

* Generation of spoolnames was fixed. It now has a preffix "spoolman_*" to avoid conflicts with other spoolnames and only tthe ID of the spool is used as a suffix. This means that the spoolname is now unique and can be used to identify the spool in the spoolman. This needs a reconfiguration of the integration and adjustsments in automation when spools are used.

### 🛠️ Fixes

* Iimproved logging for missing attributes ([dc05936](https://github.com/Disane87/spoolman-homeassistant/commit/dc0593651606d55081555553faa9b39b99e02d1e)), closes [#192](https://github.com/Disane87/spoolman-homeassistant/issues/192) [#170](https://github.com/Disane87/spoolman-homeassistant/issues/170)

## [0.8.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.7.0...v0.8.0-dev.1) (2025-03-05)

### 🚀 Features

* Adds ability to change extra fields in spoolman ([007fda0](https://github.com/Disane87/spoolman-homeassistant/commit/007fda0ab38327ea1c8875cc2bbb63867cff4ae7))

### 🛠️ Fixes

* improve error handling in SpoolManCoordinator for API calls ([efeebea](https://github.com/Disane87/spoolman-homeassistant/commit/efeebeaa823046d013ca44b7b5c6f701e38557de)), closes [#177](https://github.com/Disane87/spoolman-homeassistant/issues/177)

## [0.7.0-dev.3](https://github.com/Disane87/spoolman-homeassistant/compare/v0.7.0-dev.2...v0.7.0-dev.3) (2025-01-13)

### 🛠️ Fixes

* improve error handling in SpoolManCoordinator for API calls ([efeebea](https://github.com/Disane87/spoolman-homeassistant/commit/efeebeaa823046d013ca44b7b5c6f701e38557de)), closes [#177](https://github.com/Disane87/spoolman-homeassistant/issues/177)

## [0.7.0-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.7.0-dev.1...v0.7.0-dev.2) (2024-12-16)

### 🚀 Features

* added longitudinal color ([d2f2809](https://github.com/Disane87/spoolman-homeassistant/commit/d2f28098d6ebb169a7c9a0fb1e55685cc7d305a7)), closes [#150](https://github.com/Disane87/spoolman-homeassistant/issues/150)

## [0.7.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.6.0...v0.7.0-dev.1) (2024-12-16)

### 🚀 Features

* added multicolor images for multicolor filaments ([bbd7025](https://github.com/Disane87/spoolman-homeassistant/commit/bbd7025a4f09784d741d0d94cf5604bf911df3d2)), closes [#150](https://github.com/Disane87/spoolman-homeassistant/issues/150)

## [0.6.0](https://github.com/Disane87/spoolman-homeassistant/compare/v0.5.0...v0.6.0) (2024-12-16)

### 🚀 Features

* add `use_spool_filament` service ([6602e4a](https://github.com/Disane87/spoolman-homeassistant/commit/6602e4a046a723b415c05342c391dbca16491542))

### 📔 Docs

* update example spool ID ([70e6ed8](https://github.com/Disane87/spoolman-homeassistant/commit/70e6ed8e2f7094f130bb645e59bef241a4496e98))

## [0.5.0](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.3...v0.5.0) (2024-07-02)

### 🛠️ Fixes

* added names for service.yaml ([2f9801e](https://github.com/Disane87/spoolman-homeassistant/commit/2f9801e34b8ccda20c469bd45f7baaf2929da567))
* Fix blocking of entity picture generation ([6f54177](https://github.com/Disane87/spoolman-homeassistant/commit/6f541777a3799d3b694753ec5cc3f63e3bac850b)), closes [#121](https://github.com/Disane87/spoolman-homeassistant/issues/121)
* removed periods from descriptions and names ([6b821b6](https://github.com/Disane87/spoolman-homeassistant/commit/6b821b6f9b06fc53502a20b4cca2b9c079775cc7)), closes [#119](https://github.com/Disane87/spoolman-homeassistant/issues/119)

### 🚀 Features

* service integration to change a spool in Spoolman via API ([881a76b](https://github.com/Disane87/spoolman-homeassistant/commit/881a76bf5e149a3917b3cfd1041ca01a2d1fafd9)), closes [#119](https://github.com/Disane87/spoolman-homeassistant/issues/119)

### 📔 Docs

* changed CONTRIBUTING.md ([144c4e2](https://github.com/Disane87/spoolman-homeassistant/commit/144c4e2d9f8916a8aa2bafbfffe898b048aa2ea0))

## [0.5.0-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.5.0-dev.1...v0.5.0-dev.2) (2024-07-01)

### 🛠️ Fixes

* removed periods from descriptions and names ([6b821b6](https://github.com/Disane87/spoolman-homeassistant/commit/6b821b6f9b06fc53502a20b4cca2b9c079775cc7)), closes [#119](https://github.com/Disane87/spoolman-homeassistant/issues/119)

## [0.5.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.4-dev.1...v0.5.0-dev.1) (2024-07-01)

### 🛠️ Fixes

* added names for service.yaml ([2f9801e](https://github.com/Disane87/spoolman-homeassistant/commit/2f9801e34b8ccda20c469bd45f7baaf2929da567))

### 🚀 Features

* service integration to change a spool in Spoolman via API ([881a76b](https://github.com/Disane87/spoolman-homeassistant/commit/881a76bf5e149a3917b3cfd1041ca01a2d1fafd9)), closes [#119](https://github.com/Disane87/spoolman-homeassistant/issues/119)

## [0.4.4-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.3...v0.4.4-dev.1) (2024-06-09)

### 🛠️ Fixes

* Fix blocking of entity picture generation ([6f54177](https://github.com/Disane87/spoolman-homeassistant/commit/6f541777a3799d3b694753ec5cc3f63e3bac850b)), closes [#121](https://github.com/Disane87/spoolman-homeassistant/issues/121)

### 📔 Docs

* changed CONTRIBUTING.md ([144c4e2](https://github.com/Disane87/spoolman-homeassistant/commit/144c4e2d9f8916a8aa2bafbfffe898b048aa2ea0))

## [0.4.3](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.2...v0.4.3) (2024-04-01)


### 🛠️ Fixes

* Fixes an issue when there is no active spool in klipper ([eda5f32](https://github.com/Disane87/spoolman-homeassistant/commit/eda5f329dd7708c2b2e997923acc7f966cd6504e)), closes [#105](https://github.com/Disane87/spoolman-homeassistant/issues/105)

## [0.4.2-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.2-dev.1...v0.4.2-dev.2) (2024-03-30)

### 🛠️ Fixes
* Fixes an issue when there is no active spool in klipper ([eda5f32](https://github.com/Disane87/spoolman-homeassistant/commit/eda5f329dd7708c2b2e997923acc7f966cd6504e)), closes [#105](https://github.com/Disane87/spoolman-homeassistant/issues/105)


## [0.4.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.1...v0.4.2) (2024-03-18)
### 🛠️ Fixes
* :bug: Fixes a bug where klipper url wasn't checked correctly which leads to an exception ([441e4e5](https://github.com/Disane87/spoolman-homeassistant/commit/441e4e58ec25143fe7f0b0989d61c08b5168864f)), closes [#100](https://github.com/Disane87/spoolman-homeassistant/issues/100)

## [0.4.2-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.1...v0.4.2-dev.1) (2024-03-18)


### 🛠️ Fixes

* :bug: Fixes a bug where klipper url wasn't checked correctly which leads to an exception ([441e4e5](https://github.com/Disane87/spoolman-homeassistant/commit/441e4e58ec25143fe7f0b0989d61c08b5168864f)), closes [#100](https://github.com/Disane87/spoolman-homeassistant/issues/100)

## [0.4.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.0...v0.4.1) (2024-03-08)


### 🛠️ Fixes

* Fix key access to possibly non-existent location ([7e3a016](https://github.com/Disane87/spoolman-homeassistant/commit/7e3a0166b2354c9ecf83cc1d3a3fc5d5a28dbb3b))
* Fix key access to possibly non-existent location ([0f5f810](https://github.com/Disane87/spoolman-homeassistant/commit/0f5f810749a731773ef16ad5e3ab6aa07fa7c639))


### 📔 Docs

* Update README.md ([3b696dd](https://github.com/Disane87/spoolman-homeassistant/commit/3b696dd39d55a3a72121e7f29c5a6504acf1c130))

## [0.4.1-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.4.0...v0.4.1-dev.1) (2024-03-08)


### 🛠️ Fixes

* Fix key access to possibly non-existent location ([7e3a016](https://github.com/Disane87/spoolman-homeassistant/commit/7e3a0166b2354c9ecf83cc1d3a3fc5d5a28dbb3b))


### 📔 Docs

* Update README.md ([3b696dd](https://github.com/Disane87/spoolman-homeassistant/commit/3b696dd39d55a3a72121e7f29c5a6504acf1c130))

## [0.4.0](https://github.com/Disane87/spoolman-homeassistant/compare/v0.3.1...v0.4.0) (2024-03-06)


### 🚀 Features

* :sparkles: Added an attribute `klipper_active_spool` for spools which are active in Klipper (if Klipper url is provided in the config) ([0bd66f1](https://github.com/Disane87/spoolman-homeassistant/commit/0bd66f1673a6697c65e9ce03fd0c631258d81071)), closes [#86](https://github.com/Disane87/spoolman-homeassistant/issues/86)

## [0.4.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.3.1...v0.4.0-dev.1) (2024-03-06)


### 🚀 Features

* :sparkles: Added an attribute `klipper_active_spool` for spools which are active in Klipper (if Klipper url is provided in the config) ([0bd66f1](https://github.com/Disane87/spoolman-homeassistant/commit/0bd66f1673a6697c65e9ce03fd0c631258d81071)), closes [#86](https://github.com/Disane87/spoolman-homeassistant/issues/86)

## [0.3.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.3.0...v0.3.1) (2024-03-06)


### 🛠️ Fixes

* Bugfix for broken config flow ([24b329e](https://github.com/Disane87/spoolman-homeassistant/commit/24b329e5ffa6d8077c8f7b70a85d7f7fbd7e68b7)), closes [#84](https://github.com/Disane87/spoolman-homeassistant/issues/84)
* Proper stale bot config ([c47a1a4](https://github.com/Disane87/spoolman-homeassistant/commit/c47a1a4fc066b870899d97f362dd913ebc7b57e8))

## [0.3.0-dev.5](https://github.com/Disane87/spoolman-homeassistant/compare/v0.3.0-dev.4...v0.3.0-dev.5) (2024-03-06)


### 🛠️ Fixes

* Bugfix for broken config flow ([24b329e](https://github.com/Disane87/spoolman-homeassistant/commit/24b329e5ffa6d8077c8f7b70a85d7f7fbd7e68b7)), closes [#84](https://github.com/Disane87/spoolman-homeassistant/issues/84)
* fixed errors in automation example and added badges for achived spools in card examples ([bb36191](https://github.com/Disane87/spoolman-homeassistant/commit/bb36191ea59a14312c61ba4eb4b998bd264ac09b))
* Proper stale bot config ([c47a1a4](https://github.com/Disane87/spoolman-homeassistant/commit/c47a1a4fc066b870899d97f362dd913ebc7b57e8))

## [0.3.0-dev.4](https://github.com/Disane87/spoolman-homeassistant/compare/v0.3.0-dev.3...v0.3.0-dev.4) (2024-03-05)


### 🚀 Features

* :sparkles: Configuration of Entry can be edited later (to change values like `update_interval`) ([ed201f9](https://github.com/Disane87/spoolman-homeassistant/commit/ed201f9a35ea6f4aea49fdda1e27b4ec122071e4)), closes [#82](https://github.com/Disane87/spoolman-homeassistant/issues/82)

## [0.3.0-dev.3](https://github.com/Disane87/spoolman-homeassistant/compare/v0.3.0-dev.2...v0.3.0-dev.3) (2024-03-04)


### 🛠️ Fixes

* :bug: Fixed a bug where `used_weight` is empty sometimes ([03ce8fc](https://github.com/Disane87/spoolman-homeassistant/commit/03ce8fc133713b5a5be70b5acfce02740a323b38)), closes [#77](https://github.com/Disane87/spoolman-homeassistant/issues/77)

## [0.3.0-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.3.0-dev.1...v0.3.0-dev.2) (2024-02-06)


### 🛠️ Fixes

* :bug: Refactor debug log message for filament weight calculation ([956e5ba](https://github.com/Disane87/spoolman-homeassistant/commit/956e5bac8f94de2b0f4eba73ba2b2d44ba54e37f)), closes [#77](https://github.com/Disane87/spoolman-homeassistant/issues/77)

## [0.3.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.2-dev.3...v0.3.0-dev.1) (2024-02-06)


### 🚀 Features

* :bug: Add debug logging for spool information ([df84521](https://github.com/Disane87/spoolman-homeassistant/commit/df845215c0a90bd1f12f60866de8b02d0d1c0ed3)), closes [#77](https://github.com/Disane87/spoolman-homeassistant/issues/77)

## [0.2.2-dev.3](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.2-dev.2...v0.2.2-dev.3) (2024-02-06)
## [0.2.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.1...v0.2.2) (2023-11-02)



### 🛠️ Fixes

* :bug: Refactor SpoolmanAPI and SpoolManCoordinator warnings ([b1c0cb8](https://github.com/Disane87/spoolman-homeassistant/commit/b1c0cb82487cc1a2895ee1944becfedf9c90b394)), closes [#77](https://github.com/Disane87/spoolman-homeassistant/issues/77)

## [0.2.2-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.2-dev.1...v0.2.2-dev.2) (2023-12-08)


### 🛠️ Fixes

* Better handling of null values ([aa0d763](https://github.com/Disane87/spoolman-homeassistant/commit/aa0d7636d69ccd87fe4be1feba90b4c69cc50858)), closes [#61](https://github.com/Disane87/spoolman-homeassistant/issues/61) [#58](https://github.com/Disane87/spoolman-homeassistant/issues/58)


### 📔 Docs

* added usage of entities in cards to readme ([c99262f](https://github.com/Disane87/spoolman-homeassistant/commit/c99262f452e82c8f7da0c89cf5d2385c919aaca2)), closes [#62](https://github.com/Disane87/spoolman-homeassistant/issues/62)
* :bug: fixed a bug where location from spoolman is empty ([8ce5abd](https://github.com/Disane87/spoolman-homeassistant/commit/8ce5abd6a90b77ab4f233305ae5475623c042aa0)), closes [#44](https://github.com/Disane87/spoolman-homeassistant/issues/44)
* build ci system ([b8fa3eb](https://github.com/Disane87/spoolman-homeassistant/commit/b8fa3eba855c9c6efc3c01a1f08f47b2971abe7e))
* interims commit ([33949b6](https://github.com/Disane87/spoolman-homeassistant/commit/33949b6bc0e5cb2691e3a6349bd10062528c6f7e)), closes [#44](https://github.com/Disane87/spoolman-homeassistant/issues/44) [#44](https://github.com/Disane87/spoolman-homeassistant/issues/44)


## [0.2.2-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.1...v0.2.2-dev.1) (2023-11-02)


### 🛠️ Fixes

* :bug: fixed a bug where location from spoolman is empty ([8ce5abd](https://github.com/Disane87/spoolman-homeassistant/commit/8ce5abd6a90b77ab4f233305ae5475623c042aa0)), closes [#44](https://github.com/Disane87/spoolman-homeassistant/issues/44)
* build ci system ([b8fa3eb](https://github.com/Disane87/spoolman-homeassistant/commit/b8fa3eba855c9c6efc3c01a1f08f47b2971abe7e))
* interims commit ([33949b6](https://github.com/Disane87/spoolman-homeassistant/commit/33949b6bc0e5cb2691e3a6349bd10062528c6f7e)), closes [#44](https://github.com/Disane87/spoolman-homeassistant/issues/44) [#44](https://github.com/Disane87/spoolman-homeassistant/issues/44)

## [0.2.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.0...v0.2.1) (2023-10-07)
### 🛠️ Fixes
* fixed debug logs from info to debug ([f8defbb](https://github.com/Disane87/spoolman-homeassistant/commit/f8defbb56d679573845e98dcd299ea7a19bc376e))

## [0.2.0](https://github.com/Disane87/spoolman-homeassistant/compare/v0.1.3...v0.2.0) (2023-10-05)


### 🛠️ Fixes

* fixed event name + data and added some docs aboiut the usage of the event ([a164d99](https://github.com/Disane87/spoolman-homeassistant/commit/a164d99b5d9ee078f79cc5bab69cf5b7bbb4d51b))
* removed dead code ([9402b15](https://github.com/Disane87/spoolman-homeassistant/commit/9402b15d5fedb7c4bc9248cfec822aa446f5b76e))
* removed dead code + test commit ([bda57bc](https://github.com/Disane87/spoolman-homeassistant/commit/bda57bc08698dc7f6a36f8c5f58fd9728312325a))
* removed openapi.json ([3635ab7](https://github.com/Disane87/spoolman-homeassistant/commit/3635ab7cfe6db5ca68e5b67c62bf520b0493ef96))


### 🚀 Features

* :sparkles: Added thresholds to consume via automations ([af9accc](https://github.com/Disane87/spoolman-homeassistant/commit/af9accc07758f95f33bafa64d091fd0322f39ec2)), closes [#22](https://github.com/Disane87/spoolman-homeassistant/issues/22)
* :sparkles: Spools are now grouped by location ([0be99a0](https://github.com/Disane87/spoolman-homeassistant/commit/0be99a0c72090ff64187efd110f17a8cb773b6c5)), closes [#21](https://github.com/Disane87/spoolman-homeassistant/issues/21)
* Spoolman version in device info closes [#25](https://github.com/Disane87/spoolman-homeassistant/issues/25) ([f3f72eb](https://github.com/Disane87/spoolman-homeassistant/commit/f3f72eb274203f3eff173890a5d49ee09918c724))


### 📔 Docs

* :memo: Fixed typos ([a136657](https://github.com/Disane87/spoolman-homeassistant/commit/a136657d74cb639e3e84f543b22651bd9344e26f))
* :memo: Remove api key references + Updated screenshots to reflect HA icons ([b646fd0](https://github.com/Disane87/spoolman-homeassistant/commit/b646fd0d4463761af1c24a97f6d585828d41a3cf))

## [0.2.0-dev.6](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.0-dev.5...v0.2.0-dev.6) (2023-10-05)


### 🛠️ Fixes

* removed dead code + test commit ([bda57bc](https://github.com/Disane87/spoolman-homeassistant/commit/bda57bc08698dc7f6a36f8c5f58fd9728312325a))

## [0.2.0-dev.5](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.0-dev.4...v0.2.0-dev.5) (2023-10-05)


### 🛠️ Fixes

* removed openapi.json ([3635ab7](https://github.com/Disane87/spoolman-homeassistant/commit/3635ab7cfe6db5ca68e5b67c62bf520b0493ef96))

## [0.2.0-dev.4](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.0-dev.3...v0.2.0-dev.4) (2023-10-05)


### 🛠️ Fixes

* fixed event name + data and added some docs aboiut the usage of the event ([a164d99](https://github.com/Disane87/spoolman-homeassistant/commit/a164d99b5d9ee078f79cc5bab69cf5b7bbb4d51b))

## [0.2.0-dev.3](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.0-dev.2...v0.2.0-dev.3) (2023-10-04)


### 🚀 Features

* Spoolman version in device info closes [#25](https://github.com/Disane87/spoolman-homeassistant/issues/25) ([f3f72eb](https://github.com/Disane87/spoolman-homeassistant/commit/f3f72eb274203f3eff173890a5d49ee09918c724))

## [0.2.0-dev.2](https://github.com/Disane87/spoolman-homeassistant/compare/v0.2.0-dev.1...v0.2.0-dev.2) (2023-10-04)


### 🚀 Features

* :sparkles: Added thresholds to consume via automations ([af9accc](https://github.com/Disane87/spoolman-homeassistant/commit/af9accc07758f95f33bafa64d091fd0322f39ec2)), closes [#22](https://github.com/Disane87/spoolman-homeassistant/issues/22)

## [0.2.0-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.1.4-dev.1...v0.2.0-dev.1) (2023-10-04)


### 🚀 Features

* :sparkles: Spools are now grouped by location ([0be99a0](https://github.com/Disane87/spoolman-homeassistant/commit/0be99a0c72090ff64187efd110f17a8cb773b6c5)), closes [#21](https://github.com/Disane87/spoolman-homeassistant/issues/21)

## [0.1.4-dev.1](https://github.com/Disane87/spoolman-homeassistant/compare/v0.1.3...v0.1.4-dev.1) (2023-10-04)


### 🛠️ Fixes

* removed dead code ([9402b15](https://github.com/Disane87/spoolman-homeassistant/commit/9402b15d5fedb7c4bc9248cfec822aa446f5b76e))


### 📔 Docs

* :memo: Fixed typos ([a136657](https://github.com/Disane87/spoolman-homeassistant/commit/a136657d74cb639e3e84f543b22651bd9344e26f))
* :memo: Remove api key references + Updated screenshots to reflect HA icons ([b646fd0](https://github.com/Disane87/spoolman-homeassistant/commit/b646fd0d4463761af1c24a97f6d585828d41a3cf))
