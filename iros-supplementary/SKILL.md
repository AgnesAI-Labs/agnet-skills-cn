---
name: "iros-supplementary"
name_ar: "ملحق IROS"
description: >-
  Use when preparing the IROS video attachment as evidence — the 60-second/10 MB limit, its own deadline, storyboarding uncut real trials and labeled failures, showing playback speed honestly, anonymizing footage under the double-anonymous cycle, and compensating for the fact that IROS provides no supplementary PDF.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iros
  - supplementary
examples:
  - Use iros supplementary for this task
  - Help me apply iros supplementary to my current project
name_zh: "IROS 视频附件准备"
description_ar: "استخدم عند إعداد مرفق فيديو IROS كدليل — حد 60 ثانية/10 MB، وموعده الخاص، ورسم قصة تجارب حقيقية غير مقطوعة وفشل موسوم، وإظهار سرعة التشغيل بصدق، وإخفاء الهوية عن اللقطات في دورة التعمية المزدوجة، والتعويض عن عدم وجود ملف PDF تكميلي في IROS."
description_zh: "专门准备 IROS 的视频附件：在 60 秒、10 MB 的限制内分镜展示未剪辑的真机试验和有标注的失败案例，如实呈现播放速度，在双盲周期内对画面做匿名处理，并弥补 IROS 不提供补充 PDF 的缺口。"
examples_zh:
  - "帮我写一个 60 秒的 IROS 视频分镜脚本，要展示真机试验和失败案例"
  - "视频里出现了实验室和设备标识，双盲投稿前该怎么匿名处理？"
examples_ar:
  - "استخدم ملحق IROS لهذه المهمة"
  - "ساعدني في تطبيق ملحق IROS على مشروعي الحالي"
---

# IROS Supplementary

At IROS the "supplement" is essentially **one short video**, not an appendix. There is no supplementary
PDF, so the video is the only extra channel — and IROS caps it tighter than its siblings. Treat it as a
piece of evidence a reviewer watches *before* reading, not as a highlight reel.

## The video envelope (2026 anchor — reverify)

- **Length:** up to 60 seconds. This is half of ICRA's window; a video cut for ICRA must be re-edited,
  not merely re-uploaded.
- **Size:** up to 10 MB. Encode for clarity within the cap rather than shipping a soft 60 MB export.
- **Format:** mpg / mpeg / mp4.
- **Deadline:** its own date, a few days after the paper — plan for it separately. In 2026 the official
  pages disagreed (March 7 on the Important Dates page, "no later than March 5, 2026 (23:59 PST)" in the
  CFP text); plan to the earlier one.

## What earns its 60 seconds

- **Uncut real trials.** One or two continuous takes of the system doing the task on the real robot beats
  a montage of cuts that hides the seams.
- **At least one labeled failure.** Showing a failure and naming it builds more trust than an unbroken
  string of successes, which reviewers read as cherry-picked.
- **Honest playback speed.** Caption any speed-up ("4x") on screen; silent time compression is a
  credibility leak.
- **Legible conditions.** A caption stating the platform, the task, and that trials are representative
  orients the viewer in the first seconds.

## Storyboard for a 60-second cut

| Seconds | Content | Purpose |
|---|---|---|
| 0-8 | Title card: task, platform, "representative trials"; no author/lab identity | Orient without leaking identity |
| 8-35 | One or two uncut successful trials at honest speed | Show the system actually runs |
| 35-50 | One labeled failure with its cause on screen | Prove honesty; preempt skepticism |
| 50-60 | A condition sweep or second environment, if it fits | Show it is not one lucky setting |

## Anonymizing footage (2026 double-anonymous cycle)

- Crop or blur institute banners, door signs, logo'd safety vests, and building-specific scenery.
- Strip identifying audio (a named voice, a lab intercom) — mute or replace with captions.
- Check file metadata and the filename for author or organization strings before upload.
- Remove any on-screen URL that carries a lab organization name.

## Compensating for the missing PDF supplement

Because there is no appendix, decision-critical material cannot live "in the supplement." The metric
definition, the trial protocol, and the key ablation must be in the paper body. Use the video to *show*
behavior, not to *carry* an argument the body omits — a reviewer who mutes the video should still be able
to evaluate the contribution.

```text
Pre-upload video check:
  duration <= 60 s ?      size <= 10 MB ?      format mp4/mpg/mpeg ?
  uncut real trial shown ?   >=1 labeled failure ?   speed captioned ?
  no lab identity in frames, audio, filename, or metadata ?
  plays on a machine without lab codecs ?
```

## Output format

```text
[Video status] Ready / Needs fixes / Not ready
[Envelope] <s>s / <MB>MB / format / deadline ok?
[Evidence quality] uncut trials? failure shown? speed honest?
[Anonymity] frames/audio/metadata/filename checked?
[Body dependency] what argument must move from video into the paper body?
```
