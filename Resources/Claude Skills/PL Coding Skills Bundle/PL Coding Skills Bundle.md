---
type: resource
created: 2026-11-04
tags: [resource, claude-skills, android, kmp, mobile]
---
# PL Coding Skills Bundle

Claude Code skills for native Android and Kotlin Multiplatform architecture, plus a UI design skill and a PR quiz skill. Downloaded 2026-11-04 to `Downloads\skills\PL Coding Skills Bundle`, reviewed, cleaned and installed in `C:\Users\BillyKano\.claude\skills` (all projects).

The folders next to this note are the **installed versions**: to reinstall, copy them (not this note) into `~/.claude/skills`.

## Skills (20)

The email announced 8 skills; the bundle actually contains 20.

| Skill | Set | Use it for |
| --- | --- | --- |
| `android-module-structure` | Android | Module layout, dependency rules, Gradle convention plugins |
| `android-presentation-mvi` | Android | State / Action / Event, ViewModel, Root vs Screen composables, UiText, SavedStateHandle |
| `android-compose-components` | Android | Individual (non-screen) composables, previews, design-system components |
| `android-data-layer` | Android | Data sources, repositories, DTOs, mappers, Room, Ktor, token storage, offline-first |
| `android-di-koin` | Android | Koin modules per layer, ViewModel injection, assembling in `:app` |
| `android-error-handling` | Android | `Result<T, E>`, `DataError`, `EmptyResult` and helpers |
| `android-navigation` | Android | Type-safe Compose Navigation, feature nav graphs |
| `android-unit-testing` | Android | Adversarial unit testing: JUnit5, AssertK, Turbine, fakes |
| `android-ui-testing` | Android (no KMP twin) | Instrumented Compose UI tests, Robot pattern, E2E |
| `kmp-module-structure` | KMP | Same topics as the Android twin, for Kotlin Multiplatform (Gradle 9, Compose Multiplatform) |
| `kmp-presentation-mvi` | KMP | ″ |
| `kmp-compose-components` | KMP | ″ |
| `kmp-data-layer` | KMP | ″ |
| `kmp-di-koin` | KMP | ″, plus Android and iOS platform modules |
| `kmp-error-handling` | KMP | ″ |
| `kmp-navigation` | KMP | ″ |
| `kmp-unit-testing` | KMP | ″, with `kotlin.test` in `commonTest` |
| `kmp-compose-architecture` | KMP (no Android twin) | Screen-level Compose architecture: stability, recomposition, side effects, lazy layouts |
| `design` | General | Interview → design directions → full UI design pages, built into `docs/design/` |
| `pr-quiz` | General | A quiz in a GitHub PR description that a reviewer must pass before merging |

## Security review (2026-11-04)

Result: **safe to install.** All 39 files were read.

- No install-time code, no downloads, no access to credentials, `.ssh`, `.env` or Claude settings, no hooks and no extra tool permissions in any skill.
- Hidden-character scan: the only invisible characters are zero-width joiners inside a family emoji, used on purpose in a string-length test example (`android-unit-testing`, `kmp-unit-testing`).
- `design/scripts/design_tools.py`: reads and writes local design files and takes headless Chrome screenshots; no network, no shell.
- `design/assets/viewer.js`: page viewer with no network calls; escapes text before inserting it.
- `pr-quiz/scripts/publish_quiz.py`: edits a PR description through the `gh` CLI, as you, only when `/pr-quiz` is run.

Things to know, not threats:
- `pr-quiz`'s answer key is only base64-encoded in the PR description; the skill calls itself "a discipline tool, not a security boundary". Its GitHub Action (`pr-quiz/assets/pr-quiz.yml`) pins `actions/github-script@v7` by tag, not by commit SHA.
- Pages built by `design` load Google Fonts and the Lucide icons script from jsDelivr when opened in a browser.

## Changes from the original download

- **Descriptions of the 8 Android/KMP pairs** made mutually exclusive, so Claude picks the right set: `android-*` now say "for Android-only (single-platform) projects … for Kotlin Multiplatform projects, use kmp-x instead"; `kmp-*` now end with "Use only in Kotlin Multiplatform projects; for Android-only projects, use android-x instead". The skill bodies are unchanged.
- **Removed** 9 `.DS_Store` files (Mac folder metadata).
- Nothing else was changed. The original download stays in `Downloads\skills\PL Coding Skills Bundle`.

## Referenced but not included

Some skills point to skills that are not in the bundle. Claude will simply not find them.

| Missing skill | Referenced from |
| --- | --- |
| `android-compose-architecture` | `android-compose-components` (the bundle only has `kmp-compose-architecture`) |
| `android-background` (WorkManager) | `android-di-koin`, `android-module-structure`, `kmp-module-structure` |
| `android-integration-testing` | `android-unit-testing`, `android-ui-testing` |
| `figma-to-android-vector` | `android-compose-components`, `kmp-compose-components` |
| `kmp-integration-testing` | `kmp-module-structure`, `kmp-unit-testing` |
| `kmp-ui-testing` | `kmp-module-structure`, `kmp-unit-testing` |
| `kmp-kover-setup` | `kmp-module-structure` |

## Tasks

- [ ] Ask the author whether the 7 referenced skills above exist and can be added
- [ ] Before using `pr-quiz` on a repo, pin `actions/github-script` in `pr-quiz.yml` to a commit SHA
- [ ] Compare these skills with [[Engineering Standards]] §3.3 (Kotlin) the first time they are used on a project, and note any conflict here
