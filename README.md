<div align="center">

<img src="https://github.com/user-attachments/assets/14f81794-d093-4c8b-9ffa-ac367a9d8893" alt="YT-Rex-Analytics" width="100%">

<br>

[![Daily YouTube ETL](https://img.shields.io/github/actions/workflow/status/DishantBhere/YT-Rex-Analytics/youtube_update.yml?style=for-the-badge&label=DAILY%20ETL&labelColor=0A2A21&color=3DDC84&logo=githubactions&logoColor=D9F5E5)](https://github.com/DishantBhere/YT-Rex-Analytics/actions)
![Python](https://img.shields.io/badge/PYTHON-3.12-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=python&logoColor=D9F5E5)
![pandas](https://img.shields.io/badge/PANDAS-ETL-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=pandas&logoColor=D9F5E5)
![YouTube](https://img.shields.io/badge/YOUTUBE%20DATA%20API-V3-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=youtube&logoColor=D9F5E5)
![Power BI](https://img.shields.io/badge/POWER%20BI-DASHBOARD-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=powerbi&logoColor=D9F5E5)
![License](https://img.shields.io/badge/LICENSE-MIT-3DDC84?style=for-the-badge&labelColor=0A2A21)

### Tracks the creators worth watching. Every morning. Hands free.

[![DOWNLOAD DASHBOARD](https://img.shields.io/badge/DOWNLOAD%20DASHBOARD%20%E2%86%93-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=powerbi&logoColor=D9F5E5)](https://github.com/DishantBhere/YT-Rex-Analytics/raw/main/powerbi/YT_Creator_Analytics.pbix)
[![OVERVIEW](https://img.shields.io/badge/OVERVIEW-0A2A21?style=for-the-badge&labelColor=3DDC84)](#overview)
[![PREVIEW](https://img.shields.io/badge/PREVIEW-0A2A21?style=for-the-badge&labelColor=3DDC84)](#dashboard-preview)
[![DESIGN](https://img.shields.io/badge/DESIGN-0A2A21?style=for-the-badge&labelColor=3DDC84)](#design)
[![LIVE LINKS](https://img.shields.io/badge/LIVE%20LINKS-0A2A21?style=for-the-badge&labelColor=3DDC84)](#live-links)
[![ARCHITECTURE](https://img.shields.io/badge/ARCHITECTURE-0A2A21?style=for-the-badge&labelColor=3DDC84)](#architecture)
[![QUICK START](https://img.shields.io/badge/QUICK%20START-0A2A21?style=for-the-badge&labelColor=3DDC84)](#quick-start)
[![DEEP DIVE](https://img.shields.io/badge/DEEP%20DIVE-0A2A21?style=for-the-badge&labelColor=3DDC84)](#deep-dive)

</div>
<br>

## Overview

Every morning at 09:00 IST the pipeline pulls fresh stats for 9 data creators from the YouTube Data API v3. It cleans them with pandas, writes 3 CSV tables, commits them back to this repo and emails you a styled HTML report. Power BI reads the CSVs straight from GitHub, so one click on Refresh updates the whole dashboard. No server. No manual runs. No paid service.

<table>
<tr>
<td align="center" width="20%"><h3>9</h3>creators<br>tracked</td>
<td align="center" width="20%"><h3>6,500+</h3>videos<br>analysed</td>
<td align="center" width="20%"><h3>3</h3>clean CSV<br>tables</td>
<td align="center" width="20%"><h3>1</h3>email every<br>morning</td>
<td align="center" width="20%"><h3>0</h3>manual<br>steps</td>
</tr>
</table>

---

## Dashboard preview

<div align="center">

### YouTube Creators Analytics
<img width="100%" alt="YouTube Creators Analytics" src="https://github.com/user-attachments/assets/1658e18e-205c-4003-86cf-a2e19507d5ff" />

<br><br>

### Channel Benchmark
<img width="100%" alt="Channel Benchmark" src="https://github.com/user-attachments/assets/85da2de0-1cab-467b-a485-048928657735" />

<br><br>

### Content Performance
<img width="100%" alt="Content Performance" src="https://github.com/user-attachments/assets/b156cc70-e4f2-45d1-99c4-5d59a5ea4b08" />

<br><br>

### Publishing & Growth
<img width="100%" alt="Publishing and Growth" src="https://github.com/user-attachments/assets/f5918c7d-8432-4fc0-af75-79f6b626d203" />

</div>

---

## Design

Dark green and bright green. Same palette across the logo, banner, README and daily email.

| Role | Hex | Used for |
|:--|:--|:--|
| **Background** | `#1E3930` | Logo field, banner |
| **Deep green** | `#0A2A21` | Badge labels, email header |
| **Accent green** | `#3DDC84` | Title, badges, buttons, highlights |
| **Mint** | `#D9F5E5` | Icons, soft text |

---

## The daily email

Every run ends with an HTML report in your inbox, styled green to match the repo. A failed run sends a red **FAILED** email with a link to the log, so a broken pipeline never goes unnoticed.

| Block | What it shows |
|:--|:--|
| **KPI cards** | Channels, total subscribers, total views, videos tracked, each with the change since the previous snapshot |
| **Top 5 channels** | Ranked by subscribers |
| **Top movers** | Channels with the most views gained between the last two snapshots |
| **Top new videos** | Best performing uploads from the last 7 days |
| **Buttons** | Run log, repo, and a direct dashboard download |

> Preview it locally without sending anything: `DRY_RUN=1 python python/send_report.py` writes `email_preview.html`.

---

## What it answers

| Question | Source table |
|:--|:--|
| Who has the most subscribers and views right now? | `youtube_channels.csv` |
| Which videos perform best on views, likes and comments? | `youtube_videos.csv` |
| How fast is each channel growing day over day? | `youtube_history.csv` |

**Creators tracked:** codebasics, Alex The Analyst, techTFQ, Bas Dohmen | Data Training, LearnWidGiggs, Krish Naik, Darshil Parmar, Ankit Bansal, Analytics with Nags.

---

## Live links

<div align="center">

[![Download Dashboard](https://img.shields.io/badge/DOWNLOAD%20DASHBOARD-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=powerbi&logoColor=D9F5E5)](https://github.com/DishantBhere/YT-Rex-Analytics/raw/main/powerbi/YT_Creator_Analytics.pbix)
[![Datasets](https://img.shields.io/badge/DATASETS-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=files&logoColor=D9F5E5)](https://github.com/DishantBhere/YT-Rex-Analytics/tree/main/data)
[![GitHub Actions](https://img.shields.io/badge/GITHUB%20ACTIONS-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=githubactions&logoColor=D9F5E5)](https://github.com/DishantBhere/YT-Rex-Analytics/actions)
[![Report PDF](https://img.shields.io/badge/REPORT%20PDF-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=adobeacrobatreader&logoColor=D9F5E5)](https://github.com/DishantBhere/YT-Rex-Analytics/blob/main/YT_Creator_Analytics.pdf)

</div>

---

## Architecture

```mermaid
flowchart LR
    A[YouTube Data API v3] --> B[youtube_etl.py<br/>pandas clean]
    B --> C[(3 CSVs in /data)]
    C -->|git push by bot| D[GitHub repo]
    D -->|raw URL| E[Power BI report]
    C --> F[send_report.py]
    F -->|Gmail SMTP| G[Daily HTML email]
    H{{GitHub Actions<br/>09:00 IST}} -.triggers.-> B
    H -.triggers.-> F

    style A fill:#3DDC84,color:#0A2A21,stroke:#1E3930
    style B fill:#0A2A21,color:#D9F5E5,stroke:#3DDC84
    style C fill:#0A2A21,color:#D9F5E5,stroke:#3DDC84
    style D fill:#0A2A21,color:#D9F5E5,stroke:#3DDC84
    style E fill:#D9F5E5,color:#0A2A21,stroke:#3DDC84
    style F fill:#0A2A21,color:#D9F5E5,stroke:#3DDC84
    style G fill:#3DDC84,color:#0A2A21,stroke:#1E3930
    style H fill:#1E3930,color:#D9F5E5,stroke:#3DDC84
```

**Design rule:** Python makes CSVs and the email. Power BI only visualises. GitHub Actions glues it together. Nothing is edited by hand.

| Stage | File | What happens |
|:--|:--|:--|
| **Extract** | `youtube_etl.py` | YouTube Data API v3, videos fetched in batches of 50 |
| **Transform** | `youtube_etl.py` | Cast ints and dates, dedupe, per-channel fallback |
| **Load** | `youtube_etl.py` | Atomic CSV write, one history row per channel per day |
| **Commit** | `youtube_update.yml` | Bot pushes `data/*.csv` back to the repo |
| **Notify** | `send_report.py` | HTML email over Gmail SMTP |
| **Orchestrate** | `youtube_update.yml` | Daily cron, 09:00 IST |

### Daily timeline

```text
09:00 IST  Action starts
   |       1. Extract    YouTube API, batches of 50 videos
   |       2. Clean      ints, dates, dedupe
   |       3. Load       atomic CSV write
   |       4. Commit     bot pushes data/*.csv
   v       5. Email      HTML report to your inbox
09:10 IST  Hit Refresh in Power BI, new numbers are live
```

---

## Quick start

<details>
<summary><b>See the dashboard in a minute</b></summary>

<br>

1. [Download `YT_Creator_Analytics.pbix`](https://github.com/DishantBhere/YT-Rex-Analytics/raw/main/powerbi/YT_Creator_Analytics.pbix)
2. Open it in [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free, Windows).
3. Click **Home, then Refresh**. If asked for credentials, pick **Anonymous** and **Connect**.

No account, no API key. The repo is public and the CSVs are read anonymously.

</details>

<details>
<summary><b>Run it locally</b></summary>

<br>

**You need:** Python 3.12+ and a [YouTube Data API v3 key](https://console.cloud.google.com/apis/library/youtube.googleapis.com).

```bash
git clone https://github.com/DishantBhere/YT-Rex-Analytics.git
cd YT-Rex-Analytics
pip install -r requirements.txt
```

Create `.env` in the project root (already git-ignored):

```text
YOUTUBE_API_KEY=your_key_here
```

```bash
python python/youtube_etl.py
```

</details>

---

## Deploy your own copy

<details>
<summary><b>Setup steps</b></summary>

<br>

1. Fork or clone this repo.
2. **Settings, Secrets and variables, Actions.** Add these repository secrets:

   | Secret | Value |
   |:--|:--|
   | `YOUTUBE_API_KEY` | your API key |
   | `MAIL_USER` | Gmail address that sends the report |
   | `MAIL_PASS` | Gmail **app password** (needs 2FA, no spaces) |
   | `MAIL_TO` | recipient, comma separated for several |

3. **Settings, Actions, General, Workflow permissions:** set to **Read and write**.
4. **Actions** tab, *Daily YouTube ETL*, **Run workflow** to test.

**Track your own channels.** Edit `CHANNELS` in `python/youtube_etl.py`:

```python
CHANNELS = {
    "UC_channel_id_here": "Channel Name",
}
```

> Never commit keys or passwords. Keep them in Secrets or `.env`.

</details>

---

## Project structure

<details>
<summary><b>File tree</b></summary>

<br>

```text
YT-Rex-Analytics/
├── .github/workflows/
│   └── youtube_update.yml         daily automation
├── data/
│   ├── youtube_channels.csv       latest channel stats
│   ├── youtube_videos.csv         latest video stats
│   └── youtube_history.csv        daily snapshots, grows every day
├── powerbi/
│   ├── YT_Creator_Analytics.pbix  ready to open
│   ├── YT_Creator_Analytics.pbip  git-friendly source project
│   ├── *.Report/                  report definition
│   └── *.SemanticModel/           data model
├── python/
│   ├── youtube_etl.py             extract, clean, write CSV
│   └── send_report.py             builds and sends the HTML email
├── YT_Creator_Analytics.pdf       dashboard export
├── dishantlogo.png                project logo
├── requirements.txt
└── README.md
```

</details>

---

## Deep dive

<details>
<summary><b>Data model</b></summary>

<br>

| Table | Grain | Columns |
|:--|:--|:--|
| `youtube_channels` | one row per channel, latest | `Channel_ID` `Channel_Name` `Subscribers` `TotalVideos` `Views` `playlist_id` |
| `youtube_videos` | one row per video | `VideoID` `Channel_ID` `Channel_Name` `VideoTitle` `Published_date` `Views` `Likes` `Comments` |
| `youtube_history` | one row per channel per day | `Snapshot_Date` `Channel_ID` `Channel_Name` `Subscribers` `TotalVideos` `Views` |

`Channel_ID` joins all three tables.

</details>

<details>
<summary><b>Built to not break</b></summary>

<br>

| Safety rule | Why it matters |
|:--|:--|
| **Atomic writes** | CSVs go to a temp file, then replace. A crash never leaves a half-written file. |
| **Empty API guard** | If the API returns nothing, the run aborts and old CSVs stay untouched. |
| **Per-channel fallback** | One channel fails, its old rows are kept while the rest update. |
| **One row per day** | Re-running on the same day overwrites that day, never duplicates it. |
| **No commit on failure** | A failed ETL pushes nothing. |
| **Failure email** | The mail step uses `if: always()`, so you hear about errors too. |
| **Rebase conflict safe** | The bot rebases with `-X theirs`, so fresh generated CSVs win over a stale copy. |

</details>

<details>
<summary><b>Keeping the dashboard fresh</b></summary>

<br>

| Step | When |
|:--|:--|
| Action updates CSVs and sends the email | Daily, 09:00 IST |
| GitHub raw cache settles | about 5 min after the commit |
| You click **Refresh** in Power BI | any time after 09:10 IST |

Raw URLs never change. Same link, new contents, so the layout stays as you built it.

</details>

<details>
<summary><b>Troubleshooting</b></summary>

<br>

| Problem | Fix |
|:--|:--|
| Power BI: *Unable to connect to the remote server* | Open a raw CSV URL in the browser. If it fails, change DNS to `1.1.1.1` or `8.8.8.8`, or toggle VPN. |
| Power BI asks for credentials | Set **Anonymous** in *Data source settings*. |
| `git push` returns 403 in Actions | Set workflow permissions to **Read and write**. |
| `CONFLICT (content)` during rebase in Actions | Someone pushed while the run was going. The `-X theirs` rebase in the workflow handles it. |
| `git push` rejected locally | Run `git pull` first. The bot commits data daily. Better: never commit `data/*.csv` by hand. |
| `MAIL_USER / MAIL_PASS / MAIL_TO missing` | Secrets are per repo. Add all three to this repo. |
| `SMTPAuthenticationError` | Use a Gmail app password, pasted without spaces. |
| `quotaExceeded` or API 403 | Enable YouTube Data API v3 and check key restrictions. |
| Subscribers delta always `+0` | YouTube rounds public subscriber counts, so daily change is often zero. Views gained is the reliable growth signal. |

</details>

---

## Roadmap

- [x] Daily automated ETL with safe writes
- [x] Daily HTML email report with failure alerts
- [x] 4 page Power BI dashboard
- [ ] More creators and a category dimension
- [ ] Engagement rate and upload frequency metrics
- [ ] Data quality checks inside the ETL
- [ ] Live web version of the report

---

## Tech stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=python&logoColor=D9F5E5)
![pandas](https://img.shields.io/badge/pandas-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=pandas&logoColor=D9F5E5)
![google-api-python-client](https://img.shields.io/badge/google--api--python--client-3DDC84?style=for-the-badge&labelColor=0A2A21)
![YouTube Data API](https://img.shields.io/badge/YouTube%20Data%20API%20v3-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=youtube&logoColor=D9F5E5)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=githubactions&logoColor=D9F5E5)
![Gmail SMTP](https://img.shields.io/badge/Gmail%20SMTP-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=gmail&logoColor=D9F5E5)
![Power BI](https://img.shields.io/badge/Power%20BI-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=powerbi&logoColor=D9F5E5)

</div>

---

<div align="center">

### License

[![MIT License](https://img.shields.io/badge/LICENSE-MIT-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=opensourceinitiative&logoColor=D9F5E5)](LICENSE)

### Built by

[![Dishant Bhere](https://img.shields.io/badge/BUILT%20BY-DISHANT%20BHERE-3DDC84?style=for-the-badge&labelColor=0A2A21&logo=github&logoColor=D9F5E5)](https://github.com/DishantBhere)

If this saved you time, a star helps.

</div>
