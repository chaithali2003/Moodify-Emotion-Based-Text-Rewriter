# 🌟 Moodify — Emotion-Based Text Rewriter

A modern web application that transforms any text into different emotional tones. Simply enter your text, select an emotion, and watch it get rewritten with a completely new tone while maintaining the original meaning.

## ✨ Features

- **7 Emotion Modes**: Happy, Angry, Sad, Sarcastic, Romantic, Friendly, and Neutral
- **Real-Time Text Rewriting**: Instant emotion-based text transformation
- **Emoji Enhancement**: Toggle emoji support for expressive outputs
- **Beautiful Neon UI**: Dark theme with cyan and pink neon styling
- **Smooth Animations**: Interactive loader, animated logo, and glowing effects
- **Responsive Design**: Works on desktop and mobile devices
- **No ML Models Required**: Lightweight rule-based engine for instant processing

## 🎯 How It Works

### Input
Enter any text (e.g., "I finished my assignment.")

### Select Emotion
Choose from: Happy, Angry, Sad, Sarcastic, Romantic, Friendly, or Neutral

### Output
Get a rewritten version with the selected emotional tone:
- **Happy**: "Absolutely, I finished my assignment! 😄😊"
- **Angry**: "YEAH, I FINISHED THE DAMN ASSIGNMENT. FINALLY! 😠🤬"
- **Sad**: "I'm sorry, I finished my assignment... 😢😿"
- **Sarcastic**: "Oh, I finished my assignment. (whatever you say) 😏🤨"
- **Romantic**: "Dearest, I finished my assignment, my love. 😍🥰"
- **Friendly**: "Hey! I finished my assignment — hope you're doing well! 🙂😃"

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation & Setup

**1. Clone/Navigate to Project**
```bash
cd d:\Moodify
```

**2. Create Virtual Environment**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**3. Install Dependencies**
```powershell
pip install -r requirements.txt
```

**4. Start the Server**
```powershell
uvicorn app.main:app --reload --port 8000
```

**5. Open in Browser**
Visit: **http://127.0.0.1:8000/**

## 📁 Project Structure

```
Moodify/
├── app/
│   ├── main.py              # FastAPI app, routing, static file serving
│   └── rewrite.py           # Rule-based text rewriting engine
├── static/
│   ├── index.html           # Main UI (HTML)
│   ├── style.css            # Neon styling with animations
│   ├── script.js            # Frontend interactions and API calls
│   └── Logo.png             # Moodify logo (used in UI and loader)
├── requirements.txt         # Python dependencies
├── README.md                # This file
└── .venv/                   # Virtual environment (auto-created)
```

## 🛠️ Technology Stack

### Backend
- **FastAPI** (0.95.2): Fast, modern Python web framework
- **Uvicorn** (0.22.0): ASGI server for FastAPI

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Neon styling with gradients and animations
- **Vanilla JavaScript**: No frameworks, lightweight interactions

### Text Processing
- Python `re` and `random` modules for rule-based text transformation

## 🧠 Rewriting Engine (`app/rewrite.py`)

### Components

#### EMOJI_MAP
Each emotion has a pool of 3-4 emojis that are randomly selected for output:
```python
"Happy": ["😄", "😊", "😀", "🥳"],
"Angry": ["😠", "😡", "🤬", "😤"],
```

#### REPLACE_MAP
Dictionary of keywords that get replaced per emotion for variety:
```python
"Happy": {
    "good": ["great", "fantastic", "wonderful"],
    "finished": ["wrapped up", "completed"],
    ...
}
```

#### EMOTION_TEMPLATES
Multiple sentence templates per emotion ensure different outputs for the same input:
```python
"Happy": [
    "Absolutely {s}!",
    "{s} — that's wonderful!",
    "What a joy: {s}!",
    ...
]
```

### How It Works
1. **Sentence Splitting**: Breaks input into sentences
2. **Keyword Replacement**: Replaces common words based on emotion
3. **Template Application**: Wraps sentence in a random emotion template
4. **Emoji Addition**: Randomly selects 1-3 emojis (if enabled)
5. **Variation**: Each call produces different output for same input/emotion

## 🎨 UI Features

### Loading Screen
- Full-window overlay with animated logo and bubbles
- Smooth fade transition to main app
- "Moodify - Text Tone Changer" branding

### Main Interface
- **Header**: Logo with animated spin, title with glow effect, tagline
- **Input Section**: Large textarea with neon border
- **Controls**:
  - **Emotion Dropdown**: Styled with neon cyan border, custom arrow, hover effects, animated underline on focus
  - **Emoji Toggle**: Checkbox to enable/disable emoji output
  - **Rewrite Button**: Gradient cyan-to-pink button with hover lift effect
- **Output Section**: Displays rewritten text in a dashed neon border box
- **Footer**: Copyright and attribution

### Animations
- Logo spin and glow
- Title glow pulse
- Dropdown focus underline animation
- Button hover lift
- Loader bubble animation
- Card entrance fade-in

## 🔧 API Endpoint

### POST `/api/rewrite`

**Request:**
```json
{
  "text": "I finished my assignment.",
  "emotion": "Angry",
  "emoji": true
}
```

**Response:**
```json
{
  "rewritten": "YEAH, I FINISHED THE DAMN ASSIGNMENT. FINALLY! 😠🤬"
}
```

**Emotions**: `Happy`, `Angry`, `Sad`, `Sarcastic`, `Romantic`, `Friendly`, `Neutral`

## 💡 Examples

### Example 1: Happy Tone
- **Input**: "I have a new job."
- **Output**: "Absolutely, I have a new job! 😄😊"

### Example 2: Sarcastic Tone
- **Input**: "It's nice weather today."
- **Output**: "Yeah, it's hardly nice weather today. I'm thrilled. 😏🤨"

### Example 3: Romantic Tone
- **Input**: "You are amazing."
- **Output**: "Dearest, you are lovely — you take my breath away. 😍💖"

## 🎯 Key Points

- **Rule-Based, Not ML**: No heavy model downloads; instant results
- **Varied Outputs**: Templates and emoji lists ensure different outputs per emotion
- **Lightweight**: Fast loading, responsive UI
- **User-Friendly**: Simple, intuitive interface
- **Extensible**: Easy to add more templates, emojis, or replacement rules

## 🚢 Deployment

To run in production:
```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Or use a production ASGI server like Gunicorn with Uvicorn workers.

## 📝 Future Enhancements

- [ ] Integrate transformer models (T5, FLAN-T5) for higher-quality paraphrases
- [ ] Add custom emotion creation
- [ ] Store favorite rewrites
- [ ] Multi-language support
- [ ] Batch text processing
- [ ] Export to PDF/Word

## 📄 License

This project is open-source and free to use.

## 👤 Author

Created with ❤️ by **Chaithali S.**

---

**Built with FastAPI and a touch of emotion! 🌟**
