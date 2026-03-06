
const textInput = document.getElementById('textInput');
const parseBtn = document.getElementById('parseBtn');
const clearBtn = document.getElementById('clearBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const errorMessage = document.getElementById('errorMessage');
const resultsSection = document.getElementById('resultsSection');
const resultsList = document.getElementById('resultsList');
const statsSection = document.getElementById('statsSection');


parseBtn.addEventListener('click', handleParse);
clearBtn.addEventListener('click', handleClear);
textInput.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        handleParse();
    }
});


async function handleParse() {
    const text = textInput.value.trim();
    
    if (!text) {
        showError('Please enter some Tamil text to analyze.');
        return;
    }

    // Reset UI
    hideError();
    resultsSection.classList.add('hidden');
    statsSection.classList.add('hidden');
    
    // Show loading
    showLoading();
    parseBtn.disabled = true;

    try {
        const response = await fetch('/parse', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        });

        const data = await response.json();

        hideLoading();
        parseBtn.disabled = false;

        if (data.error) {
            showError(data.error);
        } else if (data.success && data.results) {
            displayResults(data.results);
            displayStats(data.results);
        } else {
            showError('Unexpected response from server.');
        }
    } catch (error) {
        hideLoading();
        parseBtn.disabled = false;
        showError(`Error: ${error.message}`);
        console.error('Error:', error);
    }
}

/**
 * Handle clear button
 */
function handleClear() {
    textInput.value = '';
    hideError();
    resultsSection.classList.add('hidden');
    statsSection.classList.add('hidden');
    textInput.focus();
}

/**
 * Display results
 */
function displayResults(results) {
    resultsList.innerHTML = '';

    results.forEach((wordData, index) => {
        const card = createWordCard(wordData, index);
        resultsList.appendChild(card);
    });

    resultsSection.classList.remove('hidden');
    // Scroll to results
    setTimeout(() => {
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }, 100);
}

/**
 * Create word card element
 */
function createWordCard(wordData, index) {
    const card = document.createElement('div');
    card.className = `word-card ${wordData.type || 'unknown'}`;

    const header = document.createElement('div');
    header.className = 'word-header';

    // Word text
    const wordSpan = document.createElement('span');
    wordSpan.className = 'word-text';
    wordSpan.textContent = wordData.word;

    // POS tag
    const posSpan = document.createElement('span');
    posSpan.className = 'word-pos';
    posSpan.textContent = wordData.pos || 'UNKNOWN';

    // Type badge
    const typeBadge = document.createElement('span');
    typeBadge.className = `word-type-badge ${wordData.type || 'unknown'}`;
    typeBadge.textContent = getTypeLabelText(wordData.type);

    header.appendChild(wordSpan);
    header.appendChild(posSpan);
    header.appendChild(typeBadge);

    // Analyses
    const analysesDiv = document.createElement('div');
    analysesDiv.className = 'analyses';

    if (wordData.analyses && wordData.analyses.length > 0) {
        wordData.analyses.forEach((analysis, i) => {
            const analysisElement = createAnalysisElement(analysis, i);
            analysesDiv.appendChild(analysisElement);
        });
    }

    card.appendChild(header);
    card.appendChild(analysesDiv);

    return card;
}

/**
 * Create analysis element
 */
function createAnalysisElement(analysis, index) {
    const div = document.createElement('div');
    div.className = 'analysis';

    const label = document.createElement('div');
    label.className = 'analysis-label';
    label.textContent = `Analysis ${index + 1}`;

    const row = document.createElement('div');
    row.className = 'analysis-row';

    // Lemma
    const lemmaItem = document.createElement('div');
    lemmaItem.className = 'analysis-item';
    const lemmaKey = document.createElement('div');
    lemmaKey.className = 'analysis-key';
    lemmaKey.textContent = 'Lemma';
    const lemmaValue = document.createElement('div');
    lemmaValue.className = 'analysis-value';
    lemmaValue.textContent = analysis.lemma || '—';
    lemmaItem.appendChild(lemmaKey);
    lemmaItem.appendChild(lemmaValue);

    // POS
    const posItem = document.createElement('div');
    posItem.className = 'analysis-item';
    const posKey = document.createElement('div');
    posKey.className = 'analysis-key';
    posKey.textContent = 'POS';
    const posValue = document.createElement('div');
    posValue.className = 'analysis-value';
    posValue.textContent = analysis.pos || '—';
    posItem.appendChild(posKey);
    posItem.appendChild(posValue);

    // Tags
    const tagsItem = document.createElement('div');
    tagsItem.className = 'analysis-item';
    const tagsKey = document.createElement('div');
    tagsKey.className = 'analysis-key';
    tagsKey.textContent = 'Morphological Tags';
    const tagsValue = document.createElement('div');
    tagsValue.className = 'analysis-value';
    tagsValue.textContent = analysis.tags || '—';
    tagsItem.appendChild(tagsKey);
    tagsItem.appendChild(tagsValue);

    row.appendChild(lemmaItem);
    row.appendChild(posItem);
    row.appendChild(tagsItem);

    div.appendChild(label);
    div.appendChild(row);

    return div;
}

/**
 * Display statistics
 */
function displayStats(results) {
    let totalWords = results.length;
    let foundWords = results.filter(w => w.type === 'found').length;
    let guessedWords = results.filter(w => w.type === 'guessed').length;
    let unknownWords = results.filter(w => w.type === 'unknown').length;

    document.getElementById('totalWords').textContent = totalWords;
    document.getElementById('foundWords').textContent = foundWords;
    document.getElementById('guessedWords').textContent = guessedWords;
    document.getElementById('unknownWords').textContent = unknownWords;

    statsSection.classList.remove('hidden');
}

/**
 * Show loading indicator
 */
function showLoading() {
    loadingIndicator.classList.remove('hidden');
}

/**
 * Hide loading indicator
 */
function hideLoading() {
    loadingIndicator.classList.add('hidden');
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
}

/**
 * Hide error message
 */
function hideError() {
    errorMessage.classList.add('hidden');
}

/**
 * Get type label text
 */
function getTypeLabelText(type) {
    const typeMap = {
        'found': 'Found in Lexicon',
        'guessed': 'Guessed',
        'unknown': 'Unknown',
        'punctuation': 'Punctuation',
        'numeric': 'Numeric',
        'english': 'English'
    };
    return typeMap[type] || 'Unknown';
}

/**
 * Initialize
 */
document.addEventListener('DOMContentLoaded', () => {
    // Check health status
    fetch('/health')
        .then(response => response.json())
        .then(data => {
            console.log('Health check:', data);
            if (!data.nlp_initialized) {
                console.warn('Warning: NLP Pipeline not initialized');
            }
        })
        .catch(error => console.error('Health check failed:', error));

    // Focus on input
    textInput.focus();
});

/**
 * Export results as JSON
 */
function exportResults() {
    const cards = document.querySelectorAll('.word-card');
    const results = [];

    cards.forEach(card => {
        const word = card.querySelector('.word-text').textContent;
        const pos = card.querySelector('.word-pos').textContent;
        const analyses = [];

        card.querySelectorAll('.analysis').forEach(analysis => {
            const lemma = analysis.querySelector('.analysis-value:nth-of-type(1)').textContent;
            const analysisPOS = analysis.querySelector('.analysis-value:nth-of-type(2)').textContent;
            const tags = analysis.querySelector('.analysis-value:nth-of-type(3)').textContent;

            analyses.push({
                lemma: lemma,
                pos: analysisPOS,
                tags: tags
            });
        });

        results.push({ word, pos, analyses });
    });

    const dataStr = JSON.stringify(results, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `thamizhi-analysis-${new Date().getTime()}.json`;
    link.click();
    URL.revokeObjectURL(url);
}

/**
 * Copy analysis to clipboard
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        console.log('Copied to clipboard');
    }).catch(err => {
        console.error('Failed to copy:', err);
    });
}
