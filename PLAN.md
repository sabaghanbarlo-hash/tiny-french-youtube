# Plan v3 - Tiny French (written Dec 8, 2026)

This replaces the Nov 2026 growth-test plan (kept as `PLAN-2026-11-growth-test.md`). It is based on the real YouTube Analytics for Oct 15 - Dec 7.

## What the data says
- **Shorts bring the reach:** about 85% of views (about 6,700 of 7,900). But they hold viewers only about 17 seconds.
- **Long videos convert far better.** Stories get a median of 34 views, but viewers watch about 100-130 seconds, and long videos gave about 2 subscribers per 100 views versus 0.3 per 100 from Shorts. So the French stories are the best subscriber machine, even though they are small.
- **Search is real here:** about 14% of views. Top videos are search-style questions: "Polite vs Rude: I want in French" (1,123 views) and "3 Ways to Say Excuse Me" (752).
- **The xp-style Shorts work best** (median 46 views, about 62% average viewed) compared with the older scheduled Shorts (median 25).
- **Posting time is not a lever** (06:00 vs 22:00 UTC: 43 vs 50 median views).
- **Audience:** France is the biggest country (about 17%), then Morocco, Algeria and Uzbekistan; mostly 25-34 and 13-17. Total about 49 subscribers.

## Decisions
1. **Keep the two Shorts a day** (scheduled to Jan 5) and the 8 scene-style videos.
2. **Two stories a week, rewritten for search** (Saturdays and Tuesdays): "French Conversation for Beginners: Ordering Dinner at a Restaurant (A1)". Every activity is shown on screen (eating, trying clothes on, cooking).
3. **Extend the Shorts to Jan 8** with six more in the winning style (polite vs rude, "wrong phrase" hooks, natural expressions).
4. Check all new scripts with Actions > "Check stories (no video)" (it can check the `shorts` folder too).

## Added by this plan
| Date (UTC) | Item |
|---|---|
| Sat Dec 12, 12:00 | Story: Ordering Dinner at a Restaurant (A1) |
| Tue Dec 15, 12:00 | Story: Asking for Directions to the Metro (A1) |
| Sat Dec 19, 12:00 | Story: Buying Clothes and Trying Them On (A1) |
| Tue Dec 22, 12:00 | Story: Buying Train Tickets (A1) |
| Sat Dec 26, 12:00 | Story: Cooking a Soup Together (A1) |
| Tue Dec 29, 12:00 | Story: Making Plans With a Friend (A1) |
| Sat Jan 2, 12:00 | Story: At the Market, Buying Fruit (A1) |
| Tue Jan 5, 12:00 | Story: French Greetings for Beginners (A1) |
| Jan 6-8, 15:00 and 23:00 | 6 Shorts: "je suis plein", 3 ways to say no problem, polite vs rude bill, "bonne nuit" at 8 PM, "je suis delicieux", "ca marche" vs "d'accord" |

12:00 UTC is 13:00 in France (lunch time) and keeps at least 3 hours between each story and the Shorts.

## How we will judge it (check on Dec 22 and Jan 8)
- Keep two stories a week if the median story gets at least 50 views and the stories keep about 100 seconds of watch time. If views stay near 30 but subscribers per video stay high, keep one a week.
- Shorts: aim for a median of at least 60 views (up from 25-46) and at least 55% average viewed.
- Watch the search share (about 14%): the "Polite vs Rude" and "3 ways to say" formats are the model for more explainers.
- Ask Claude for a fresh channel analysis any time; it can read the analytics directly.

## Card Shorts (added Dec 13)

A new kind of Short, `kind: card`: a single learning card with the hosts under it. Four types: **compound** (words that join into a new word, e.g. pomme + de + terre = potato), **quiz** (4 questions, think pause, answer), **what's this?** (pictures and their words) and **twist** (the logical guess is wrong, here is the real word).

- **When:** 2 a week, Wed and Sat at 19:00 UTC (20:00 in France), from Dec 16 to Jan 9: 8 cards. They sit between the 15:00 and 23:00 Shorts.
- **How:** scripts live in `cards/` (same format as the Reels in `tiny-french-story`), `schedule.json` lists them with `"kind": "card"`, and the daily Scheduled publishing run renders them with `tiny-scene-reels/cards` (`--youtube` writes the title, description and thumbnail) and uploads them like every other Short.
- **Why only 2 a week:** the plan above already runs 2 Shorts a day plus stories, and YouTube allows about 6 uploads a day.
- **To judge on Jan 8:** do cards beat the median Short (60 views, 55% viewed)? The compound-word and "false friends" ideas also fit the search-style titles that work here.
- French was written with AI help: have a French speaker check `cards/` before the dates.
