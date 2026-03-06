# Thamizhi-Morph: Tamil Morphological Analysis Tool

![Tamil Language](https://img.shields.io/badge/Language-Tamil-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Flask](https://img.shields.io/badge/Flask-3.0.0-lightgrey)
![License](https://img.shields.io/badge/License-Open%20Source-brightgreen)

##  Overview

**Thamizhi-Morph** is a comprehensive Tamil language morphological analysis engine that breaks down Tamil words into their constituent parts (morphemes), identifies root words, and provides detailed grammatical analysis. It combines **Finite State Transducers (FSTs)**, **NLP-based POS tagging**, and **lexicon-based lookup** to deliver accurate morphological insights.

### Key Capabilities

- **Word Decomposition**: Breaks Tamil words into roots, stems, and affixes
- **POS Tagging**: Assigns part-of-speech tags using Stanza NLP (NOUN, VERB, ADJ, ADV, PRON, etc.)
- **Lexicon Lookup**: Cross-references comprehensive Tamil lexicons for validation
- **Morphological Features**: Identifies grammatical suffixes and inflectional markers
- **Batch Processing**: Analyze single words, sentences, or entire documents
- **Web Interface**: User-friendly Flask-based web UI
- **RESTful API**: Easy integration with external applications
- **Multi-Model Support**: 20+ FST models covering verbs, nouns, adjectives, and adverbs

## Features

### Core Analysis Features
- **Lemmatization**: Identifies base/root forms of words
- **Morpheme Segmentation**: Splits words into meaningful units
- **Inflection Analysis**: Identifies verb conjugations, noun declensions, and adjective forms
- **Guess Recognition**: Handles unknown words using guesser models
- **Status Classification**: "Found in Lexicon" vs "Unknown" categorization

### Technical Features
- **Stanza Integration**: State-of-the-art NLP for Tamil tokenization and tagging
- **FST-Based Morphology**: 20+ trained Finite State Transducers for different word classes
- **Lexicon Database**: 500+ Tamil government wordlist + Open Tamil resources
- **Caching**: Performance optimization for repeated queries
- **Error Handling**: Graceful fallbacks when models unavailable
- **Logging**: Comprehensive logging for debugging and monitoring

##  Project Structure

```
thamizhi-morph-master/
├── app.py                          # Main Flask application
├── config_template.py              # Configuration template
├── requirements.txt                # Python dependencies
├── test_api.py                     # API testing script
├── download_foma.py                # Download FOMA tools
├── MORPHOLOGICAL_ANALYSIS_EXPLANATION.txt  # Detailed analysis guide
├── TAMIL_TEST_SENTENCES.txt        # Test data
├── tamil_tamil_government_wordnet_500.csv  # Tamil wordlist
│
├── static/                         # Web interface assets
│   ├── style.css                   # Styling
│   └── script.js                   # Frontend logic
│
├── templates/                      # Flask templates
│   └── index.html                  # Web UI
│
├── FST-Models/                     # Finite State Transducers
│   ├── noun.fst / noun-guess.fst
│   ├── verb-c*.fst / verb-guess.fst
│   ├── adj.fst / adj-guess.fst
│   ├── adv.fst / adv-guess.fst
│   ├── pronoun.fst
│   ├── part.fst
│   ├── fst-list                    # List of active FST models
│   └── guesser-list                # List of guesser models
│
├── Lexicons/                       # Tamil lexicon resources
│   ├── Nouns-animals
│   ├── Nouns-AUKBC
│   ├── Nouns-birds
│   ├── Nouns-flowers
│   ├── Nouns-trees
│   ├── Nouns-Propernouns
│   └── Unique-word-list/
│       ├── Unique-nouns
│       ├── Unique-verbs
│       ├── Unique-verbs-*.txt     # Various verb forms
│
├── Generated-Verbs/                # Pre-generated verb forms
│   ├── words-C1 through words-C18  # Verb classes
│   ├── words-CIru
│   ├── words-CPadu
│   ├── words-CPeru
│   └── words-CVidu
│
├── futureuse/                      # Docker & deployment
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── run.sh / run.bat
│   └── README.md
│
└── test-data/                      # Test datasets
    ├── Grade1-Unique-Wordlist
    └── UD data
```

##  Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- 2GB+ disk space (for models)
- Windows, macOS, or Linux

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/thamizhi-morph.git
cd thamizhi-morph-master
```

2. **Create virtual environment** (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure the application**
```bash
# Copy configuration template
cp config_template.py config.py

# Edit config.py with your settings (optional - defaults work)
```

5. **Download required models** (optional - downloads on first run)
```bash
python download_foma.py
```

## Usage

### Web Interface

**Start the Flask server:**
```bash
python app.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

**Features:**
- Text input field for analysis
- Real-time morphological breakdown
- Batch sentence processing
- Results display with detailed morpheme information

### Command-Line / Python API

**Test the API:**
```bash
python test_api.py
```

**In your Python code:**
```python
from app import TamilMorphAnalyzer

# Initialize analyzer
analyzer = TamilMorphAnalyzer()

# Analyze a single word
result = analyzer.analyze_word("மாணவன்")
print(result)
# Output: {'word': 'மாணவன்', 'lemma': 'மாணவன்', 'pos': 'NOUN', 'tags': '_', 'status': 'Found in Lexicon'}

# Analyze a sentence
sentence = "நான் ஓர் மாணவன்."
results = analyzer.analyze_sentence(sentence)
for word_analysis in results:
    print(word_analysis)
```

### REST API

**Note:** API endpoints are available through the Flask application

**Analyze a single word:**
```
GET /api/analyze?word=மாணவன்
```

**Response:**
```json
{
  "word": "மாணவன்",
  "lemma": "மாணவன்",
  "pos": "NOUN",
  "tags": "_",
  "status": "Found in Lexicon"
}
```

## Output Explanation

Each analysis includes these fields:

| Field | Description | Example |
|-------|-------------|---------|
| **WORD** | The Tamil word being analyzed | நாம் |
| **Stanza POS Tag** | Part-of-speech from NLP model | PRON (Pronoun) |
| **Status** | "Found in Lexicon" or "Unknown" | Found in Lexicon |
| **Lemma** | Root/base form of the word | நாம் |
| **Analysis POS** | POS classification from morphological analysis | PRON |
| **Morphological Tags** | Grammatical suffixes and features | _ (none) |

### Example Output

```
WORD: நான்
───────────────────────────
Stanza POS Tag: PRON
Status: Unknown

ANALYSIS:
  Lemma: _
  POS: PRON
  Tags: _

MEANING: First person pronoun (I)
```

**See [MORPHOLOGICAL_ANALYSIS_EXPLANATION.txt](MORPHOLOGICAL_ANALYSIS_EXPLANATION.txt) for detailed examples.**

```
##  Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.0.0 | Web framework |
| Stanza | 1.8.2 | NLP & POS tagging |
| PyTorch | 2.0.0 | Deep learning (for Stanza) |
| NumPy | 1.24.3 | Numerical computing |
| Requests | 2.31.0 | HTTP library |

See `requirements.txt` for complete list.

##  Project Statistics

- **FST Models**: 20+
- **Lexicon Entries**: 500+ (Tamil Government Wordnet)
- **Verb Conjugation Classes**: 18+ classes
- **Supported Word Types**: Nouns, Verbs, Adjectives, Adverbs, 

## To Run
/venv/Scripts/python.exe app.py