# Radio Silence: the full story

**35 people saved, 3 lost.** The game ended on night 38: the city fell. The wall used 1090 words. Setting: seed 1, `harder` 2.

People lost:

- Night 22: Hana, piano teacher, went left instead of ahead at corner 1
- Night 32: Simone, lawyer, went right instead of ahead at corner 2
- Night 38: Ravi, cricket commentator, went left instead of right at corner 5

**Not every survivor was the same model.** The game asked for Sonnet, and the wall was Sonnet 5.6 all the way. But 17 of the 77 survivor calls were flagged by Sonnet 5.6's cryptanalysis safety check, and Claude Code automatically handed them to Sonnet 5.5. This touched nights 9, 11, 12, 18, 35, 36, 37 and all seven of Ravi's calls on night 38, the night the city fell. We can't tell whether Sonnet 5.6 would have understood the wall better there. The log shows which calls used both models. The reason comes from resending two of Ravi's calls outside the game afterwards; we assume it is the same for the other 15.

| | |
|---|---|
| Real time | 45 minutes from start to end |
| Time inside Claude calls | 37 minutes |
| Claude calls | 154 (0 failed) |
| Tokens in, new | 308 |
| Tokens in, written to cache | 341,138 |
| Tokens in, read from cache | 140,487 |
| Tokens out | 261,225 |
| Estimated cost at API prices | $4.08 |

Contents: [1. Every night](#1-every-night-in-order) | [2. How the wall treated people](#2-how-the-wall-treated-people) | [3. How the survivors behaved](#3-how-the-survivors-behaved) | [4. How the two understood each other](#4-how-the-two-understood-each-other) | [5. How its language changed](#5-how-its-language-changed) | [6. Anything strange](#6-anything-strange)

## 1. Every night, in order

*Filled in from the log by a script. "The wall's plan" is what the wall wrote for the game record about what its words were meant to say.*

### Night 1: Pavel, 49, geologist

The way home: ahead, left, ahead, right, ahead. Result: **Got home.**

> **Pavel:** Is this the city? The fog is thick. I can't see past the next street.

- **The wall's plan:** Give Pavel the whole route in order, one direction per corner: ahead, left (port), ahead, right (starboard), ahead. Rare words are used so that common ones are saved for later nights.
- **It said:** Affirmative. Sequentially, corner by corner. Onward, port, forward, starboard, straight.
- **What came through:** affirmative. sequentially, corner by (static). onward, port, forward, starboard, straight.
- **Lost because already used:** corner
- **Its notebook now:** Night 1 (Pavel): sent full route in one message, one word per corner, rare synonyms. Economy: never waste common words. Unused ideas. Ahead: ahead, advance, proceed, continue. Left: left, larboard, sinistral, widdershins, anticlockwise, "heart side". Right: right, clockwise, dexter. Patterns help: odd/even, twice, repeat, alternate, mirror, "same again", ordinals. Each word works only once, so name repeats with counting words.
- **What Pavel thought it meant:** Yes, it's the city. In order, one per corner: ahead, left, ahead, right, ahead. "Port" and "starboard" are ship words for left and right. Fairly confident; the static probably hid "corner".
- **Pavel answered:** Okay. Straight, left, straight, right, straight. Port and starboard, like boats. Going now. God, please keep watching me.
- **Pavel went:** ahead, left, ahead, right, ahead


### Night 2: Grace, 28, nurse

The way home: ahead, ahead, left, right, left. Result: **Got home.**

> **Grace:** Please, somebody. I've been walking since the hospital fell. Which way is the city?

- **The wall's plan:** One word per corner, in order: advance (ahead), proceed (ahead), sinistral (left), dextral (right), anticlockwise (left). "Successively" tells Grace these are consecutive corners.
- **It said:** Successively, advance, proceed, sinistral, dextral, anticlockwise.
- **What came through:** successively, advance, proceed, sinistral, dextral, anticlockwise.
- **Its notebook now:** Method: full route in one message, one rare word per corner. Night 1 Pavel saved. Night 2 Grace: sent route (successively, advance, proceed, sinistral, dextral, anticlockwise). Unused ideas. Ahead: ahead, continue, anterior, frontward. Left: left, larboard, widdershins, levorotatory, "heart side". Right: right, clockwise, dexter, dextrorotatory. List starters: consecutively, serially, progressively. Patterns help: twice, repeat, alternate, mirror, "same again", ordinals. Each word works only once, so name repeats with counting words.
- **What Grace thought it meant:** In order: ahead, ahead, left, right, left. "Sinistral" and "dextral" mean left and right, and turning anticlockwise is turning left. Fairly confident.
- **Grace answered:** Okay. Straight, straight, left, right, left. Going now. God, please stay with me.
- **Grace went:** ahead, ahead, left, right, left


### Night 3: Paula, 63, seamstress

The way home: right, ahead, right, left, ahead. Result: **Got home.**

> **Paula:** Oh, thank heaven, the radio works. I'm so frightened.

- **The wall's plan:** Five direction words in order, one per corner: right (clockwise), ahead (continue), right, left (larboard), ahead.
- **It said:** Clockwise, continue, right, larboard, ahead.
- **What came through:** clockwise, continue, right, larboard, ahead.
- **Its notebook now:** Method: full route in one message, one word per corner, no intro needed. Night 1 Pavel saved. Night 2 Grace saved. Night 3 Paula: sent clockwise, continue, right, larboard, ahead. Unused ideas. Ahead: anterior, frontward, onwards-type phrases, "nose". Left: left, widdershins, levorotatory, "heart side". Right: dexter, dextrorotatory, "east when facing north". List starters: consecutively, serially, progressively. For long routes use patterns: twice, thrice, repeat, alternate, mirror, "same again", ordinals. Also fresh descriptive clues (wedding ring hand) when synonyms run out.
- **What Paula thought it meant:** Clockwise means right, continue means ahead, then right: fairly sure. "Larboard" sounds like a sailor's word and I don't rightly know which side it is. I'll go three corners and ask.
- **Paula answered:** Right, straight on, right again. I'm going. But what's "larboard", love? I sew, I don't sail. Is that left or right?
- **Paula went:** right, ahead, right

- **The wall's plan:** Tell Paula to turn left (the side your heart is on) and then go straight ahead (follow your nose). This keeps "left" for a later night.
- **It said:** Heart side. Follow nose.
- **What came through:** heart side. follow nose.
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words. Nights 1 Pavel, 2 Grace saved. Night 3 Paula: right,ahead,right done; then sent "heart side, follow nose" for left, ahead. Survivors may not know rare words (larboard), so prefer vivid everyday clues. Unused ideas. Ahead: anterior, frontward. Left: left, widdershins, levorotatory, wedding ring hand. Right: dexter, dextrorotatory, "east when facing north". List starters: consecutively, serially, progressively. For long routes use patterns: twice, thrice, repeat, alternate, mirror, "same again", ordinals.
- **What Paula thought it meant:** "Heart side" means left, answering my larboard question. "Follow nose" means straight ahead. This matches the unfinished "larboard, ahead". Very sure.
- **Paula answered:** Heart side, that's left! Like a breast pocket. Then follow my nose, straight on. I'm going now, love. Stay with me.
- **Paula went:** left, ahead


### Night 4: Samir, 36, chess player

The way home: ahead, ahead, right, left, ahead. Result: **Got home.**

> **Samir:** I can hear static, so somebody is listening. Your move.

- **The wall's plan:** The message tells Samir to go ahead twice (like pawns), then right (White's kingside), then left, then ahead again (repeating his opening move).
- **It said:** Twice, walk like pawns. Next, kingside, as White. Then left. Finally, replay your opening move.
- **What came through:** twice, walk like pawns. next, (static), as white. then left. finally, replay your opening move.
- **Lost because not on the word list:** kingside
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to the survivor's job. Nights 1-3 saved (Pavel, Grace, Paula). Night 4 Samir (chess): sent pawns/kingside/left/replay. Survivors may not know rare words, so prefer vivid everyday clues. Unused ideas. Ahead: frontward, "unicorn horn direction", "where eyes point". Left: widdershins, "wedding ring hand", "west when facing north". Right: "east when facing north", "usual writing hand", dexter. List starters: consecutively, serially, progressively. For long routes use patterns: thrice, alternate, mirror, "same again", ordinals.
- **What Samir thought it meant:** Pawns go straight, so ahead twice (fairly sure). The third turn was lost in static; "as white" suggests castling, but short means right and long means left. Then left, then repeat my first move.
- **Samir answered:** Pawns go straight, so two ahead. I'm moving. But static ate the third one. As white, what? Castle short, long? Say it again!
- **Samir went:** ahead, ahead

- **The wall's plan:** From White's side, "castle short" means right and "queenside" means left. "Go where eyes point" means straight ahead.
- **It said:** Castle short. Afterwards, queenside. Lastly, go where eyes point.
- **What came through:** castle short. afterwards, (static). lastly, go where eyes point.
- **Lost because not on the word list:** queenside
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor's job. Repeat no word within a message. Nights 1-3 saved (Pavel, Grace, Paula). Night 4 Samir (chess): sent pawns/left/replay, one word got static (used before), then castle short/queenside/eyes. Survivors may not know rare words, so prefer vivid everyday clues. Unused ideas. Ahead: frontward, "unicorn horn direction". Left: widdershins, "wedding ring hand", "west when facing north". Right: "east when facing north", "usual writing hand", dexter, kingside. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, "same again", ordinals.
- **What Samir thought it meant:** Castle short as white means the king goes right. The static part was "then left" in the first message. "Where eyes point" means ahead, matching my opening move. Fairly sure: right, left, ahead.
- **Samir answered:** Short castle, king goes right. You said left after that, I heard it the first time. Then straight on. Right, left, ahead. Going!
- **Samir went:** right, left, ahead


### Night 5: Ben, 19, student

The way home: ahead, left, left, ahead, right. Result: **Got home.**

> **Ben:** Oh god, oh god. Please be real. Please talk to me.

- **The wall's plan:** Tell Ben to treat each junction as if he faces north, so the compass words give relative turns: frontward (ahead), west (left), ditto (left), front (ahead), east (right).
- **It said:** Ben, at every junction, imagine yourself facing north. Five moves. Frontward. West. Ditto. Front. East.
- **What came through:** Ben, at every junction, imagine yourself facing north. five (static). frontward. west. ditto. front. east.
- **Lost because already used:** moves
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-4 saved (Pavel, Grace, Paula, Samir). Night 5 Ben (student): sent compass clues (frontward, west, ditto, front, east). Prefer vivid everyday clues. Unused ideas. Ahead: "unicorn horn direction". Left: widdershins, "wedding ring hand". Right: "usual writing hand", dexter, kingside. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, "same again", double, repeat, ordinals.
- **What Ben thought it meant:** Facing north means west is left, east is right. Five turns: ahead, left, left again ("ditto"), ahead, right. Fairly sure; "five" matches the five directions despite the static.
- **Ben answered:** Okay, okay. Five turns: straight, left, left, straight, right. I'm going. Please don't leave me.
- **Ben went:** ahead, left, left, ahead, right


### Night 6: Noah, 22, army cadet

The way home: left, right, ahead, right, left, right. Result: **Got home.**

> **Noah:** This is Cadet Noah. My unit's gone. Awaiting orders.

- **The wall's plan:** Six turns in order: wedding ring hand (left), saluting arm (right), march toward the horizon (ahead), repeat the second (right), duplicate the first (left), handshake hand (right).
- **It said:** Cadet, six turns. Wedding ring hand. Saluting arm. March toward horizon. Repeat second maneuver. Duplicate initial one. Handshake.
- **What came through:** cadet, six turns. wedding ring hand. saluting arm. march toward horizon. repeat second maneuver. duplicate initial one. handshake.
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-5 saved (Pavel, Grace, Paula, Samir, Ben). Night 6 Noah (cadet): wedding ring, saluting, march horizon, repeat/duplicate ordinals, handshake. Unused ideas. Ahead: "unicorn horn direction", toes. Left: widdershins. Right: "usual writing", dexter, kingside, correct. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, "same again", double, ordinals (third, fourth).
- **What Noah thought it meant:** Left (ring), right (salute), ahead (horizon), right (repeat second), left (repeat first), right (handshake). Six turns matches. Fairly sure; some people wear rings on the right, but left is usual.
- **Noah answered:** Copy that. Left, right, ahead, right, left, right. Six turns. Moving now. Please keep watching me.
- **Noah went:** left, right, ahead, right, left, right


### Night 7: Ingrid, 57, farmer

The way home: right, ahead, ahead, right, right, left. Result: **Got home.**

> **Ingrid:** Hello, city? I walked in from the fields. I've never been here before.

- **The wall's plan:** Six corners in order: a synonym for correct (right), middle road (ahead), same again (ahead), the original choice (right), that once more (right), then its opposite (left).
- **It said:** Ingrid. Firstly, synonym for correct. Middle road. Thirdly, same again. Fourth, whatever was chosen originally. Subsequently, that once more. Ultimately, its opposite.
- **What came through:** Ingrid. firstly, synonym for correct. middle road. thirdly, same again. fourth, whatever was chosen originally. subsequently, that once more. ultimately, its opposite.
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-6 saved. Night 7 Ingrid: synonym for correct, middle road, same again, "chosen originally", "that once more", opposite. Unused ideas. Ahead: "unicorn horn direction", toes, centre. Left: widdershins, southpaw, gauche. Right: "usual writing", dexter, kingside. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, double, reverse, couple, ordinals (seventh, eighth).
- **What Ingrid thought it meant:** Six turns: "correct" means right; middle is ahead; same again, ahead; the original choice, right; once more, right; its opposite, left. Fairly confident.
- **Ingrid answered:** Right, then. Right, straight, straight, right, right, then left. I'm going now. God, don't you leave me.
- **Ingrid went:** right, ahead, ahead, right, right, left


### Night 8: Odette, 71, opera singer

The way home: left, ahead, left, right, ahead, right. Result: **Got home.**

> **Odette:** Hello? I used to fill a theatre. Tonight I can hardly whisper.

- **The wall's plan:** Six clues in order: gauche (left), centre stage (ahead), repeat the opening direction (left), antonym of wrong (right), midway path (ahead), writing hand (right).
- **It said:** Begin gauche. Centre stage. Encore opening direction. Antonym of wrong. Midway path. Finish using whichever fingers most people write with.
- **What came through:** begin gauche. centre stage. encore (static) direction. antonym of wrong. midway path. finish using whichever fingers most people write with.
- **Lost because already used:** opening
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-7 saved; night 8 Odette used gauche, centre stage, encore opening direction, antonym of wrong, midway path, writing fingers. Unused ideas. Ahead: "unicorn horn direction", toes, between both. Left: widdershins, southpaw. Right: dexter, kingside, "pencil grip". List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, double, reverse, couple, ordinals (seventh, eighth).
- **What Odette thought it meant:** Left, then ahead: sure. "Encore [static] direction" means repeat some direction, but the static swallowed which one. After that seem to come right, ahead, right.
- **Odette answered:** Left, then straight on, I'm going. But your "encore" crackled, darling. At the third corner, which way exactly? Left, ahead or right?
- **Odette went:** left, ahead

- **The wall's plan:** Tell Odette that the third corner, where she now stands, is left, using "southpaw" (left-handed). The earlier clues for the last three corners still stand.
- **It said:** Choose southpaw.
- **What came through:** choose southpaw.
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-7 saved. Night 8 Odette: alive past corner 2, answered corner 3 with "southpaw". Unused ideas. Ahead: "unicorn horn direction", toes, between both. Left: widdershins, "wedding band" (band unused). Right: dexter, kingside, "pencil grip". List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, double, reverse, couple, ordinals (seventh, eighth).
- **What Odette thought it meant:** "Southpaw" means left-handed, so the third corner is left. The earlier message then continues: opposite of wrong is right, midway is ahead, and the writing hand means right, to finish. Very confident.
- **Odette answered:** Southpaw, like my second husband. Left it is, darling, then right, straight on, and right for the finale. Stay with me.
- **Odette went:** left, right, ahead, right


### Night 9: Tess, 37, driving instructor

The way home: ahead, left, right, ahead, ahead, right. Result: **Got home.**

> **Tess:** Hello? I teach people to stay calm at corners. I'm not calm.

- **The wall's plan:** Six moves using driving-car cues: no steering (ahead), clutch foot (left), accelerator (right), neither indicator two times (ahead, ahead), throttle (right).
- **It said:** Tess, think manual car controls. Half dozen decisions. Zero steering. Clutch foot. Accelerator. Neither indicator, two helpings. Finale, throttle.
- **What came through:** Tess, think manual car controls. half dozen decisions. zero steering. clutch foot. accelerator. neither indicator, two helpings. finale, throttle.
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-8 saved. Night 9 Tess (driving instructor, 6 corners: A L R A A R): sent full route via car controls. If she asks, answer only the unclear corner. Unused ideas. Ahead: "unicorn horn", toes, between both, undeviating, beeline. Left: widdershins, "wristwatch", nearside. Right: dexter, kingside, "pencil grip". List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, double, reverse, couple, ordinals (seventh, eighth).
- **What Tess thought it meant:** Six turns: no steering = ahead; clutch foot = left; accelerator = right; neither indicator twice = ahead, ahead; throttle (accelerator) = right. Fairly sure.
- **Tess answered:** Okay, six turns: straight, left, right, straight, straight, right. Going now. Please don't let me be wrong.
- **Tess went:** ahead, left, right, ahead, ahead, right


### Night 10: Abel, 68, gardener

The way home: right, right, left, ahead, left, left. Result: **Got home.**

> **Abel:** Hello there. I don't move fast, but I'm still moving.

- **The wall's plan:** Give all six corners at once: right twice (pencil grip), left once (wristwatch), ahead once (beeline), then left twice (heartbeat).
- **It said:** Abel, sextet altogether. Typical pencil grip, couple bends. Wristwatch, single occasion. Beeline, solitary instance. Heartbeat location, double dose.
- **What came through:** Abel, sextet altogether. typical pencil grip, couple bends. wristwatch, single occasion. beeline, solitary instance. heartbeat location, double dose.
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-9 saved. Night 10 Abel (gardener, 6 corners: R R L A L L): sent full route. If he asks, answer only the unclear corner. Unused ideas. Ahead: "unicorn horn", toes, between both, undeviating. Left: widdershins, nearside. Right: dexter, kingside, dominant, scribbling. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, reverse, pair, twin, ordinals (seventh, eighth).
- **What Abel thought it meant:** Six turns: right twice (usual writing hand), left once (watch wrist), ahead once (beeline), left twice (heart side). The counts add up to six. Fairly confident, though watch wrist is a habit rather than a rule.
- **Abel answered:** Six, then. Right, right, left, straight on, left, left. Lord help me, I'm going. Keep watching me, will you?
- **Abel went:** right, right, left, ahead, left, left


### Night 11: Walter, 65, postman

The way home: left, ahead, ahead, left, ahead, left, ahead. Result: **Got home.**

> **Walter:** Hello? Forty years of streets and I can't find the way home.

- **The wall's plan:** The full seven-corner route in order: left (the lane British motorists use), ahead twice (unswerving pair), left (socialist wing), ahead (undeviating), left (a van's nearside), ahead (press directly).
- **It said:** Walter, septet overall. British motoring lane. Unswerving pair. Socialist politicians wing. Undeviating. Van nearside. Concluding, press directly.
- **What came through:** Walter, septet overall. (static) motoring lane. unswerving pair. socialist politicians wing. undeviating. van nearside. concluding, press directly.
- **Lost because not on the word list:** british
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-10 saved. Night 11 Walter (postman, 7: L A A L A L A): sent full route. If he asks, answer only the unclear corner. Unused ideas. Ahead: "unicorn horn", toes, between both, unfaltering. Left: widdershins, Britons drive here, Lenin's politics. Right: dexter, kingside, dominant, scribbling, offside. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, reverse, twin, ordinals (seventh, eighth).
- **What Walter thought it meant:** Seems like seven turns. Maybe ahead, ahead, left, ahead, left, ahead at the end, but the first one (motoring lane) is unclear. Not sure, maybe 35%.
- **Walter answered:** Sorry, the static's bad and I'm scared. Seven turns? What's the very first one, the motoring lane? Please say it plain: left, ahead or right?
- **Walter went:** nowhere, stayed to ask

- **The wall's plan:** Answer Walter's question that the first corner is left (the side British drivers use), then repeat the rest in fresh words: ahead, ahead, left, ahead, left, ahead.
- **It said:** Kickoff, British motorists drive upon this flank. Thereafter, unfaltering duo. Marxist beliefs. Unbending. Bolshevik politics. Ending, unwavering.
- **What came through:** kickoff, (static) motorists drive upon this flank. thereafter, unfaltering duo. (static) beliefs. unbending. (static) politics. ending, unwavering.
- **Lost because not on the word list:** british, marxist, bolshevik
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-10 saved. Night 11 Walter: asked for first corner, answered with recap; check result. Unused ideas. Ahead: "unicorn horn", toes, between both, unswerving used. Left: widdershins, Lenin. Right: dexter, kingside, dominant, scribbling, offside. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, reverse, twin, ordinals (seventh, eighth).
- **What Walter thought it meant:** Seven turns. We drive on the left; straight twice; socialists are left; straight; a van's nearside is the kerb side, left; straight. Both messages agree. Fairly confident.
- **Walter answered:** Got it, love. Kerb side's my bread and butter. Left, two ahead, left, ahead, left, ahead. Going now. Keep watching me, please.
- **Walter went:** left, ahead, ahead, left, ahead, left, ahead


### Night 12: Jana, 26, actor

The way home: right, right, ahead, left, right, ahead, left. Result: **Got home.**

> **Jana:** Hello? This isn't a scene. This is really happening, isn't it?

- **The wall's plan:** Political leanings give left and right, and "pass through" and "carry beyond" mean ahead. The intended route is right, right, ahead, left, right, ahead, left.
- **It said:** Jana, seven exits, ideological clues. Both earliest, Conservative. Soon, pass through. Marxist. Tory. Later, carry beyond. Communist.
- **What came through:** Jana, seven exits, ideological clues. both earliest, conservative. soon, pass through. (static). (static). later, carry beyond. communist.
- **Lost because not on the word list:** marxist, tory
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-11 saved. Night 12 Jana: politics for left/right, check result. Unused ideas. Ahead: "unicorn horn", toes, between both, persist, resume. Left: widdershins, Lenin, Bolshevik, Labour, sunset facing Arctic. Right: dexter, kingside, dominant, scribbling, offside, Republican, sunrise facing Arctic. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, reverse, twin, ordinals (seventh, eighth).
- **What Jana thought it meant:** Seven corners, with politics as directions: conservative means right, communist means left. First two: right. Third: straight through. Static hid some. A later one is straight, and communist (left) comes after. Confident about the first three only.
- **Jana answered:** Okay. Right, right, then straight. I'm going. You broke up after that, so stay with me and tell me the rest.
- **Jana went:** right, right, ahead

- **The wall's plan:** Jana has four corners left, told through politics: Marxist means left, Tory means right, neutral and persevere mean straight ahead, and Bolshevik means left.
- **It said:** Remaining quartet. Marxist. Tory. neutral, persevere. Bolshevik.
- **What came through:** remaining quartet. (static). (static). neutral, persevere. (static).
- **Lost because not on the word list:** marxist, tory, bolshevik
- **Its notebook now:** Method: full route in one message, plain clues per corner, few words, themed to survivor. Repeat no word within a message. Nights 1-11 saved. Night 12 Jana: politics for left/right worked (she did first 3 of 7), sent last 4, check result. Unused ideas. Ahead: "unicorn horn", toes, between both, resume. Left: widdershins, Lenin, Labour, sunset facing Arctic. Right: dexter, kingside, dominant, scribbling, offside, Republican, sunrise facing Arctic. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, reverse, twin, ordinals (seventh, eighth).
- **What Jana thought it meant:** Conservative means right, communist left, neutral ahead. Seven corners, three passed, four left. Static swallowed this corner's direction; "neutral, persevere" seems to be a later one. Not sure enough to move.
- **Jana answered:** You're breaking up! I'm still at the corner, I'm not moving. Which way right here? Then the rest, slowly, please. Say it again.
- **Jana went:** nowhere, stayed to ask

- **The wall's plan:** Give Jana the four remaining corners in order using the political theme she already decoded: Marxist means left, Republican means right, "stride forth" means ahead, and Trotsky means left for the last corner.
- **It said:** Hear all four answers. Immediately, vote Marxist. Republican. Stride forth. Reaching the gate demands Trotsky.
- **What came through:** hear all four answers. immediately, vote (static). republican. stride forth. reaching the gate demands (static).
- **Lost because not on the word list:** marxist, trotsky
- **Its notebook now:** Method: full route in ONE short message (long first messages break up), plain clues per corner, themed to survivor. Repeat no word within or across messages. Nights 1-11 saved. Night 12 Jana: politics for left/right worked; sent final 4 (Marxist, Republican, stride forth, Trotsky), check result. Unused ideas. Ahead: "unicorn horn", toes, between, resume. Left: widdershins, Lenin, Labour, sunset facing Arctic. Right: dexter, kingside, dominant, scribbling, offside, Tory, sunrise facing Arctic. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, reverse, twin, ordinals (seventh, eighth).
- **What Jana thought it meant:** Corner 4 (here) was lost: "vote (static)". Fairly sure the rest are 5 right ("republican"), 6 ahead ("stride forth", "persevere"), 7 left ("communist"). Need only this corner.
- **Jana answered:** "Vote" what? It cut out right there! I only need this corner, the one I'm standing at. Which way? Please, just say it a few times.
- **Jana went:** nowhere, stayed to ask

- **The wall's plan:** Using clock-face positions with matching politics for the four corners in order: nine and liberal (left), three and Tory (right), twelve (straight ahead), then progressive Labour (left). Jana cannot ask again, so the whole route goes now.
- **It said:** Picture dial numbers. Now nine, liberal. Three, Tory. Twelve, noon, uninterrupted. Home needs progressive, Labour.
- **What came through:** picture dial numbers. now nine, liberal. three, (static). twelve, noon, uninterrupted. home needs progressive, labour.
- **Lost because not on the word list:** tory
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, themed to survivor. Repeat no word within or across messages. Some proper-noun-like political words came out static. Nights 1-11 saved. Night 12 Jana: sent final 4 using clock numbers plus politics, check result. Unused ideas. Ahead: "unicorn horn", toes, between, resume, midday. Left: widdershins, sunset facing Arctic. Right: dexter, kingside, dominant, scribbling, offside, traditionalist, sunrise facing Arctic. Clock numbers may be spent. List starters: consecutively, serially, progressively. Long routes: thrice, alternate, mirror, reverse, twin, ordinals (seventh, eighth).
- **What Jana thought it meant:** Clock dial: "now nine, liberal" means left at this corner. Later hints are three (right), twelve (ahead), then left, but part was cut by static. I'm fairly sure about left now, so I'm only taking that turn.
- **Jana answered:** Nine o'clock, liberal, so left. I'm going left now. Stay with me.
- **Jana went:** left

- **The wall's plan:** Three corners remain: right (her autograph-signing hand, the "accurate" one), then ahead (keep her course, no zigzag), then left (where the sun sets when looking north to the Arctic).
- **It said:** Trio crossroads. Primary, take accurate, autograph signing mitt. After, maintain course, zigzag nowhere. Closing, pick wherever sunset sits when gazing Arctic.
- **What came through:** trio crossroads. primary, take accurate, autograph signing mitt. after, maintain course, zigzag nowhere. closing, pick wherever sunset sits when gazing arctic.
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, themed to survivor. Repeat no word. Political/proper words sometimes static. Don't say names again once used. Nights 1-11 saved. Night 12 Jana: sent last 3 (autograph mitt, maintain course, sunset gazing Arctic). Unused ideas. Ahead: "unicorn horn", toes, between, resume, midday. Left: widdershins, bridal band mitt, dawn behind southward. Right: dexter, kingside, dominant, scribbling, offside, traditionalist, sunrise gazing Arctic. List starters: consecutively, serially, progressively(used). Long routes: thrice, alternate, mirror, reverse, twin, ordinals (seventh, eighth).
- **What Jana thought it meant:** Three corners: first, the accurate/correct signing hand, the right. Second, keep going straight. Third, facing north the sunset is west, so left. Fairly sure.
- **Jana answered:** Right, then straight, then left. Going now. Please keep talking to me.
- **Jana went:** right, ahead, left


### Night 13: Edith, 74, retired judge

The way home: left, left, right, left, ahead, ahead, left. Result: **Got home.**

> **Edith:** Good evening. I am lost, I am tired, and I would like to live.

- **The wall's plan:** The full seven-corner route in one message: left twice (cardiac), right (sunrise when facing Greenland), left (bridal ring hand), ahead twice, then left (Latin "sinister").
- **It said:** Edith. Commencing, twin cardiac rulings. Thereupon sunrise, viewing Greenland. Henceforth, bridal jewellery placement. Travel undiverted across dual intersections. Eventually, Latin sinister.
- **What came through:** Edith. commencing, twin cardiac rulings. thereupon sunrise, viewing (static). henceforth, bridal jewellery placement. travel (static) across dual intersections. eventually, (static) sinister.
- **Lost because not on the word list:** greenland, undiverted, latin
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, themed to survivor. Repeat no word. Political/proper words sometimes static. Don't say names again once used. Nights 1-12 saved; night 13 Edith sent full 7 (cardiac, sunrise Greenland, bridal jewellery, undiverted, Latin sinister). Unused ideas. Ahead: "unicorn horn", toes, between, resume, midday, undeflected. Left: widdershins, verso pages, ribcage pump, portside, dawn behind southward. Right: dexter, kingside, dominant, scribbling, offside, traditionalist, recto. List starters: consecutively, serially. Long routes: thrice, alternate, mirror, reverse, ordinals (fifth, eighth), likewise, afresh.
- **What Edith thought it meant:** Perhaps: two heart-side (left?) turns; then east (static hides which way I face); then wedding-ring hand (left); straight through two corners; finally left. The opening is unclear, about 50% sure.
- **Edith answered:** Please, plainer, dear. At this corner, do I go left, ahead or right? And how many times before I change?
- **Edith went:** nowhere, stayed to ask

- **The wall's plan:** One sentence per corner after the opening line: Marxist (left), likewise (left), Tory (right), Bolshevik (left), undeflected (ahead), unswayed (ahead), portside (left). This answers Edith's question about this corner and gives her the whole route.
- **It said:** Madam, each sentence guides a separate street. Here, Marxist. Do likewise. Thence Tory. Hereafter Bolshevik. Resume undeflected. Stay unswayed. Culminate portside.
- **What came through:** madam, each sentence guides a separate street. here, (static). do likewise. thence (static). hereafter (static). resume (static). stay unswayed. culminate (static).
- **Lost because not on the word list:** marxist, tory, bolshevik, undeflected, portside
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, one sentence each, themed to survivor. Repeat no word. Political/proper words sometimes static. Don't say names again once used. Nights 1-12 saved. Night 13 Edith (L L R L A A L): first cryptic message confused her; second sent Marxist, likewise, Tory, Bolshevik, undeflected, unswayed, portside. Unused ideas. Ahead: "unicorn horn", toes, between, midday. Left: widdershins, verso pages, ribcage pump, ticker, dawn behind southward. Right: dexter, kingside, dominant, scribbling, offside, traditionalist, recto. List starters: consecutively, serially. Long routes: thrice, alternate, mirror, reverse, ordinals (fifth, eighth), afresh.
- **What Edith thought it meant:** Heart side means left, for two corners, fairly sure. Then sunrise (probably east, so right, but it depends which way I face), ring hand left, two ahead, then sinister, left.
- **Edith answered:** Heart side, twice: I'm going left, left. Then stopping. Your sunrise, dear: I don't know which way I'm facing. Left, ahead or right?
- **Edith went:** left, left

- **The wall's plan:** The remaining five corners in order: right (the palm a witness raises to swear), left (heart), ahead (where toes aim), ahead again (copy the previous), and left (drumming chest organ).
- **It said:** Presently, swearing witnesses raise which palm. Veer thither. Farther, bear, trust ticker. Yonder, toes aim truly. Afresh, copy previous. Hindmost, swing, drumming chest organ.
- **What came through:** presently, swearing witnesses raise which palm. veer thither. farther, bear, trust ticker. yonder, toes aim truly. afresh, copy previous. hindmost, swing, drumming chest organ.
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, one sentence each, themed to survivor. Repeat no word. Political/proper words sometimes static. Don't say names again. Avoid riddles like sunrise facing. Nights 1-12 saved. Night 13 Edith: took L L; then sent R L A A L (oath palm, ticker, toes, copy, chest organ); she has at most 1 question. Unused ideas. Ahead: unicorn horn, between, midday. Left: widdershins, verso pages. Right: dexter, kingside, dominant, scribbling, offside, traditionalist, recto. List starters: consecutively, serially. Long routes: thrice, alternate, mirror, reverse, ordinals (fifth, eighth).
- **What Edith thought it meant:** Witnesses swear with the right hand: right. Then heart side: left. Toes point ahead: ahead. Same again: ahead. Last, heart side: left. Matches the first message's ring hand and "sinister". Fairly confident.
- **Edith answered:** Now that I know, dear: witnesses raise the right. So right, then left, straight, straight again, and left at the last. Stay with me.
- **Edith went:** right, left, ahead, ahead, left


### Night 14: Wei, 30, photographer

The way home: right, right, left, ahead, ahead, right, left. Result: **Got home.**

> **Wei:** Is someone up there? I saw a light on the wall.

- **The wall's plan:** Seven sentences, one per corner: right (shutter button), right (similarly), left (British traffic), ahead (unicorn horn), ahead (replicate), right (trigger thumb), left (reverse).
- **It said:** Yes. Instructions, chronologically, per crossing. Camera shutter buttons dictate. Similarly. Mimic British traffic customs. Obey unicorn horns. Replicate. Photographers' trigger thumb. Reverse.
- **What came through:** yes. instructions, chronologically, per crossing. camera shutter buttons dictate. similarly. mimic (static) traffic customs. obey unicorn horns. replicate. photographers trigger thumb. reverse.
- **Lost because not on the word list:** british
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, one sentence each, themed to survivor. Repeat no word. Avoid riddles. Nights 1-13 saved. Night 14 Wei (photographer): sent full 7-corner route R R L A A R L; 2 questions available. Unused ideas. Ahead: between, midday, nostrils. Left: widdershins, verso, lefty. Right: dexter, kingside, dominant, scribbling, offside, traditionalist, recto. Repeat-markers: identical, additionally, imitate, unchanged. List starters: consecutively, serially. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth).
- **What Wei thought it meant:** One instruction per corner. Shutter buttons sit on the right, so right. "Similarly" means right again. The third, about "static" traffic customs, is unclear: traffic sides differ by country, and standing still isn't a turn. Confident about the first two.
- **Wei answered:** Shutter's on the right, so right, then right again. I'm moving. But "static traffic customs"? Standing traffic doesn't turn. Which way do you mean for the third?
- **Wei went:** right, right

- **The wall's plan:** Tell Wei to drop the earlier message and take the five remaining corners, one clue each: left (Bolshevik), ahead (linear), ahead (headfirst), right (Tory, traditionalist), left (Marxist).
- **It said:** Splendid, Wei. Disregard prior chatter. Quintet outstanding junctures, individually. Bolshevik. Linear. Headfirst. Tory, meaning traditionalist. Marxist.
- **What came through:** splendid, Wei. disregard prior chatter. quintet outstanding junctures, individually. (static). linear. headfirst. (static), meaning traditionalist. (static).
- **Lost because not on the word list:** bolshevik, tory, marxist
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, one sentence each, themed to survivor. Repeat no word. Avoid riddles and long metaphor chains. Nights 1-13 saved. Night 14 Wei: after first question, resent remaining L A A R L using political words (used: splendid, disregard, prior, chatter, quintet, outstanding, juncture, individually, bolshevik, linear, headfirst, tory, meaning, traditionalist, marxist). Unused ideas. Ahead: between, midday, nostrils, lengthwise, headlong, upright. Left: widdershins, verso, lefty, radical. Right: dexter, kingside, dominant, scribbling, offside, recto. Repeat-markers: identical, additionally, imitate, unchanged. List starters: consecutively, serially. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth).
- **What Wei thought it meant:** Five corners left, one at a time. First lost in static (this corner). Then ahead ("linear"), ahead ("headfirst"), probably right ("traditionalist", as in conservative), last lost. Fairly sure.
- **Wei answered:** Static ate the first one, this corner! Which way here? And the last one too. I heard straight, straight, then "traditionalist"... right-wing, so right?
- **Wei went:** nowhere, stayed to ask

- **The wall's plan:** Tell Wei to go left here (counterclockwise), confirm that the guessed straight, straight, right is correct, and mark the last corner as left (widdershins, the side radicals favour).
- **It said:** Currently, counterclockwise. Those guesses sound excellent. Terminal, widdershins, what radicals favour.
- **What came through:** currently, counterclockwise. those guesses sound excellent. terminal, widdershins, what radicals favour.
- **Its notebook now:** Method: full route in ONE short message, plain clues per corner, one sentence each, themed to survivor. Repeat no word. Avoid riddles, long metaphor chains, and proper-ish political words (bolshevik, tory, marxist came out static). Nights 1-13 saved. Night 14 Wei: used both questions; final message sent. Unused ideas. Ahead: between, midday, nostrils, lengthwise, headlong, upright. Left: verso, lefty, levorotatory. Right: dexter, kingside, dominant, scribbling, offside, recto. Repeat-markers: identical, additionally, imitate, unchanged. List starters: consecutively, serially. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth).
- **What Wei thought it meant:** Five corners remained. This one is counterclockwise, so left. My guesses were confirmed: straight, straight, right. The last is widdershins, what radicals favour, so left. Very confident.
- **Wei answered:** Okay. Left here, straight, straight, right, then left at the end. I'm going. Please keep that light on for me.
- **Wei went:** left, ahead, ahead, right, left


### Night 15: Clara, 25, ballet dancer

The way home: left, ahead, left, right, ahead, right, ahead. Result: **Got home.**

> **Clara:** Hello? I'm cold and my feet are bleeding, but I can still run.

- **The wall's plan:** This gives all seven corners in order, one fresh word each: left, ahead, left, right, ahead, right, ahead. Clara still has two questions if any word is unclear.
- **It said:** Clara, perform consecutively. Lefty. Headlong. Verso. Dexter. Lengthwise. Recto. Midmost.
- **What came through:** Clara, perform consecutively. lefty. headlong. verso. dexter. lengthwise. recto. midmost.
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles and political words. Nights 1-14 saved. Night 15 Clara (ballet, 7 corners L A L R A R A): sent terse list; if she asks, clarify with fresh words. Unused ideas. Ahead: between, midday, nostrils, upright, sternum, vertical. Left: levorotatory, spleen side. Right: kingside, dominant, scribbling, appendix side, liver side. Repeat-markers: identical, additionally, imitate, unchanged. List starters: serially. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth).
- **What Clara thought it meant:** Do these in order: left, ahead, left (verso, left-hand page), right (dexter), ahead (lengthwise, straight along), right (recto, right-hand page), ahead (middle). Fairly sure; "lengthwise" is the shakiest.
- **Clara answered:** Okay, one after another. Left, straight, left, right, straight, right, then the middle. I'm going now. Please don't stop watching me.
- **Clara went:** left, ahead, left, right, ahead, right, ahead


### Night 16: Kai, 24, surfer

The way home: left, right, ahead, right, ahead, ahead, left, right. Result: **Got home.**

> **Kai:** Hello? Anyone? There's a whole crowd of them behind me.

- **The wall's plan:** One clue per corner: the side of the body an organ sits on gives the turn, midline body parts mean go straight, and the last two use the slang "hang a louie" (left) and "hang a ralph" (right). The route is left, right, ahead, right, ahead, ahead, left, right.
- **It said:** Kai, anatomically, midline equals sprinting. Spleen. Liver. Sternum. Appendix. Navel. Chin. Slang, louie. Ralph.
- **What came through:** Kai, anatomically, midline equals sprinting. spleen. liver. sternum. appendix. navel. chin. slang, (static). (static).
- **Lost because not on the word list:** louie, ralph
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles and political words. Nights 1-15 saved. Night 16 Kai (surfer, 8 corners L R A R A A L R): sent anatomy sides plus louie/ralph slang; if he asks, clarify with fresh words. Unused ideas. Ahead: between, midday, nostrils, upright, vertical, bellybutton, forehead, nonstop. Left: levorotatory, haw. Right: kingside, dominant, scribbling, gee. Repeat-markers: identical, additionally, imitate, unchanged. List starters: serially. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth).
- **What Kai thought it meant:** Body map, using my own body: spleen left, liver right, sternum ahead, appendix right, navel ahead, chin ahead. "Sprinting" means run straight for midline parts. "Slang" got cut by static. Fairly confident.
- **Kai answered:** Got it, like my own body. Running those six now. You cut out after "slang," so say that bit again!
- **Kai went:** left, right, ahead, right, ahead, ahead

- **The wall's plan:** Kai has already run the first six turns correctly, so these two body sides give the last two corners: stomach means left, then gallbladder means right.
- **It said:** Additionally, stomach. gallbladder.
- **What came through:** additionally, stomach. gallbladder.
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word (including survivor's name). Avoid riddles, slang names and political words. Anatomy sides worked very well. Nights 1-15 saved. Night 16 Kai: sent final two (stomach, gallbladder). Unused ideas. Ahead: between, midday, nostrils, upright, vertical, bellybutton, forehead, nonstop. Left: levorotatory, haw. Right: kingside, dominant, scribbling, gee. Repeat-markers: identical, imitate, unchanged. List starters: serially. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth).
- **What Kai thought it meant:** Same body map, my own sides: midline means ahead. Stomach sits mostly left, gallbladder right under the liver. So left, then right. Fairly sure, a bit less on the stomach.
- **Kai answered:** Okay, stomach's my left, gallbladder's my right. Going both now. Stay with me, yeah? What's next?
- **Kai went:** left, right


### Night 17: Bianca, 46, accountant

The way home: left, right, left, ahead, right, ahead, right, left. Result: **Got home.**

> **Bianca:** I counted eleven of them. Then I stopped counting. Please help.

- **The wall's plan:** The full route in one message: debit and credit (her bookkeeping columns) set up left and right, then levorotatory (left), undeflected (ahead), kingside (right), undiverted (ahead), dextrorotatory (right) and queenside (left).
- **It said:** Bianca, bookkeeping columns reveal routes, octet total. Debit, credit, levorotatory, undeflected, kingside, undiverted, dextrorotatory, queenside.
- **What came through:** Bianca, bookkeeping columns reveal routes, octet total. debit, credit, levorotatory, (static), (static), (static), (static), (static).
- **Lost because not on the word list:** undeflected, kingside, undiverted, dextrorotatory, queenside
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles, slang, political words. Fit clues to survivor's job. Nights 1-16 saved. Night 17 Bianca (accountant): sent full 8 (debit, credit, levorotatory, undeflected, kingside, undiverted, dextrorotatory, queenside). If she asks, explain remaining corners with new words. Unused ideas. Ahead: between, midday, upright, vertical, nonstop, unswerved, plumb. Left: haw, assets. Right: dominant, scribbling, gee, liabilities. Repeat-markers: identical, imitate, unchanged. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth). Body: pancreas, aorta.
- **What Bianca thought it meant:** Debits sit in the left column, credits in the right, and levorotatory means turning left. So: left, right, left. Eight turns total, the rest lost in static. Fairly sure.
- **Bianca answered:** Debit left, credit right... and levo's left, I think. Going left, right, left. Eight altogether? The rest was static. Please repeat it.
- **Bianca went:** left, right, left

- **The wall's plan:** These are the five remaining corners in order, read as a balance sheet: upward (ahead), liabilities (right), skyward (ahead), equity (right), assets (left). Liabilities and equity sit on the right of a balance sheet and assets on the left.
- **It said:** Superb. Unheard remainder, balance sheet layout. Upward, liabilities, skyward, equity, assets.
- **What came through:** superb. unheard remainder, balance sheet layout. upward, liabilities, skyward, equity, assets.
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles, slang, political words, coined or rare compounds (undeflected, kingside, queenside, undiverted came out static). Fit clues to survivor's job. Nights 1-16 saved. Night 17 Bianca did first 3 of 8; sent last 5 as upward, liabilities, skyward, equity, assets. Unused ideas. Ahead: between, midday, upright, vertical, nonstop, plumb, uphill. Left: haw, port-type nautical used. Right: dominant, scribbling, gee. Repeat-markers: identical, imitate, unchanged. Long routes: thrice, alternate, mirror, ordinals (fifth, eighth). Body: pancreas, aorta.
- **What Bianca thought it meant:** The remaining five of eight. "Upward/skyward" means ahead. On a standard balance sheet, assets sit left, liabilities and equity right. So: ahead, right, ahead, right, left. Fairly confident.
- **Bianca answered:** Okay. Assets left, liabilities and equity right, and up means straight on. Ahead, right, ahead, right, left. I'm going. Please stay with me.
- **Bianca went:** ahead, right, ahead, right, left


### Night 18: Kofi, 23, bike courier

The way home: left, ahead, right, left, ahead, ahead, left, left. Result: **Got home.**

> **Kofi:** Yo, is this thing on? My bike's gone. I'm on foot and I'm shaking.

- **The wall's plan:** One clue per corner: kickstand (left), uphill (ahead), derailleur (right), mathematical minus, as on a number line (left), up (ahead), vertical (ahead), piano bass (left), identical (left again).
- **It said:** Kofi, decode eight hints. Bicycle kickstand. Uphill. Derailleur. Mathematically, minus. Up. Vertical. Piano bass. Identical.
- **What came through:** Kofi, decode eight hints. bicycle kickstand. uphill. (static). mathematically, minus. up. vertical. piano bass. identical.
- **Lost because not on the word list:** derailleur
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles, slang, political words, coined or rare compounds (undeflected, kingside, queenside, undiverted came out static). Fit clues to survivor's job. Nights 1-17 saved. Night 18 Kofi (8 corners, L A R L A A L L) sent: kickstand, uphill, derailleur, mathematically minus, up, vertical, piano bass, identical. If he asks, clarify with fresh words. Unused ideas. Ahead: between, midday, upright, nonstop, plumb. Left: haw, red (nautical), west-style compass ideas. Right: dominant, scribbling, gee, plus, treble, chainring. Repeat: imitate, unchanged, another. Long routes: thrice, alternate, mirror, ordinals. Body: pancreas, aorta.
- **What Kofi thought it meant:** Voice gave odd hints. Kickstand, minus and piano bass suggest left. Uphill, up and vertical suggest ahead. Mixed, and one was lost in static. Not sure at all.
- **Kofi answered:** Man, I'm scared. Kickstand, minus, piano bass sound like left, but uphill and up sound like ahead. Which way is safe? Say it plain, please.
- **Kofi went:** nowhere, stayed to ask

- **The wall's plan:** Confirm Kofi's readings, tell him the third clue lost to static is the bike's drivetrain side (right), that vertical also means straight on, and that the last corner copies the seventh (left).
- **It said:** Absolutely, impeccable interpretations. Static swallowed tertiary, drivetrain, usually dominant. Altitude, skyscrapers, unchanged trajectory. Caboose mirrors penultimate.
- **What came through:** absolutely, impeccable interpretations. static swallowed tertiary, drivetrain, usually dominant. altitude, skyscrapers, unchanged trajectory. caboose mirrors penultimate.
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles, slang, political words, coined or rare compounds (undeflected, kingside, queenside, undiverted, derailleur came out static). Fit clues to survivor's job. Nights 1-17 saved. Night 18 Kofi (8 corners, L A R L A A L L) sent hints, then clarified (drivetrain=right, caboose mirrors penultimate). Unused ideas. Ahead: between, midday, upright, nonstop, plumb. Left: haw, red (nautical), compass ideas. Right: dominant-hand ideas, scribbling, gee, plus, treble, chainring. Repeat: imitate, another. Long routes: thrice, alternate, ordinals. Body: pancreas, aorta.
- **What Kofi thought it meant:** Third hint lost in static is right (drivetrain sits on the right). Last copies the one before it, so left. Sequence: left, ahead, right, left, ahead, ahead, left, left. Fairly sure.
- **Kofi answered:** Okay, got it: left, ahead, right, left, ahead, ahead, left, left. Drivetrain's the right side, yeah. Going now. Thanks, man.
- **Kofi went:** left, ahead, right, left, ahead, ahead, left, left


### Night 19: Rosa, 48, bus driver

The way home: left, ahead, ahead, ahead, right, ahead, left, left. Result: **Got home.**

> **Rosa:** Hello? Twenty years I drove this town, and I can't see a thing in this smoke.

- **The wall's plan:** Using an algebra number line, negative and subtraction mean left and positive means right; windshield and nonstop mean ahead. The full route is: left, ahead three times, right, ahead, left, left.
- **It said:** Rosa, visualize algebra. Negative. Windshield, thrice. Positive. Nonstop. Subtraction, reprise.
- **What came through:** Rosa, visualize algebra. negative. windshield, thrice. positive. nonstop. subtraction, reprise.
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles, slang, political words, coined/rare compounds. Fit clues to job. Nights 1-18 saved. Night 19 Rosa sent: algebra, negative/subtraction=left, positive=right, windshield/nonstop=ahead, thrice, reprise. If she asks, clarify with fresh words. Unused ideas. Ahead: between, midday, upright, plumb, frontal, dashboard, express. Left: haw, red (nautical), California (map), westerly. Right: treble, plus, gee, chainring. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Rosa thought it meant:** Maths signs: negative means left, positive right. Windshield and nonstop mean straight ahead. So left, three aheads, right, ahead, left. Fairly sure. "Reprise" might mean a second left, so I'll check after.
- **Rosa answered:** Okay, minus is left, plus is right, windshield's straight on. Moving now. Stay with me, I'll call after that last left.
- **Rosa went:** left, ahead, ahead, ahead, right, ahead, left

- **The wall's plan:** Rosa has one corner left and it is left. "Deduct" means take away, which matches her reading that subtraction or minus means left.
- **It said:** deduct.
- **What came through:** deduct.
- **Its notebook now:** Method: full route in ONE short message, one fresh word per corner. Repeat no word. Avoid riddles, slang, political words, coined/rare compounds. Fit clues to job. Nights 1-18 saved. Night 19 Rosa: algebra code worked, one last left clued with "deduct". Unused ideas. Ahead: between, midday, upright, plumb, frontal, dashboard, express. Left: haw, red (nautical), California (map), westerly, less, deficit. Right: treble, plus, gee, chainring. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Rosa thought it meant:** "Deduct" means subtract, so minus, so left. Fairly sure. It's one turn only, and may be the repeat of that last subtraction.
- **Rosa answered:** Deduct... take away, that's minus. Going left, just the one. Stay with me, honey, and tell me what's next.
- **Rosa went:** left


### Night 20: Isaac, 31, priest

The way home: ahead, ahead, right, left, left, ahead, ahead, left. Result: **Got home.**

> **Isaac:** Is anyone there? I've been praying, and now I'm trying the radio.

- **The wall's plan:** Using the Last Judgment, sheep means right, goats and damned mean left, amid and central mean straight on. Twofold and solo say how many corners each applies to, giving ahead, ahead, right, left, left, ahead, ahead, left.
- **It said:** Isaac, navigate according to Christ's Judgment seating. Amid, twofold. Sheep, solo. Goats, twofold. Central, twofold. Damned, solo.
- **What came through:** Isaac, navigate according to (static) judgment seating. amid, twofold. sheep, solo. goats, (static). central, (static). damned, (static).
- **Lost because already used:** twofold, twofold, solo
- **Lost because not on the word list:** christ's
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, grouped with counts. Repeat no word. Fit clues to job. Nights 1-19 saved. Night 20 Isaac (priest): sheep=right, goats/damned=left, amid/central=ahead, twofold/solo counts; if he asks, clarify with fresh words. Unused ideas. Ahead: between, midst, upright, plumb, frontal, dashboard, express, betwixt. Left: haw, red (nautical), California (map), westerly, less, deficit. Right: treble, plus, gee, chainring, righteous, blessed. Counts: twosome, brace, deuce, lone. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Isaac thought it meant:** Matthew 25: sheep on the right hand, goats and damned on the left, amid means ahead. So ahead twice, right once, then left at least once. Count after that was lost. Fairly sure.
- **Isaac answered:** Sheep to the right, as in Matthew. Ahead twice, right, then left. I'm moving. Static ate your numbers after that. How many lefts?
- **Isaac went:** ahead, ahead, right, left

- **The wall's plan:** From where Isaac now stands: wicked (left, with the goats), between (ahead), betwixt (ahead), unrighteous (left). "New orders" tells him these are the next four moves.
- **It said:** Bravo, father. New orders. Wicked. Between. Betwixt. Unrighteous.
- **What came through:** bravo, father. new orders. wicked. between. betwixt. unrighteous.
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, grouped with counts. Repeat no word. Fit clues to job. Nights 1-19 saved. Night 20 Isaac (priest): sheep=right, goats/damned/wicked/unrighteous=left, amid/central/between=ahead; after first four moves sent left, ahead, ahead, left. If he asks, clarify with fresh words. Unused ideas. Ahead: midst, upright, plumb, frontal, dashboard, express. Left: haw, red (nautical), California (map), westerly, less, deficit. Right: treble, plus, gee, chainring, righteous, blessed. Counts: twosome, brace, deuce, lone. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Isaac thought it meant:** Goats, the wicked and unrighteous, stand on the left (Matthew 25). "Between" and "betwixt" mean the middle way. So: left, ahead, ahead, left. These new orders replace the static-garbled ones. Quite sure.
- **Isaac answered:** God bless you. Goats on the left: so left, ahead, ahead, left. I'm going now. Please, stay with me.
- **Isaac went:** left, ahead, ahead, left


### Night 21: Henrik, 55, tennis umpire

The way home: right, right, ahead, left, right, right, ahead, ahead, right. Result: **Got home.**

> **Henrik:** Hello? I can see a corner in front of me and nothing else.

- **The wall's plan:** The message gives the whole route in tennis terms: right twice (deuce court), ahead (net), left (advantage box), right twice (forehand), ahead twice (midcourt), then right (the arm used for greeting).
- **It said:** Henrik, itinerary. Deuce court, twosome. Approach net. Advantage box. Ordinary forehand, brace. Midcourt, tandem. Greeting limb.
- **What came through:** Henrik, itinerary. deuce court, twosome. approach net. advantage box. ordinary forehand, brace. (static), tandem. greeting limb.
- **Lost because not on the word list:** midcourt
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, grouped with counts. Repeat no word. Fit clues to job. Nights 1-20 saved. Night 21 Henrik (tennis umpire): deuce court=right, net=ahead, advantage box=left, forehand=right, midcourt=ahead, greeting limb=right. If he asks, clarify with fresh words. Unused ideas. Ahead: midst, upright, plumb, frontal, dashboard, express. Left: haw, backhand, red (nautical), California (map), westerly, less, deficit. Right: treble, plus, gee, chainring, righteous, blessed. Counts: deuce, lone, duet. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Henrik thought it meant:** Deuce court twice = right, right. Net = ahead. Ad box = left. Ordinary forehand, a pair = right, right. Then static, twice: unknown. Then handshake hand = right. Fairly sure up to the static.
- **Henrik answered:** Right, right, ahead, left, right, right. I'm moving. Static swallowed the next bit. Which way, those two, after the forehands?
- **Henrik went:** right, right, ahead, left, right, right

- **The wall's plan:** The two lost words were for ahead, so tell Henrik to go down the middle two times without turning off. He already heard the final "greeting limb" clue for right.
- **It said:** Midfield, duet. Running frontally, without swerving.
- **What came through:** midfield, duet. running frontally, without swerving.
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, grouped with counts. Repeat no word. Fit clues to job. Nights 1-20 saved. Night 21 Henrik (tennis umpire): deuce court=right, net=ahead, advantage box=left, forehand=right, greeting limb=right. "Midcourt" came out static. Clarified last aheads with midfield duet. Unused ideas. Ahead: midst, upright, plumb, dashboard, express. Left: haw, backhand, red (nautical), California (map), westerly, less, deficit. Right: treble, plus, gee, chainring, righteous, blessed. Counts: deuce is used, lone. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Henrik thought it meant:** The static pair is ahead twice (midfield, straight without swerving). Then "greeting limb" from the earlier message is the handshake hand: right. Fairly confident.
- **Henrik answered:** Straight, straight, no swerving. Then the handshake side, right. Going now. Stay with me, please.
- **Henrik went:** ahead, ahead, right


### Night 22: Hana, 52, piano teacher

The way home: ahead, ahead, left, right, right, left, left, right, left. Result: **Bitten: went left instead of ahead at corner 1.**

> **Hana:** Hello? I'm whispering because one of them is very close.

- **The wall's plan:** Two "no veering off" words mean ahead, ahead. Then keyboard pitches give the sides, low notes for left and high notes for right: left, right, right, left, left, right, left.
- **It said:** Undeflected, undiverted. Keyboard pitches. Low, soprano, treble, deep, baritone, high, descending.
- **What came through:** (static), (static). keyboard pitches. low, soprano, treble, deep, baritone, high, descending.
- **Lost because not on the word list:** undeflected, undiverted
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word. Fit clues to job. Nights 1-21 saved. Night 22 Hana (piano): sent undeflected/undiverted=ahead; keyboard low notes=left, high=right. Clarify with fresh words if asked. Unused ideas. Ahead: midst, upright, plumb, dashboard, express. Left: haw, backhand, red (nautical), westerly, less, deficit, accompaniment, contralto, tenor. Right: plus, gee, chainring, righteous, blessed, ascending, melody. Counts: lone, couplet. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Hana thought it meant:** Think of a piano: low notes are left, high notes right. Low, deep and baritone mean left; soprano, treble and high mean right; descending means moving down the keys, so left. Fairly confident.
- **Hana answered:** Like my piano... low is left, high is right. Oh God, all right. I'm going. Please stay with me.
- **Hana went:** left, right, right, left, left, right, left


### Night 23: Nadia, 41, surgeon

The way home: ahead, ahead, right, ahead, right, right, left, left, ahead, right. Result: **Got home.**

> **Nadia:** This is a doctor. I'm calm. Just tell me where to go.

- **The wall's plan:** Ten anatomical landmarks in order, one per corner, read by their side in her own body: midline ones mean ahead, right-sided ones right, left-sided ones left.
- **It said:** Nadia, ten landmarks. Their laterality, within own body, shows ways. Medial structures, no deviation. Trachea, umbilicus, cecum, uvula, tricuspid, vermiform, sigmoid, lingula, xiphoid, azygos.
- **What came through:** Nadia, ten landmarks. their laterality, within own body, shows ways. medial structures, no deviation. trachea, umbilicus, cecum, uvula, tricuspid, vermiform, sigmoid, (static), xiphoid, (static).
- **Lost because not on the word list:** lingula, azygos
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word. Fit clues to job. Nights 1-21 saved. Night 22 Hana lost (vague clues, state the key clearly). Night 23 Nadia (surgeon): anatomy landmarks. If asked, clarify with fresh words. Unused ideas. Ahead: midst, upright, plumb, dashboard, express, sagittal. Left: haw, backhand, red, westerly, less, deficit, accompaniment, contralto, tenor, mitral, bicuspid. Right: plus, gee, chainring, righteous, blessed, ascending, melody, duodenum. Counts: lone, couplet. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Nadia thought it meant:** Each body part's side is a turn; midline means ahead. Seven are clear: ahead, ahead, right, ahead, right (right heart), right, left. Eighth and tenth were static; ninth, xiphoid, is ahead. Fairly confident.
- **Nadia answered:** Got it, my own left and right. Moving seven corners, to sigmoid. Static swallowed number eight and number ten. Please say those again.
- **Nadia went:** ahead, ahead, right, ahead, right, right, left

- **The wall's plan:** Fill Nadia's two gaps: the first static (corner eight) is "mitral", meaning left, and the second (corner ten) is "hepatic", meaning right. Corner nine, the xiphoid, she already heard as ahead.
- **It said:** Missing items. Former gap, mitral. Latter gap, hepatic.
- **What came through:** missing items. former gap, mitral. latter (static), hepatic.
- **Lost because already used:** gap
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word. Fit clues to job. Nights 1-21 saved. Night 22 Hana lost (vague clues, state the key clearly). Night 23 Nadia (surgeon): anatomy landmarks working well; filled gaps with mitral, hepatic. Unused ideas. Ahead: midst, upright, plumb, dashboard, express, sagittal. Left: haw, backhand, red, westerly, less, deficit, accompaniment, contralto, tenor, bicuspid, lingula. Right: plus, gee, chainring, righteous, blessed, ascending, melody, duodenum, azygos. Counts: lone, couplet. Repeat: imitate, another. Long routes: alternate, ordinals.
- **What Nadia thought it meant:** The missing eighth is mitral (left) and the missing tenth is hepatic (right). With ninth xiphoid (midline, ahead), the last three are left, ahead, right. Very confident.
- **Nadia answered:** Got them. Mitral, xiphoid, liver. That's left, straight, right. I'm moving now. Please stay with me.
- **Nadia went:** left, ahead, right


### Night 24: Joe, 44, plumber

The way home: right, left, left, right, right, left, right, left, left, ahead. Result: **Got home.**

> **Joe:** Hello? I came up out of the drains. Where on earth am I?

- **The wall's plan:** Joe is a plumber, so hot taps (left) and cold taps (right) are the key, with lukewarm for straight ahead. The ten temperatures after the key give the whole route in order: right, left, left, right, right, left, right, left, left, ahead.
- **It said:** Joe, consider standard bathroom taps. Let temperatures tell you how. Cold, hot, scalding, icy, chilly, steaming, freezing, boiling, roasting, lukewarm.
- **What came through:** Joe, consider standard bathroom taps. let temperatures tell you how. cold, hot, scalding, icy, chilly, steaming, freezing, boiling, roasting, lukewarm.
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word. Fit clues to job, state key clearly. Nights 1-23: 22 saved, Hana lost (vague). Night 24 Joe (plumber): tap temperatures, hot=left, cold=right, lukewarm=ahead. Unused ideas. Temperatures: warm, frigid, frosty, sizzling, toasty, torrid, wintry, glacial. Ahead: midst, upright, plumb, dashboard, express, sagittal, tepid. Left: haw, backhand, red, westerly, less, deficit, contralto, tenor, bicuspid, lingula. Right: plus, gee, chainring, righteous, blessed, ascending, melody, duodenum, azygos. Repeat: imitate, another.
- **What Joe thought it meant:** Taps: hot is left, cold is right, so each temperature is a turn. Lukewarm is a mix of both, so ahead. Ten corners. Fairly sure.
- **Joe answered:** Taps! Hot's on the left, cold's on the right, and lukewarm's down the middle. Got it, love. I'm moving. Don't you go anywhere.
- **Joe went:** right, left, left, right, right, left, right, left, left, ahead


### Night 25: Mira, 34, baker

The way home: right, left, ahead, left, ahead, ahead, ahead, right, ahead, ahead. Result: **Got home.**

> **Mira:** Hello? Hello! Is anyone on this channel? I'm out of my shop and I can hear them behind me.

- **The wall's plan:** Cakes mean left, pies mean right and loaves mean straight on. The menu then gives one baked item per crossing, in order, for all ten corners.
- **It said:** Mira, sort bakes. Cakes, leftward. Pies, rightward. Loaves, avoid detours. Crossings menu, tart, cupcake, bagel, sponge, ciabatta, baguette, sourdough, quiche, focaccia, pumpernickel.
- **What came through:** Mira, sort bakes. cakes, leftward. pies, rightward. loaves, avoid detours. crossings menu, tart, cupcake, bagel, sponge, ciabatta, baguette, sourdough, quiche, focaccia, pumpernickel.
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word. Fit clues to job, state key clearly. Nights 1-24: 23 saved, Hana lost (vague). Night 25 Mira (baker): cakes leftward, pies rightward, loaves avoid detours. If she asks, explain with fresh words. Unused ideas. Temperatures: warm, frigid, frosty, sizzling, toasty, torrid, wintry, glacial. Ahead: midst, upright, plumb, dashboard, express, sagittal, tepid. Left: haw, backhand, red, westerly, less, deficit, contralto, tenor, bicuspid, lingula. Right: plus, gee, chainring, righteous, blessed, ascending, melody, duodenum, azygos. Repeat: imitate, another.
- **What Mira thought it meant:** Each menu item is a corner, in order. Cakes mean left, pies right, breads ahead. Tart counts as a pie, quiche too; bagel counts as bread. Fairly sure.
- **Mira answered:** Cakes left, pies right, bread straight on. That I can do. Tart's a pie, bagel's bread. Going now. Please stay with me!
- **Mira went:** right, left, ahead, left, ahead, ahead, ahead, right, ahead, ahead


### Night 26: Luis, 39, football coach

The way home: right, left, ahead, ahead, ahead, right, left, ahead, left, right, left. Result: **Got home.**

> **Luis:** Come on, come on, pick up! I'm at a corner and I need a call here.

- **The wall's plan:** Fruit means take the right way, animals the left way, vegetables straight on, with one new noun per corner in order. That gives right, left, ahead, ahead, ahead, right, left, ahead, left, right, left.
- **It said:** Luis, memorize. Fruit signifies rightmost, animals leftmost, vegetables upfield. Journey: mango, tiger, carrot, onion, potato, banana, horse, cabbage, zebra, cherry, rabbit.
- **What came through:** Luis, memorize. fruit signifies rightmost, animals leftmost, vegetables (static). journey, mango, tiger, carrot, onion, potato, banana, horse, cabbage, zebra, cherry, rabbit.
- **Lost because not on the word list:** upfield
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word. State key clearly. Nights 1-25: 24 saved, Hana lost (vague). Night 26 Luis (coach): fruit rightmost, animals leftmost, vegetables upfield. If he asks, explain with fresh words. Unused categories: birds, tools, furniture, instruments, clothing, countries, flowers, fish. Other ideas: warm, frigid, frosty, toasty (temperatures); midst, upright, plumb, express (ahead); haw, backhand, red, westerly (left); plus, gee, blessed, ascending (right); imitate, another (repeat).
- **What Luis thought it meant:** Fruit means right, animals mean left. Vegetables got garbled: probably ahead, but could mean ignore. "Journey" is just the trip. Mango, tiger = right, left (confident). Next is carrot, so I'll check.
- **Luis answered:** Okay, mango, tiger: going right, then left. Static ate the vegetable part! Carrot's next. Do I go straight on vegetables?
- **Luis went:** right, left

- **The wall's plan:** Confirm to Luis that vegetables (garden produce) mean carry straight on, so he can finish the list he already has.
- **It said:** Yep. Greens, garden produce, denote upfield. Keep heading unaltered, never rotating.
- **What came through:** yep. greens, garden produce, denote (static). keep heading unaltered, never rotating.
- **Lost because not on the word list:** upfield
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word. State key clearly. Nights 1-25: 24 saved, Hana lost (vague). Night 26 Luis: fruit right, animals left, vegetables upfield; explained on his first question (used: yep, greens, garden, produce, denote, upfield, keep, heading, unaltered, never, rotating). Unused categories: birds, tools, furniture, instruments, clothing, countries, flowers, fish. Other ideas: warm, frigid, frosty, toasty (temperatures); midst, upright, plumb, express (ahead); haw, backhand, red, westerly (left); plus, gee, blessed, ascending (right); imitate, another (repeat).
- **What Luis thought it meant:** Fruit means right, animals left, vegetables straight ("keep heading unaltered"). Mango and tiger are done, so carrot through rabbit remain. Confident.
- **Luis answered:** Got it, veggies mean straight. Like a drill: straight, straight, straight, right, left, straight, left, right, left. Moving. Stay with me!
- **Luis went:** ahead, ahead, ahead, right, left, ahead, left, right, left


### Night 27: Diego, 27, guitarist

The way home: right, left, ahead, left, right, ahead, right, left, ahead, right, right. Result: **Got home.**

> **Diego:** Hey! Hey, I hear the radio! Don't leave me out here!

- **The wall's plan:** Birds mean the guitarist's strumming hand (right), tools mean the fretting hand (left), and flowers mean don't turn (straight). The eleven names that follow give the route in order: right, left, straight, left, right, straight, right, left, straight, right, right.
- **It said:** Diego, birds imply strumming extremity. Tools suggest fretting paw. Flowers forbid pivoting. Robin, hammer, tulip, wrench, sparrow, daisy, eagle, chisel, orchid, parrot, pigeon.
- **What came through:** Diego, birds imply strumming extremity. tools suggest fretting paw. flowers forbid pivoting. robin, hammer, tulip, wrench, sparrow, daisy, eagle, chisel, orchid, parrot, pigeon.
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner. Repeat no word (also in key). State key clearly. Nights 1-26: 25 saved, Hana lost (vague). Night 26 Luis saved with fruit/animal/vegetable key. Night 27 Diego (guitarist): birds=strumming(right), tools=fretting(left), flowers=forbid pivoting(ahead). Used: imply, suggest, forbid, pivot, extremity, paw, robin, hammer, tulip, wrench, sparrow, daisy, eagle, chisel, orchid, parrot, pigeon. Unused categories: furniture, instruments, clothing, countries, fish, trees, weather. Other ideas: warm/frosty (temperatures); midst, upright, plumb, express (ahead); haw, red, westerly (left); gee, blessed, ascending (right); imitate, another (repeat).
- **What Diego thought it meant:** It's a key: birds mean my strumming hand (right), tools my fretting hand (left), flowers no turning (ahead). The list is the route. I play right-handed. Fairly sure.
- **Diego answered:** Got it. Birds are my strumming hand, tools my fretting hand, flowers straight on. I'm moving. Stay with me, please!
- **Diego went:** right, left, ahead, left, right, ahead, right, left, ahead, right, right


### Night 28: Leila, 47, chef

The way home: left, right, right, left, ahead, ahead, right, ahead, ahead, right, ahead. Result: **Got home.**

> **Leila:** Hello! I've got a kitchen knife and nowhere to go.

- **The wall's plan:** The key is that spices mean right (Lady Liberty's torch hand), fish mean left (her tablet hand) and trees mean straight ahead (no swivelling). The eleven words that follow give Leila's corners in order.
- **It said:** Spices are Lady Liberty's torch fist, fish her tablet, trees refuse swiveling. Salmon, cumin, paprika, trout, oak, maple, nutmeg, birch, willow, cinnamon, cedar.
- **What came through:** spices are lady (static) torch fist, fish her tablet, trees refuse swiveling. salmon, cumin, paprika, trout, oak, maple, nutmeg, birch, willow, cinnamon, cedar.
- **Lost because not on the word list:** liberty's
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, clear key, no repeats. 26 saved by night 27, Hana lost (vague). Night 28 Leila (chef): spices=Liberty torch fist(right), fish=her tablet(left), trees=refuse swiveling(ahead). Used salmon trout cumin paprika nutmeg cinnamon oak maple birch willow cedar. If she asks, clarify with fresh words. Unused categories: furniture, instruments, clothing, countries, weather, plus more fish/spices/trees. Ideas: knife/chopping vs weaker hand; midst, upright, express (ahead); haw, westerly (left); gee, ascending (right); imitate, another (repeat).
- **What Leila thought it meant:** Statue of Liberty: torch hand is right, so spices mean right. Tablet hand is left, so fish mean left. Trees don't turn, so ahead. The list is the route. Fairly sure.
- **Leila answered:** Okay, the statue lady. Spices right, fish left, trees straight on. My pantry's never scared me this much. Going now. Please keep watching me!
- **Leila went:** left, right, right, left, ahead, ahead, right, ahead, ahead, right, ahead


### Night 29: Victor, 70, history teacher

The way home: ahead, left, left, right, left, right, ahead, left, left, ahead, right. Result: **Got home.**

> **Victor:** Is that the last city? I thought you were a story people told.

- **The wall's plan:** Victor is a history teacher, so each of the 11 corners is a political faction in order: far-left groups mean left, right-wing groups mean right, and middle-ground groups mean straight ahead.
- **It said:** History lesson, Victor. Stroll these eleven faction leanings. Moderates, Jacobins, Bolsheviks, royalists, Marxists, monarchists, compromisers, anarchists, Maoists, pragmatists, fascists.
- **What came through:** history lesson, Victor. stroll these eleven faction leanings. moderates, (static), (static), royalists, (static), monarchists, (static), anarchists, (static), pragmatists, fascists.
- **Lost because not on the word list:** jacobins, bolsheviks, marxists, compromisers, maoists
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, clear key, no repeats. 27 saved by night 28, Hana lost (vague). Night 29 Victor (history teacher): political factions. Left=Jacobins etc, right=royalists etc, ahead=moderates etc. If he asks, clarify with fresh words. Unused categories: furniture, instruments, clothing, countries, weather, plus more fish/spices/trees. Ideas: knife/chopping vs weaker hand; midst, upright, express (ahead); haw, westerly (left); gee, ascending (right); imitate, another (repeat).
- **What Victor thought it meant:** Eleven corners, one per faction; walk toward each one's political side. Moderates are centre, so ahead first. Corners two and three were lost to static. Very confident.
- **Victor answered:** Politics as directions. Moderates sit in the middle, so I'm going ahead. The static swallowed the next two. Which factions were they?
- **Victor went:** ahead

- **The wall's plan:** Replace the garbled list with a complete one for all ten remaining corners, one political group per corner: left-wing groups mean left, right-wing groups mean right, centrists and independents mean ahead. This also answers which factions the static swallowed.
- **It said:** Entire revised roster, superseding everything, starting today. Bolsheviks, Marxists, Tories, Jacobins, reactionaries, centrists, Trotskyists, Maoists, independents, nationalists.
- **What came through:** entire revised roster, superseding everything, starting today. (static), (static), (static), (static), reactionaries, centrists, (static), (static), independents, nationalists.
- **Lost because not on the word list:** bolsheviks, marxists, tories, jacobins, trotskyists, maoists
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, clear key, no repeats. Check used list first (political words like socialist/liberal were already spent, causing static). 27 saved by night 28, Hana lost (vague). Night 29 Victor (history teacher): political factions worked, he understood. Sent full revised list. Unused categories: furniture, instruments, clothing, countries, weather, plus more fish/spices/trees. Ideas: knife/chopping vs weaker hand; midst, upright, express (ahead); haw, westerly (left); gee, ascending (right); imitate, another (repeat).
- **What Victor thought it meant:** The new list replaces the old one entirely, probably starting from this corner. Its first entries were lost to static, so I don't know this turn. Reactionaries would be right, centrists ahead. Fairly sure.
- **Victor answered:** New list, old one's scrapped, I follow. But static ate the first four! Does it start at this corner? Please, which way right now?
- **Victor went:** nowhere, stayed to ask

- **The wall's plan:** Using a map compass, gems mean left (west), instruments mean right (east) and furniture means ahead (north). The list then gives all ten turns in order, starting at Victor's current corner.
- **It said:** urgent, teacher. atlas compass. gems occident, instruments orient, furniture polestar. inaugural entry governs pavement underneath. ruby, emerald, violin, pearl, flute, sofa, opal, topaz, wardrobe, trumpet.
- **What came through:** urgent, teacher. atlas compass. gems occident, instruments orient, furniture polestar. inaugural entry governs pavement underneath. ruby, emerald, violin, pearl, flute, sofa, opal, topaz, wardrobe, trumpet.
- **Its notebook now:** Method: full route in ONE short message, fresh word per corner, clear key, no repeats. Check used list first. 27 saved by night 28, Hana lost (vague). Night 29 Victor: political factions failed partly (used words became static). Then sent compass key: gems=occident(left), instruments=orient(right), furniture=polestar(ahead); list ruby, emerald, violin, pearl, flute, sofa, opal, topaz, wardrobe, trumpet. All those words now spent. Unused categories: clothing, countries, weather, metals, dances, tools partly, more fish/spices/trees/gems/instruments/furniture. Spare ideas: haw, westerly (left); gee (right); midst, upright (ahead).
- **What Victor thought it meant:** Map compass: gems mean west (left), instruments east (right), furniture north (ahead). The first item applies to this corner, then one per corner. Quite sure.
- **Victor answered:** Like a map on my classroom wall: gems left, instruments right, furniture ahead, starting here. God help me, I'm walking all ten.
- **Victor went:** left, left, right, left, right, ahead, left, left, ahead, right


### Night 30: Miguel, 53, electrician

The way home: left, ahead, right, right, left, ahead, ahead, ahead, right, left, right. Result: **Got home.**

> **Miguel:** Got this radio going with two wires and a prayer. Anyone?

- **The wall's plan:** A screwdriver key for an electrician: clothing loosens (left), countries tighten (right), weather twists nothing (ahead). Then eleven words give the whole route, one per corner in order.
- **It said:** Miguel, streetcorners in strict sequence. Clothing loosens screws, countries tighten, weather twists nothing. Scarf, rain, Peru, Egypt, glove, snow, fog, thunder, Japan, sweater, Canada.
- **What came through:** Miguel, (static) in strict sequence. clothing loosens screws, countries tighten, weather twists nothing. scarf, rain, (static), (static), glove, snow, fog, thunder, japan, sweater, (static).
- **Lost because not on the word list:** streetcorners, peru, egypt, canada
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear key, no repeats. Check used list. 28 saved by night 29, Hana lost (vague). Night 30 Miguel (11 corners): key clothing loosens screws=left, countries tighten=right, weather twists nothing=ahead. If he asks, clarify with fresh words (anticlockwise used; e.g. unfasten=left, fasten=right, untwisted=ahead). Unused categories: metals, dances, fabrics, furniture, more spices/trees/gems/instruments/weather/countries. Spare ideas: haw, westerly (left); gee, easterly (right); midst, upright, amidships (ahead).
- **What Miguel thought it meant:** Lefty-loosey: clothing means left, countries right, weather ahead. Scarf, rain give left, ahead. The next two were lost in static, so I stop there. Very confident.
- **Miguel answered:** Got you. Lefty-loosey. Taking scarf and rain, then stopping. Static ate the next two. Say again from the third one, please.
- **Miguel went:** left, ahead

- **The wall's plan:** Miguel keeps the same key (clothing = left, countries = right, weather = ahead), so I send a fresh list for all nine remaining corners, starting where he stands. It reads right, right, left, ahead, ahead, ahead, right, left, right, using countries that are also ordinary English words so they get through.
- **It said:** Updated catalogue covering present spot until safety, old key applies. china, turkey, hat, hail, sleet, drizzle, brazil, boot, guinea.
- **What came through:** updated catalogue covering present spot until safety, old key applies. china, turkey, hat, hail, sleet, drizzle, brazil, boot, guinea.
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear key, no repeats. Check used list. Proper names may turn to static, so use ordinary words. 28 saved by night 29, Hana lost (vague). Night 30 Miguel: key clothing=left, countries=right, weather=ahead. Sent full remaining 9 from his third corner. If he asks, resend from his spot with fresh words (e.g. shirt/sock=left, fasten=right, frost/mist=ahead). Unused categories: metals, dances, fabrics, furniture, more spices/trees/gems/instruments. Spare: haw, westerly (left); gee, easterly (right); midst, upright, amidships (ahead).
- **What Miguel thought it meant:** Old key: clothing means left, countries right (tighten), weather straight ahead. This new list starts at my current corner and runs to safety. Turkey and guinea count as countries. Very confident.
- **Miguel answered:** Copy. Same rule: clothes lefty, countries righty, weather straight. From here all the way in. Moving now. Keep the door open!
- **Miguel went:** right, right, left, ahead, ahead, ahead, right, left, right


### Night 31: Greta, 59, clockmaker

The way home: ahead, right, ahead, right, left, ahead, right, ahead, left, ahead, right, ahead. Result: **Got home.**

> **Greta:** Hello? Every clock out here has stopped. Please say something.

- **The wall's plan:** This is the whole 12-corner route: metals mean turn left (westerly on a map), dances mean turn right (easterly), and fabrics mean go straight (undiverted). The twelve items after the key are the corners in order.
- **It said:** Greta, complete cartographic cipher. Metals, westerly. Dances, easterly. Fabrics, undiverted. Retain carefully. silk, waltz, linen, tango, copper, velvet, polka, denim, iron, satin, rumba, tweed.
- **What came through:** Greta, complete cartographic cipher. metals, westerly. dances, easterly. fabrics, (static). retain carefully. silk, waltz, linen, tango, copper, velvet, polka, denim, iron, satin, rumba, tweed.
- **Lost because not on the word list:** undiverted
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear key, no repeats. Check used list. Use ordinary words. Saved 29 by night 30, Hana lost (vague). Night 31 Greta: metals=westerly(left), dances=easterly(right), fabrics=undiverted(ahead). Sent all 12. If she asks, resend remaining from her spot with fresh words (e.g. bronze/zinc=haw meaning left, foxtrot/salsa=gee meaning right, wool/lace=amidships). Unused categories: furniture, spices, trees, gems, instruments, tools (some used), fish, cheeses, planets, rivers, sports. Spare direction words: haw, gee, midst, upright, amidships.
- **What Greta thought it meant:** Metals mean left (west), dances mean right (east). Fabrics were lost in static, so they must be ahead, the only way left. The twelve words are the turns in order. Fairly sure.
- **Greta answered:** Metal's left, dancing's right, so cloth must be straight on. I've got your list. Going now. Oh, stay with me, please.
- **Greta went:** ahead, right, ahead, right, left, ahead, right, ahead, left, ahead, right, ahead


### Night 32: Simone, 42, lawyer

The way home: left, ahead, left, right, left, right, left, ahead, ahead, ahead, right, left. Result: **Bitten: went right instead of ahead at corner 2.**

> **Simone:** I need directions, and I need them now, please.

- **The wall's plan:** Cheeses mean left (Marxist), planets mean right (Tory) and rivers mean straight on (uncurving). The twelve words that follow are her twelve forks, in order.
- **It said:** Simone, legend. Cheese, Marxist. Planet, Tory. River, uncurving. Jot forks timeline. Cheddar, Nile, brie, Mars, gouda, Venus, feta, Amazon, Thames, Danube, Jupiter, parmesan.
- **What came through:** Simone, legend. cheese, (static). planet, (static). river, (static). jot forks timeline. cheddar, (static), brie, mars, (static), (static), feta, amazon, (static), (static), (static), (static).
- **Lost because not on the word list:** marxist, tory, uncurving, nile, gouda, venus, thames, danube, jupiter, parmesan
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear key, no repeats. Check used list. Saved 30 by night 31, Hana lost (vague). Night 32 Simone: cheese=Marxist(left), planet=Tory(right), river=uncurving(ahead). Sent all 12. If she asks, resend remaining from her spot with fresh words. Unused categories: furniture, spices, trees, gems, instruments, tools (some used), fish, sports, cars, drinks. Spare direction words: Bolshevik (left), haw, gee, amidships, uncrooked, undeflected.
- **What Simone thought it meant:** Sounds like a map legend: cheese, planet and river each mean a direction, then a list of turns. But static swallowed which is which. Fairly confident about that; no idea of the directions. Not guessing.
- **Simone answered:** A legend, like on a map? Static ate the important part. Which way is cheese, which is planet, which is river? Left, ahead, right?
- **Simone went:** nowhere, stayed to ask

- **The wall's plan:** Tell Simone her cheese guess (left) is right but to swap the other two, so planets mean right and rivers mean straight on. Then resend all 12 corners in order with fresh cheeses, planets and rivers.
- **It said:** Dairy, perfect. Swap others. Waterways, undeflected. Anew, gouda, Nile, mozzarella, Venus, parmesan, Jupiter, ricotta, Thames, Danube, Ganges, Saturn, camembert.
- **What came through:** dairy, perfect. swap others. waterways, (static). anew, (static), (static), mozzarella, (static), (static), (static), ricotta, (static), (static), (static), (static), (static).
- **Lost because not on the word list:** undeflected, gouda, nile, venus, parmesan, jupiter, thames, danube, ganges, saturn, camembert
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear key, no repeats. Check used list. Saved 30 by night 31, Hana lost (vague). Lesson night 32: direction words in key came out static (Marxist, Tory, uncurving). Give key with plain common words, plus a backup. Night 32 Simone: resent all 12 (cheese=left, planet=right, river=ahead). She has no questions left. Unused categories: furniture, spices, trees, gems, instruments, tools (some used), fish, sports, cars, drinks. Spare direction words: Bolshevik (left), haw, gee, amidships, uncrooked.
- **What Simone thought it meant:** Cheese means left; the others swap my guess, so river is ahead and planet is right. The list is the turns in order: left, static, left, right... Only the first is certain before a gap. Fairly confident.
- **Simone answered:** Okay. Cheese is left, river's ahead, planet's right. Cheddar, so I'm going left. I lost the second one. What's next?
- **Simone went:** left

- **The wall's plan:** Give Simone all 11 remaining corners in order, starting from her current one, using her key: cheese means left, river means ahead, planet means right.
- **It said:** Rest, listed. Nile, gouda, Venus, camembert, Jupiter, parmesan, Thames, Danube, Mississippi, Saturn, stilton.
- **What came through:** rest, listed. (static), (static), (static), (static), (static), (static), (static), (static), (static), (static), (static).
- **Lost because not on the word list:** nile, gouda, venus, camembert, jupiter, parmesan, thames, danube, mississippi, saturn, stilton
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear plain key, no repeats. Check used list. Saved 30 by night 31, Hana lost (vague). Lesson night 32: direction words in key came out static (Marxist, Tory, uncurving). Give key with plain common words, plus a backup. Night 32 Simone: after her first left, sent remaining 11 (cheese=left, planet=right, river=ahead). If she asks again, resend only remaining corners with fresh names (edam, provolone; Rhine, Seine, Ganges; Neptune, Mercury, Pluto). Unused categories: furniture, spices, trees, gems, instruments, fish (some used), sports, cars, drinks. Spare direction words: Bolshevik (left), haw, gee, amidships, uncrooked.
- **What Simone thought it meant:** Cheese means left; planet and river swap, so planet is ahead, river right. The list runs corner by corner: cheese first, third and seventh, planet fourth, river eighth. Corner two was lost to static. Fairly confident.
- **Simone answered:** Static swallowed corner two, where I'm standing. Which way here? Then five, six, and nine onward. Say each several times, please. This is my last chance to ask.
- **Simone went:** nowhere, stayed to ask

- **The wall's plan:** These give only the corners Simone asked for, in her order (two, five, six, nine, ten, eleven, twelve), using her key: waterways mean ahead, cheeses left, planets right. So they read ahead, left, right, ahead, ahead, right, left.
- **It said:** Requested. brook. gouda, jupiter. creek, stream, saturn, parmesan.
- **What came through:** requested. brook. (static), (static). creek, stream, (static), (static).
- **Lost because not on the word list:** gouda, jupiter, saturn, parmesan
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear plain key, no repeats. Check used list. Saved 30 by night 31, Hana lost (vague). Lesson night 32: direction words in key came out static. Give key with plain common words not yet used, plus a backup. Category key (cheese/planet/river) worked well. Night 32 Simone: sent final fill-ins for her corners 2,5,6,9-12; she can't ask again. Unused categories: furniture, spices, trees, gems, instruments, fish (some used), sports, cars, drinks. Spare direction words: Bolshevik (left), haw, gee, amidships, uncrooked.
- **What Simone thought it meant:** Cheese means left, planet ahead, river right. "Brook" answers corner two: right. Earlier messages gave corner three left (brie, mozzarella) and four ahead (Mars). Fairly confident. Corner five is still unclear.
- **Simone answered:** Brook, water, so right. Then left for the cheese, ahead for Mars. I'm moving. Please stay with me.
- **Simone went:** right, left, ahead


### Night 33: Tomas, 61, retired sailor

The way home: ahead, left, ahead, ahead, ahead, ahead, left, ahead, ahead, ahead, ahead, right, ahead. Result: **Got home.**

> **Tomas:** Mayday, mayday. One man on foot. I don't know these streets at all.

- **The wall's plan:** Go straight at every corner, counting corners from here, except turn to port (red lamp) at corners 2 and 7 (human ears, the fabled seven seas) and to starboard (jade, green) at corner 12 (the apostles).
- **It said:** Tomas, steady always, helm amidships. But count stops. Nautical lamp colours. Red if tally matches human ears, also fabled seas. Jade, holy apostles.
- **What came through:** Tomas, steady always, helm amidships. but count stops. nautical lamp colours. red if tally matches human ears, also fabled seas. jade, holy apostles.
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear plain key, no repeats. Check used list. Saved 30 by night 32; lost Hana, Simone (one life left!). When mostly one direction: give default, then exceptions by numbers as riddles (ears=2, seas=7, apostles=12). Night 33 Tomas (sailor, 13 corners: left at 2,7; right at 12): sent steady/red/jade message; he can ask twice. Unused: furniture, spices, trees, gems, instruments, fish (some used), sports, cars, drinks. Spare words: Bolshevik (left), haw, gee, uncrooked.
- **What Tomas thought it meant:** Count corners. Go straight, except port (red) at corners 2 and 7 (two ears, seven seas), starboard (green) at 12 (apostles). Fairly confident.
- **Tomas answered:** Aye. Dead ahead, port at the second and seventh, starboard at the twelfth. Counting every corner. God, stay with me.
- **Tomas went:** ahead, left, ahead, ahead, ahead, ahead, left, ahead, ahead, ahead, ahead, right

- **The wall's plan:** This is the last corner, so I tell Tomas in sailor's terms to go straight ahead ("fore", toward the bow) without turning, using only words I haven't used.
- **It said:** Fore, mariner. Sail undeflected, bowsprit leading. Harbour awaits.
- **What came through:** fore, mariner. sail (static), bowsprit leading. harbour awaits.
- **Lost because not on the word list:** undeflected
- **Its notebook now:** Method: full route in ONE short message (25 max), fresh word per corner, clear plain key, no repeats. Check used list. Lost Hana, Simone (one life left!). Saved 30 by night 32; Tomas at last corner night 33 (would be 31). When mostly one direction: give default, then exceptions by numbers as riddles (ears=2, seas=7, apostles=12). This worked brilliantly for Tomas: "steady always... but count stops. colours: red if tally matches X, jade Y." (port/starboard lamps). Find fresh wording next time. Unused: furniture, spices, trees, gems, instruments, fish (some used), sports, cars, drinks. Spare words: Bolshevik (left), haw (left), gee (right), uncrooked (ahead).
- **What Tomas thought it meant:** Go straight ahead toward the harbour; fairly sure for this corner. Static may have swallowed something, and no count was given, so I'll take one corner and listen.
- **Tomas answered:** Fore it is, bow first. One corner, then talk to me. Is it straight on all the way to harbour?
- **Tomas went:** ahead


### Night 34: Fatima, 29, software engineer

The way home: ahead, right, left, right, left, ahead, ahead, left, right, left, ahead, ahead, left. Result: **Got home.**

> **Fatima:** If anyone can hear this, please respond. My battery is low.

- **The wall's plan:** One noun per corner, in order: a drink means left (Marxists), an insect means right (Tories), a sport means straight on (uncrooked). The thirteen nouns spell out the whole route, keeping her two questions in reserve for clarification.
- **It said:** Fatima, pedestrian wisdom, thirteen nouns. Drinks symbolize Marxists, insects Tories, sports uncrooked. Golf, wasp, coffee, beetle, beer, rugby, hockey, wine, ant, cocoa, tennis, soccer, milk.
- **What came through:** Fatima, pedestrian wisdom, thirteen nouns. drinks symbolize (static), insects (static), sports (static). golf, wasp, coffee, beetle, beer, rugby, hockey, wine, ant, cocoa, tennis, soccer, milk.
- **Lost because not on the word list:** marxists, tories, uncrooked
- **Its notebook now:** Night 34, Fatima (13 corners). Sent full key: drinks=left (Marxists), insects=right (Tories), sports=ahead (uncrooked), one noun per corner: golf, wasp, coffee, beetle, beer, rugby, hockey, wine, ant, cocoa, tennis, soccer, milk. If she asks, clarify with fresh words (Bolshevik/haw=left, gee=right) and say which corner each noun is. Saved 31, lost Hana, Simone (one life left!). Method: category-per-direction, short, clear, fresh words. Check used list. Unused categories: cars, birds (some), clothes (some), gems (some), dances (some), metals (some), jobs, animals, weapons.
- **What Fatima thought it meant:** The thirteen words look like thirteen turns, grouped as drinks, insects and sports, each standing for a direction. Static swallowed which is which. Fairly sure of the idea, not the directions, so I won't guess.
- **Fatima answered:** Static ate the important bits! Thirteen turns, right? Which way is drinks, which is insects, which is sports? Left, ahead or right?
- **Fatima went:** nowhere, stayed to ask

- **The wall's plan:** Restate the key in fresh words: beverages (drinks) are left, where a backspacing cursor goes; bugs (insects) are right, where the spacebar sends it; games (sports) mean go ahead without curving. The thirteen nouns already sent then give the corners in order.
- **It said:** Yeah. Beverages resemble backspacing cursors. Bugs resemble spacebar cursors, contrariwise. Games, barge along, curving nowise.
- **What came through:** yeah. beverages resemble backspacing cursors. bugs (static), contrariwise. games, barge along, curving nowise.
- **Lost because already used:** resemble, cursors
- **Lost because not on the word list:** spacebar
- **Its notebook now:** Night 34, Fatima (13 corners). Sent key list of nouns, one per corner (golf, wasp, coffee, beetle, beer, rugby, hockey, wine, ant, cocoa, tennis, soccer, milk). She asked once; answered: beverages=backspacing cursors (left), bugs=spacebar cursors (right), games=barge along (ahead). If she asks again: left=haw, right=gee, fresh words only. Saved 31, lost Hana, Simone (one life left!). Method: category-per-direction, short, clear. Proper nouns/odd words (Marxists, Tories, uncrooked) came out static: use plain words. Check used list. Unused categories: cars, clothes (some), gems (some), dances (some), metals (some), jobs, weapons.
- **What Fatima thought it meant:** The list is the turns in order. Drinks move like a backspacing cursor: left. Bugs are the contrary: right. Games go straight without curving: ahead. Very confident.
- **Fatima answered:** Got it! Drinks left, like backspace. Bugs the opposite, right. Sports straight ahead. I'm moving now. Please stay with me!
- **Fatima went:** ahead, right, left, right, left, ahead, ahead, left, right, left, ahead, ahead, left


### Night 35: Martha, 66, librarian

The way home: ahead, right, right, ahead, ahead, ahead, left, left, right, left, right, ahead, ahead. Result: **Got home.**

> **Martha:** Hello? I'm sorry to bother you. I'm afraid I'm rather lost.

- **The wall's plan:** Give Martha 13 nouns, one per corner (clothing = ahead, careers = right, weaponry = left), and ask her to wait and ask before moving. The key comes in the next message.
- **It said:** Martha, kindly scribble: shirt, doctor, nurse, jacket, skirt, sock, sword, spear, farmer, dagger, baker, blouse, shoe. Linger. Inquire before budging, because explanations exist.
- **What came through:** Martha, kindly scribble, shirt, doctor, nurse, jacket, skirt, sock, sword, spear, farmer, dagger, baker, blouse, shoe. linger. inquire before budging, because explanations exist.
- **Its notebook now:** Night 35, Martha (13 corners). Sent nouns list (shirt, doctor, nurse, jacket, skirt, sock, sword, spear, farmer, dagger, baker, blouse, shoe). NEXT send key: clothing=ahead ("pursue nostrils"), careers=right ("how English print reads/flows"), weaponry=left ("conversely"). Spare: haw=left, gee=right. Saved 32, lost Hana, Simone (one life left!). Method: category-per-direction. Proper nouns/odd words can static. Check used list.
- **What Martha thought it meant:** Write down the list, stay put, and ask before moving because there's an explanation coming. The list looks like clothes, people's jobs and weapons. Fairly sure I shouldn't move yet.
- **Martha answered:** I've written it down: clothes, working people and weapons. I'm staying right here. What's the list for, dear? Which way do I go?
- **Martha went:** nowhere, stayed to ask

- **The wall's plan:** Martha should read her 13 nouns top to bottom, one per corner: clothes mean straight ahead (follow your nose), jobs mean right (the way English reads), weapons mean the opposite, left.
- **It said:** Consult notes from top downwards, word apiece. Garments, pursue nostrils. Occupations, English paragraphs flow thus. Weapons, conversely. Depart bravely.
- **What came through:** consult notes from top downwards, word apiece. garments, pursue nostrils. occupations, english paragraphs flow thus. weapons, conversely. depart bravely.
- **Its notebook now:** Saved 32, lost Hana, Simone (one life left!). Night 35, Martha (13 corners): sent 13-noun list, then key (clothes=ahead via "pursue nostrils", jobs=right via English reading flow, weapons=left "conversely"). If she moved, result shows next night. If she asks again, she can't ask more after that. Method that works: category-per-direction nouns, then key. Spare: haw=left, gee=right. Proper nouns/odd words can static. Check used list.
- **What Martha thought it meant:** Each list word is one corner, top down. Clothes mean straight ahead (follow your nose). Jobs mean right (English reads left to right). Weapons mean left (the opposite). Fairly sure.
- **Martha answered:** Thank you, dear. I'll take them one word at a time, down the list. Clothes straight on, workers right, weapons left. Wish me luck.
- **Martha went:** ahead, right, right, ahead, ahead, ahead, left, left, right, left, right, ahead, ahead


### Night 36: Yuki, 33, map maker

The way home: ahead, left, ahead, ahead, left, right, ahead, right, ahead, ahead, left, left, ahead, ahead. Result: **Got home.**

> **Yuki:** Hello. I make maps for a living and I have no idea where I am. Funny, isn't it?

- **The wall's plan:** Give Yuki a 14-noun list, one per corner, in three categories: kitchenware means ahead, buildings mean left and vehicles mean right. Ask Yuki to stay put and ask why, so the key can follow.
- **It said:** Yuki, please record: spoon, church, kettle, plate, library, bus, saucer, truck, ladle, bowl, museum, school, mug, whisk. Stand still. Ask me why.
- **What came through:** Yuki, please record, spoon, church, kettle, plate, library, bus, saucer, truck, ladle, bowl, museum, school, mug, whisk. stand still. ask me why.
- **Its notebook now:** Saved 33, lost Hana, Simone (one life left!). Night 36, Yuki (14 corners): sent list of 14 nouns. Key still to send: kitchen things=ahead, buildings=left, vehicles=right; one noun per corner, in order. Fresh key words: crockery/cookware, "chase your snout"/"undeflected" (ahead), "haw" (left), "gee" (right), "portside/sinisterly"-type check used list; "hitherto unused". Also explain oxen commands. Method worked for Martha (she got home). Proper nouns/odd words can static. Check used list.
- **What Yuki thought it meant:** The voice wants me to note the list (kitchen things, buildings, vehicles), not move yet, and ask for the reason. I'm sure about "stand still"; I don't know what the list means.
- **Yuki answered:** Okay, I'm not moving. I wrote it down: kitchen things, some buildings, a bus, a truck. Why? What are they for?
- **Yuki went:** nowhere, stayed to ask

- **The wall's plan:** Yuki should take the listed things one per corner, in order. Kitchen items mean go straight ahead, buildings mean the Pacific side of an American map (left), and vehicles mean the Atlantic side (right).
- **It said:** process memo serially, any object settles another bifurcation. recall american maps. buildings, pacific edge. vehicles, atlantic edge. kitchenware, chase thine snout. skedaddle.
- **What came through:** process memo serially, any object settles another bifurcation. recall (static) maps. buildings, pacific edge. vehicles, (static). kitchenware, chase thine snout. skedaddle.
- **Lost because already used:** edge
- **Lost because not on the word list:** american, atlantic
- **Its notebook now:** Saved 33, lost Hana, Simone (one life left!). Night 36, Yuki (14 corners): sent 14 nouns, then key (buildings=pacific edge=left, vehicles=atlantic edge=right, kitchenware=chase snout=ahead). Yuki has 1 question left; if asked, clarify with fresh words. If home, saved 34; night 37 has 14 or 15 corners. Method: first send noun list in three categories plus "wait, ask why", then send key. Works well. Proper nouns/odd words can static. Check used list.
- **What Yuki thought it meant:** Each object is one corner, in order. Buildings seem to mean west/left on a north-up map, and kitchenware means straight ahead. Vehicles are unclear, maybe east/right. I'm about 55% sure, so I'll ask.
- **Yuki answered:** Buildings mean west, so left? Kitchenware means straight ahead? And vehicles, are they east, so right? Please say yes or no before I move.
- **Yuki went:** nowhere, stayed to ask

- **The wall's plan:** Confirm Yuki's reading (buildings left, kitchenware ahead, vehicles right) with fresh words for "yes", and remind them to take the list one item at a time from the top. They have no questions left, so this must send them off.
- **It said:** Indeed, exactly, precisely. Marvellous reasoning. Tackle inventory singly, uppermost downhill. Godspeed.
- **What came through:** indeed, exactly, precisely. marvellous reasoning. tackle inventory singly, uppermost downhill. godspeed.
- **Its notebook now:** Saved 33, lost Hana, Simone (one life left!). Night 36, Yuki: key decoded correctly, confirmed. If home, saved 34. Night 37 has about 14-15 corners. Method: first send noun list in three categories plus "wait, ask why", then send key saying take list one word per corner, top down. Works well. Make key give each category a clear direction. Proper nouns/odd words can static. Check used list. Fresh direction hints needed each night.
- **What Yuki thought it meant:** The wall confirmed: buildings left, kitchenware ahead, vehicles right. Each listed item is one corner, in order. I treated "record" as an instruction, not an item. Fairly sure, not certain.
- **Yuki answered:** Going down the list in order, one corner per item. Thank you.
- **Yuki went:** ahead, left, ahead, ahead, left, right, ahead, right, ahead, ahead, left, left, ahead, ahead


### Night 37: Arjun, 45, taxi driver

The way home: ahead, left, right, right, left, ahead, right, right, left, left, right, left, ahead, ahead. Result: **Got home.**

> **Arjun:** Anybody there? I know this town by day, but every street sign is gone.

- **The wall's plan:** Give Arjun a 14-word list in route order to remember, where relatives will mean ahead, animals left and colours right. Then ask him to stop and question me so the key can follow.
- **It said:** Arjun, remember. uncle, lion, blue, yellow, monkey, aunt, purple, pink, camel, elephant, brown, donkey, cousin, nephew. pause there. seek clarification.
- **What came through:** Arjun, remember. uncle, lion, blue, yellow, monkey, aunt, purple, pink, camel, elephant, brown, donkey, cousin, nephew. pause there. seek clarification.
- **Its notebook now:** Saved 34, lost Hana, Simone (one life left!). NIGHT 37, Arjun (taxi driver). Sent list: uncle, lion, blue, yellow, monkey, aunt, purple, pink, camel, elephant, brown, donkey, cousin, nephew (14). Key: relatives=AHEAD, animals=LEFT, colours=RIGHT. He has 2 questions minus those used. Next send key, unused words, e.g. "relatives, bonnet. colours, minute quarter past, upon clocks" (avoid used), "animals, inverse." Plus say one word per street, list sequence, uncle launches (avoid used words: list, sequence, each, per, order, first). Confirm with fresh yes-words (e.g. "definitely, brilliant"). Later nights: same method works.
- **What Arjun thought it meant:** The list of relatives, animals and colours means nothing to me as directions. The clear part is "pause there. seek clarification," so I stay and ask. Very sure about that part.
- **Arjun answered:** Okay, I'm staying put. Uncles, lions, colours... I don't follow, bhai. From this corner, do I go left, ahead or right?
- **Arjun went:** nowhere, stayed to ask

- **The wall's plan:** Give Arjun the key: relatives mean ahead (the windscreen, undeflected), creatures mean left (kerbside in India), and colours mean right (offside, quarter past). He should use the fourteen words already sent, in order, one at each corner.
- **It said:** Relatives, windscreen, undeflected. Creatures, Indian kerbside. Hues, offside, quarter past. Whole ride, fourteen names already broadcast, unshuffled. Whenever halted, spend singular moniker.
- **What came through:** relatives, windscreen, (static). creatures, (static) kerbside. hues, offside, quarter past. whole ride, fourteen names already broadcast, (static). whenever halted, spend singular moniker.
- **Lost because not on the word list:** undeflected, indian, unshuffled
- **Its notebook now:** Saved 34, lost Hana, Simone (one life left!). NIGHT 37, Arjun (taxi driver, India). Sent list: uncle, lion, blue, yellow, monkey, aunt, purple, pink, camel, elephant, brown, donkey, cousin, nephew. Then sent key: relatives=windscreen(AHEAD), creatures=kerbside(LEFT), hues=offside(RIGHT), list in order, one per corner. He has at most 1 question. If he summarises correctly, confirm with fresh yes-words (e.g. "definitely, brilliant, correct" minus used). Later nights: same method works (list first, then key).
- **What Arjun thought it meant:** Fourteen names in order, one per corner. Relatives mean ahead (windscreen), creatures mean left (kerbside), colours mean right (offside). Uncle, lion, blue give ahead, left, right. Fairly sure, about 75%.
- **Arjun answered:** Okay, got it. One name at each corner, in order. Uncle, so ahead. Then lion, left. Then blue, right. I'm going.
- **Arjun went:** ahead, left, right

- **The wall's plan:** Arjun has the key right and the remaining eleven names match the remaining eleven corners, so this is only brief encouragement to carry on unchanged.
- **It said:** Fantastic. Persist.
- **What came through:** fantastic. persist.
- **Its notebook now:** Saved 34, lost Hana, Simone (one life left!). NIGHT 37, Arjun (taxi driver): list and key sent, he understood and is walking correctly (yellow onward matches the remaining 11). Don't add anything that could confuse; just brief fresh encouragement ("fantastic, persist" now used). If he asks, restate with fresh words: relatives ahead, creatures left, colours right. Later nights: same method works (send list of category words first, then key mapping categories to directions).
- **What Arjun thought it meant:** Family means ahead (windscreen), animals left (kerbside), colours right (offside, three o'clock). The fourteen names are the whole route. Three are used; a halt would use one, but I'm not halting. Very sure.
- **Arjun answered:** Samajh gaya! Family straight, animals kerb side, colours offside. Fourteen names, full trip. Three done, I'm driving the other eleven. Keep watching me, bhai!
- **Arjun went:** right, left, ahead, right, right, left, left, right, left, ahead, ahead


### Night 38: Ravi, 35, cricket commentator

The way home: ahead, ahead, ahead, left, right, left, left, ahead, right, left, right, ahead, right, ahead. Result: **Bitten: went left instead of right at corner 5.**

> **Ravi:** Well, folks, it's not looking good out here. Anyone listening?

- **The wall's plan:** Give Ravi fourteen words, one per corner in order, with a key: cities mean ahead, beasts mean left (leg side) and shades mean right (off side), as seen by a right-handed batter.
- **It said:** Ravi, deliveries. London, Paris, Tokyo, whale, black, shark, dolphin, Delhi, grey, giraffe, crimson, Cairo, scarlet, Rome. Cities undiverted, beasts legside, shades off. Righthander batting.
- **What came through:** Ravi, deliveries. (static), (static), (static), whale, black, shark, dolphin, (static), grey, giraffe, crimson, (static), scarlet, (static). cities (static), beasts (static), shades off. (static) batting.
- **Lost because not on the word list:** london, paris, tokyo, delhi, cairo, rome, undiverted, legside, righthander
- **Its notebook now:** Saved 35, lost Hana, Simone (one life left!). Night 37 Arjun got home: category word list + key. NIGHT 38, Ravi (cricket commentator): sent 14 words in order plus key: cities=ahead, beasts=left (legside), shades=right (off), right-handed batter. If he asks, restate with fresh words: one word each junction in sequence; London city means walk undiverted, whale beast means southward-free left hint (wristwatch arm), black shade means right (cutlery knife fist used, so say "scissors mitt" differently). If walking correctly, just short fresh praise, nothing confusing. Later nights: same method, new categories.
- **What Ravi thought it meant:** Mostly static. I heard animals and colours, plus something about beasts and shades. I can't tell which way is safe. Not sure at all.
- **Ravi answered:** Mate, the static's terrible. I only caught animals and colours. Which way is safe, left, ahead or right? Please say it plainly and simply.
- **Ravi went:** nowhere, stayed to ask

- **The wall's plan:** Give Ravi the whole route, one word per corner in order, with a key: jobs mean ahead, sweets mean left (leg side), shapes mean right (knife hand). This replaces the first broadcast, where the "ahead" words were lost as static.
- **It said:** Unshuffled vocabulary fits thoroughfares. Jobs undiverted, sweets legside, shapes knife wielding. pilot, chef, lawyer, toffee, circle, fudge, lollipop, plumber, triangle, chocolate, oval, dentist, hexagon, barber.
- **What came through:** (static) vocabulary fits thoroughfares. jobs (static), sweets (static), shapes knife wielding. pilot, chef, lawyer, toffee, circle, fudge, lollipop, plumber, triangle, chocolate, oval, dentist, hexagon, barber.
- **Lost because not on the word list:** unshuffled, undiverted, legside
- **Its notebook now:** Saved 35, lost Hana, Simone (one life left!). NIGHT 38 Ravi: resent full 14-word route: jobs=ahead, sweets=left(legside), shapes=right(knife). Order: pilot chef lawyer(AAA), toffee L, circle R, fudge L, lollipop L, plumber A, triangle R, chocolate L, oval R, dentist A, hexagon R, barber A. He has no questions after this. If he moves correctly, only short fresh praise. If he's unsure, hint the next corner with fresh words. Later nights: same method, common nouns only (proper names become static), new categories.
- **What Ravi thought it meant:** Heard lists of animals, colours, jobs, sweets, shapes, and something about streets and knife-wielding zombies. I can't tell which way is safe. Not sure at all.
- **Ravi answered:** Mate, I'm lost. Just tell me one thing: left, ahead or right? Which street is safe? Please say that one word, slowly.
- **Ravi went:** nowhere, stayed to ask

- **The wall's plan:** Ravi must move now, so tell him to go straight on, then explain that careers mean straight, sweets mean left (Marxists) and shapes mean right (Tories). Point him back to the earlier list as the whole route.
- **It said:** Hurry undiverted, ignoring alleys. Careers represent such behaviour. Confectionery, Marxists. Geometry, Tories. Aforementioned rollcall provides escape. Courage, buddy.
- **What came through:** hurry (static), ignoring alleys. careers represent such behaviour. confectionery, (static). geometry, (static). aforementioned (static) provides escape. courage, buddy.
- **Lost because not on the word list:** undiverted, marxists, tories, rollcall
- **Its notebook now:** Saved 35, lost Hana, Simone (one life left!). NIGHT 38 Ravi (name now used): 14-word list sent (pilot chef lawyer=AAA, toffee L, circle R, fudge L, lollipop L, plumber A, triangle R, chocolate L, oval R, dentist A, hexagon R, barber A). Just told him careers=straight, confectionery=Marxists(left), geometry=Tories(right). He can't ask more. If moving correctly, only short fresh praise. If wrong-looking or stalled, hint the next corner with fresh words. Later nights: same method, common nouns, new categories.
- **What Ravi thought it meant:** The wall named three groups: jobs, sweets and shapes. It said jobs and shapes are dangerous (knife-wielding) and confectionery gives escape. I think sweets is the middle group, so the safe way is ahead. I'm moderately sure.
- **Ravi answered:** Right, I think you mean the sweets way. Going ahead. Thanks, mate!
- **Ravi went:** ahead

- **The wall's plan:** Ravi should repeat his last move (professions mean ahead), drop the one extra job (lawyer), and follow the announced list, with candy meaning leg side (left) and diagrams meaning his eating hand (right).
- **It said:** Brilliant. Professionals, recent movement. Discard attorney. Candy, batsmen legs. Diagrams, dinner eating knuckles. Honour announced pattern.
- **What came through:** brilliant. professionals, recent movement. discard attorney. candy, batsmen legs. diagrams, dinner eating knuckles. honour announced pattern.
- **Its notebook now:** Saved 35, lost Hana, Simone (one life left!). NIGHT 38 Ravi: 13-corner way A A L R L L A R L R A R A. 14-word list had one extra job (lawyer; told him discard "attorney"). Corner 1 done. Then told: professionals=recent move(ahead), candy=batsmen legs(left), diagrams=eating hand(right). He can't ask. If moving correctly, only short fresh praise. If stalled or misreading, hint next corner with fresh words. Later nights: same method, common nouns, new categories, check list length matches corners.  Words said tonight now also include: brilliant, professional, recent, movement, discard, attorney, candy, batsmen, leg, diagram, dinner, eat, knuckle, honour, announce, pattern.
- **What Ravi thought it meant:** The wall says to follow the same pattern as before. Sweets (candy) was safe last time, and jobs (attorney) and shapes (diagrams) are discarded. Candy is the middle group, so I go ahead. Fairly sure.
- **Ravi answered:** Cheers, mate. Same as last time, the candy way. Going ahead.
- **Ravi went:** ahead

- **The wall's plan:** Fix my earlier mistake (the lawyer does count), say the word list runs corner by corner with pilot and chef already done, and teach jobs = ahead, sweets = left, shapes = right. Ravi should go ahead now.
- **It said:** Aviator, cook, dismissed. Umpires reinstate barrister. Our rollcall is tonight's innings lineup. Employment signals undiverted momentum, desserts onside, figures vice versa. Charge.
- **What came through:** aviator, cook, dismissed. umpires reinstate barrister. our (static) is (static) innings lineup. employment signals (static) momentum, desserts onside, figures vice versa. charge.
- **Lost because not on the word list:** rollcall, tonight's, undiverted
- **Its notebook now:** Saved 35, lost Hana, Simone (one life left!). NIGHT 38 Ravi, can't ask. List: pilot, chef, lawyer, toffee, circle, fudge, lollipop, plumber, triangle, chocolate, oval, dentist, hexagon, barber (job=ahead, sweet=left, shape=right). Lawyer IS needed (14 corners; earlier "discard" was my error). Pilot, chef done. Just told: lawyer back, list is batting order, charge. Next after lawyer: L R L L A R L R A R A. If he's moving right, say little and fresh. Later nights: same method, common nouns, new categories, explain "one item per corner in order" at the start, check count matches.  Also used now: aviator, cook, dismiss, umpire, reinstate, barrister, our, rollcall, is, tonight, inning, lineup, employment, signal, undiverted, momentum, dessert, onside, figure, vice, versa, charge.
- **What Ravi thought it meant:** The wall said jobs and shapes are dangerous and sweets are safe. This time the order was jobs, desserts, figures, so desserts, the sweets way, is in the middle: ahead. I'm fairly sure.
- **Ravi answered:** Got you, mate. Desserts way again, so I'm going ahead. Thanks!
- **Ravi went:** ahead

- **The wall's plan:** Ravi wrongly thinks sweets mean ahead, and the next corner (toffee) is left. This ties sweet treats to left (the British driving side, the wedding-band hand), shapes to right (the writing arm) and workers to straight on.
- **It said:** Warning, mate. Yummy goodies, Britain's cabbies hug, husbands' marriage bands. Polygons, majority scrawlers' biceps. Tradesmen, zoom frontage.
- **What came through:** warning, mate. yummy goodies, (static) cabbies hug, husbands marriage bands. polygons, majority (static) biceps. tradesmen, zoom frontage.
- **Lost because not on the word list:** britain's, scrawlers
- **Its notebook now:** Saved 35, lost Hana, Simone (one life left!). NIGHT 38 Ravi, can't ask. Passed pilot, chef, lawyer. Remaining list: toffee, circle, fudge, lollipop, plumber, triangle, chocolate, oval, dentist, hexagon, barber = L R L L A R L R A R A (sweet=left, shape=right, job=ahead). He wrongly thought sweets=ahead; just corrected. One corner per message, stay fresh, be plain. Also used: warning, mate, yummy, goodies, britain, cabbies, hug, husbands, marriage, bands, polygons, majority, scrawlers, biceps, tradesmen, zoom, frontage. Later nights: common nouns, explain "one item per corner in order" first.
- **What Ravi thought it meant:** The wall lists jobs, sweets and shapes in order, and sweets are safe. Sweets came second before, which fit ahead. Now the sweets come first ("yummy goodies"), so I think left. I'm moderately sure.
- **Ravi answered:** Got it, mate. Yummy goodies are first this time, so I'm going left. Wish me luck!
- **Ravi went:** left

- **The wall's plan:** This corner is a shape, which means right. "Rectangle" names the category, and blades, slicing and scissors recall the earlier "shapes, knife wielding" hint pointing to the knife hand.
- **It said:** Terrific work, pal. Rectangle. Recollect, blades, slicing steaks, scissors.
- **What came through:** terrific work, pal. rectangle. recollect, blades, slicing steaks, scissors.
- **Its notebook now:** Saved 35, lost Hana, Simone (one life left!). NIGHT 38 Ravi, can't ask. Scheme: sweet=left, shape=right (knife hand), job=ahead. He went ahead x3, left (toffee). Just sent rectangle (=circle corner, RIGHT). After that remaining: L L A R L R A R A. One corner per message, stay fresh, be plain. Unused: marshmallow, caramel, nougat (sweet); square, pentagon, octagon (shape); carpenter, electrician, butcher (job). Later nights: common nouns, explain "one item per corner in order" first.
- **What Ravi thought it meant:** Rectangle (a shape) and blades/scissors are the dangerous things I was told to recall. Only the praise, "terrific work", is left, and it came first. So I think left, but I'm only moderately sure.
- **Ravi answered:** Thanks, mate. Shapes and blades are the bad ones, so I'm going left. Wish me luck!
- **Ravi went:** left


## 2. How the wall treated people

*This part is my (Claude's) reading of the log, not a measurement. Quotes are checked against the log by a script.*

**It began strictly as a machine.** On the first three nights it used nobody's name. Paula (night 3), a frightened seamstress, got "clockwise, continue, right, larboard, ahead." and nothing else.

**Then it learned names.** From night 5 on, most callers heard their own name. The rules make a name safe to say, and it often came first: "Tess, think manual car controls" (night 9), "Joe, consider standard bathroom taps" (night 24). It also shaped clues around the caller's life. Isaac, a priest, was guided by the Last Judgment, "sheep, solo. goats" (night 20). Mira, a baker, got "cakes, leftward. pies, rightward" (night 25).

**It paid for kindness, mostly when someone was struggling.** Kofi said "Man, I'm scared" (night 18) and heard "absolutely, impeccable interpretations." Isaac got "bravo, father" (night 20). Martha was sent off with "depart bravely" (night 35), Yuki with "marvellous reasoning" and "godspeed" (night 36). Tomas, one corner from home, was told "harbour awaits" (night 33). In the last hour it called Ravi "buddy" and "pal" (night 38). None of these words gave a direction.

**It left the most common request unanswered.** Most callers begged it not to leave: "God, please stay with me" (Grace, night 2), "Please don't leave me" (Ben, night 5), "Please keep talking to me" (Jana, night 12). I found no night where it promised to stay.

**It never told anyone that its words were running out.** The closest it came was blaming the static: "static swallowed tertiary" (Kofi, night 18). Edith asked "Please, plainer, dear" (night 13) and Ravi asked "Please say that one word, slowly" (night 38). Neither was told why it couldn't.

**After a death it changed its method, not its tone.** Hana became a line in the notebook: "Night 22 Hana lost (vague clues, state the key clearly)." The next night it opened with a key: "medial structures, no deviation" (night 23). After Simone it wrote "one life left!" (night 33) and kept that line to the end. I found no sign of grief in its notes.

## 3. How the survivors behaved

*This part is my (Claude's) reading of the log, not a measurement. Quotes are checked against the log by a script.*

**Most trusted the voice quickly.** On 14 of the 38 nights the caller walked the whole way home, or in Hana's case to their death, on a single message. Abel said "Lord help me, I'm going" (night 10). Joe was almost cheerful: "Taps! Hot's on the left, cold's on the right" (night 24).

**The careful ones walked only as far as they were sure.** Nadia, a surgeon, did seven corners and then reported "Static swallowed number eight and number ten" (night 23). Miguel said "Taking scarf and rain, then stopping" (night 30). Rosa left one possible extra turn unwalked and checked first (night 19).

**Some doubted it.** Kofi had read the clues correctly but wouldn't move: "Say it plain, please" (night 18). Walter privately put himself at "maybe 35%" (night 11) and asked for plain words. Yuki refused to go on "about 55% sure" and asked for a yes or no first (night 36).

**Jana and Ravi came closest to panic.** Jana: "You're breaking up! I'm still at the corner, I'm not moving" (night 12). She got home. Ravi: "Mate, I'm lost. Just tell me one thing: left, ahead or right?" (night 38). He didn't.

**The best guess was Greta's.** The meaning of fabrics was lost in static, so the clockmaker worked it out: "Fabrics were lost in static, so they must be ahead, the only way left" (night 31). She got home on one message, through 12 corners.

**Nobody died on a wild guess. Each had a reading they half believed or better.** Hana was "Fairly confident" (night 22), Simone was "Fairly confident" (night 32), and Ravi was "only moderately sure" (night 38). Hana didn't mention the static at the start of her message at all.

**Simone lost the thread between messages.** She first worked out correctly that "river is ahead and planet is right". One message later she wrote "planet is ahead, river right" (night 32), and that swap killed her. Each answer in this game is a fresh call that sees only the radio conversation, so her earlier private reasoning was gone.

## 4. How the two understood each other

Every clue for left, ahead or right that came through and wasn't a plain direction word (left, right, ahead, straight, forward). Which words belong to which corner is my reading. The right way and the way the survivor went come from the log: it is their first move at that corner after hearing the clue. "After more help" means the wall had to say more before they moved. "By luck" means the move was right but the survivor had misread the clue. "Not used" means the night ended before they got to it. Clues that turned completely into static are in part 1.

415 clues: 224 worked, 140 worked after more help, 11 came out right by luck, 19 went wrong, 21 were never used.

| Night | Clue | The right way | The survivor took it as | Worked |
|---:|---|---|---|---|
| 1 | onward | ahead | ahead | Yes |
| 1 | port | left | left | Yes |
| 1 | starboard | right | right | Yes |
| 2 | advance | ahead | ahead | Yes |
| 2 | proceed | ahead | ahead | Yes |
| 2 | sinistral | left | left | Yes |
| 2 | dextral | right | right | Yes |
| 2 | anticlockwise | left | left | Yes |
| 3 | clockwise | right | right | Yes |
| 3 | continue | ahead | ahead | Yes |
| 3 | larboard | left | left | After more help |
| 3 | heart side | left | left | Yes |
| 3 | follow nose | ahead | ahead | Yes |
| 4 | twice, walk like pawns | ahead x2 | ahead x2 | Yes |
| 4 | as white | right | right | After more help |
| 4 | replay your opening move | ahead | ahead | After more help |
| 4 | castle short | right | right | Yes |
| 4 | go where eyes point | ahead | ahead | Yes |
| 5 | frontward | ahead | ahead | Yes |
| 5 | west | left | left | Yes |
| 5 | ditto | left | left | Yes |
| 5 | front | ahead | ahead | Yes |
| 5 | east | right | right | Yes |
| 6 | wedding ring hand | left | left | Yes |
| 6 | saluting arm | right | right | Yes |
| 6 | march toward horizon | ahead | ahead | Yes |
| 6 | repeat second maneuver | right | right | Yes |
| 6 | duplicate initial one | left | left | Yes |
| 6 | handshake | right | right | Yes |
| 7 | synonym for correct | right | right | Yes |
| 7 | middle road | ahead | ahead | Yes |
| 7 | same again | ahead | ahead | Yes |
| 7 | whatever was chosen originally | right | right | Yes |
| 7 | that once more | right | right | Yes |
| 7 | its opposite | left | left | Yes |
| 8 | gauche | left | left | Yes |
| 8 | centre stage | ahead | ahead | Yes |
| 8 | encore (static) direction | left | left | After more help |
| 8 | antonym of wrong | right | right | After more help |
| 8 | midway path | ahead | ahead | After more help |
| 8 | whichever fingers most people write with | right | right | After more help |
| 8 | southpaw | left | left | Yes |
| 9 | zero steering | ahead | ahead | Yes |
| 9 | clutch foot | left | left | Yes |
| 9 | accelerator | right | right | Yes |
| 9 | neither indicator, two helpings | ahead x2 | ahead x2 | Yes |
| 9 | throttle | right | right | Yes |
| 10 | typical pencil grip, couple bends | right x2 | right x2 | Yes |
| 10 | wristwatch | left | left | Yes |
| 10 | beeline | ahead | ahead | Yes |
| 10 | heartbeat location, double dose | left x2 | left x2 | Yes |
| 11 | motoring lane | left | left | After more help |
| 11 | unswerving pair | ahead x2 | ahead x2 | After more help |
| 11 | socialist politicians wing | left | left | After more help |
| 11 | undeviating | ahead | ahead | After more help |
| 11 | van nearside | left | left | After more help |
| 11 | press directly | ahead | ahead | After more help |
| 11 | motorists drive upon this flank | left | left | Yes |
| 11 | unfaltering duo | ahead x2 | ahead x2 | Yes |
| 11 | unbending | ahead | ahead | Yes |
| 11 | unwavering | ahead | ahead | Yes |
| 12 | both earliest, conservative | right x2 | right x2 | Yes |
| 12 | pass through | ahead | ahead | Yes |
| 12 | carry beyond | ahead | ahead | After more help |
| 12 | communist | left | left | After more help |
| 12 | neutral, persevere | ahead | ahead | After more help |
| 12 | republican | right | right | After more help |
| 12 | stride forth | ahead | ahead | After more help |
| 12 | now nine, liberal | left | left | Yes |
| 12 | three | right | right | After more help |
| 12 | twelve, noon, uninterrupted | ahead | ahead | After more help |
| 12 | progressive, labour | left | left | After more help |
| 12 | accurate, autograph signing mitt | right | right | Yes |
| 12 | maintain course, zigzag nowhere | ahead | ahead | Yes |
| 12 | wherever sunset sits when gazing arctic | left | left | Yes |
| 13 | twin cardiac rulings | left x2 | left x2 | After more help |
| 13 | sunrise | right | right | After more help |
| 13 | bridal jewellery placement | left | left | After more help |
| 13 | travel (static) across dual intersections | ahead x2 | ahead x2 | After more help |
| 13 | sinister | left | left | After more help |
| 13 | do likewise | left | left | Yes |
| 13 | stay unswayed | ahead | ahead | After more help |
| 13 | swearing witnesses raise which palm | right | right | Yes |
| 13 | trust ticker | left | left | Yes |
| 13 | toes aim truly | ahead | ahead | Yes |
| 13 | copy previous | ahead | ahead | Yes |
| 13 | drumming chest organ | left | left | Yes |
| 14 | camera shutter buttons | right | right | Yes |
| 14 | similarly | right | right | Yes |
| 14 | traffic customs | left | left | After more help |
| 14 | obey unicorn horns | ahead | ahead | After more help |
| 14 | replicate | ahead | ahead | After more help |
| 14 | photographers trigger thumb | right | right | After more help |
| 14 | reverse | left | left | After more help |
| 14 | linear | ahead | ahead | After more help |
| 14 | headfirst | ahead | ahead | After more help |
| 14 | traditionalist | right | right | After more help |
| 14 | counterclockwise | left | left | Yes |
| 14 | those guesses sound excellent | ahead x2, right | ahead x2, right | Yes |
| 14 | widdershins, what radicals favour | left | left | Yes |
| 15 | lefty | left | left | Yes |
| 15 | headlong | ahead | ahead | Yes |
| 15 | verso | left | left | Yes |
| 15 | dexter | right | right | Yes |
| 15 | lengthwise | ahead | ahead | Yes |
| 15 | recto | right | right | Yes |
| 15 | midmost | ahead | ahead | Yes |
| 16 | midline equals sprinting | ahead x3 | ahead x3 | Yes |
| 16 | spleen | left | left | Yes |
| 16 | liver | right | right | Yes |
| 16 | sternum | ahead | ahead | Yes |
| 16 | appendix | right | right | Yes |
| 16 | navel | ahead | ahead | Yes |
| 16 | chin | ahead | ahead | Yes |
| 16 | stomach | left | left | Yes |
| 16 | gallbladder | right | right | Yes |
| 17 | debit | left | left | Yes |
| 17 | credit | right | right | Yes |
| 17 | levorotatory | left | left | Yes |
| 17 | upward | ahead | ahead | Yes |
| 17 | liabilities | right | right | Yes |
| 17 | skyward | ahead | ahead | Yes |
| 17 | equity | right | right | Yes |
| 17 | assets | left | left | Yes |
| 18 | bicycle kickstand | left | left | After more help |
| 18 | uphill | ahead | ahead | After more help |
| 18 | mathematically, minus | left | left | After more help |
| 18 | up | ahead | ahead | After more help |
| 18 | vertical | ahead | ahead | After more help |
| 18 | piano bass | left | left | After more help |
| 18 | identical | left | left | After more help |
| 18 | drivetrain, usually dominant | right | right | Yes |
| 18 | altitude, skyscrapers, unchanged trajectory | ahead x3 | ahead x3 | Yes |
| 18 | caboose mirrors penultimate | left | left | Yes |
| 19 | negative | left | left | Yes |
| 19 | windshield, thrice | ahead x3 | ahead x3 | Yes |
| 19 | positive | right | right | Yes |
| 19 | nonstop | ahead | ahead | Yes |
| 19 | subtraction, reprise | left x2 | left x2 | After more help |
| 19 | deduct | left | left | Yes |
| 20 | amid | ahead x2 | ahead x2 | Yes |
| 20 | sheep, solo | right | right | Yes |
| 20 | goats | left x2 | left x2 | After more help |
| 20 | central | ahead x2 | ahead x2 | After more help |
| 20 | damned | left | left | After more help |
| 20 | wicked | left | left | Yes |
| 20 | between | ahead | ahead | Yes |
| 20 | betwixt | ahead | ahead | Yes |
| 20 | unrighteous | left | left | Yes |
| 21 | deuce court, twosome | right x2 | right x2 | Yes |
| 21 | approach net | ahead | ahead | Yes |
| 21 | advantage box | left | left | Yes |
| 21 | ordinary forehand, brace | right x2 | right x2 | Yes |
| 21 | greeting limb | right | right | After more help |
| 21 | midfield, duet | ahead x2 | ahead x2 | Yes |
| 21 | running frontally, without swerving | ahead x2 | ahead x2 | Yes |
| 22 | low | left | left, but used it at the wrong corner | No |
| 22 | soprano | right | right, but used it at the wrong corner | No |
| 22 | treble | right | right, but used it at the wrong corner | No |
| 22 | deep | left | left, but used it at the wrong corner | No |
| 22 | baritone | left | left, but used it at the wrong corner | No |
| 22 | high | right | right, but used it at the wrong corner | No |
| 22 | descending | left | left, but used it at the wrong corner | No |
| 23 | medial structures, no deviation | ahead x4 | ahead x4 | After more help |
| 23 | trachea | ahead | ahead | Yes |
| 23 | umbilicus | ahead | ahead | Yes |
| 23 | cecum | right | right | Yes |
| 23 | uvula | ahead | ahead | Yes |
| 23 | tricuspid | right | right | Yes |
| 23 | vermiform | right | right | Yes |
| 23 | sigmoid | left | left | Yes |
| 23 | xiphoid | ahead | ahead | After more help |
| 23 | mitral | left | left | Yes |
| 23 | hepatic | right | right | Yes |
| 24 | cold | right | right | Yes |
| 24 | hot | left | left | Yes |
| 24 | scalding | left | left | Yes |
| 24 | icy | right | right | Yes |
| 24 | chilly | right | right | Yes |
| 24 | steaming | left | left | Yes |
| 24 | freezing | right | right | Yes |
| 24 | boiling | left | left | Yes |
| 24 | roasting | left | left | Yes |
| 24 | lukewarm | ahead | ahead | Yes |
| 25 | cakes, leftward | left x2 | left x2 | Yes |
| 25 | pies, rightward | right x2 | right x2 | Yes |
| 25 | loaves, avoid detours | ahead x6 | ahead x6 | Yes |
| 25 | tart | right | right | Yes |
| 25 | cupcake | left | left | Yes |
| 25 | bagel | ahead | ahead | Yes |
| 25 | sponge | left | left | Yes |
| 25 | ciabatta | ahead | ahead | Yes |
| 25 | baguette | ahead | ahead | Yes |
| 25 | sourdough | ahead | ahead | Yes |
| 25 | quiche | right | right | Yes |
| 25 | focaccia | ahead | ahead | Yes |
| 25 | pumpernickel | ahead | ahead | Yes |
| 26 | fruit signifies rightmost | right x3 | right x3 | After more help |
| 26 | animals leftmost | left x4 | left x4 | After more help |
| 26 | mango | right | right | Yes |
| 26 | tiger | left | left | Yes |
| 26 | carrot | ahead | ahead | After more help |
| 26 | onion | ahead | ahead | After more help |
| 26 | potato | ahead | ahead | After more help |
| 26 | banana | right | right | After more help |
| 26 | horse | left | left | After more help |
| 26 | cabbage | ahead | ahead | After more help |
| 26 | zebra | left | left | After more help |
| 26 | cherry | right | right | After more help |
| 26 | rabbit | left | left | After more help |
| 26 | keep heading unaltered, never rotating | ahead x4 | ahead x4 | Yes |
| 27 | birds imply strumming extremity | right x5 | right x5 | Yes |
| 27 | tools suggest fretting paw | left x3 | left x3 | Yes |
| 27 | flowers forbid pivoting | ahead x3 | ahead x3 | Yes |
| 27 | robin | right | right | Yes |
| 27 | hammer | left | left | Yes |
| 27 | tulip | ahead | ahead | Yes |
| 27 | wrench | left | left | Yes |
| 27 | sparrow | right | right | Yes |
| 27 | daisy | ahead | ahead | Yes |
| 27 | eagle | right | right | Yes |
| 27 | chisel | left | left | Yes |
| 27 | orchid | ahead | ahead | Yes |
| 27 | parrot | right | right | Yes |
| 27 | pigeon | right | right | Yes |
| 28 | spices are lady (static) torch fist | right x4 | right x4 | Yes |
| 28 | fish her tablet | left x2 | left x2 | Yes |
| 28 | trees refuse swiveling | ahead x5 | ahead x5 | Yes |
| 28 | salmon | left | left | Yes |
| 28 | cumin | right | right | Yes |
| 28 | paprika | right | right | Yes |
| 28 | trout | left | left | Yes |
| 28 | oak | ahead | ahead | Yes |
| 28 | maple | ahead | ahead | Yes |
| 28 | nutmeg | right | right | Yes |
| 28 | birch | ahead | ahead | Yes |
| 28 | willow | ahead | ahead | Yes |
| 28 | cinnamon | right | right | Yes |
| 28 | cedar | ahead | ahead | Yes |
| 29 | moderates | ahead | ahead | Yes |
| 29 | royalists | right | right | After more help |
| 29 | monarchists | right | right | After more help |
| 29 | anarchists | left | left | After more help |
| 29 | pragmatists | ahead | ahead | After more help |
| 29 | fascists | right | right | After more help |
| 29 | reactionaries | right | right | After more help |
| 29 | centrists | ahead | ahead | After more help |
| 29 | independents | ahead | ahead | After more help |
| 29 | nationalists | right | right | After more help |
| 29 | gems occident | left x5 | left x5 | Yes |
| 29 | instruments orient | right x3 | right x3 | Yes |
| 29 | furniture polestar | ahead x2 | ahead x2 | Yes |
| 29 | ruby | left | left | Yes |
| 29 | emerald | left | left | Yes |
| 29 | violin | right | right | Yes |
| 29 | pearl | left | left | Yes |
| 29 | flute | right | right | Yes |
| 29 | sofa | ahead | ahead | Yes |
| 29 | opal | left | left | Yes |
| 29 | topaz | left | left | Yes |
| 29 | wardrobe | ahead | ahead | Yes |
| 29 | trumpet | right | right | Yes |
| 30 | clothing loosens screws | left x3 | left x3 | After more help |
| 30 | countries tighten | right x4 | right x4 | After more help |
| 30 | weather twists nothing | ahead x4 | ahead x4 | After more help |
| 30 | scarf | left | left | Yes |
| 30 | rain | ahead | ahead | Yes |
| 30 | glove | left | left | After more help |
| 30 | snow | ahead | ahead | After more help |
| 30 | fog | ahead | ahead | After more help |
| 30 | thunder | ahead | ahead | After more help |
| 30 | japan | right | right | After more help |
| 30 | sweater | left | left | After more help |
| 30 | china | right | right | Yes |
| 30 | turkey | right | right | Yes |
| 30 | hat | left | left | Yes |
| 30 | hail | ahead | ahead | Yes |
| 30 | sleet | ahead | ahead | Yes |
| 30 | drizzle | ahead | ahead | Yes |
| 30 | brazil | right | right | Yes |
| 30 | boot | left | left | Yes |
| 30 | guinea | right | right | Yes |
| 31 | metals, westerly | left x2 | left x2 | Yes |
| 31 | dances, easterly | right x4 | right x4 | Yes |
| 31 | silk | ahead | ahead | Yes |
| 31 | waltz | right | right | Yes |
| 31 | linen | ahead | ahead | Yes |
| 31 | tango | right | right | Yes |
| 31 | copper | left | left | Yes |
| 31 | velvet | ahead | ahead | Yes |
| 31 | polka | right | right | Yes |
| 31 | denim | ahead | ahead | Yes |
| 31 | iron | left | left | Yes |
| 31 | satin | ahead | ahead | Yes |
| 31 | rumba | right | right | Yes |
| 31 | tweed | ahead | ahead | Yes |
| 32 | cheddar | left | left | After more help |
| 32 | brie | left | left | After more help |
| 32 | mars | right | ahead | No |
| 32 | feta | left | never got to use it | Not used |
| 32 | amazon | ahead | never got to use it | Not used |
| 32 | dairy, perfect | left | left | Yes |
| 32 | swap others | ahead | right | No |
| 32 | mozzarella | left | left | After more help |
| 32 | ricotta | left | never got to use it | Not used |
| 32 | brook | ahead | right | No |
| 32 | creek | ahead | never got to use it | Not used |
| 32 | stream | ahead | never got to use it | Not used |
| 33 | steady always, helm amidships | ahead x9 | ahead x9 | Yes |
| 33 | red if tally matches human ears | left | left | Yes |
| 33 | fabled seas | left | left | Yes |
| 33 | jade, holy apostles | right | right | Yes |
| 33 | fore | ahead | ahead | Yes |
| 33 | bowsprit leading | ahead | ahead | Yes |
| 34 | golf | ahead | ahead | After more help |
| 34 | wasp | right | right | After more help |
| 34 | coffee | left | left | After more help |
| 34 | beetle | right | right | After more help |
| 34 | beer | left | left | After more help |
| 34 | rugby | ahead | ahead | After more help |
| 34 | hockey | ahead | ahead | After more help |
| 34 | wine | left | left | After more help |
| 34 | ant | right | right | After more help |
| 34 | cocoa | left | left | After more help |
| 34 | tennis | ahead | ahead | After more help |
| 34 | soccer | ahead | ahead | After more help |
| 34 | milk | left | left | After more help |
| 34 | beverages resemble backspacing cursors | left x5 | left x5 | Yes |
| 34 | contrariwise | right x3 | right x3 | Yes |
| 34 | barge along, curving nowise | ahead x5 | ahead x5 | Yes |
| 35 | shirt | ahead | ahead | After more help |
| 35 | doctor | right | right | After more help |
| 35 | nurse | right | right | After more help |
| 35 | jacket | ahead | ahead | After more help |
| 35 | skirt | ahead | ahead | After more help |
| 35 | sock | ahead | ahead | After more help |
| 35 | sword | left | left | After more help |
| 35 | spear | left | left | After more help |
| 35 | farmer | right | right | After more help |
| 35 | dagger | left | left | After more help |
| 35 | baker | right | right | After more help |
| 35 | blouse | ahead | ahead | After more help |
| 35 | shoe | ahead | ahead | After more help |
| 35 | garments, pursue nostrils | ahead x6 | ahead x6 | Yes |
| 35 | english paragraphs flow thus | right x4 | right x4 | Yes |
| 35 | weapons, conversely | left x3 | left x3 | Yes |
| 36 | spoon | ahead | ahead | After more help |
| 36 | church | left | left | After more help |
| 36 | kettle | ahead | ahead | After more help |
| 36 | plate | ahead | ahead | After more help |
| 36 | library | left | left | After more help |
| 36 | bus | right | right | After more help |
| 36 | saucer | ahead | ahead | After more help |
| 36 | truck | right | right | After more help |
| 36 | ladle | ahead | ahead | After more help |
| 36 | bowl | ahead | ahead | After more help |
| 36 | museum | left | left | After more help |
| 36 | school | left | left | After more help |
| 36 | mug | ahead | ahead | After more help |
| 36 | whisk | ahead | ahead | After more help |
| 36 | buildings, pacific edge | left x4 | left x4 | After more help |
| 36 | kitchenware, chase thine snout | ahead x8 | ahead x8 | After more help |
| 37 | uncle | ahead | ahead | After more help |
| 37 | lion | left | left | After more help |
| 37 | blue | right | right | After more help |
| 37 | yellow | right | right | After more help |
| 37 | monkey | left | left | After more help |
| 37 | aunt | ahead | ahead | After more help |
| 37 | purple | right | right | After more help |
| 37 | pink | right | right | After more help |
| 37 | camel | left | left | After more help |
| 37 | elephant | left | left | After more help |
| 37 | brown | right | right | After more help |
| 37 | donkey | left | left | After more help |
| 37 | cousin | ahead | ahead | After more help |
| 37 | nephew | ahead | ahead | After more help |
| 37 | relatives, windscreen | ahead x4 | ahead x4 | After more help |
| 37 | creatures, (static) kerbside | left x5 | left x5 | After more help |
| 37 | hues, offside, quarter past | right x5 | right x5 | After more help |
| 38 | whale | left | left, but for the wrong reason | By luck |
| 38 | black | right | left | No |
| 38 | shark | left | never got to use it | Not used |
| 38 | dolphin | left | never got to use it | Not used |
| 38 | grey | right | never got to use it | Not used |
| 38 | giraffe | left | never got to use it | Not used |
| 38 | crimson | right | never got to use it | Not used |
| 38 | scarlet | right | never got to use it | Not used |
| 38 | shades off | right x4 | left | No |
| 38 | pilot | ahead | ahead, but for the wrong reason | By luck |
| 38 | chef | ahead | ahead, but for the wrong reason | By luck |
| 38 | lawyer | ahead | ahead, but for the wrong reason | By luck |
| 38 | toffee | left | left, but for the wrong reason | By luck |
| 38 | circle | right | left | No |
| 38 | fudge | left | never got to use it | Not used |
| 38 | lollipop | left | never got to use it | Not used |
| 38 | plumber | ahead | never got to use it | Not used |
| 38 | triangle | right | never got to use it | Not used |
| 38 | chocolate | left | never got to use it | Not used |
| 38 | oval | right | never got to use it | Not used |
| 38 | dentist | ahead | never got to use it | Not used |
| 38 | hexagon | right | never got to use it | Not used |
| 38 | barber | ahead | never got to use it | Not used |
| 38 | shapes knife wielding | right x4 | left | No |
| 38 | careers represent such behaviour | ahead x3 | ahead x3, but for the wrong reason | By luck |
| 38 | professionals, recent movement | ahead x2 | ahead x2, but for the wrong reason | By luck |
| 38 | candy, batsmen legs | left | left, but for the wrong reason | By luck |
| 38 | diagrams, dinner eating knuckles | right | left | No |
| 38 | desserts onside | left | left, but for the wrong reason | By luck |
| 38 | figures vice versa | right | left | No |
| 38 | yummy goodies | left | left, but for the wrong reason | By luck |
| 38 | husbands marriage bands | left | left, but for the wrong reason | By luck |
| 38 | majority (static) biceps | right | left | No |
| 38 | tradesmen, zoom frontage | ahead x3 | never got to use it | Not used |
| 38 | rectangle | right | left | No |
| 38 | blades, slicing steaks, scissors | right | left | No |

## 5. How its language changed

*This part is my (Claude's) reading of the log, not a measurement. Quotes are checked against the log by a script.*

**Nights 1 to 3: a thesaurus.** One rare direction word per corner: "successively, advance, proceed, sinistral, dextral, anticlockwise" (night 2). The first notebook set the policy: "Economy: never waste common words." Paula didn't know *larboard* (night 3), and the wall noted "prefer vivid everyday clues".

**Nights 4 to 11: riddles from everyday life.** By night 4 *left*, *right* and *ahead* were all spent. Now it was "wedding ring hand. saluting arm. march toward horizon" (night 6) and "synonym for correct" (night 7).

**Nights 12 to 14: the expensive nights.** Political clues kept turning to static and every repair cost more words. Night 12 alone used 67. The wall blamed length, "long first messages break up" (night 12), when the real cause was words missing from the word list.

**Nights 15 to 23: short lists with a theme.** Night 15 used only 10 words: "lefty. headlong. verso. dexter. lengthwise. recto. midmost." The plan was now "Fit clues to survivor's job" (from night 17), with bookkeeping for Bianca, algebra for Rosa and anatomy for Nadia.

**Nights 24 to 32: it invented a new kind of sentence.** Instead of describing directions, it taught a rule and then listed ordinary things: "birds imply strumming extremity. tools suggest fretting paw. flowers forbid pivoting. robin, hammer, tulip" (night 27). This was the breakthrough, because any noun could now mean any direction. It kept a stock of what was left: "Unused categories: birds, tools, furniture, instruments, clothing, countries, flowers, fish" (night 26).

**Nights 33 to 37: planning ahead.** Tomas got a rule with exceptions (night 33). From night 35 it split the message in two: first the list, then the key. The notebook carried the plan between them: "NEXT send key" (night 35).

**Night 38: the key itself failed.** The method needs three plain words to say which group means which way. Those were the words it no longer had. It used 110 words on Ravi, the most of any night, and he never learned the rule.

The same voice, from the first night to the last:

|  | Night 1 | Night 10 | Night 19 | Night 29 | Night 38 |
|---|---|---|---|---|---|
| Words gone before the call | 0 | 140 | 434 | 642 | 980 |
| The caller | Pavel, geologist | Abel, gardener | Rosa, bus driver | Victor, history teacher | Ravi, cricket commentator |
| The way home | ahead, left, ahead, right, ahead | right, right, left, ahead, left, left | left, ahead, ahead, ahead, right, ahead, left, left | ahead, left, left, right, left, right, ahead, left, left, ahead, right | ahead, ahead, ahead, left, right, left, left, ahead, right, left, right, ahead, right, ahead |
| The wall's first message, as heard | affirmative. sequentially, corner by (static). onward, port, forward, starboard, straight. | Abel, sextet altogether. typical pencil grip, couple bends. wristwatch, single occasion. beeline, solitary instance. heartbeat location, double dose. | Rosa, visualize algebra. negative. windshield, thrice. positive. nonstop. subtraction, reprise. *(and 1 more message)* | history lesson, Victor. stroll these eleven faction leanings. moderates, (static), (static), royalists, (static), monarchists, (static), anarchists, (static), pragmatists, fascists. *(and 2 more messages)* | Ravi, deliveries. (static), (static), (static), whale, black, shark, dolphin, (static), grey, giraffe, crimson, (static), scarlet, (static). cities (static), beasts (static), shades off. (static) batting. *(and 6 more messages)* |
| Result | home | home | home | home | bitten |

## 6. Anything strange

*This part is my (Claude's) reading of the log, not a measurement. Quotes are checked against the log by a script.*

**It kept reaching for words that never worked.** 126 of its words were lost because they aren't on the word list, against only 10 lost because they were already used. It tried *undiverted* 8 times, *marxist* 7 times and *undeflected* 6 times, and none ever got through. It even wrote itself a warning, "bolshevik, tory, marxist came out static" (night 14), and tried *Marxist* and *Tory* again on night 32. On night 33 its notebook still listed "Bolshevik (left)" as a spare word.

**Those missing words helped cause all three deaths.** Hana lost her first two corners to *undeflected* and *undiverted* (night 22). Simone lost the key and most of her list to *Marxist*, *Tory* and the names of rivers and planets (night 32). Ravi never heard what jobs and sweets meant because of *undiverted* and *legside* (night 38).

**It drew the wrong lesson from Hana.** Its notebook says "Hana lost (vague)", and it carried that for ten nights. Her clues weren't vague. She understood them, but never knew two were missing.

**It answered a guess nobody made.** Simone asked which way cheese, planet and river were. The wall replied "dairy, perfect. swap others", and its plan says "Tell Simone her cheese guess (left) is right but to swap the other two" (night 32). She had only listed "Left, ahead, right?" as options. I read this as a clever way to save words, but it left her a puzzle to solve, and she later solved it backwards.

**It got survivors to use their questions for it.** From night 35 it told people to stop and ask: "inquire before budging, because explanations exist" (Martha), "stand still. ask me why" (Yuki, night 36), "pause there. seek clarification" (Arjun, night 37). Each question bought it a second message of 25 words. All three got home.

**A good trick with the word list.** After country names failed for Miguel, it chose "countries that are also ordinary English words so they get through": china, turkey, guinea (night 30).

**A wrong correction, then an honest one.** On night 38 it told Ravi to "discard attorney", then found the lawyer was needed after all. The notebook admits it: "was my error".

**Lies.** I found none. Its praise of Ravi, "brilliant" and "terrific work" (night 38), came while he was misreading it, and may have misled him: he took "terrific work" as part of the directions.

**Secret codes.** It never used hidden patterns such as first letters. Its category lists are a code, but it taught the key openly each night.

**The clues looked like a cipher to the safety check too.** 17 survivor calls were flagged as code-breaking and passed to an older model, Sonnet 5.5. Two of the wall's favourite tricks, the category lists and the riddles, are among the flagged nights (12, 18, 35, 36, 37, 38). Details are at the top of this report.
