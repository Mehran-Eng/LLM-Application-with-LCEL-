# LangChain Translation API

A FastAPI-based translation service powered by LangChain and the Groq API. This project provides a simple REST API for translating text from English to various languages using the Gemma2-9B-It model.

## Features

- 🌍 Multi-language translation support
- ⚡ Fast inference using Groq's API
- 🔗 Built with LangChain for composable AI chains
- 🚀 RESTful API using FastAPI
- 📦 LangServe integration for easy deployment

## Project Structure

- **langchain.py** - Example LangChain translation implementation
- **serve.py** - FastAPI server with LangServe routes
- **requirements.txt** - Python dependencies

## Prerequisites

- Python 3.8 or higher
- Groq API key ([Get one here](https://console.groq.com))

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd langchain
```

2. Create and activate a virtual environment:
```bash
# On Windows
python -m venv myenv
myenv\Scripts\activate

# On macOS/Linux
python -m venv myenv
source myenv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the root directory and add your Groq API key:
```
GROQ_API_KEY=your_api_key_here
```

## Usage

### Run the API Server

```bash
python serve.py
```

The API will be available at `http://localhost:8000`

**API Documentation:**
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Example Request

```bash
curl -X POST "http://localhost:8000/chain/invoke" \
  -H "Content-Type: application/json" \
  -d '{
    "language": "French",
    "text": "hello! how are you?"
  }'
```

### Run the Example Script

```bash
python langchain.py
```

## API Endpoints

- **POST `/chain/invoke`** - Translate text to a specified language
- **POST `/chain/batch`** - Batch translate multiple texts
- **POST `/chain/stream`** - Stream translation responses

## Model Details

- **Model:** Gemma2-9B-It (via Groq API)
- **Provider:** Groq

## Dependencies

See [requirements.txt](requirements.txt) for the complete list of dependencies.

## Environment Variables

- `GROQ_API_KEY` - Your Groq API key (required)

## License

This project is open source. See LICENSE file for details.

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

## Troubleshooting

### "GROQ_API_KEY not found"
- Make sure you have a `.env` file in the root directory
- Verify your API key is correctly set

### Port 8000 already in use
- Change the port in `serve.py`: `uvicorn.run(app, host="localhost", port=8001)`

## Support

For issues and questions, please open an GitHub issue or contact the maintainers.

EMAIL: mehranullahcse33@gmail.com
phone no: +923419026287
