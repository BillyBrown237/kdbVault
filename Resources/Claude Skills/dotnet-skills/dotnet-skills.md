---
type: resource
created: 2026-11-11
tags: [resource, claude-skills, dotnet, csharp]
---
# dotnet-skills

Official .NET skills for coding agents, from the .NET team at Microsoft: [github.com/dotnet/skills](https://github.com/dotnet/skills) (MIT, see `LICENSE.txt`). Downloaded 2026-11-11 at commit `96c3d68` (2026-11-06).

The repo is a **Claude Code plugin marketplace** (`dotnet-agent-skills`) with 16 plugins. This folder *is* the marketplace: it is registered in `~/.claude/settings.json` (`extraKnownMarketplaces`) as a directory source, and all 16 plugins are installed at user scope (all projects). Claude Code reads the plugins straight from `plugins/` here, so **don't rename or move this folder**: the plugins would stop loading.

Only `.claude-plugin/marketplace.json`, `plugins/`, the README and the license were copied; the repo's tests, eval configs and CI files were left out.

## Plugins (16 installed: 106 skills, 16 agents)

| Plugin | Skills | Use it for |
| --- | --- | --- |
| `dotnet` | 5 | Core: `csharp-expert`, `csharp-refactoring`, `dotnet-breaking-changes`, `msbuild`, `setup-local-sdk`, plus the C# language server (LSP) |
| `dotnet-aspnetcore` | 2 | Web APIs (`dotnet-webapi`), Blazor Server → Blazor Web App |
| `dotnet-blazor` | 10 | Components, forms, auth, JS interop, prerendering, data fetching |
| `dotnet-data` | 2 | EF Core query optimisation, data-driven ASP.NET Core apps |
| `dotnet-test` | 24 | Running/writing tests (MSTest), coverage, CRAP score, test smells, testability; 10 agents (`test-engineer`, `code-testing-*`, `test-quality-auditor`…) |
| `dotnet-test-migration` | 6 | MSTest v1/v2→v3→v4, xUnit→v3, xUnit/NUnit→MSTest, VSTest→MTP; agent `test-migration` |
| `dotnet-upgrade` | 6 | .NET 8→9→10→11, nullable references, AOT compatibility, Thread.Abort |
| `dotnet-msbuild` | 21 | Build failures (binlogs), build performance, project-file quality; 3 agents (`msbuild`, `build-perf`, `msbuild-code-review`) and the **binlog MCP server** |
| `dotnet-diag` | 7 | Performance analysis, traces, dumps, benchmarks, Android/Apple crash symbolication; agent `optimizing-dotnet-performance` |
| `dotnet-maui` | 8 | MAUI doctor (environment), lifecycle, CollectionView, binding, DI, safe area, Shell navigation, theming |
| `dotnet-template-engine` | 6 | `dotnet new`: find, compare, use and author templates; agent `template-engine` |
| `dotnet-advanced` | 4 | C# scripts, P/Invoke, NuGet trusted publishing, SIMD vectorisation |
| `dotnet-ai` | 1 | Choosing AI/ML tech in .NET (LLMs, agents, RAG, MCP, ML.NET) |
| `dotnet-nuget` | 1 | Central Package Management (`convert-to-cpm`) |
| `dotnet-winforms` | 1 | Windows Forms |
| `dotnet11` | 2 | New .NET 11 APIs: Process, System.Text.Json |

Not installed: `plugins/dotnet-experimental` (2 experimental test-analysis skills). It is in the repo but not in the marketplace list.

In Claude Code, skills show as `<plugin>:<skill>` (e.g. `/dotnet-test:run-tests`); list them with `/skills` and the agents with `/agents`.

## Requirements

- **The .NET SDK is not installed on this machine** (2026-11-11). Most skills run `dotnet` commands, and two features need **.NET 10 SDK or later** (they use `dotnet dnx`):
	- the C# language server in `dotnet` (`roslyn-language-server`, `.lsp.json`)
	- the `binlog` MCP server in `dotnet-msbuild` (`Microsoft.AITools.BinlogMcp`)
	- Both download their NuGet package on first use, with `--prerelease`.
- PowerShell scripts in `dotnet-diag`, `dotnet-test` (coverage) and `dotnet-upgrade` (nullable readiness) need PowerShell; Windows has it.

## Security review (2026-11-11)

Result: **safe to install.** Source is the official `dotnet` GitHub organisation.

- No hooks, no install-time code. Only plugin extras: 1 LSP server and 1 MCP server (above), and 16 agents. Several `dotnet-test` agents are allowed to run shell commands, edit files and spawn sub-agents, as expected for test-writing agents.
- Hidden-character scan of all files: none. No `curl | sh` / `iwr | iex` patterns, no access to credentials, `.ssh` or Claude settings.
- Scripts (8): only the two crash-symbolication scripts (`dotnet-diag`) use the network: they download symbols from `msdl.microsoft.com` and packages from `api.nuget.org`, into temp folders they clean up. The other scripts only read local coverage/project files.
- External links in the docs point almost only to Microsoft (learn.microsoft.com, GitHub, NuGet).

## Updating

This copy does not update itself. To update:
1. Download the new version of the repo (it has very long test-file paths: clone with `git -c core.longpaths=true clone https://github.com/dotnet/skills`).
2. Replace `plugins/` and `.claude-plugin/marketplace.json` here, re-run the security checks above, and update this note (commit, date).
3. Run `claude plugin marketplace update dotnet-agent-skills`, then restart Claude Code.

To turn a plugin off without uninstalling it: `/plugin` → Installed → disable, or `claude plugin disable <plugin>@dotnet-agent-skills`.

## Tasks

- [ ] Install the .NET 10 SDK (or later) so the skills, the C# LSP and the binlog MCP server work
- [ ] After using them on a first project, disable the plugins you don't need (MAUI, WinForms, Blazor…): every installed skill's description is loaded in every Claude Code session
- [ ] Compare these skills with [[Engineering Standards]] the first time they are used on a .NET project, and note any conflict here
