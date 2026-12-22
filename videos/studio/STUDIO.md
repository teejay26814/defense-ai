# AI drama studio: what the research says, and how to set it up

Checked 22 December 2026. "Reported" means a news site or company said it and I could not check it at the source.

## 1. What is getting views

| Example | Reported result | What to learn from it |
|---|---|---|
| Billion Naira Bride (Nigerian, real actors, 60 vertical episodes) | 25 million views in 4 days, 66 million in 3 weeks | A six-month fake marriage. She needs hospital money, he needs his inheritance. She makes her own choices. |
| The Untouchable Security Man (Nigerian, AI-made, TikTok) | About 2 million views in 2 days, episode 1 is about 109 seconds | An AI drama set in Nigeria can travel. One company blog is the only source. |
| Fruit Love Island (AI, TikTok and YouTube) | Episodes averaging over 10 million views | Simple characters people can take sides on. |
| An AI in-law feud ending "was this even or too far?" | 5.9 million views | Ending on a question gives people something to argue about. |
| "He invited his EX to our wedding" as the first line | 1.9 million views | The whole problem in one sentence. |

The other side: a report on 9,227 YouTube AI drama channels puts the average new 2026 video at 5,815 views, with a middle value of 2,854. A few hits take most of the views, so plan for many episodes, not one.

I found no reliable Facebook numbers. Facebook pages can't be opened from here.

### The pattern we will use

1. The whole problem is spoken in the first 3 seconds.
2. One conflict per episode, about 60 to 90 seconds.
3. Something new is revealed every 8 to 12 seconds.
4. The same two or three faces every time.
5. The last 5 seconds are written first, and they open a new question.
6. The caption asks viewers to choose a side.

## 2. What each platform requires

- **Label realistic AI video** on Facebook, Instagram and YouTube. On Meta, unlabelled videos can lose recommendations. A Page that regularly shows an AI-made person also needs the "AI-generated Page" label (on Instagram, "AI-generated profile").
- **YouTube money:** AI is allowed, but generic, repetitive or template videos can't earn, and channels built on them can be removed from the earning programme. Original scripts and a real story protect us.
- No real people's faces or voices, no real bank or company brands, no copied characters.

## 3. Tools

| Job | Tool | State |
|---|---|---|
| Research | Web search | Ready |
| Real YouTube view counts | Monid | Ready, $0.386 left, searches cost well under 1 cent |
| Scripts, prompts, captions | Claude | Ready |
| Character pictures and video | ToAPIs | Ready, $6.05 left |
| Voices | Gemini voices | Ready |
| Phone screens, titles, subtitles, sound, editing | Code | Ready |
| Approval messages | Telegram through n8n | A Telegram login already exists in n8n |
| Facebook, Instagram, YouTube | n8n | **Not connected** |

### What an episode costs (about 51 seconds of generated video, the rest is free code)

| Model | One pass | If every shot is made twice |
|---|---|---|
| Gemini Omni 1.2, 720p ($0.20 a clip, up to 15 s) | $1.20 | $2.40 |
| MiniMax H3, 768p | $2.04 | $4.08 |
| MiniMax H3, 2K | $3.32 | $6.63 |

Add about $0.10 for character pictures, once per series.

## 4. Connecting your accounts

Never send a password or token in chat. You sign in on Facebook's and Google's own pages.

**Step 1: get the accounts ready (you, on your phone)**
1. Facebook: a Page, not a personal profile.
2. Instagram: Settings, then account type, then switch to a professional account. Link it to the Facebook Page.
3. YouTube: a channel with the phone number verified.

**Step 2: first posts by hand, free**
- Meta Business Suite schedules to Facebook and Instagram together.
- YouTube Studio schedules Shorts.
- Claude hands over the video, cover, captions and times. You press schedule.

**Step 3: automatic posting through your n8n**
1. YouTube: add a YouTube login in n8n and sign in with Google. YouTube's notes say that since 2 November 2026, uploads from unreviewed apps are no longer forced to private. Some older pages still say the opposite, so test with an unlisted video.
2. Facebook and Instagram: create an app at developers.facebook.com, then allow it to read your Page, publish to your Page, and publish to Instagram.
3. Claude builds the workflow: finished episode, then a Telegram message with Approve and Reject, then posting to all three. Nothing goes out without Approve.
4. Test each account with one post before turning on the schedule.

Limits are far above what we need: Facebook Reels 30 a day by app, Instagram 50 to 100 (Meta's own pages disagree).

**Step 4: learning from results**
- Every week: views, watch time, shares, comments and where people stop watching.
- Keep the opening style that holds the most viewers and change one thing at a time.
- Posting time: there is no audience data yet. Start at 7:30pm Lagos time and compare it with 12:30pm for two weeks.

## 5. What can't be fully automatic

- Making video spends credit, so each episode needs a budget you agreed to.
- AI video needs checking. Faces, hands and speech go wrong, and some shots need a second try.
- Views can't be promised.

## Sources

- https://guardian.ng/life/film/billion-naira-bride-signals-africas-microdrama-future/
- https://thedailyinfluence.co/posts/nigerias-micro-drama-audience-is-booming-can-its-business-model-keep-up
- https://www.atlascloud.ai/blog/tips/ai-nollywood-movie
- https://en.wikipedia.org/wiki/Fruit_Love_Island
- https://jollytoday.com/youtube-ai-short-drama-report-2026-06/
- https://www.clip-short.com/guides/ai-short-dramas
- https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/
- https://support.google.com/youtube/answer/14328491
- https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- https://developers.google.com/youtube/data/revision_history
- https://developers.facebook.com/documentation/video-api/guides/reels-publishing
- https://developers.facebook.com/documentation/instagram-platform/content-publishing

These were read as search summaries, because the pages themselves can't be opened from here.
