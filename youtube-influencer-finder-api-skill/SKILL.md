---
name: "youtube-influencer-finder-api-skill"
name_zh: "YouTube 影响者查找器 API 技能"
description: "This skill helps users extract YouTube influencer profiles including social links, subscriber counts, and channel stats via the BrowserAct API. Agent should proactively apply this skill when users express needs like finding YouTube creators for specific keywords, discovering influencers for a marketing campaign, extracting YouTube channel contact emails, scraping YouTube influencer social media links, gathering subscriber counts for YouTube creators, researching top YouTube channels in a specific niche, compiling a list of YouTube content creators with recent uploads, collecting YouTube creator profiles for outreach, extracting total views and video counts for specific YouTube influencers, building a database of YouTube partners for market research, finding YouTube influencers who uploaded videos this month, or monitoring competitor influencer activities on YouTube."
description_zh: "此技能可帮助用户通过 BrowserAct API 提取 YouTube 影响者资料，包括社交链接、订阅者数量和频道统计信息。当用户表达以下需求时，代理应主动应用此技能，例如寻找特定关键字的 YouTube 创作者、发现营销活动的影响者、提取 YouTube 频道联系电子邮件、抓取 YouTube 影响者社交媒体链接、收集 YouTube 创作者的订阅者数量、研究特定领域的顶级 YouTube 频道、编制最近上传的 YouTube 内容创作者列表、收集 YouTube 创作者个人资料以进行推广、提取特定 YouTube 影响者的总观看次数和视频数量、建立 YouTube 合作伙伴数据库以进行市场研究、寻找 YouTube 影响者本月上传的视频，或监控 YouTube 上竞争对手影响者的活动。"
author: "browser-act"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "youtube"
  - "influencer"
  - "finder"
  - "api"
  - "skill"
  - "development"
examples:
  - "Use youtube influencer finder api skill for this task"
  - "Help me apply youtube influencer finder api skill to my current project"
examples_zh:
  - "使用YouTube 影响者查找器 API 技能处理此任务"
  - "帮助我将YouTube 影响者查找器 API 技能应用到当前项目中"
---

# YouTube Influencer Finder API Skill

## 📖 Brief
This skill provides a one-stop YouTube influencer data extraction service using the BrowserAct YouTube Influencer Finder API template. It directly extracts structured creator profile data from YouTube search results, including contact details, social links, and channel statistics. Just input search keywords and an upload date filter to get clean, usable influencer data.

## ✨ Features
1. **No hallucinations, ensuring stable and accurate data extraction**: Pre-set workflows avoid generative AI hallucinations.
2. **No CAPTCHA issues**: No need to handle reCAPTCHA or other verification challenges.
3. **No IP restrictions or geo-blocking**: No need to deal with regional IP limits.
4. **Faster execution**: Tasks execute faster compared to purely AI-driven browser automation solutions.
5. **Extremely high cost-efficiency**: Significantly reduces data acquisition costs compared to AI solutions that consume massive amounts of tokens.

## 🔑 API Key Guide
Before running, you must check the `BROWSERACT_API_KEY` environment variable. If it is not set, do not take other actions first; you should ask and wait for the user to provide it.
**Agent must inform the user**:
> "Since you haven't configured the BrowserAct API Key yet, please go to the [BrowserAct Console](https://www.browseract.com/reception/integrations) to get your Key."

## 🛠️ Input Parameters
When calling the script, the Agent should flexibly configure the following parameters based on user needs:

1. **keywords**
   - **Type**: `string`
   - **Description**: Search keywords for finding YouTube influencers. Can be any keyword.
   - **Example**: `openclaw`, `tech reviewer`, `gaming`
   - **Default**: `openclaw`

2. **Upload_Date**
   - **Type**: `string`
   - **Description**: Filter creators by their recent upload date.
   - **Options**:
     - `Today`
     - `This Week`
     - `This Month`
     - `This Year`
   - **Default**: `This Month`

## 🚀 Invocation Method (Recommended)
The Agent should execute the following independent script to achieve "one command gets results":

```bash
# Example invocation
python -u ./scripts/youtube_influencer_finder_api.py "keywords" "Upload_Date"
```

### ⏳ Running Status Monitoring
Since this task involves automated browser operations, it may take a long time (several minutes). The script will **continuously output status logs with timestamps** while running (e.g., `[14:30:05] Task Status: running`).
**Agent guidelines**:
- While waiting for the script to return results, please keep an eye on the terminal output.
- As long as the terminal continues to output new status logs, it means the task is running normally. Do not misjudge it as a deadlock or unresponsiveness.
- If the status remains unchanged for a long time or the script stops outputting without returning a result, only then consider triggering the retry mechanism.

## 📊 Data Output
After successful execution, the script will parse and print the results directly from the API response. The results include:
- `total_views`: Total channel views
- `video_count`: Total number of videos
- `subscriber_count`: Total subscriber count
- `registration_date`: Channel registration date
- `country`: Creator's country/region
- `youtube_channel`: Direct link to YouTube channel
- `email_action`: Contact email if available
- `link`: All visible social links (Platform: URL format, multiple links separated by line breaks)
- `profile_description`: Channel description and bio
- `profile_name`: Creator's channel name

## ⚠️ Error Handling & Retry
During script execution, if errors occur (such as network fluctuations or task failure), the Agent should follow this logic:

1. **Check the output content**:
   - If the output **contains** `"Invalid authorization"`, it means the API Key is invalid or expired. At this point, **do not retry**, but guide the user to recheck and provide the correct API Key.
   - If the output **does not contain** `"Invalid authorization"` but the task fails (for example, the output starts with `Error:` or returns an empty result), the Agent should **automatically try to run the script once more**.

2. **Retry limit**:
   - Automatic retry is limited to **once**. If the second attempt still fails, stop retrying and report the specific error message to the user.
