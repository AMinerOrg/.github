<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="AMiner Research Skills: Real Academic Data for AI Agents. AMiner Team, Z.ai / AMiner." src="assets/header-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://github.com/AMinerOrg/aminer-research-skills"><img alt="Skills" src="https://img.shields.io/badge/skills-24-0ea5e9?style=flat-square"></a>
  <a href="https://www.aminer.cn/"><img alt="Try online" src="https://img.shields.io/badge/try_online-AMiner_%E2%86%97-1f6feb?style=flat-square"></a>
  <a href="https://www.aminer.cn/open/docs"><img alt="AMiner Data API" src="https://img.shields.io/badge/AMiner-Data_API_%E2%86%97-22a06b?style=flat-square"></a>
  <a href="https://github.com/AMinerOrg/aminer-research-skills/blob/main/INSTALL.en.md"><img alt="Install" src="https://img.shields.io/badge/install-Claude_Code_%7C_Codex_%7C_OpenClaw-111827?style=flat-square"></a>
  <a href="https://github.com/AMinerOrg/aminer-research-skills/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat-square"></a>
</p>

**Abstract.** AI agents write fluently about research but often get the facts wrong: citations that do not exist, scholars mixed up, SOTA numbers with no source. We release **AMiner Research Skills** [1], an open collection of 24 agent skills that ground every step of the research lifecycle in real academic data from AMiner [2]: papers, scholars, institutions, venues, and patents. Eight end-to-end research workflows run directly in the AMiner web app; all 24 install into a local agent with one command.

**摘要**　AMiner Research Skills 是面向科研全流程的开源 Agent 技能库，共 24 个技能，基于 AMiner 的论文、学者、机构、期刊、专利数据，让 AI 的每一步都有真实数据和可追溯的证据。其中 8 个科研工作流可在 AMiner 网页版直接使用，全部技能都可一行命令装到本地 Agent。

## 1&nbsp;&nbsp;Introduction

Our contributions are threefold:

1. **Real data, not guesses.** Skills query AMiner's academic data [3] instead of relying on what the model remembers, so references, scholars, and results can be checked.
2. **Whole workflows, not single tools.** From picking a topic to answering reviewers, from a thesis proposal to a defense, from prior-art search to a patent draft.
3. **Open and portable.** MIT-licensed `SKILL.md` packages that run in Claude Code, Codex, OpenClaw, and other agents.

## 2&nbsp;&nbsp;Method: the research metro

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/metro-dark.svg">
  <img alt="Research metro map: six transit lines of skills (Survey, Paper, Intelligence, Evidence, Integrity, Thesis &amp; Grant) running on the AMiner data line." src="assets/metro-light.svg" width="100%">
</picture>

<p align="center"><sub><b>Figure 1.</b> Each line is a research journey, each station a skill. ◉ = runs online in AMiner.</sub></p>

<br>

<p align="center"><sub><b>Table 1.</b> Lines and stations. Click a station to open the skill.</sub></p>

| Line | Stations |
|---|---|
| ![Survey](https://img.shields.io/badge/Survey-0ea5a4?style=flat-square) | [Daily Paper](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-daily-paper) → [Deep Search](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-deep-search) → [Deep Reading](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-paper-deep-reading) → [Taxonomy](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/scientific-taxonomy) → [Deep Research](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/deep-research) |
| ![Paper](https://img.shields.io/badge/Paper-1f6feb?style=flat-square) | [Topic Selection](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-topic-selection) → [Deep Reading](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-paper-deep-reading) → [Experiment to Paper](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-experiment-to-paper) → [Paper Writing](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-paper-writing) → [Citation Faithfulness](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/citation-faithfulness) |
| ![Intelligence](https://img.shields.io/badge/Intelligence-22a06b?style=flat-square) | [Deep Research](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/deep-research) → [Contribution Dossier](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-contribution-dossier) → [Patent Intelligence](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-patent-tech-intelligence) |
| ![Evidence](https://img.shields.io/badge/Evidence-e8890c?style=flat-square) | [PDF to Markdown](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-pdf-ocr) → [Experiment Extraction](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-exp-extraction) → [SOTA Finder](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/sota-finder) → [Baseline Finder](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/baseline-finder) → [Related-Work Audit](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/related-work-audit) |
| ![Integrity](https://img.shields.io/badge/Integrity-e5484d?style=flat-square) | [Citation Verifier](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/pdf-citation-verifier) → [Reference Audit](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/structured-reference-audit) → [Citation Faithfulness](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/citation-faithfulness) → [Source Trace](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/paper-source-trace) |
| ![Thesis & Grant](https://img.shields.io/badge/Thesis_%26_Grant-8e4ec6?style=flat-square) | [Advisor Selection](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-advisor-selection) → [Thesis Writing](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-thesis-writing) → [Grant Application](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-grant-application) |
| ![AMiner Data](https://img.shields.io/badge/AMiner_Data-1f2328?style=flat-square) | [Free Academic](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-free-academic) ⇄ [Academic Search](https://github.com/AMinerOrg/aminer-research-skills/tree/main/skills/aminer-academic-search) |

## 3&nbsp;&nbsp;Getting started

<p align="center"><sub><b>Table 2.</b> Three ways in.</sub></p>

| Route | What you get | Start here |
|---|---|---|
| **Online** | The 8 ◉ research workflows in the AMiner web app, no install | [![Try online](https://img.shields.io/badge/Try_online_%E2%86%97-1f6feb?style=for-the-badge)](https://www.aminer.cn/) |
| **Local agent** | All 24 skills in Claude Code, Codex, OpenClaw, and more | [![Install](https://img.shields.io/badge/Install_%E2%86%97-111827?style=for-the-badge)](https://github.com/AMinerOrg/aminer-research-skills#quick-install) |
| **Data API** | Build your own tools on AMiner academic data | [![Get API Key](https://img.shields.io/badge/Get_API_Key_%E2%86%97-22a06b?style=for-the-badge)](https://www.aminer.cn/open/board?tab=control) |

```bash
npx skills add AMinerOrg/aminer-research-skills --agent claude-code --skill '*' --yes
export AMINER_API_KEY="<YOUR_KEY>"   # from the API console above
```

Then describe your task in plain language, for example *"recommend recent highly cited papers on multimodal agents"*, and the agent picks the right skill.

## References

[1] AMiner Research Skills. [github.com/AMinerOrg/aminer-research-skills](https://github.com/AMinerOrg/aminer-research-skills)<br>
[2] AMiner: smart search, AI reading, Res Labs, AI2000. [www.aminer.cn](https://www.aminer.cn/)<br>
[3] AMiner Data API. [www.aminer.cn/open/docs](https://www.aminer.cn/open/docs)

<details>
<summary><b>Cite this work</b></summary>

```bibtex
@misc{aminer_research_skills,
  title        = {AMiner Research Skills: Real Academic Data for AI Agents},
  author       = {{AMiner Team}},
  year         = {2026},
  howpublished = {\url{https://github.com/AMinerOrg/aminer-research-skills}}
}
```

</details>

<p align="center">
  <a href="https://x.com/AMiner_Research"><img alt="X" src="https://img.shields.io/badge/X-%40AMiner__Research-000000?logo=x&logoColor=white&style=flat-square"></a>
  <a href="https://bsky.app/profile/aminerzp.bsky.social"><img alt="Bluesky" src="https://img.shields.io/badge/Bluesky-%40aminerzp-0285FF?logo=bluesky&logoColor=white&style=flat-square"></a>
  <a href="https://www.xiaohongshu.com/user/profile/62947ab80000000021029ebf"><img alt="Xiaohongshu" src="https://img.shields.io/badge/%E5%B0%8F%E7%BA%A2%E4%B9%A6-AMiner--%E7%A7%91%E7%A0%94%E6%90%AD%E5%AD%90-FF2442?logo=xiaohongshu&logoColor=white&style=flat-square"></a>
  <a href="https://www.weibo.com/u/1870858943"><img alt="Weibo" src="https://img.shields.io/badge/%E5%BE%AE%E5%8D%9A-AMiner%E5%AD%A6%E6%9C%AF%E5%A4%B4%E6%9D%A1-E6162D?logo=sinaweibo&logoColor=white&style=flat-square"></a>
  <a href="mailto:report@aminer.cn"><img alt="Email" src="https://img.shields.io/badge/email-report%40aminer.cn-59636e?style=flat-square"></a>
</p>
