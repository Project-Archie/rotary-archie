---
title: "Install Archie"
---

Archie is a skill that you add to the AI assistant you already use. Setup takes about five minutes, and there are two ways to do it:

- **Claude:** add Archie from GitHub, with no file to download. Go to [Claude](#claude) below.
- **ChatGPT desktop app:** add Archie from GitHub the same way. Go to [ChatGPT](#chatgpt) below.
- **ChatGPT on the web, and Grok:** upload one file, `rotary-archie.zip`, using the three steps below. This works on Claude too.
- **ChatGPT, Archie and its companions together:** one plugin file adds Archie, Rotary Brand Voice, Rotary Design System and Archie Companion Builder (beta). Go to [One plugin with all four](#one-plugin-with-all-four) below.

If you run an AI agent in a terminal window instead, see [Install in a command-line agent](/rotary-archie/get/cli/).

## Upload the zip file, three steps

1. **Download the file.** Click https://github.com/Project-Archie/rotary-archie/releases/latest/download/rotary-archie.zip. Your browser saves `rotary-archie.zip` to your Downloads folder, and the link always gives you the newest version. Leave the file zipped: do not open it or unzip it.
2. **Upload it as a skill.** Open your assistant's skills settings and upload the zip. Your assistant's section below shows exactly where to click.
3. **Check that it loaded.** Start a new conversation and ask "What version of Archie are you?" Archie answers with a version number and a date. Compare them with the version on the Archie website home page (https://project-archie.github.io/rotary-archie/).

If the download link does not work for you, open https://github.com/Project-Archie/rotary-archie/releases/latest, scroll down to the heading **Assets**, and click `rotary-archie.zip`.

| Assistant | Plans that can add skills | Where you upload | Watch for |
| --- | --- | --- | --- |
| Claude | Every plan, including Free | **Customize**, then **Skills** | Turn on **Create and edit files** first |
| ChatGPT | Plus, Business, Enterprise, Edu, and Healthcare. Not Free | **Plugins**, then **Skills** | Archie answers only in **Work** mode |
| Grok | SuperGrok and SuperGrok Heavy | **Plugins**, then **Skills** | Grok may ask for your birth year |

## Claude

Works on every Claude plan: Free, Pro, Max, Ultra, Team, and Enterprise. You can add Archie from GitHub, with no file to download, or upload the zip.

### Add Archie from GitHub

Archie's GitHub page doubles as a plugin marketplace: a list of add-ons that Claude can read directly. You do not need a GitHub account.

1. Open https://claude.ai/customize/plugins and sign in, or open the Claude desktop app and click **Customize**, then **Plugins**.
2. Click **Add**, then **Add marketplace**, then **Add from a repository**.
3. Type `Project-Archie/rotary-archie`, pick the result named rotary-archie if a list appears, and click **Sync**. Four add-ons appear: Archie, Rotary Brand Voice, Rotary Design System and Archie Companion Builder (beta).
4. On the **Archie** row, click **Add**. Rotary Brand Voice is optional. It helps with Rotary writing. Rotary Design System is optional too. It helps you build web pages, slides and documents in Rotary's colors and fonts, and it never draws a Rotary logo. Archie Companion Builder is a beta for district leaders: it helps you build your own private companion skill from your district's documents.
5. Start a new conversation and ask "What version of Archie are you?" Archie answers with a version number and a date.

Archie is now on your Claude account, so it also works in the Claude app on your phone.

If you uploaded the Archie zip to Claude before, remove that copy under **Customize**, then **Skills**, so that you do not have an old Archie beside the new one.

To get a new version, go back to **Plugins**, click **Add**, then **Manage marketplaces**. Open the menu beside rotary-archie and choose **Check for updates**. The menu also has a **Sync automatically** setting. Turn it on if you want new versions to arrive by themselves; Claude may ask you to give it access to GitHub first. You can still choose **Check for updates** at any time.

Plugins are available on every Claude plan, including Free. On a Team or Enterprise plan, your organization may limit which marketplaces you can add. If Claude refuses, ask your administrator or use the zip file.

### Or upload the zip

1. Open https://claude.ai in your web browser and sign in.
2. Click your name at the bottom left, then **Settings**. In the settings list, click **Capabilities**, and make sure **Create and edit files** is switched on. Skills need it.
3. Close Settings. In the left sidebar, click **Customize**, then the **Skills** tab.
4. Click **Add** in the upper right, then **Upload skill**.
5. Drag `rotary-archie.zip` onto the box that says **Drag and drop skill files here, or browse**, or click **browse** and choose the file. Click **Upload**. A short security scan runs first.
6. If you installed Archie before, Claude asks **Replace "rotary-archie" skill?** Click **Upload and replace**.
7. Confirm **rotary-archie** appears in your skills list.

If Claude answers a Rotary question without Archie, type `/` in the message box and choose **rotary-archie**.

## ChatGPT

Works on ChatGPT Plus and on work and school workspaces (Business, Enterprise, Edu, and Healthcare). ChatGPT Free cannot upload skills, but it can add Archie from GitHub in the desktop app. Uploading on Go and Pro has not been tested.

### Add Archie from GitHub in the desktop app

1. Open the ChatGPT desktop app on a Mac or a Windows PC and click **Plugins**.
2. Click **Add**, then **Add marketplace**. The wording varies a little by app version.
3. Enter `Project-Archie/rotary-archie` as the source. If you see **Git ref** and **Sparse paths**, leave them empty.
4. Choose the new marketplace in the plugin list, select **Archie**, and install it. If the marketplace does not appear, quit the app and open it again.
5. Start a new conversation in **Codex**, inside the same app, and ask "What version of Archie are you?"

Added this way, Archie works in Codex inside the desktop app. To use Archie in ordinary ChatGPT conversations, on the web or on your phone, upload the zip instead. If the app says it needs Git, install it from https://git-scm.com/downloads or use the zip.

### Or upload the zip in ChatGPT

1. Sign in at https://chatgpt.com. If you have both a personal and a work login, check that the account you want shows at the bottom left.
2. In the left sidebar, click **Plugins**, then the **Skills** tab at the top.
3. Click **Add** at the top right, then **Upload from your computer**.
4. Drag `rotary-archie.zip` onto the **Upload a skill** dialog, or click it and choose the file. When it says **Skill uploaded**, click **Done**.
5. If you installed Archie before, click **Replace existing**.
6. Confirm **Rotary Archie** appears under **Installed**. On a work workspace, leave it personal; do not share it to your workspace unless your administrator asks.

**Use Work mode.** At the top of a new conversation, ChatGPT shows a toggle with **Chat** and **Work**. Switch it to **Work** before you ask a Rotary question. In our tests, ChatGPT used Archie only in Work mode; in Chat mode it answered from the web, with no citation, and got a Rotary rule wrong. To call Archie directly, type `/` while in Work mode and choose **Rotary Archie** under **Skills**. Even in Work mode, ChatGPT may add a web source beside Archie's answer. Trust an answer when it names a Rotary document and section.

### One plugin with all four

`rotary-archie-suite.zip` holds Archie, Rotary Brand Voice, Rotary Design System and Archie Companion Builder (beta) as one ChatGPT plugin, so a single upload adds all four. Tested on ChatGPT Plus; other plans have not been tested.

1. Download the file: https://project-archie.github.io/rotary-archie/downloads/rotary-archie-suite.zip. Leave it zipped.
2. At https://chatgpt.com, click **Plugins** in the left sidebar, then **Add**, then **Upload plugin archive**.
3. Choose `rotary-archie-suite.zip` and click **Add plugin**.
4. Confirm **Rotary Archie Suite** opens with four skills listed.

If you uploaded `rotary-archie.zip` under **Skills** before, delete that copy so that you do not have two copies of Archie.

To update, download the file again. In **Plugins**, open **Rotary Archie Suite**, click **...**, then **Edit**. On the edit page, click the **...** beside **Save and publish**, choose **Upload new version**, and pick the new file. Clicking **Add** a second time does not work: ChatGPT refuses a second plugin with the same name.

Archie answers in **Work** mode here too.

## Grok

Works on SuperGrok and SuperGrok Heavy. The free tier cannot add skills. The steps use grok.com in a web browser on a computer, because downloading a file and finding it again is simpler there than on a phone.

1. Go to https://grok.com and sign in.
2. In the left sidebar, click **Plugins** (near the bottom), then the **Skills** tab.
3. Click **New Skill** in the upper right, then **Upload skill file**.
4. Drag `rotary-archie.zip` onto the box that says **Drop a .zip, .skill, or .md file here**, or click the box and choose the file.
5. Confirm **rotary-archie** shows in your Personal list.
6. The first time you chat, Grok may ask you to confirm your birth year. Enter it and continue.

To update later, click the **...** next to rotary-archie, choose **Delete** (there is no confirmation step), then upload the new zip the same way.

## Test it

Start a new conversation (on ChatGPT, in **Work** mode) and ask:

> Can a club exempt members from attendance under the Rule of 85?

You should get a short answer in prose with a citation to a specific document and section, and a confidence marker (✅ Directly supported, ⚠️ Inferred, or ❌ Not found). Then ask:

> What version of Archie are you?

Archie should answer with a version number and a date. If it does not name a version, the skill did not load; see Troubleshooting. For a fuller check, see [Test your setup](/rotary-archie/get/test/).

## Troubleshooting

**The upload was rejected.** The most common cause is an unzipped file. If your Downloads folder holds a `rotary-archie` folder rather than a `rotary-archie.zip` file, your browser unzipped it on arrival. Download the zip again and do not open it. On a Mac, you can stop Safari from unzipping downloads by opening Safari's **Settings**, clicking **General**, and unticking **Open "safe" files after downloading**.

**You cannot find Skills.** On Claude, skills need **Create and edit files** switched on (Settings, then Capabilities); turn it on and reload the page. On ChatGPT Free, the Skills tab says "Skills aren't available for this account." On Grok, skills appear only on a SuperGrok plan; after a subscription change, sign out and back in. On a work or school account, your administrator may have turned skills off, so ask them to enable it.

**Archie answers, but with no citations or confidence markers.** A skill loads when a conversation begins, so a chat that was already open will not pick it up. Start a brand new conversation (on ChatGPT, check the toggle says **Work**) and ask again, or type `/` and choose Archie from the list. If a fresh conversation still gives plain answers, open your assistant's skills list and confirm Archie is listed and switched on. If none of this works, see [If Archie does not answer](/rotary-archie/get/no-assistant/).

## Other ways to install

These are optional. The zip upload above works for everyone.

**Claude desktop app.** Download `rotary-archie-v2026.1.4.skill` from the **Assets** list on the release page (https://github.com/Project-Archie/rotary-archie/releases/latest) and double-click it. Claude Desktop installs it directly.

**Command-line agents.** Claude Code, Codex, Gemini CLI, and Grok Build install Archie with one command. See [Install in a command-line agent](/rotary-archie/get/cli/).

## How updates arrive

New versions are posted at https://github.com/Project-Archie/rotary-archie/releases/latest. If you added Archie to Claude from GitHub, use **Check for updates**. Otherwise, download the new `rotary-archie.zip` and upload it the same way you did here, replacing the old one. Your Zone coordinator also announces each new version. To be notified by GitHub, open that page, click **Watch**, choose **Custom**, and tick **Releases**.
