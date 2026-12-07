# Дополнительный анализ tests/

Vulture raw exit: 3; with documented whitelist: 0
Bandit raw exit: 1; findings: 231

Raw nonzero exit codes are preserved above. Only individually classified test findings are accepted.

| File | Line | Rule | Decision |
|---|---|---|---|
| tests/ru/hse/client/TestServerClientSystem.py | 33 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 34 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 49 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 50 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 57 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 58 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 59 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 62 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 63 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 64 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 65 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 68 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 70 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 71 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerClientSystem.py | 72 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 20 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 35 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 36 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 37 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 44 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 64 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 67 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 73 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 76 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 87 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 104 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 107 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 108 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 111 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 114 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 121 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 142 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 145 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 148 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 151 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 154 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 162 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 181 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 184 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 191 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 211 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 214 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 217 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 220 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 223 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 230 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 251 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 254 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 257 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 260 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 263 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 277 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 280 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 283 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 286 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 297 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 300 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 303 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 306 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 317 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 320 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 323 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 326 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 343 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 346 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 349 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 352 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 355 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 369 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 372 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 375 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 378 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 381 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 395 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 398 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 401 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 404 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 407 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 414 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 438 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 441 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 444 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 447 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountManagerAuth.py | 450 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 27 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 30 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 33 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 57 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 58 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 61 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 64 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 67 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 99 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 102 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 105 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 121 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 124 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 127 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 152 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 153 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 156 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 188 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 189 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 192 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 195 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 198 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 229 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 232 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 235 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 250 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 253 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 256 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 279 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 280 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 283 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 286 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 289 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 321 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 324 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 327 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessAccountModuleData.py | 339 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 21 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 36 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 37 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 52 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 70 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 77 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 100 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 107 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 130 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 138 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 160 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 163 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 166 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 173 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 186 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 189 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 190 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 197 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 216 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 228 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 249 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 252 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 259 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 283 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 286 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationAuth.py | 287 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 20 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 42 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 47 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 77 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 80 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 95 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 124 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 127 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 134 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 154 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 161 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 185 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 192 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 223 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 226 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 233 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 271 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 286 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 308 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 323 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 355 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 362 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 385 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 388 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 391 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 398 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 423 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 430 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 460 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 467 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 495 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 498 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 505 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 541 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 556 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 579 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 582 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 597 | B105 | fixed synthetic credentials for local mocks, not a real account secret |
| tests/ru/hse/client/TestServerlessClientIntegrationData.py | 629 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/support/server.py | 8 | B404 | owned local Java fixture; resolved executable, fixed JAR and argv, no shell |
| tests/support/server.py | 73 | B603 | owned local Java fixture; resolved executable, fixed JAR and argv, no shell |
| tests/test_ci_runner.py | 28 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 29 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 30 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 31 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 32 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 43 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 44 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 56 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 57 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 68 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_ci_runner.py | 69 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 21 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 27 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 28 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 29 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 35 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 36 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 42 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 43 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 48 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 49 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 50 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 51 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 52 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 56 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 105 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 126 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 127 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 145 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 147 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 148 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 149 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 150 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 172 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 182 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 184 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 185 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 195 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 203 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 214 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 225 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 226 | B101 | pytest assertions are the test oracle, not production access checks |
| tests/test_regressions.py | 227 | B101 | pytest assertions are the test oracle, not production access checks |
