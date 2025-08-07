# Romeo and Juliet Example in Container

This directory contains everything you need to run the Romeo and Juliet extraction example in a containerized environment.

## Quick Start Options

### Option 1: Using Ollama (Local Models - No API Key Required)

This runs everything locally using Ollama with a small language model.

```bash
# Create output directory
mkdir -p output

# Start Ollama and run the example
docker-compose -f docker-compose.romeo.yml --profile ollama up --build

# The first time, you'll need to pull the model (in another terminal):
docker-compose -f docker-compose.romeo.yml exec ollama ollama pull gemma2:2b
```

### Option 2: Using Gemini API (Cloud Models - Requires API Key)

This uses Google's Gemini API (requires an API key).

```bash
# Set your Google API key
export GOOGLE_API_KEY="your-api-key-here"

# Create output directory
mkdir -p output

# Run the example
docker-compose -f docker-compose.romeo.yml --profile gemini up --build
```

### Option 3: Simple Docker Run

You can also run the example directly with Docker:

```bash
# With Gemini API
docker build -f Dockerfile.romeo -t romeo-juliet-example .
docker run -e GOOGLE_API_KEY="your-api-key" -v $(pwd)/output:/app/output romeo-juliet-example

# With Ollama (requires Ollama running separately)
docker run -e USE_OLLAMA=true -e OLLAMA_HOST=http://host.docker.internal:11434 -v $(pwd)/output:/app/output romeo-juliet-example
```

## What the Example Does

The script will:

1. **Extract entities** from a Romeo and Juliet text sample including:
   - Characters (ROMEO, JULIET)
   - Emotions ("But soft!", "O Romeo, Romeo!")  
   - Relationships ("Juliet is the sun")

2. **Save results** to:
   - `output/romeo_juliet_extractions.jsonl` - Structured data
   - `output/romeo_juliet_visualization.html` - Interactive visualization

3. **Display results** in the terminal showing:
   - Number of extracted entities
   - Each entity with its class, text, and attributes

## Getting a Gemini API Key

If you want to use the Gemini API:

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Click "Get API key" 
3. Create a new API key
4. Set it as an environment variable: `export GOOGLE_API_KEY="your-key"`

## Troubleshooting

- **Ollama connection issues**: Make sure Ollama service is healthy before running the example
- **API key errors**: Ensure `GOOGLE_API_KEY` is set correctly
- **Permission issues**: Make sure the `output` directory is writable
- **Model not found**: For Ollama, run `docker-compose exec ollama ollama pull gemma2:2b`

## Clean Up

```bash
# Stop and remove containers
docker-compose -f docker-compose.romeo.yml down

# Remove volumes (optional)
docker-compose -f docker-compose.romeo.yml down -v

# Remove images (optional)
docker rmi romeo-juliet-example
```
