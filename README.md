# Emotion Detection - Flask Web Application

A Flask web application that uses IBM Watson NLP to detect emotions in text.

## Features

- Analyzes text for emotions: anger, disgust, fear, joy, sadness
- Identifies the dominant emotion
- Clean web interface using Bootstrap

## Prerequisites

- Python 3.7+
- IBM Cloud account with Natural Language Understanding service

## Setup

1. Clone the repository:
```bash
git clone https://github.com/Shambhavi-5/emotion-detector.git
cd emotion-detector
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure IBM Watson credentials:
   - Create an account on [IBM Cloud](https://cloud.ibm.com)
   - Create a Natural Language Understanding service
   - Copy `.env.example` to `.env` and add your API key:
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

5. Run the application:
```bash
python server.py
```

6. Open http://localhost:5000 in your browser

## API Endpoint

```
GET /emotionDetector?textToAnalyze=<your text>
```

Returns:
```
For the given statement, the system response is 
'anger': 0.02, 'disgust': 0.01, 'fear': 0.05, 
'joy': 0.89 and 'sadness': 0.03. The dominant emotion is joy.
```

## License

MIT License