# Configuration Template for ThamizhiMorph Web UI
# Copy this to config.py and modify as needed

import os

# ========== FLASK CONFIGURATION ==========
DEBUG = True                                # Enable debug mode (False for production)
HOST = '0.0.0.0'                          # Server host (0.0.0.0 for network access)
PORT = 5000                                # Server port
SECRET_KEY = 'your-secret-key-here'       # Secret key for sessions

# ========== NLP CONFIGURATION ==========
NLP_LANGUAGE = 'ta'                        # Language code: 'ta' for Tamil
NLP_PROCESSORS = 'tokenize,pos'           # Stanza processors to use

# Stanza Model Paths
TOKENIZE_MODEL_PATH = './models/ta_ttb_tokenizer.pt'
POS_MODEL_PATH = './models/ta_amr_tagger.pt'
POS_PRETRAIN_PATH = './models/ta_amr.pretrain.pt'

# ========== FST CONFIGURATION ==========
FST_MODELS_DIR = 'FST-Models/'            # Directory containing FST models
FST_LIST_FILE = 'FST-Models/fst-list'    # File listing FST models
GUESSER_LIST_FILE = 'FST-Models/guesser-list'  # File listing guesser models

# FST Timeout (in seconds)
FST_TIMEOUT = 10

# ========== PERFORMANCE CONFIGURATION ==========
MAX_TEXT_LENGTH = 10000                    # Maximum text length to process
MAX_WORDS = 500                            # Maximum words per analysis
CACHE_ENABLED = True                       # Enable caching
CACHE_TTL = 3600                          # Cache time-to-live in seconds

# ========== LOGGING CONFIGURATION ==========
LOG_LEVEL = 'INFO'                        # Logging level: DEBUG, INFO, WARNING, ERROR
LOG_FILE = 'thamizhi-morph.log'          # Log file path
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# ========== CORS CONFIGURATION ==========
CORS_ENABLED = False                      # Enable CORS for cross-origin requests
CORS_ORIGINS = ['*']                      # Allowed origins (* allows all)

# ========== SECURITY CONFIGURATION ==========
REQUIRE_AUTH = False                      # Require authentication
API_KEY_REQUIRED = False                  # Require API key
RATE_LIMIT_ENABLED = False                # Enable rate limiting
RATE_LIMIT_REQUESTS = 100                # Requests per window
RATE_LIMIT_WINDOW = 60                   # Window in seconds

# ========== DATABASE CONFIGURATION (if needed) ==========
DB_TYPE = 'sqlite'                        # Database type: sqlite, postgresql, mysql
DB_PATH = 'thamizhi_morph.db'            # SQLite database path

# ========== UPLOAD CONFIGURATION ==========
UPLOAD_ENABLED = False                    # Enable file upload
UPLOAD_FOLDER = 'uploads'                 # Upload folder
MAX_FILE_SIZE = 10485760                  # Max file size: 10MB

# ========== UI CONFIGURATION ==========
UI_THEME = 'light'                        # Theme: light or dark
UI_LANGUAGE = 'en'                        # UI language: en or ta
RESULTS_PER_PAGE = 50                     # Results per page for pagination

# ========== OUTPUT CONFIGURATION ==========
OUTPUT_FORMAT = 'json'                    # Default output format: json, xml, csv
INCLUDE_CONFIDENCE = False                # Include confidence scores
INCLUDE_TIMESTAMPS = True                 # Include processing timestamps

# ========== ADVANCED CONFIGURATION ==========
STEMMING_ENABLED = False                  # Enable stemming
LEMMATIZATION_ENABLED = True              # Enable lemmatization
STOPWORD_REMOVAL = False                  # Remove stopwords

# POS Tag Configuration
POS_MAPPING_ENABLED = True                # Use POS mapping
POS_CONFIDENCE_THRESHOLD = 0.5            # Minimum POS confidence

# Morphology Configuration
MORPH_ANALYSIS_DEPTH = 'full'             # Analysis depth: minimal, standard, full
HANDLE_SANDHI = True                      # Handle Tamil Sandhi rules
INCLUDE_ALTERNATIVES = True               # Include alternative analyses

# ========== EXAMPLE USAGE IN PYTHON ==========
"""
# Load configuration
from config import DEBUG, PORT, HOST, NLP_LANGUAGE

# Use in Flask app
app.config['DEBUG'] = DEBUG
app.run(host=HOST, port=PORT, debug=DEBUG)

# Use for NLP
nlp_config = {
    'language': NLP_LANGUAGE,
    'processors': NLP_PROCESSORS,
    'tokenize_model_path': TOKENIZE_MODEL_PATH,
    'pos_model_path': POS_MODEL_PATH,
    'pos_pretrain_path': POS_PRETRAIN_PATH,
}
"""

# ========== ENVIRONMENT VARIABLE OVERRIDE ==========
"""
You can override these settings using environment variables:

# Set in terminal before running:
export DEBUG=False
export PORT=8000
export HOST=localhost

# Or in Windows:
set DEBUG=False
set PORT=8000
set HOST=localhost

# Then load in Python:
import os
DEBUG = os.getenv('DEBUG', DEBUG) == 'True'
PORT = int(os.getenv('PORT', PORT))
HOST = os.getenv('HOST', HOST)
"""

# ========== PRODUCTION SETTINGS ==========
"""
For production deployment, use these settings:

DEBUG = False
HOST = '127.0.0.1'  # or load balancer address
PORT = 5000
NLP_PROCESSORS = 'tokenize,pos'
RATE_LIMIT_ENABLED = True
CORS_ENABLED = True
CORS_ORIGINS = ['your-domain.com']
REQUIRE_AUTH = True
API_KEY_REQUIRED = True
LOG_LEVEL = 'WARNING'
CACHE_ENABLED = True
CACHE_TTL = 7200
"""
