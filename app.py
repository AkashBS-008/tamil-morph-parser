from flask import Flask, render_template, request, jsonify
import stanza
import os
import json
import re
from pathlib import Path

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

try:
    config = {
        'processors': 'tokenize,pos',
        'lang': 'ta',
        'download_method': 'reuse_resources',
    }
    nlp = stanza.Pipeline(**config)
    nlp_initialized = True
    print("✓ Stanza models loaded successfully")
except Exception as e:
    print(f"Warning: Stanza initialization failed. Error: {e}")
    print("Attempting to download models...")
    try:
        stanza.download('ta')
        config = {
            'processors': 'tokenize,pos',
            'lang': 'ta',
        }
        nlp = stanza.Pipeline(**config)
        nlp_initialized = True
        print("✓ Stanza models downloaded and loaded successfully")
    except Exception as e:
        nlp_initialized = False
        print(f"✗ Could not initialize Stanza models: {e}")

# Punctuation mapping
punct_dict = {".": "period", ",": "comma", ";": "semi-colon", ":": "colon", 
              "-": "hyphen", "(": "open-bracket", ")": "close-bracket"}

# ==================== MORPHOLOGICAL ANALYZER ====================

class TamilMorphAnalyzer:
    """Pure Python Tamil morphological analyzer using lexicon-based lookup"""
    
    def __init__(self):
        self.noun_lexicon = set()
        self.verb_lexicon = set()
        self.adj_lexicon = set()
        self.adv_lexicon = set()
        self.morpheme_rules = {}
        self.load_lexicons()
        print("✓ Tamil morphological analyzer initialized")
    
    def load_lexicons(self):
        """Load Tamil word lexicons from project"""
        lexicon_dir = "Lexicons"
        
        # Load noun lexicon
        noun_files = ["Nouns-AUKBC", "Nouns-animals", "Nouns-birds", 
                      "Nouns-flowers", "Nouns-trees", "Nouns-Propernouns"]
        for noun_file in noun_files:
            path = os.path.join(lexicon_dir, noun_file)
            if os.path.exists(path):
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        for line in f:
                            word = line.strip()
                            if word:
                                self.noun_lexicon.add(word)
                except Exception as e:
                    print(f"Warning: Could not load {noun_file}: {e}")
        
        # Load verb lexicon
        verb_dir = "Generated-Verbs"
        if os.path.exists(verb_dir):
            try:
                for verb_file in os.listdir(verb_dir):
                    if verb_file.startswith("words-"):
                        path = os.path.join(verb_dir, verb_file)
                        with open(path, 'r', encoding='utf-8') as f:
                            for line in f:
                                word = line.strip()
                                if word:
                                    self.verb_lexicon.add(word)
            except Exception as e:
                print(f"Warning: Could not load verb lexicon: {e}")
        
        # Load unique word lists
        unique_dir = os.path.join(lexicon_dir, "Unique-word-list")
        if os.path.exists(unique_dir):
            try:
                unique_nouns_path = os.path.join(unique_dir, "Unique-nouns")
                if os.path.exists(unique_nouns_path):
                    with open(unique_nouns_path, 'r', encoding='utf-8') as f:
                        for line in f:
                            word = line.strip().split()[0] if line.strip() else ""
                            if word:
                                self.noun_lexicon.add(word)
            except Exception as e:
                print(f"Warning: Could not load unique nouns: {e}")
        
        print(f"✓ Loaded {len(self.noun_lexicon)} nouns, {len(self.verb_lexicon)} verbs")
    
    def segment_word(self, word):
        """Segment Tamil word into root + suffix using pattern matching"""
        analyses = []
        
        # Try exact match first
        if word in self.noun_lexicon:
            analyses.append({"root": word, "pos": "NOUN", "suffix": ""})
        elif word in self.verb_lexicon:
            analyses.append({"root": word, "pos": "VERB", "suffix": ""})
        
        # Tamil common suffixes for segmentation
        tamil_suffixes = [
            # Plural/Case markers
            ('கள்', 'plural'),
            ('ஐ', 'accusative'),
            ('க்கு', 'dative'),
            ('ஆல்', 'instrumental'),
            ('இல்', 'locative'),
            ('இடம்', 'ablative'),
            
            # Verb conjugations
            ('கிறது', 'present'),
            ('கிறேன்', 'present-1st'),
            ('கிறாய்', 'present-2nd'),
            ('கிற', 'present-participle'),
            ('ட்டு', 'past'),
            ('ட்டுக்கு', 'past-dative'),
            ('ண்டு', 'perfect'),
            ('வேண்டும்', 'necessity'),
            ('ப்பு', 'infinitive'),
            ('ல்', 'adjectival'),
            
            # Adjective/Adverb
            ('ஆ', 'adjectival-suffix'),
            ('ஆக', 'adverbial'),
        ]
        
        # Try suffix matching
        for suffix, tag in tamil_suffixes:
            if len(word) > len(suffix) and word.endswith(suffix):
                root = word[:-len(suffix)]
                if root in self.noun_lexicon or root in self.verb_lexicon:
                    analyses.append({
                        "root": root,
                        "pos": "NOUN" if root in self.noun_lexicon else "VERB",
                        "suffix": suffix,
                        "tag": tag
                    })
                    break
        
        return analyses
    
    def analyze(self, word):
        """Analyze a Tamil word and return morphological breakdown"""
        return self.segment_word(word)

# Initialize analyzer
try:
    morph_analyzer = TamilMorphAnalyzer()
    analyzer_initialized = True
except Exception as e:
    analyzer_initialized = False
    print(f"Warning: Morphological analyzer initialization failed: {e}")
    morph_analyzer = None

# ==================== REQUEST HANDLERS ====================

def is_english(text):
    """Check if text is English"""
    try:
        text.encode(encoding='utf-8').decode('ascii')
    except UnicodeDecodeError:
        return False
    return True

def parse_text(text):
    """Parse Tamil text and return morphological analysis"""
    if not nlp_initialized:
        return {"error": "NLP Pipeline not initialized"}
    
    try:
        # Process text with Stanza
        doc = nlp(text.replace("-", " - ").replace("(", " ( ").replace(")", " ) "))
        results = []
        
        for sent in doc.sentences:
            for word in sent.words:
                word_analysis = {
                    "word": word.text,
                    "pos": word.upos,
                    "analyses": []
                }
                
                # Handle punctuation
                if word.text in punct_dict:
                    word_analysis["type"] = "punctuation"
                    word_analysis["analyses"] = [{
                        "lemma": "_",
                        "pos": "PUNCT",
                        "tags": punct_dict[word.text]
                    }]
                
                # Handle numeric
                elif word.text.isnumeric():
                    word_analysis["type"] = "numeric"
                    word_analysis["analyses"] = [{
                        "lemma": word.text,
                        "pos": "NUM",
                        "tags": "numeric"
                    }]
                
                # Handle English
                elif is_english(word.text):
                    word_analysis["type"] = "english"
                    word_analysis["analyses"] = [{
                        "lemma": word.text,
                        "pos": "FOREIGN",
                        "tags": "english"
                    }]
                
                # Handle Tamil words
                else:
                    if analyzer_initialized and morph_analyzer:
                        analyses = morph_analyzer.analyze(word.text.strip())
                        
                        if analyses:
                            word_analysis["type"] = "found"
                            for analysis in analyses:
                                word_analysis["analyses"].append({
                                    "lemma": analysis.get("root", word.text),
                                    "pos": analysis.get("pos", word.upos),
                                    "tags": analysis.get("suffix", "") or analysis.get("tag", "_"),
                                    "root": analysis.get("root", word.text),
                                    "suffix": analysis.get("suffix", "")
                                })
                        else:
                            word_analysis["type"] = "unknown"
                            word_analysis["analyses"] = [{
                                "lemma": "_",
                                "pos": word.upos,
                                "tags": "_"
                            }]
                    else:
                        # Fallback if analyzer not initialized
                        word_analysis["type"] = "unknown"
                        word_analysis["analyses"] = [{
                            "lemma": "_",
                            "pos": word.upos,
                            "tags": "analyzer-unavailable"
                        }]
                
                results.append(word_analysis)
        
        return {"success": True, "results": results}
    
    except Exception as e:
        return {"error": str(e), "type": "parsing_error"}

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/parse', methods=['POST'])
def parse():
    """Handle text parsing request"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({"error": "No text provided"}), 400
        
        result = parse_text(text)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "nlp_initialized": nlp_initialized,
        "morphological_analyzer_initialized": analyzer_initialized,
        "nouns_in_lexicon": len(morph_analyzer.noun_lexicon) if morph_analyzer else 0,
        "verbs_in_lexicon": len(morph_analyzer.verb_lexicon) if morph_analyzer else 0
    })

@app.route('/analyze/<word>', methods=['GET'])
def analyze_word(word):
    """Analyze a single word"""
    if not analyzer_initialized or not morph_analyzer:
        return jsonify({"error": "Analyzer not initialized"}), 500
    
    analyses = morph_analyzer.analyze(word)
    return jsonify({
        "word": word,
        "analyses": analyses,
        "found": len(analyses) > 0
    })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("ThamizhiMorph Web Server")
    print("="*60)
    print("Starting Flask application...")
    print("Open your browser to: http://localhost:5000")
    print("="*60 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
