---
title: "Install in a command-line agent"
---

This guide is for people who run an AI agent in a terminal window rather than in a browser. If that is not you, go back to [Start here](/rotary-archie/start-here/) and pick a browser guide instead. Nothing here is required.

Archie installs into Claude Code, Codex, Gemini CLI, Grok Build, and any other client that reads skills from agentskills.io.

## Claude Code: install as a plugin

If you use Claude Code, this is the easiest way in. Archie is published as a plugin, and Claude Code can fetch it for you and keep track of the version.

1. Open Claude Code.
2. Type this and press Return:

```
/plugin marketplace add Project-Archie/rotary-archie
```

3. Then type this and press Return:

```
/plugin install rotary-archie@project-archie
```

4. Restart Claude Code so it picks up the new plugin.

Claude Code does not update outside marketplaces on its own. To have new versions arrive by themselves, type `/plugin`, open the **Marketplaces** tab, select project-archie, and turn on auto-update. To update by hand instead, run both of these in your terminal, in this order, then restart Claude Code:

```
claude plugin marketplace update project-archie
claude plugin update rotary-archie@project-archie
```

There is a second plugin in the same marketplace, `rotary-brand-voice`, which helps with Rotary writing rather than policy. Install it the same way if you want it: `/plugin install rotary-brand-voice@project-archie`. A third, `archie-companion-builder`, is a beta that helps a district leader build a private companion skill from the district's own documents: `/plugin install archie-companion-builder@project-archie`. A fourth, `rotary-design-system`, helps build web pages, slides and documents in Rotary's colors and fonts: `/plugin install rotary-design-system@project-archie`. Each is optional. Archie works on its own.

The version check further down this page still applies. Ask "What version of Archie are you?" after you restart.

## Codex: install as a plugin

Run these two commands in your terminal, then start a new session:

```
codex plugin marketplace add Project-Archie/rotary-archie
codex plugin add rotary-archie@project-archie
```

To get a newer version later, run `codex plugin marketplace upgrade project-archie`.

## Grok Build: install as a plugin

Grok Build is xAI's terminal app. Run these two commands, then start a new session:

```
grok plugin marketplace add Project-Archie/rotary-archie
grok plugin install rotary-archie --trust
```

The `--trust` flag tells Grok Build to go ahead with the install. To get a newer version later, run `grok plugin marketplace update`, then `grok plugin update rotary-archie`.

## The one command

This works everywhere, including Claude Code if you would rather not use the plugin route above.

1. Open your terminal.
2. Run this command:

```
npx skills add Project-Archie/rotary-archie
```

3. Answer the prompts. The installer asks which agent you are installing into and writes the skill there for you.
4. Restart your agent, or reload its skills, so it notices the new folder. Agents read their skills directory at startup, so a session you already had running will not see Archie until it restarts.

## Installing by hand

If you would rather place the files yourself, download `rotary-archie.zip` from https://github.com/Project-Archie/rotary-archie/releases/latest, unzip it into a folder named `rotary-archie`, and put that folder in the directory for your agent.

| Agent | Skills directory |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Grok Build | `~/.grok/skills/` |

Restart the agent afterwards.

## Test it

Start a new session and ask:

> Can a club exempt members from attendance under the Rule of 85?

You should get a short cited answer with a confidence marker. Then ask:

> What version of Archie are you?

Archie should answer with a version number and a date. Compare it with the version on the Archie website home page (https://project-archie.github.io/rotary-archie/). If it does not name a version, the skill did not load. Confirm that the folder landed in the right directory for your agent, and that you restarted the agent after installing.

## How updates arrive

If you installed the plugin in Claude Code, turn on auto-update or run the two update commands in the plugin section at the top of this page, then restart Claude Code.

If you installed the plugin in Codex or Grok Build, use the update command in that section.

Everyone else: run `npx skills add Project-Archie/rotary-archie` again and let it overwrite the old copy. If you cloned the repository instead, run `git pull` in it. Either way, restart your agent afterwards. Every release is listed at https://github.com/Project-Archie/rotary-archie/releases, and your Zone coordinator announces each new version.
