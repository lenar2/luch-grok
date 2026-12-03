<p><img src="assets/luch-ray.svg" width="38" alt="LUCH"></p>

# LUCH for Grok Build
### Take the task beyond the editor — and bring the evidence back.

I brought LUCH to Grok Build so coding work can reach the environment around it. **LUCH connects that work to the resources you select**: permitted files, a browser session and the exact test server you choose. The aim is a diagnosis and a reviewable change, not a blind release.

This package is for **Grok Build**. It is not a Grok Chat plugin and it is not listed in Grok Chat.

[**See the Grok Build workflow**](docs/GROK_BUILD_WORKFLOW.md) · [**Install**](#connect-in-grok-build) · [Русский](README.ru.md) · [LUCH platform](https://github.com/lenar2/luch)

![Grok Build workflow: issue, selected repository and test server, reviewable patch](assets/grok-build-workflow.svg)

## A Grok Build workflow: from bug report to reviewable patch

A bug report says that a page fails after a recent change. Instead of guessing from the code alone:

1. Ask Grok Build to inspect the exact repository and issue you selected.
2. If you have paired a test server, ask LUCH for its current status and bounded diagnostic output.
3. Compare the observed environment with the code and identify the likely cause.
4. Prepare a minimal patch and run only the checks you approve.
5. Review the diff and test result. Decide separately whether to merge or deploy.

**What comes back:** the evidence behind the diagnosis, a proposed code change and the checks that were actually run. The release decision stays with you.

[**Open the debugging workflow →**](docs/GROK_BUILD_WORKFLOW.md)

## What LUCH adds to Grok Build

| Grok Build's working context | LUCH extends it with |
| --- | --- |
| Repository and code | Read or edit the files you selected, with a clear change boundary |
| Browser and running page | Inspect a permitted public page in an isolated server-browser session |
| Test environment | Check the exact paired server and run bounded diagnostic commands when exposed |
| Multi-step fix | Preserve the original, prepare a reviewable change and verify the result |

The plugin includes 12 skills for browser, files, computer, server, control, safety and multi-step workflows. The current Grok Build session determines which tools and permissions are actually available. A skill does not install a missing tool.

## The same LUCH, a Grok Build adapter

The skills and the remote MCP are the public LUCH client, with Grok Build named where the Claude and Cursor packages name their own host. The hosted runtime stays separate and is not Apache-2.0.

[**All 12 LUCH capabilities →**](https://github.com/lenar2/luch/blob/main/docs/CAPABILITIES.md)

Sibling clients, not forks of the product: [Claude](https://github.com/lenar2/luch-claude-plugin) · [Cursor](https://github.com/lenar2/luch-cursor).

## Connect in Grok Build

The catalog entry is submitted to [xAI's plugin marketplace](https://github.com/xai-org/plugin-marketplace). Until that pull request is merged, Grok Build will not show LUCH as an official marketplace install. This README does not claim a listing.

1. Use Grok Build's plugin install for this public repository, or the marketplace entry after xAI merges it.
2. Complete the host-managed OAuth connection for your own enabled LUCH account. Do not paste tokens into chat.
3. Ask Grok Build to list the LUCH tools it can actually see.
4. Start with an inspection-only request: *“Check the status of the test server I selected. Do not run changes.”*

Network endpoint used by this package: `https://luch.lenarsalimov.ru/luch/core/mcp` (HTTPS, OAuth). Anonymous calls are rejected. No API key is shipped in the repo.

[Plugin manifest](.grok-plugin/plugin.json) · [MCP configuration](.mcp.json) · [Technical setup](https://luchone.com/docs/get-started/)

## Your code. Your environment. Your release decision.

You choose the repository, server and permission scope. A proposed patch is not a deployment. Installing this plugin does not grant access to the publisher's devices or to another tenant.

Service access and device pairing depend on your account and on what Grok Build exposes. See [service status](https://luchone.com/en/status/) or [support](https://luchone.com/support/).

<details><summary>For developers and reviewers</summary>

- Grok Build plugin version: v0.1.8; 12 skills.
- Manifest: [`.grok-plugin/plugin.json`](.grok-plugin/plugin.json). Remote MCP: [`.mcp.json`](.mcp.json). No hooks, commands, agents, or install scripts.
- Skills are the current public client skills with the host name set to Grok Build. They were adapted from [luch-cursor](https://github.com/lenar2/luch-cursor) `d67eb22a05445c25c769710bf991454e27347e19` and match [luch-claude-plugin](https://github.com/lenar2/luch-claude-plugin) `9c5c72da7cc1c4b585773513cc5b53cc6e925532` aside from that host name.
- Apache-2.0 applies to these client files only.
- [Release gates](docs/PUBLIC_RELEASE_GATES.md) · [Security](SECURITY.md) · [Apache-2.0](LICENSE).

</details>
