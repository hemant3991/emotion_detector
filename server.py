"""
Flask web server for emotion detection application
"""

from flask import Flask, request, jsonify, render_template_string
from emotion_detector import emotion_predictor

app = Flask(__name__)

# HTML template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Emotion Detection</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        textarea {
            width: 100%;
            height: 100px;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            resize: vertical;
        }
        button {
            background-color: #007bff;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }
        button:hover {
            background-color: #0056b3;
        }
        .result {
            margin-top: 20px;
            padding: 15px;
            border-radius: 5px;
            background-color: #f8f9fa;
            border-left: 4px solid #007bff;
        }
        .error {
            background-color: #f8d7da;
            border-left-color: #dc3545;
            color: #721c24;
        }
        .emotion-scores {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 10px;
            margin-top: 10px;
        }
        .emotion-item {
            padding: 10px;
            background-color: white;
            border-radius: 5px;
            text-align: center;
            border: 1px solid #ddd;
        }
        .dominant {
            border-color: #28a745;
            background-color: #d4edda;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Emotion Detection</h1>
        <p>Enter some text below to detect the emotions expressed:</p>
        
        <textarea id="textInput" placeholder="Enter your text here..."></textarea>
        <br>
        <button onclick="detectEmotion()">Detect Emotion</button>
        
        <div id="result"></div>
    </div>

    <script>
        async function detectEmotion() {
            const text = document.getElementById('textInput').value;
            const resultDiv = document.getElementById('result');
            
            if (!text.trim()) {
                resultDiv.innerHTML = '<div class="result error">Please enter some text to analyze.</div>';
                return;
            }
            
            try {
                const response = await fetch('/emotion', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ text: text })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    displayResult(data);
                } else {
                    resultDiv.innerHTML = `<div class="result error">Error: ${data.error}</div>`;
                }
            } catch (error) {
                resultDiv.innerHTML = `<div class="result error">Network error: ${error.message}</div>`;
            }
        }
        
        function displayResult(data) {
            const resultDiv = document.getElementById('result');
            
            let html = '<div class="result">';
            html += '<h3>Emotion Analysis Results:</h3>';
            
            if (data.dominant_emotion) {
                html += `<p><strong>Dominant Emotion:</strong> ${data.dominant_emotion.toUpperCase()}</p>`;
            }
            
            html += '<div class="emotion-scores">';
            
            const emotions = ['anger', 'disgust', 'fear', 'joy', 'sadness'];
            emotions.forEach(emotion => {
                const value = data[emotion];
                const isDominant = emotion === data.dominant_emotion;
                const className = isDominant ? 'emotion-item dominant' : 'emotion-item';
                const displayValue = value !== null ? (value * 100).toFixed(1) + '%' : 'N/A';
                html += `<div class="${className}">
                    <strong>${emotion.charAt(0).toUpperCase() + emotion.slice(1)}</strong><br>
                    ${displayValue}
                </div>`;
            });
            
            html += '</div></div>';
            resultDiv.innerHTML = html;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    """Render the home page"""
    return render_template_string(HTML_TEMPLATE)

def _validate_request_data(data):
    """Validate request data and return error response if invalid."""
    if not data:
        return jsonify({
            'error': 'Invalid request format. JSON data required.',
            'status_code': 400
        }), 400

    if 'text' not in data:
        return jsonify({
            'error': 'Missing required field: text',
            'status_code': 400
        }), 400

    return None, None


def _validate_text_content(text):
    """Validate text content and return error response if invalid."""
    if not text:
        return jsonify({
            'error': 'Text field cannot be empty',
            'status_code': 400
        }), 400

    if not text.strip():
        return jsonify({
            'error': 'Text cannot contain only whitespace',
            'status_code': 400
        }), 400

    if len(text.strip()) < 1:
        return jsonify({
            'error': 'Text must contain at least one character',
            'status_code': 400
        }), 400

    if len(text) > 50000:  # Reasonable limit for text analysis
        return jsonify({
            'error': 'Text is too long. Maximum 50000 characters allowed.',
            'status_code': 400
        }), 400

    return None, None


def _handle_specific_errors(error):
    """Handle specific error types and return appropriate responses."""
    if isinstance(error, ValueError):
        return jsonify({
            'error': f'Invalid input data: {str(error)}',
            'status_code': 400
        }), 400

    if isinstance(error, ConnectionError):
        return jsonify({
            'error': 'Service temporarily unavailable. Please try again later.',
            'status_code': 503
        }), 503

    if isinstance(error, TimeoutError):
        return jsonify({
            'error': 'Request timeout. The service took too long to respond.',
            'status_code': 408
        }), 408

    return None, None


@app.route('/emotion', methods=['POST'])
def detect_emotion():
    """API endpoint for emotion detection"""
    try:
        data = request.get_json()

        # Validate request data
        error_response, status_code = _validate_request_data(data)
        if error_response:
            return error_response, status_code

        text = data['text']

        # Validate text content
        error_response, status_code = _validate_text_content(text)
        if error_response:
            return error_response, status_code

        result = emotion_predictor(text)

        # Check if emotion detection failed
        if result['dominant_emotion'] is None:
            return jsonify({
                'error': (
                    'Emotion detection failed. '
                    'The text may not contain sufficient emotional content.'
                ),
                'status_code': 422
            }), 422

        return jsonify(result)

    except (ValueError, ConnectionError, TimeoutError) as specific_error:
        error_response, status_code = _handle_specific_errors(specific_error)
        return error_response or jsonify({
            'error': 'An unexpected error occurred. Please try again later.',
            'status_code': 500
        }), status_code or 500

    except RuntimeError as runtime_error:
        # Handle runtime errors specifically
        app.logger.error('Runtime error in emotion detection: %s', str(runtime_error))
        return jsonify({
            'error': 'Service temporarily unavailable. Please try again later.',
            'status_code': 503
        }), 503

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
