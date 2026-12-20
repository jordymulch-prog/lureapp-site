# Lure Instagram: content plan (approved by Jordy 20 Nov 2026, made human-first on 22 Nov 2026)

**STOPPED 20 Dec 2026 (Jordy): the GTA 6 world series and every post list below are history. Choose posts from `tools/ig/strategy.md`. Budget, posting note, map accuracy and hours check below still apply.**

**Read `tools/ig/lure-marketing.md` section "Comments + selling" (24 Nov 2026) first. It overrides anything below that conflicts with it.** Then read `ig/learnings.md` (playbook + open experiment) and follow `tools/ig/skills/learning/SKILL.md`; the loop may rework upcoming posts below when the data says so.

Post the next post in this list that is not yet in `ig/log.json` (match on the "plan" field). After post 10, write a new list of 10 in the same style, based on what performed best (reach, shares, saves, comments in the log), and keep going.

## GTA 6 WORLD SERIES (Jordy 4 Dec, rule 0 in ig/learnings.md: goes above every list below)
Every post = GTA 6 side-quests format (hook card "GTA 6 map: huge. [City] on a [day]:" → 3 real spots for that city from public.venues (not hidden; tip verbatim if any, else name + type as in the DB) → real Lure map → "1, 2 or 3? Comment the number." → 'Free on iPhone'), 0 credits, ~14 s. Hashtags per city.

| # | date | plan id | city / hook | status |
|---|---|---|---|---|
| G1 | Sat 5 Dec | G1 | London on a Saturday night | DONE 5 Dec 11:53 UTC (media 18133050874831468) |
| G2 | Sun 6 Dec | G2 | New York on a Sunday | DONE 6 Dec 11:50 UTC (media 18087547004651233) |
| G3 | Mon 7 Dec | G3 | Paris on a Monday | DONE 7 Dec 17:49 UTC (media 18147897220593994) |
| G4 | Tue 8 Dec | G4 | Berlin on a Tuesday | DONE 8 Dec 17:48 UTC (media 18135812803915645) |
| G5 | Wed 9 Dec | G5 | Barcelona on a Wednesday | DONE 9 Dec 17:57 UTC (media 17945732238401525) |
| G6 | Thu 10 Dec | G6 | Miami on a Thursday | POSTED 10 Dec 17:51 UTC (media 17867951064693775) |
| G7 | Fri 11 Dec | G7 | **Amsterdam on a Friday (control, moved up from G8 on 10 Dec)**: Rijks, Muziekgebouw, Paradiso with team tips verbatim. KEY TEST: city effect or format aged? | POSTED 11 Dec (media 17915065254303574) |
| G8 | Sat 12 Dec | G8 | Tokyo on a Saturday night. G7 Amsterdam had reach 9 (<30), so the ready file was shelved and G8 was REBUILT with fresh visuals + own new beat (E16, ig/g8-tokyo-b.mp4) | POSTED 12 Dec 11:53 UTC (media 18132099400913572) |
| G9 | Sun 13 Dec | G9 | **'GTA 6: Game of the Year.' New York on a Sunday night** (E17: new GTA 6 line after the GOTY win of 10 Dec; visuals + beat = G8 B). Experimental Cocktail Club, The Bitter End, Webster Hall | POSTED 13 Dec ~12:50 UTC (media 17918387331287106) |
| G10 | Wed 16 Dec | G10 | Los Angeles on a Wednesday (fresh visuals + own beat2; 14-15 Dec were missed): Bottega Louie, Zebulon L.A., Echoplex | POSTED 16 Dec 17:55 UTC (media 18005237985044979) |
| G11 | Thu 17 Dec | G11 | Madrid on a Thursday: LobByto Cocktail Bar, Bodega de la Ardosa, La Riviera | POSTED 17 Dec 17:52 UTC (media 18069554870524867) |
| G12 | Fri 18 Dec | G12 | Lisbon on a Friday night: Onda Cocktail Room, Botequim, Vortex (first true city map) | POSTED 18 Dec 15:53 UTC (media 18083695517759149) |
| G13 | Sat 19 Dec | G13 | **E19: "GTA 6 has side quests. So does Berlin tonight:"** Schleusenkrug (dinner, Tiergarten), Queso y Jamon Cocktails & Tapas (cocktails, Prenzlauer Berg), Frannz Club (bar, Prenzlauer Berg). ig/g13-berlin.mp4, no weekday in the hook | READY |
| G14 | Sun 20 Dec | G14 | **E19 again: "GTA 6 has side quests. So does Rome tonight:"** (DB 18 Dec, hours cover Sunday evening): Zi Rosetta - Ristorante Osteria Romana (dinner), Harry's Bar (bar, no hours in DB), Klang Roma (bar). NOT Piper Club (DB: currently closed) or Cencio la Parolaccia (closed on Sundays) | |
| G15+ | 21-26 Dec | G15.. | Milan, Prague, Copenhagen, Rotterdam, Toronto, Sydney, Dubai (check city + spots + osm_hours in the DB first; hook line = winner of E19 vs "map: huge") | |
| NYE | 27-31 Dec | NYE1.. | E18: same skeleton, hook "New Year's Eve plan: none. / [City] on 31 December:" (GTA 6 is fading); no opening-hours or event claims | unless Jordy says no |
After G7: keep going with other cities (Madrid, Lisbon, Los Angeles, Rome, Milan, Prague, Copenhagen, Dubai, Sydney, Toronto, Rotterdam, now and then Amsterdam); pick the cities with the most reach more often. Variation one thing at a time (city, day, or GTA 6 line such as "GTA 6 has side quests. So does [City] tonight:"). Stop only after 2 posts in a row under 30 reach, and then show Jordy the numbers first.
POSTING NOTE (9 Dec): push first, then wait until the 'pages build and deployment' run for that commit is completed (gh api repos/jordymulch-prog/lureapp-site/actions/runs?per_page=1) BEFORE the first create_video_post. A too-early try makes lureapp.nl cache the 404 and later tries fail with container ERROR; then add ?v=<date> to video_url and cover_url.
MAP ACCURACY (17 Dec): the app screenshot is Amsterdam, so G1-G6 and G8-G11 showed Amsterdam streets behind 'On the Lure map: [other city]'. From G12 on: quest cards use `spots` (all visible DB spots of that city with lat/lng) + `km`, and the phone scene gets `note: "App screen shown: Amsterdam"`. Best fix: a real screenshot of Lure opened on another city (asked Jordy 17 Dec).
HOURS CHECK (18 Dec): always read `osm_hours` of a spot before planning it; skip spots that are closed (that day or permanently), above all with a "tonight" hook.
STOP-CHECK (18 Dec): G3 16, G4 28, G5 2, G6 2, G7 13, G8 28, G9 10, G10 6 = eight judged posts in a row under 30 (G11 Madrid early 7). Numbers + one ask (real clips, E20) to Jordy an eighth time; format unchanged until he decides.
STOP-CHECK (17 Dec): judged streak unchanged (G3-G9, seven under 30); G10 Los Angeles early (24 h) reach 6, skip 66.7 %. Numbers + options to Jordy a seventh time; format unchanged until he decides.
STOP-CHECK (16 Dec): G3 16, G4 28, G5 2, G6 2, G7 13, G8 28, G9 10 = seven judged posts in a row under 30. Numbers + options to Jordy a sixth time; format unchanged until he decides.
STOP-CHECK (13 Dec): G3 16, G4 28, G5 2, G6 2, G7 13, G8 27 (early, 25 h) = six in a row under 30; numbers to Jordy a fifth time. Hopeful sign: G8 Tokyo B (fresh visuals) skip 59.3 % (best ever), day reach 30. Format unchanged until Jordy decides.
STOP-CHECK (12 Dec): G3 16, G4 28, G5 2, G6 2, G7 Amsterdam 9 (early) = five in a row under 30, Amsterdam control included; numbers to Jordy a fourth time. Format unchanged until he decides; inside the format: fresh visuals (G8 B) and a fresh GTA 6 line (G9).
STOP-CHECK (11 Dec): G3 16, G4 28, G5 2, G6 1 (early) = four world-city posts in a row under 30; numbers to Jordy a third time. Still no decision from him in the repo; series unchanged.
STOP-CHECK (9 Dec): G3 Paris 16 (judged) + G4 Berlin 28 (24 h, early) = very likely 2 in a row under 30. Numbers sent to Jordy 9 Dec; the series continues unchanged until he decides (no own format switch).
DB note (5 Dec): most world cities have exactly 10 visible spots and 0 team tips; only Amsterdam (12) and Groningen (7) have tips. home-safe-pov is SHELVED (not posted).

## Budget
Jordy gives max **200 Higgsfield credits per month**. Up to 20 Nov, 110 were used; about 90 are left until 20 Dec. Before generating, check the balance and the estimate. If a post would leave less than the credits needed for the remaining planned crew videos, make the cheaper version (real app, design, one shot instead of three). Never buy credits.

## The crew (virtual, AI). BACK ON (24 Nov 2026)
> Paused 22 Nov, switched back on by Jordy on 24 Nov: followable characters got the most reach. Use them in fixed series (see the posts below), one 6 s Kling shot per Reel (12 credits) to stay in budget.

Same faces every time.
Always start crew shots from these Higgsfield stills (use the job id as `start_image` with Kling 3.0, `sound: on`):

| Name | Role | Look | Still (job id) | Local copy |
|---|---|---|---|---|
| Daan | host, holds the mic | 23, curly brown hair, orange hoodie | 629b8a96-9533-4877-9839-44d95af6bc79 | ig/jobs/crew/host.png |
| Mila | cities | 24, dark hair in bun, round glasses, cream sweater | 9418c68c-1dbe-4bfd-abd7-649edd60ad06 | ig/jobs/crew/mila.png |
| Yusuf | product | 26, short beard, denim jacket, white tee | 241e7c5b-2857-4524-9d6f-1e12a670d3bb | ig/jobs/crew/yusuf.png |
| Lotte | community | 22, wavy blonde hair, striped colourful sweater | fd6bb0c5-43ee-4a2e-9911-ab43bce4aa15 | ig/jobs/crew/lotte.png |

Setting: Lure HQ, a startup office in an Amsterdam canal house (warm wood, plants, canal windows, orange wall with neon lines, wall screen with a city map). For scenes elsewhere (bar, street, event), generate a new still with nano_banana that describes the same person precisely, then animate it.

Rules: the crew may act out scripted stories ("I met my best friend at an ESN party, we scanned each other on Lure"), like actors in a commercial. Do NOT write anything about AI in the caption. Instagram has its own "AI-label toevoegen" switch for realistic AI photos and videos; Windsor.ai cannot set it, so Jordy switches it on himself. In your report, remind him which post needs the AI label. Facts they say about the app or numbers must be true (check the database).

Kling 3.0 costs: 6 s = 12 credits, 8 s = 16 credits (std, sound on). One speaker per shot works best; the interviewer can ask from off-screen. Interview layer: `scenes.py` type `caption` (question on top, name tag). Cut with `edit.py` (`"audio": true` keeps the speech, music at `"music_volume": 0.12`).

## Realism first (Jordy, 21 Nov 2026)
Jordy wants the images AND the voices as realistic as possible. Treat this as a hard quality gate for every crew shot:
- **Images:** prompt like a real phone or documentary camera: natural daylight or practical lamps, slight handheld movement, real skin texture, no plastic glow, no over-smooth faces, no perfect symmetry, normal clothes with creases. Keep motion small and natural (talking, a nod, a hand gesture); no big camera moves or fast actions, those break faces and hands.
- **Voices:** describe the voice in the Kling prompt every time and keep it the same per person (Daan: warm, relaxed, young Dutch man speaking English with a light Dutch accent; Mila: calm, clear, light Dutch accent; Yusuf: friendly, low, Amsterdam accent; Lotte: bright, quick, light Dutch accent). Casual spoken English with small pauses and contractions; never announcer or ad-read tone. Lines short (max ~12 words per 6 s shot) so the speech isn't rushed.
- **Check before posting:** extract frames every 0.5 s around faces and hands; look for warped hands, teeth, eyes, jumping faces, a face that doesn't match the still, lips that don't move with the speech. If a shot fails, regenerate it once (within budget) or cut it and use app scenes instead. Never post a shot that looks fake. You cannot listen to audio yourself: keep the speech short and natural by prompt, check the lip movement on frames, and in your report ask Jordy to tell you if a voice sounds off.

## The 10 posts (revised 24 Nov 2026: crew series, every post asks for comments and sells Lure)
Budget on 24 Nov: 73 credits until 20 Dec. One 6 s Kling 3.0 shot = 12 credits, a nano_banana still = 1. Posts 4-8 use ~61. If the balance is below what a post needs, make the 0-credit version: the crew still (subtle zoom in `scenes.py`/`edit.py`), real app scenes, text on screen, same comment prompt. Never buy credits.

| # | plan id | Format | Idea | Comment prompt | Credits |
|---|---|---|---|---|---|
| 1 | hq-interview | Reel 32 s | DONE 21 Nov (crew interview). Best so far: 81 reach, 1 share. | | 0 |
| 2 | group-chat | Reel 13 s | DONE 22 Nov (Lotte). | | 17 |
| 3 | four-taps | Carousel | DONE 23 Nov (real app). 1 reach after a day: plain info carousels don't work. | | 0 |
| 4 | ask-hq-2 | Reel 15 s | Series **"Ask Lure HQ"** ep. 2. Daan asks from off-screen: "First thing you do in a new city?" Mila (6 s): "I open Lure and check where everyone's going tonight." → real map scene → prompt → end card. | "Your first move in a new city? And what should we ask the crew next?" (caption keeps one question: the first) | 12 |
| 5 | daans-pick | Reel 15 s | Series **"Daan's pick"**. Daan (6 s) holds up two fingers: "Two spots for tonight. You pick." → two REAL Amsterdam spots from the database (name + type), shown on the real map → "A or B?" | "A or B? Comment the letter." | 12 |
| 6 | lotte-friday-1 | Reel 15 s, post on Friday | Series **"Lotte's Friday"** ep. 1. 8 PM, group chat silent. Lotte on her sofa (6 s): "Nobody decides. So I'm opening the vote." → real Lure Drop vote scene ("Where are we going tonight?", vote till 21:00) → "Bar or club? You decide where she goes next Friday." | "Bar or club?" | 12 |
| 7 | mila-maps | Reel 15 s | Series **"Mila maps the city"**. New nano_banana still of Mila by an Amsterdam canal at night (same look), animated 6 s: "Three spots in Amsterdam I'd send you to." → 3 real spots from the database with the Lure team tip, on the real map → "Which city should I do next?" | "Which city next? Name it." | 13 |
| 8 | yusuf-feature | Reel 12 s | Series **"Yusuf, feature of the week"**. Yusuf (6 s): "You can send one friend your live location until you're home." → real Get home safe / Friends screen → "What should we build next?" (no promise that we will). | "What should we build next? One sentence." | 12 |
| 9 | results-1 | Reel or carousel, 0 credits | **"You picked"**: results of posts 5 and 6 from the REAL comments (counts only, no usernames). No votes? Say so honestly and ask again. Crew stills + real app + end card. | "Next round: vote again below." | 0 |
| 10 | lotte-friday-2 | Reel 15 s, post on Friday | "Lotte's Friday" ep. 2: Lotte goes where the comments sent her (bar or club; if no votes: she picked, say so). New still + 6 s shot only if the balance allows, else the 0-credit version. Ends with the next A/B choice. | next A/B | 0-13 |

**Ready posts (24 Nov):** an entry in `ig/log.json` with `"status": "ready"` is already made (video, cover, caption). On its `ready_for` date (or later, if a run was missed) the run posts THAT file via Windsor instead of making a new post, then sets `"status": "posted"` and the media_id. First check with Windsor that nothing was posted today already (no double posts). Posts marked "post on Friday" are only used on a Friday; on other days take the next post.

**Fri 27 Nov: NO automated post.** Jordy posts gta-friends himself in the Instagram app (with a song from Instagram's library). The 27 Nov run only does the learning part. If Windsor shows no post from him by the next run, mention it to Jordy and continue with the queue.

**MORE LIFE update (27 Nov, Jordy):** every post below is now made in the lively format of `lure-marketing.md` "MORE LIFE" (outdoors, multi-shot, cuts every 1-2 s, push-ins, loud beat, our own open-world HUD; trend hooks allowed by name, never their assets). Budget stays 200/month: Higgsfield balance 26 credits on 27 Nov until 20 Dec = **one more full crew Reel (~15 cr)**, the rest 0-5 credit lively posts that re-cut footage we already have. Reworked queue:
- Fri 27 Nov: **daans-pick-2** (ready; GTA 6 hook, Daan street → bar → club, "A or B?").
- Sat 28: DONE (posted 28 Nov, 0 credits, media 17970664512199774). **mila-maps** as 0-2 credit version: real Lure map zooms into 3 real Amsterdam spots (database, team tips), kinetic text, HUD "Side quests", "Which city next? Name it." No new Kling.
- Sun 29: DONE (posted 29 Nov, 0 credits, media 18080307113438432, file ig/home-safe.mp4; Yusuf not shown, rule 8). **yusuf-feature** 0-credit. FACT CHECK 28 Nov (app code `src/app/home-safe.tsx`): Get home safe is NOT live location. It sends ONE friend your current location as a map link through WhatsApp/iMessage ("Heading home now. I'll text you when I'm in."), then one tap on "I'm home" tells them you made it; Lure never stores where you walk. Line to use: "Send one friend where you are. One tap when you're home." No App Store screenshot of this screen exists: rebuild it only with the exact texts from the code, or ask Jordy for a screen recording. **E8 B**: open on a real app screen with the hook line on top (vs mila-maps text card). "What should we build next?"
- Mon 30: **side-quests-2** is READY in the log (29 Nov): same side-quests format as mila-maps (our best post: reach 106, skip 67 %) with 3 other real Amsterdam spots, only the prompt changes (E3: "1, 2 or 3? Comment the number."). results-1 is DROPPED: daans-pick was never posted, so there are no votes to report. Old text: **results-1** 0-credit: re-cut daans-pick-2 footage: "You picked A/B" with the REAL comment counts (or honestly: "No votes yet, so Daan picked"), then the winner shot.
- Tue 1-Thu 3 Dec: new list (posts 11+), lively 0-5 credit versions, December hooks (exam week, Sinterklaas 5 Dec, Christmas markets). Candidate (27 Nov research): **"Lure night calendar"**, 1-24 Dec, every day one door opens on a REAL spot from the Lure map (database + team tip), hard cuts, one-word question ("Been here? Yes/no"). 0 credits. Decide in the 30 Nov run (weekly review). 29 Nov learning: the side-quests format (meme hook card + real spots) is the leader, so the calendar idea fits it (one real spot per door); GTA 6 hooks only until ~3 Dec.
- Mon 30: DONE (posted 30 Nov 18:49, media 17999593347108614, E3).

## Posts 11-20 (rewritten 30 Nov evening after Jordy: more AI people, varying young people, something different every post, budget stays 200)
Read `lure-marketing.md` "PEOPLE + VARIETY" first. Never two posts in a row of the same kind. Credits: ~21 left after no-plan until 20 Dec (check balance first; cheapest people shot = Seedance 2.0 Mini 5 s 720p no audio, 5 cr; Hailuo 2.3 fast 6 s, 4 cr; a nano_banana still ~1 cr). If a planned people post doesn't fit the budget, swap it with a 0-credit kind that differs from yesterday's.
Spot facts (DB, 30 Nov): Amsterdam 50 spots, 12 with a team tip; unused tipped: Holtkamp, Muziekgebouw, Paradiso (all in on-hold side-quests-3), Rijks, Blauwe Theehuis, 't Mandje. Never write a "team tip" ourselves.

| # | date | plan id | kind | Idea | Prompt (one-word answer) | cr |
|---|---|---|---|---|---|---|
| 11 | Tue 1 Dec | no-plan | AI people video | READY. 4 friends on an Amsterdam street at night, staring at phones: "Group chat: 99+ messages. Plan: none." → "21:00. Still on the street." → real map: "Can't decide? Amsterdam votes. At 21:00 one spot wins" → question | "Minutes, hours or never?" | 5 |
| 11 | | | | DONE 1 Dec 17:48 UTC (media 18110483987636577). Early: reach 21, skip 90.5 %. | | |
| 12 | Wed 2 Dec | chat-meme | chat/POV meme, 0 cr | DONE 2 Dec 17:54 UTC (media 18112322957353946, E12). Group chat "idk, you pick" → "2 hours later: still idk." → real map "Skip the idk. See where your friends already are." | "Are you the idk friend? Yes or no." | 0 |
| 13 | Thu 3 Dec | photo-dump | DONE 3 Dec 17:53 UTC as 0-credit hot-take scoreboard 'pre-drinks' (media 18224702242357490, E9): Higgsfield refused all generations (grace-period limit). Original idea below kept for when credits work. AI photo-dump | **Frame 1 = hook text card (rule 1, 2 Dec), photos from ~1.5 s.** Hook card: "Pre-drinks > the actual night." Then 4-5 AI phone photos of one night out (pre-drinks, street, bar, late snack), hard cuts on the beat; app moment = map with friends out. **E9**: opinion prompt | "Pre-drinks are better than the actual night. Agree or disagree?" | 4-5 |
| 14 | Fri 4 Dec | this-or-that | A/B pick, 0 cr | DONE 4 Dec 15:48 UTC (media 17976157635193010, E14). SWAPPED 3 Dec (Higgsfield blocked): Friday edition. Hook card first (full-screen, rule 1): "Friday. One spot. Pick." → two real tipped spots split-screen (e.g. Blauwe Theehuis vs 't Mandje, team tips verbatim, check DB) → real map → question | "A or B?" | 0 |
| 14b | when Higgsfield works again | friday-people | AI people video | Hook text card first (rule 1), people from ~1.5 s. Friday 20:00: friends getting ready / on a tram, one opens Lure and sees which friends are out on the map → they go | "Bar or club?" | 5 |
| 15 | Sat 5 Dec | home-safe-pov | feature POV, 0 cr | READY (made 4 Dec, E15): hook card "“Text me when you’re home.” / You, at 3 AM:" (open loop, rule 13) → Noor's unanswered texts → Lure writes the message → I'm home → doesn't track → "Do you actually text when you're home? Yes or no." | "Yes or no" | 0 |
| 15b | Sun 6 Dec or later | pakjesavond | meme card + real spots, 0 cr | MOVED 4 Dec (same kind as this-or-that; Sinterklaas is over after 5 Dec, so rework the hook or drop). If used: open-loop card (rule 13) | meme card + real spots, 0 cr | Sinterklaas: "Pakjesavond: done. Now what?" → 3 real spots (side-quests-3 spots, tips verbatim) | "1, 2 or 3?" | 0 |
| 16 | Sun 6 Dec | (moved) | | this-or-that moved to Fri 4 Dec. Sun 6 Dec: friday-people/people post if Higgsfield works, otherwise home-safe-pov (0 cr, no two kinds in a row) | | |
| 17 | Mon 7 Dec | exam-people | AI people video | Hook text card first (rule 1). Exam week: student in a library at 22:00 shuts the laptop, friends outside the window wave → map. Hook: "Exam season and one night out. These can coexist btw." | "Library or bar tonight?" | 4-5 |
| 18 | Tue 8 Dec | (moved) | | home-safe-pov moved to Sat 5 Dec. Tue 8 Dec: candidate "Dear Santa, all I want is a group chat that actually picks a spot:" → city vote (0 cr, open-loop card, rule 13) | | |
| 18-old | | home-safe-pov | feature POV, 0 cr | POV text: "3 AM. 'Text me when you're home.'" → real Get home safe facts (one friend gets a map link via WhatsApp/iMessage, one tap 'I'm home'; nothing stored) | "Do you text when you're home? Yes or no." | 0 |
| 19 | Wed 9 Dec | photo-dump-2 | AI photo-dump | Christmas-market night with friends (only real spots if a market is in the DB, otherwise no place names) | "Glühwein or beer?" | 3-4 |
| 20 | Thu 10 Dec | results-2 | results, 0 cr | Real comment counts of posts 11-19 (numbers only, no usernames); none = say so honestly | next one-word question | 0 |
The "Lure night calendar" and lotte-friday-1 (crew) are DROPPED (Jordy 30 Nov: varying young people, not the crew; and only 6 tipped spots left).

- (DROPPED 30 Nov, see posts 11-20) Fri 4 Dec: **lotte-friday-1** = the one full crew Reel left (~15 cr, multi-shot: sofa → vote on Lure → bar), with E4.
Old order notes below stay for reference.

**Order update (26 Nov):** the 25 Nov run was missed, so ask-hq-2 went out on Thu 26 Nov. Fri 27 Nov: daans-pick (ready, Friday "tonight" fits). Then Sat 28 mila-maps, Sun 29 yusuf-feature, Mon 30 results-1 (real comments of daans-pick only, and say so honestly; lotte-friday-1 is not out yet), Fri 4 Dec lotte-friday-1 (with E4). Tue 1-Thu 3 Dec need posts 11+: write the new list of 10 by the 30 Nov run (December ideas in `ig/learnings.md` research log). Budget 26 Nov: Higgsfield balance 41 credits; lotte-friday-1 + mila-maps + yusuf-feature need ~37, so the new list starts with 0-credit versions until 20 Dec.

After post 10: write the next 10 from what brought the most **comments per reach** (series + prompt type), keep the same rules.
