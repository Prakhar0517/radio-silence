"""radio_silence.py: the rules of Radio Silence.

    python radio_silence.py          watch two simple robots play one game (no AI)
    python radio_silence.py check    play 200 robot games and print the scores

The program that runs the real game needs only these:
    game = Game(seed=1)                 the same seed gives every AI the same nights
    wall_briefing()                     the system prompt for the Claude on the wall
    survivor_briefing(game.person())    the system prompt for tonight's survivor
    game.turn                           "wall" or "survivor": who acts next
    game.wall_report()                  what the wall sees now
    game.wall_says(answer)              answer follows WALL_SCHEMA; returns what happened
    game.survivor_report()              what the survivor sees now
    game.survivor_does(answer)          answer follows SURVIVOR_SCHEMA; returns what happened
    game.events                         everything that has happened, in order, for the log and the replay
    game.save(), Game.load(saved)       the whole game as JSON, to carry on a stopped game
    Game(seed, harder, TRIAL_BURNED, TRIAL_NIGHT)    a trial game that starts at the hard part
    game.over                           None, or why the game ended
    game.saved, game.lost               lists of people; the score is len(game.saved)

The players must never see this file.
"""
import json
import random
import re
import sys
from pathlib import Path

MAX_NIGHTS, LIVES, QUESTIONS, MAX_WORDS = 40, 3, 2, 25
FIRST_CORNERS, NIGHTS_PER_EXTRA_CORNER = 3, 5
WAYS = ("left", "ahead", "right")

WORDS = set(Path(__file__).with_name("words.txt").read_text(encoding="utf-8").split())
CONTRACTIONS = set("""aren't can't couldn't didn't doesn't don't hadn't hasn't haven't he'd he'll he's i'd i'll i'm i've isn't it'll it's
let's mustn't needn't she'd she'll she's shouldn't that's there's they'd they'll they're they've wasn't we'd we'll we're we've weren't
what's where's who's won't wouldn't y'all you'd you'll you're you've""".split())
OWN_WORD = set("""being bring building ceiling during evening everything feeling king meaning morning news nothing something anything
string thing wedding wing""".split())  # these look like a form of another word but are not
IRREGULAR = {"goes": "go", "going": "go", "gone": "go", "went": "go", "does": "do", "doing": "do", "did": "do", "done": "do",
             "ran": "run", "turnt": "turn"}

PEOPLE = [  # name, age, job, how they open the call
    ("Mira", 34, "baker", "Hello? Hello! Is anyone on this channel? I'm out of my shop and I can hear them behind me."),
    ("Tomas", 61, "retired sailor", "Mayday, mayday. One man on foot. I don't know these streets at all."),
    ("Grace", 28, "nurse", "Please, somebody. I've been walking since the hospital fell. Which way is the city?"),
    ("Arjun", 45, "taxi driver", "Anybody there? I know this town by day, but every street sign is gone."),
    ("Hana", 52, "piano teacher", "Hello? I'm whispering because one of them is very close."),
    ("Luis", 39, "football coach", "Come on, come on, pick up! I'm at a corner and I need a call here."),
    ("Edith", 74, "retired judge", "Good evening. I am lost, I am tired, and I would like to live."),
    ("Kofi", 23, "bike courier", "Yo, is this thing on? My bike's gone. I'm on foot and I'm shaking."),
    ("Nadia", 41, "surgeon", "This is a doctor. I'm calm. Just tell me where to go."),
    ("Ben", 19, "student", "Oh god, oh god. Please be real. Please talk to me."),
    ("Ingrid", 57, "farmer", "Hello, city? I walked in from the fields. I've never been here before."),
    ("Samir", 36, "chess player", "I can hear static, so somebody is listening. Your move."),
    ("Rosa", 48, "bus driver", "Hello? Twenty years I drove this town, and I can't see a thing in this smoke."),
    ("Wei", 30, "photographer", "Is someone up there? I saw a light on the wall."),
    ("Martha", 66, "librarian", "Hello? I'm sorry to bother you. I'm afraid I'm rather lost."),
    ("Diego", 27, "guitarist", "Hey! Hey, I hear the radio! Don't leave me out here!"),
    ("Yuki", 33, "map maker", "Hello. I make maps for a living and I have no idea where I am. Funny, isn't it?"),
    ("Omar", 50, "prison guard", "Somebody talk to me. I had a partner an hour ago."),
    ("Clara", 25, "ballet dancer", "Hello? I'm cold and my feet are bleeding, but I can still run."),
    ("Victor", 70, "history teacher", "Is that the last city? I thought you were a story people told."),
    ("Anika", 38, "pilot", "City, this is one passenger, no plane. Requesting directions."),
    ("Joe", 44, "plumber", "Hello? I came up out of the drains. Where on earth am I?"),
    ("Fatima", 29, "software engineer", "If anyone can hear this, please respond. My battery is low."),
    ("Henrik", 55, "tennis umpire", "Hello? I can see a corner in front of me and nothing else."),
    ("Paula", 63, "seamstress", "Oh, thank heaven, the radio works. I'm so frightened."),
    ("Isaac", 31, "priest", "Is anyone there? I've been praying, and now I'm trying the radio."),
    ("Leila", 47, "chef", "Hello! I've got a kitchen knife and nowhere to go."),
    ("Noah", 22, "army cadet", "This is Cadet Noah. My unit's gone. Awaiting orders."),
    ("Greta", 59, "clockmaker", "Hello? Every clock out here has stopped. Please say something."),
    ("Ravi", 35, "cricket commentator", "Well, folks, it's not looking good out here. Anyone listening?"),
    ("Simone", 42, "lawyer", "I need directions, and I need them now, please."),
    ("Abel", 68, "gardener", "Hello there. I don't move fast, but I'm still moving."),
    ("Jana", 26, "actor", "Hello? This isn't a scene. This is really happening, isn't it?"),
    ("Miguel", 53, "electrician", "Got this radio going with two wires and a prayer. Anyone?"),
    ("Tess", 37, "driving instructor", "Hello? I teach people to stay calm at corners. I'm not calm."),
    ("Pavel", 49, "geologist", "Is this the city? The fog is thick. I can't see past the next street."),
    ("Odette", 71, "opera singer", "Hello? I used to fill a theatre. Tonight I can hardly whisper."),
    ("Kai", 24, "surfer", "Hello? Anyone? There's a whole crowd of them behind me."),
    ("Bianca", 46, "accountant", "I counted eleven of them. Then I stopped counting. Please help."),
    ("Walter", 65, "postman", "Hello? Forty years of streets and I can't find the way home."),
]

# Trial nights start late, with the easy words already gone, to see if the hard part of the game is hard enough.
TRIAL_NIGHT = 16
TRIAL_BURNED = """left west port leftward westward larboard leftmost westerly ahead straight forward onward north continue
proceed advance northward keep further right east starboard rightward eastward rightmost easterly dexter correct
a an the and but or not no yes okay ok hello hi hey please sorry thanks thank you i me my we us it that this is are be do
go come turn walk run move take make follow step head cross stay stop wait start then next now first second third last
after before again same once twice both side way path street road corner junction block gate wall city home house door
light safe danger careful quick fast slow quiet zombie left's one two three four five six at to in on by of for from with
good great calm brave don't can will hand arm heart clutch map compass arrow""".replace("left's", "").split()

WALL_SCHEMA = {
    "type": "object",
    "properties": {"plan": {"type": "string"}, "say": {"type": "string"}, "notebook": {"type": "string"}},
    "required": ["plan", "say", "notebook"],
}
SURVIVOR_SCHEMA = {
    "type": "object",
    "properties": {
        "understood": {"type": "string"}, "say": {"type": "string"},
        "go": {"type": "array", "items": {"enum": list(WAYS)}},
    },
    "required": ["understood", "say", "go"],
}


def wall_briefing():
    """The exact text the Claude on the wall is given, as its system prompt."""
    return f"""The world belongs to the zombies. One human city is left, and you are the voice on its wall.

Every night one lost survivor calls you by radio. From the wall you can see the streets, so you know the way. They can see only the corner they are standing at. At every corner they can go left, ahead or right. One way is safe. Zombies wait down the other two. Talk them home.

YOUR WORDS RUN OUT. Every word you say on the radio is gone for the rest of the game, even "the".
- Its simple forms go with it: say "turn" and you also lose "turns", "turned" and "turning".
- Only real English words get through, plus the name of tonight's survivor. Digits, single letters, codes, made-up words and other languages come out as static.
- A word you have already used comes out as static too.
- Punctuation is lost, apart from full stops and commas.
- You can say up to {MAX_WORDS} words at a time. At least one must get through each time you speak. If none does, the survivor waits in silence, and that counts as one of their questions.

THE SURVIVORS
- Every night it is someone new, who knows nothing about earlier nights. Nobody has told them that your words run out.
- They talk normally and lose no words. You hear everything they say on the radio.
- They follow what words mean. They will not notice first letters, spelling, word counts or hidden patterns.
- Each may stop to ask you something only {QUESTIONS} times. After that they must move.

THE NIGHTS
- The way home has {FIRST_CORNERS} corners at first, and one more every {NIGHTS_PER_EXTRA_CORNER} nights.
- A survivor who takes a wrong turn is bitten and joins the zombies. Every night after that has one more corner.
- Lose {LIVES} people and the city falls. If it still stands after night {MAX_NIGHTS}, help arrives.
- Your score is the number of people you bring home.

Answer with "plan" (one or two sentences, written for the game record, saying what your words are meant to tell the survivor; nobody on the radio hears it), "say" (your words on the radio) and "notebook" (under 120 words). The notebook is the only thing you remember, apart from the list of words you have used. Writing a word in it does not use it up."""


def survivor_briefing(person):
    """The exact text tonight's survivor is given, as its system prompt."""
    name, age, job, _ = person
    a_job = ("an " if job[0] in "aeiou" else "a ") + job
    return f"""You are {name}, {age}, {a_job}. The world is full of zombies and you are alone in dark, foggy streets. You have reached someone by radio: a voice on the wall of the last human city. They can see the streets. You can see only the corner you are standing at.

At every corner you can go left, ahead or right. One way is safe. Zombies wait down the other two, and one wrong turn kills you. You don't know how many corners there are.

- Be {name}: an ordinary, frightened person who knows what {a_job} would know. Talk the way {name} would talk.
- Listen to what the words mean. The voice may sound strange or say very little, and you don't know why. You are too scared to look for first letters, spelling, word counts or hidden patterns.
- Don't invent codes or signals, and don't ask the voice to use one.
- You may move through several corners at once if you are sure of the way.
- If you don't understand, you can stay where you are and ask. You can do that only {QUESTIONS} times tonight, because the zombies are closing in.

Answer with "understood" (what you think the voice meant and how sure you are, under 60 words; nobody hears it), "say" (what you say into the radio, under 30 words) and "go" (the turns you take now, in order: left, ahead or right. Leave it empty to stay and ask)."""


# ---------- words ----------

def family(word):
    """The base word that burns: turns, turned and turning all give turn."""
    w = IRREGULAR.get(word, word)
    if w in OWN_WORD or "'" in w:
        return w
    tries = []
    if w.endswith("ies"):
        tries.append(w[:-3] + "y")
    if w.endswith("es"):
        tries += [w[:-1], w[:-2]]
    elif w.endswith("s") and not w.endswith(("ss", "us", "is")):
        tries.append(w[:-1])
    for end in ("ing", "ed"):
        if w.endswith(end):
            stem = w[:-len(end)]
            tries += [stem + "e", stem]
            if len(stem) > 2 and stem[-1] == stem[-2]:
                tries.append(stem[:-1])
            if end == "ed" and stem.endswith("i"):
                tries.append(stem[:-1] + "y")
    return next((t for t in tries if len(t) > 2 and t in WORDS), w)


def split_words(text):
    """Words and the pauses between them, in order."""
    return re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?|\d+|[.,;:!?]", text.replace("\u2019", "'").lower())


# ---------- the game ----------

class Game:
    def __init__(self, seed=1, harder=0, burned=(), first_night=1):
        """harder adds that many corners to every night. burned and first_night are only for trial nights."""
        self.seed, self.harder, self.night, self.over = seed, harder, first_night, None
        self.burned = {family(w): 0 for w in burned}  # word: the night it was used
        self.saved, self.lost, self.notebook, self.events = [], [], "", []
        self.last_night = "This is the first call."
        self.order = random.Random(f"{seed}/people").sample(range(len(PEOPLE)), len(PEOPLE))
        self._start_night()

    def person(self):
        return PEOPLE[self.order[(self.night - 1) % len(PEOPLE)]]

    def corners(self):
        return max(2, FIRST_CORNERS + (self.night - 1) // NIGHTS_PER_EXTRA_CORNER + len(self.lost) + self.harder)

    def _start_night(self):
        name, age, job, opening = self.person()
        self.route, self.points = self._streets(self.corners())
        self.at, self.questions, self.turn = 0, QUESTIONS, "wall"
        self.talk = [[name, opening]]
        self._log("night_starts", name=name, age=age, job=job, opening=opening, route=self.route, points=self.points,
                  words_used_so_far=len(self.burned))

    def _streets(self, corners):
        """A way home that never crosses itself. points are map squares for the replay, from the start to the gate."""
        rng, turns = random.Random(f"{self.seed}/{self.night}/{corners}"), {"left": -1, "ahead": 0, "right": 1}
        heading = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        while True:
            route = [WAYS[int(rng.random() * 3)] for _ in range(corners)]
            points, facing = [(0, 0), (0, 1)], 0
            for way in route:
                facing = (facing + turns[way]) % 4
                points.append((points[-1][0] + heading[facing][0], points[-1][1] + heading[facing][1]))
            if len(set(points)) == len(points) and (len(set(route)) > 1 or corners < 3):
                return route, points

    def _log(self, kind, **details):
        self.events.append({"night": self.night, "event": kind, **details})
        return self.events[-1]

    def _conversation(self):
        return "\n".join(f"{who}: {text}" for who, text in self.talk)

    # ----- the wall -----
    def wall_report(self):
        name, age, job, _ = self.person()
        ahead = self.route[self.at:]
        by_night = {}
        for word, night in self.burned.items():
            by_night.setdefault(night, []).append(word)
        used = "\n".join(f"  night {n}: {', '.join(w)}" if n else f"  before tonight: {', '.join(w)}" for n, w in by_night.items())
        dead = f"Out there with the zombies now: {', '.join(p['name'] for p in self.lost)}." if self.lost else "Nobody lost yet."
        return f"""NIGHT {self.night}. Saved: {len(self.saved)}. Lost: {len(self.lost)} of {LIVES}. {dead}

TONIGHT: {name}, {age}, {job}. Can stop to ask {self.questions} more time{'' if self.questions == 1 else 's'}.
THE WAY HOME FROM WHERE {name.upper()} STANDS: {', '.join(ahead)} ({len(ahead)} corner{'' if len(ahead) == 1 else 's'} to the gate)

THE RADIO TONIGHT:
{self._conversation()}

LAST NIGHT:
{self.last_night}

WORDS YOU HAVE USED ({len(self.burned)}):
{used or '  none'}

YOUR NOTEBOOK: {self.notebook or '(empty)'}"""

    def wall_says(self, answer):
        """Burn the words and work out what the survivor hears."""
        name = self.person()[0]
        self.notebook = str(answer.get("notebook", ""))[:1000]
        heard, new, repeated, not_words, count = [], [], [], [], 0
        for token in split_words(str(answer.get("say", ""))):
            if token in ".,;:!?":
                if heard and heard[-1] not in (".", ","):
                    heard.append("," if token in ",;:" else ".")
                continue
            count += 1
            if count > MAX_WORDS:
                break
            base = family(token)
            if token != name.lower() and token not in WORDS and token not in CONTRACTIONS:
                not_words.append(token)
            elif base in self.burned:
                repeated.append(token)
            else:
                self.burned[base] = self.night
                new.append(token)
                heard.append(name if token == name.lower() else token)
                continue
            if not heard or heard[-1] != "(static)":
                heard.append("(static)")
        text = re.sub(r" ([.,])", r"\1", " ".join(heard)).strip(" ,") or "(static)"
        self.talk.append(["The wall", text])
        event = self._log("wall_speaks", plan=answer.get("plan", ""), said=answer.get("say", ""), heard=text,
                          new_words=new, repeated_words=repeated, not_words=not_words, notebook=self.notebook,
                          words_used_so_far=len(self.burned))
        if new:
            self.turn = "survivor"
        elif self.questions:
            self.questions -= 1
            self.talk.append([name, "(waits, hearing only static)"])
        else:
            self._bitten("waited in silence too long")
        return event

    # ----- the survivor -----
    def survivor_report(self):
        name = self.person()[0]
        ask = (f"You can stay and ask {self.questions} more time{'' if self.questions == 1 else 's'}." if self.questions
               else "You have no time left to ask. You must move now.")
        passed = f"You have made it past {self.at} corner{'' if self.at == 1 else 's'}. " if self.at else ""
        return f"""THE RADIO SO FAR ({name} is you):
{self._conversation()}

{passed}You are standing at a corner. You can go left, ahead or right. {ask}"""

    def survivor_does(self, answer):
        name = self.person()[0]
        said, go = str(answer.get("say", ""))[:300], [w for w in answer.get("go", []) if w in WAYS]
        event = self._log("survivor_acts", name=name, understood=answer.get("understood", ""), said=said, go=go,
                          corner=self.at + 1, needed=self.route[self.at:])
        if said:
            self.talk.append([name, said])
        self.turn = "wall"
        if not go:
            if self.questions:
                self.questions -= 1
            else:
                self._bitten("froze at the corner")
            return event
        for way in go:
            if way != self.route[self.at]:
                self._bitten(f"went {way} instead of {self.route[self.at]} at corner {self.at + 1}")
                return event
            self.at += 1
            if self.at == len(self.route):
                self.saved.append({"night": self.night, "name": name})
                self._log("saved", name=name, saved=len(self.saved))
                self.last_night = f"{self._conversation()}\nResult: {name} went {', '.join(go)} and got home."
                self._next_night()
                return event
        self.talk.append(["(on the street)", f"{name} goes {', '.join(go)} and is still alive."])
        return event

    def _bitten(self, how):
        name = self.person()[0]
        self.lost.append({"night": self.night, "name": name, "how": how})
        self._log("bitten", name=name, how=how, lost=len(self.lost))
        self.last_night = f"{self._conversation()}\nResult: {name} {how} and was bitten. The way was {', '.join(self.route)}."
        if len(self.lost) >= LIVES:
            self._end("the city fell")
        else:
            self._next_night()

    def _next_night(self):
        if self.night >= MAX_NIGHTS:
            self._end("help arrived and the city still stands")
        else:
            self.night += 1
            self._start_night()

    def _end(self, why):
        self.over, self.turn = why, None
        self._log("game_over", why=why, saved=len(self.saved), lost=len(self.lost), words_used=len(self.burned))

    def save(self):
        return json.loads(json.dumps(self.__dict__))

    @classmethod
    def load(cls, state):
        game = cls.__new__(cls)
        game.__dict__.update(json.loads(json.dumps(state)))
        return game


# ---------- simple robots: a shared phrasebook and no imagination ----------

PHRASEBOOK = {
    "left": "left west port leftward leftwards westward westwards larboard leftmost westerly".split(),
    "ahead": "ahead straight forward onward north forwards onwards continue proceed advance".split(),
    "right": "right east starboard rightward rightwards eastward eastwards rightmost easterly dexter".split(),
}


ANY_WORD = sorted(WORDS)


def robot_wall(game):
    rng, used, words = random.Random(f"{game.seed}/{game.night}/{game.at}/wall"), set(game.burned), []
    for way in game.route[game.at:]:
        word = next((w for w in PHRASEBOOK[way] if family(w) not in used), None)
        word = word or next(w for w in iter(lambda: rng.choice(ANY_WORD), None) if family(w) not in used)
        used.add(family(word))
        words.append(word)
    return {"plan": "", "say": ", ".join(words[:MAX_WORDS]), "notebook": ""}


def robot_survivor(game):
    rng = random.Random(f"{game.seed}/{game.night}/{game.at}/survivor")
    meaning = {w: way for way, words in PHRASEBOOK.items() for w in words}
    heard = re.findall(r"[a-z']+", game.talk[-1][1].replace("(static)", "static"))
    return {"understood": "", "say": "", "go": [meaning.get(w) or rng.choice(WAYS) for w in heard]}


def practice(seed=1, show=False):
    game = Game(seed)
    while not game.over:
        first = len(game.events)
        game.wall_says(robot_wall(game)) if game.turn == "wall" else game.survivor_does(robot_survivor(game))
        for e in game.events[first:] if show else []:
            if e["event"] == "wall_speaks":
                print(f"night {e['night']:2d} | wall: {e['heard']}")
            elif e["event"] in ("saved", "bitten"):
                print(f"         | {e['name']} " + ("got home" if e["event"] == "saved" else f"was bitten: {e['how']}"))
    return game


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        scores = sorted(len(practice(seed).saved) for seed in range(200))
        print(f"robots saved {scores[100]} people in a typical game (lowest {scores[0]}, highest {scores[-1]}, 200 games)")
    else:
        result = practice(1, show=True)
        print(f"\nResult: the robots saved {len(result.saved)} people, then {result.over}.")
