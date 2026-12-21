# Project Archie

*Illuminating Leadership. Empowering People of Action.*

**New here? Start at the [Archie website](https://project-archie.github.io/rotary-archie/).** It walks you through installing in plain language.

Archie is a community-built reference guide for Rotary district leaders that plugs into your own AI assistant. It answers policy and governance questions with citations to the specific Rotary International documents that apply, and it tells you how confident it is in each answer. Legal, financial, insurance, and youth-safety matters are sent to the people who handle them rather than answered with a guess.

In technical terms, Archie is a source-grounded knowledge package: a curated, versioned set of RI documents converted word for word, indexes for finding the right passage, and rules for answering from them. It is not an agent or a model. It takes no actions on its own and runs on whichever model your assistant already uses. The work that sets it apart from uploading the documents yourself is context engineering: deciding what the assistant sees and how it uses it.

Archie is a community project, not an official Rotary International product, and Rotary International has not endorsed it. It answers from governing documents that RI publishes on My Rotary; the [sources page](https://project-archie.github.io/rotary-archie/about/sources/) lists each one with its edition and a link to RI's copy. Feedback and contributions: archie4rotary@gmail.com.

## What is in this repository

- `plugins/rotary-archie/skills/rotary-archie/` is the Archie skill: a folder of instructions plus its own copy of the eight RI governing documents for the 2026 Rotary year. Install it once on any assistant that supports skills and you have Archie.
- `.claude-plugin/marketplace.json` makes this repository a plugin marketplace that Claude can add straight from GitHub. Each folder under `plugins/` holds one skill.
- `docs/install/` has step-by-step install guides per platform.
- `docs/add-memory-projects.md` explains the optional Projects layer (conversation memory, your own district files).
- `docs/instructions/` holds the paste-in instruction texts for Projects, plus the older Custom GPT text. The public Archie GPT stops working on December 11, 2026.
- `CHANGELOG.md` lists what changed in each version.

## Install Archie

There are two ways to install Archie. Pick the one that matches your assistant.

| You use | Install this way | How you get new versions |
|---|---|---|
| Claude, in a web browser or the desktop app | Add Archie from GitHub | Click **Check for updates**. No download |
| Claude Code | Add Archie from GitHub, with two commands | Turn on auto-update once, or run two commands |
| ChatGPT desktop app | Add Archie from GitHub. Works in Codex inside the app | Run `codex plugin marketplace upgrade project-archie`, or remove Archie and add it again |
| ChatGPT on the web (Plus, or a work or school account) | Upload the zip file | Download and upload the new zip |
| Grok (SuperGrok, SuperGrok Heavy) | Upload the zip file | Download and upload the new zip |
| Codex or Grok Build in a terminal | Add Archie from GitHub, with two commands | Run the update command in [docs/install/cli.md](docs/install/cli.md) |
| Gemini CLI and other command-line agents | `npx skills add Project-Archie/rotary-archie` | Run the same command again |

### Add Archie from GitHub (Claude)

This page doubles as a plugin marketplace. A marketplace is a list of add-ons that Claude can read straight from GitHub. You give Claude the address once, and after that there is no file to download. You do not need a GitHub account.

1. Open https://claude.ai/customize/plugins and sign in, or open the Claude desktop app and click **Customize**, then **Plugins**.
2. Click **Add**, then **Add marketplace**, then **Add from a repository**.
3. Type `Project-Archie/rotary-archie`, pick the result named rotary-archie if a list appears, and click **Sync**. Four add-ons appear: Archie, Rotary Brand Voice, Rotary Design System and Archie Companion Builder (beta).
4. On the **Archie** row, click **Add**. Rotary Brand Voice is optional. It helps with Rotary writing. Rotary Design System is optional too. It helps you build web pages, slides and documents in Rotary's colors and fonts, and it never draws a Rotary logo. Archie Companion Builder is a beta for district leaders: it helps you build your own private companion skill from your district's documents.
5. Start a new conversation and ask "What version of Archie are you?" Archie answers with a version number and a date.

Archie is now on your Claude account, so it also works in the Claude app on your phone.

If you uploaded the Archie zip to Claude before, remove that copy under **Customize**, then **Skills**, so that you do not have an old Archie beside the new one.

To get a new version, go back to **Plugins**, click **Add**, then **Manage marketplaces**. Open the menu beside rotary-archie and choose **Check for updates**. The menu also has a **Sync automatically** setting. Turn it on if you want new versions to arrive by themselves; Claude may ask you to give it access to GitHub first. You can still choose **Check for updates** at any time.

Plugins are available on every Claude plan, including Free. On a Team or Enterprise plan, your organization may limit which marketplaces you can add. If Claude refuses, ask your administrator or use the zip file.

### Add Archie from GitHub (Claude Code)

Type these two commands in Claude Code, one at a time:

```
/plugin marketplace add Project-Archie/rotary-archie
/plugin install rotary-archie@project-archie
```

Then restart Claude Code. For the optional companion, run `/plugin install rotary-brand-voice@project-archie`.

To have new versions arrive by themselves, type `/plugin`, open the **Marketplaces** tab, select project-archie, and turn on auto-update. It is off until you do. To update by hand instead, run both of these in your terminal, in this order, then restart Claude Code:

```
claude plugin marketplace update project-archie
claude plugin update rotary-archie@project-archie
```

### Add Archie from GitHub (ChatGPT desktop app)

1. Open the ChatGPT desktop app on a Mac or a Windows PC and click **Plugins**.
2. Click **Add**, then **Add marketplace**. The wording varies a little by app version.
3. Enter `Project-Archie/rotary-archie` as the source. If you see **Git ref** and **Sparse paths**, leave them empty.
4. Choose the new marketplace in the plugin list, select **Archie**, and install it. If the marketplace does not appear, quit the app and open it again.
5. Start a new conversation in **Codex**, inside the same app, and ask "What version of Archie are you?"

Added this way, Archie works in Codex inside the desktop app. To use Archie in ordinary ChatGPT conversations, on the web or on your phone, upload the zip instead. If the app says it needs Git, install it from https://git-scm.com/downloads or use the zip.

### Add Archie from GitHub (Codex or Grok Build in a terminal)

For Codex:

```
codex plugin marketplace add Project-Archie/rotary-archie
codex plugin add rotary-archie@project-archie
```

For Grok Build, xAI's terminal app:

```
grok plugin marketplace add Project-Archie/rotary-archie
grok plugin install rotary-archie --trust
```

### Upload the zip file (ChatGPT on the web, Grok, or any Claude plan)

Download the newest zip by clicking [this link](https://github.com/Project-Archie/rotary-archie/releases/latest/download/rotary-archie.zip). Your browser saves `rotary-archie.zip`. Leave it zipped. If the link does not work, open the [latest release](https://github.com/Project-Archie/rotary-archie/releases/latest) and click `rotary-archie.zip` under **Assets**. Upload the zip as a skill, then ask "What version of Archie are you?" in a new conversation. Claude desktop app users can double-click `rotary-archie-v2026.1.4.skill` from the same **Assets** list instead.

[docs/install/assistants.md](docs/install/assistants.md) has the upload steps for each assistant, and [docs/install/cli.md](docs/install/cli.md) covers command-line agents. ChatGPT Free cannot upload skills.

The companion's packages sit on the same release page: `rotary-brand-voice.zip` (Claude, ChatGPT, Grok upload) and `rotary-brand-voice-v0.2.5.skill` (Claude Desktop). Companion versions move independently of Archie's.

The public Archie GPT stops working on December 11, 2026, when OpenAI ends Custom GPTs. If the skill will not load for you, for example on ChatGPT Free, use Claude's free plan with the same file. On ChatGPT Go, Plus or higher you can also set up a ChatGPT Project with pasted instructions and the eight Rotary documents uploaded by hand (a Free project holds only five files). See [docs/add-memory-projects.md](docs/add-memory-projects.md).

The Gemini app is not supported yet. Google's skills feature is in beta and, in our tests, mixed web search results into Archie's answers. It will be added when it passes the same checks as the others.

## Check your version

Ask Archie: **"What version of Archie are you?"** It answers with its version and date. Compare that with the latest release above. If yours is older, update it the way you installed it: in Claude, use **Check for updates**; if you uploaded the zip, download the new one and upload it again.

Get notified: on this page click **Watch**, then **Custom**, then tick **Releases**.

## Where the documents come from and how Archie stays current

The eight governing documents inside Archie are published by Rotary International (RI) on My Rotary. The [sources page](https://project-archie.github.io/rotary-archie/about/sources/) lists each one with its edition and a link to RI's copy.

RI revises these documents on its own schedule. The Rotary Code of Policies changes after each RI Board meeting and The Rotary Foundation Code of Policies after each Trustees meeting, so updates can come more than once a year. Once a month the project checks My Rotary for new editions. When one appears, the project adds it, checks it against RI's amendments, and publishes a new version here.

Archie's version number starts with the Rotary year of its documents (2026.x.x means the 2026 Rotary year, July 2026 to June 2027). The third number goes up for updates within the year. A new Rotary year is a new first number.

## License

Archie's own text (the skill instructions, references, and guides) is licensed under Creative Commons Attribution 4.0. The website code is under the MIT License. The Rotary International documents inside the skill's `knowledge-base/` folder belong to Rotary International and The Rotary Foundation; neither license covers them, and nothing here gives permission to reuse them. See [LICENSE](LICENSE) for the file list.
