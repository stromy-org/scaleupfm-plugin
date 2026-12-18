---
name: asset-guide
description: "Product guide for editing your website and brand through the asset-broker connector, covering pages, layout, menu, styles, icons, images, UI text, logo, colours and tone, what each skill does, how a draft becomes a real preview and a reviewed pull request, and how to give feedback. Use whenever someone asks \"how do I edit my website, brand, logo or colours\", \"how do I add a page\", \"how do I give feedback\", or any orientation question about website or brand edits. For first-time install, switching on connectors, or a general \"how do I get started\", the `getting-started` skill is the entry point."
---
<!--
  GENERATED FILE — DO NOT EDIT.
  Owner:       scripts/sync-mcp-skill-stubs.py (via sync-on-mcp-skill-change.yml)
  Source:      MCPs/asset-broker-mcp/skills/asset-guide/SKILL.md
  This workflow pushes DIRECT to this repo's main — a local edit here will be
  overwritten or rejected non-fast-forward. Edit the source, push, then:
    gh workflow run sync-on-mcp-skill-change.yml -R stromy-org/stromy-org
  Hand-authored skill? Set `_local: true` in frontmatter instead.
-->

# Asset Guide — getting started with your brand, website, and assets (MCP-hosted skill)

This skill's full instructions are hosted on the `asset-broker` MCP server. Do not hardcode workflow logic locally — always fetch the live version from the MCP.

## Before you start — this skill needs the `asset-broker` connector

This skill's instructions live on the `asset-broker` MCP, a sign-in connector the plugin bundles. Each user connects it once. Before step 1 below, check whether this conversation actually has the `asset-broker` MCP's tools (`fs_read` / `fs_list`) available to call.

**If those tools are not present at all, STOP — and do not retry.** A missing tool is not a slow server: it means the connector is not connected yet, or not switched on for this conversation. Retrying cannot fix it. Tell the user plainly what to do, naming the connector:

> This needs the **Asset Broker** connector, which isn't connected for this chat. Sign in once with your work account, in the place your assistant keeps it:
>
> - **Claude app:** open Customize, then Plugins, choose this plugin and open its **Connectors** tab. Click **Connect** next to **Asset Broker** (if it says **Not added**, add it there first, or ask your workspace owner to), then make sure it is switched on for this conversation.
> - **Codex:** run `codex mcp login asset-broker` (a browser window opens once).
> - **ChatGPT, Gemini, VS Code, Cursor or another assistant:** open its MCP or connector settings, find **Asset Broker** and choose sign in or authenticate.
>
> Then ask me again.

Then stop and wait. Never fall back to a local or identically-named base skill, and never answer from your own knowledge instead — an unsourced answer is **wrong output, not a fallback**.

## Loading instructions

1. Read the main skill instructions:
   → call the `fs_read` tool on the `asset-broker` MCP with `path="skills/asset-guide/SKILL.md"`.

   **Read it to the end.** `fs_read` returns one page at a time. If the result's `next_offset_chars` is not null — or the returned text ends in a `<<< PARTIAL READ … >>>` block — the body is incomplete: call `fs_read` again with `offset_chars` set to that value and concatenate, repeating until it comes back null. Do **not** start work on a partial skill body. Hard rules and anti-patterns often sit in the final third, and a partial read fails silently — it looks like a complete skill.

2. Discover any other skill assets, then read on demand:
   → call `fs_list` with `path="skills/asset-guide"`,
   → call `fs_read` with `path="skills/asset-guide/<file>"`.

Follow the instructions returned by the MCP exactly.

## This MCP is the only correct path

Produce this skill's output **only** by following the live SKILL.md fetched above and calling the `asset-broker` MCP's own tools. Do **not** substitute a local or identically-named base skill from elsewhere, and do **not** invent your own output path. A locally-produced or unbranded artifact is **wrong output, not a fallback** — it bypasses the server-side brand and quality gates.
