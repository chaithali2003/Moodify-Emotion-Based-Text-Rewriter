import re
import random

EMOJI_MAP = {
    "Happy": ["😄", "😊", "😀", "🥳", "😆", "😁", "🤗", "✨"],
    "Angry": ["😠", "😡", "🤬", "😤", "👿", "🔥", "😾"],
    "Sad": ["😢", "😿", "😔", "😥", "😭", "💧", "🥺"],
    "Sarcastic": ["😏", "🙃", "🤨", "😒", "😬", "🫠"],
    "Romantic": ["😍", "🥰", "💖", "💕", "😘", "💞", "💗"],
    "Friendly": ["🙂", "🤝", "😃", "🤗", "👋", "😊"],
    "Neutral": ["😐"],
}

# Simple replacement dictionaries for a lightweight rule-based style transfer.
REPLACE_MAP = {
    "Happy": {
        "good": ["great", "fantastic", "wonderful"],
        "nice": ["lovely", "pleasant", "charming"],
        "great": ["amazing", "splendid"],
        "hello": ["hey there", "hi there", "hello friend"],
        "i": ["I"],
        "finished": ["finished", "wrapped up", "completed"],
        "assignment": ["assignment", "task", "project"],
        "thanks": ["thanks so much", "many thanks", "thanks a ton"],
        "sorry": ["no worries", "it's okay", "don't worry about it"],
    },
    "Angry": {
        "good": ["unacceptable", "ridiculous", "infuriating"],
        "nice": ["hardly nice", "not acceptable"],
        "hello": ["what now", "oh great, you again"],
        "i": ["I"],
        "finished": ["finished", "finally finished", "got it done"],
        "assignment": ["assignment", "damn assignment", "stupid assignment"],
        "thanks": ["whatever", "yeah right"],
        "sorry": ["not good enough", "this is annoying"],
        "really": ["really", "seriously", "for real"],
    },
    "Sad": {
        "good": ["not so great", "a bit bleak"],
        "nice": ["not really nice", "kind of empty"],
        "hello": ["oh... hello", "hey..."],
        "i": ["I"],
        "thanks": ["i guess thanks", "thanks..."],
        "sorry": ["i'm really sorry", "i'm so sorry"],
    },
    "Sarcastic": {
        "good": ["oh, fantastic (not)", "what a surprise"],
        "nice": ["how nice (not)", "thrilling, truly"],
        "hello": ["well hello there", "oh look, hello"],
        "thanks": ["thrilled, truly"],
        "sorry": ["sure, fine"],
    },
    "Romantic": {
        "good": ["lovely", "enchanting"],
        "nice": ["darling, so nice", "so sweet"],
        "hello": ["my dear", "hello, love"],
        "thanks": ["thank you, my dear", "many thanks, love"],
        "sorry": ["i'm so sorry, love", "please forgive me"]
    },
    "Friendly": {
        "good": ["nice", "pleasant", "great"],
        "nice": ["nice one", "that's nice"],
        "hello": ["hey there", "hi friend"],
        "thanks": ["thanks a lot", "cheers"],
        "sorry": ["no problem", "it's okay, friend"]
    },
    "Neutral": {},
}


# Templates to vary the sentence structure per emotion. {s} will be replaced with the sentence.
EMOTION_TEMPLATES = {
    "Happy": [
        "Absolutely {s}!",
        "{s} — that's wonderful!",
        "What a joy: {s}!",
        "{s}. Couldn't be happier!",
        "Yay — {s}!",
    ],
    "Angry": [
        "Seriously? {s}!",
        "Yeah, {s}. Finally.",
        "{s}!!! This is unacceptable.",
        "No. Just no. {s}!",
        "Ugh — {s}.",
    ],
    "Sad": [
        "I'm sorry, {s}...",
        "{s} — it's so hard sometimes.",
        "{s}. I wish things were different.",
        "{s}... I don't know what to say.",
    ],
    "Sarcastic": [
        "Oh, {s}. (whatever you say)",
        "{s} — how original.",
        "Yeah, {s}. I'm thrilled.",
        "{s}? Sure, why not.",
    ],
    "Romantic": [
        "Dearest, {s}.",
        "{s}, my love.",
        "If only I could tell you: {s}.",
        "{s} — you take my breath away.",
    ],
    "Friendly": [
        "Hey! {s}",
        "{s} — hope you're doing well!",
        "Nice one — {s}",
        "Oh nice, {s}",
    ],
    "Neutral": ["{s}."]
}


def sentence_split(text: str):
    # Very simple sentence splitter
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    return parts


def apply_replacements(sent: str, emotion: str) -> str:
    # Replace a few keywords using the map
    mapping = REPLACE_MAP.get(emotion, {})
    def repl(match):
        w = match.group(0).lower()
        if w in mapping:
            choice = random.choice(mapping[w])
            # preserve capitalization
            if match.group(0)[0].isupper():
                choice = choice.capitalize()
            return choice
        return match.group(0)

    if not mapping:
        return sent

    pattern = r'\b(' + '|'.join(map(re.escape, mapping.keys())) + r')\b'
    return re.sub(pattern, repl, sent, flags=re.IGNORECASE)


def apply_template(sent: str, emotion: str) -> str:
    """Apply a randomly chosen template for the emotion to vary outputs."""
    templates = EMOTION_TEMPLATES.get(emotion, EMOTION_TEMPLATES["Neutral"])
    template = random.choice(templates)
    s = sent.strip()
    # Ensure the sentence doesn't have trailing punctuation that will look odd inside templates
    s = re.sub(r'[\.!?]+$','', s).strip()
    out = template.format(s=s)

    # Small post-processing per emotion
    if emotion == "Angry":
        # vary casing: sometimes full uppercase, sometimes normal with a trailing exclamation
        if random.random() < 0.35:
            out = out.upper()
        if not out.endswith('!') and random.random() < 0.7:
            out = out + '!'
    if emotion == "Sad":
        # keep a softer tone
        out = out.replace("I'M", "I'm")
    return out


def tone_enrich(sent: str, emotion: str) -> str:
    s = sent.strip()
    if emotion == "Happy":
        if not s.endswith("!"):
            s = s + "!"
        s = "Absolutely " + s
    elif emotion == "Angry":
        s = s.replace("?", "!")
        if not s.endswith("!"):
            s = s + "!"
        s = s.upper()
    elif emotion == "Sad":
        if not s.endswith("."):
            s = s + "..."
        s = "I'm afraid " + s
    elif emotion == "Sarcastic":
        if not s.endswith(".") and not s.endswith("!"):
            s = s + "."
        s = s + " (whatever you say)"
    elif emotion == "Romantic":
        if not s.endswith(".") and not s.endswith("!"):
            s = s + ", my love."
        s = "Dearest, " + s
    elif emotion == "Friendly":
        if not s.endswith("!"):
            s = s + "!"
        s = "Hey! " + s
    elif emotion == "Neutral":
        s = s
    return s


def maybe_add_emoji(text: str, emotion: str, enabled: bool) -> str:
    if not enabled:
        return text
    # choose 1-3 emojis from the emoji list for this emotion, random order
    pool = EMOJI_MAP.get(emotion, [])
    if not pool:
        return text
    count = random.randint(1, min(3, len(pool)))
    choices = random.sample(pool, count)
    return f"{text} {' '.join(choices)}"


def rewrite_text(text: str, emotion: str = "Neutral", emoji: bool = True) -> str:
    """Rewrite text into the requested emotion using light rule-based transforms.

    This is intentionally lightweight so it runs without heavy ML models.
    """
    if not text or not text.strip():
        return ""

    emotion = emotion if emotion in REPLACE_MAP else "Neutral"
    sentences = sentence_split(text)
    out_sents = []
    for s in sentences:
        s2 = apply_replacements(s, emotion)
        s3 = apply_template(s2, emotion)
        out_sents.append(s3)

    out = " ".join(out_sents)
    out = maybe_add_emoji(out, emotion, emoji)
    return out
