# FlowCraft API

FlowCraft is an API for generating diagrams, infographics, and illustrations from text descriptions using AI.

## Live API

API Documentation: https://flowcraft-api-cb66lpneaq-ue.a.run.app/docs

## Prerequisites

- Python 3.9+
- Supabase account
- Replicate account
- OpenAI account
- Anthropic account

## Environment Variables

Create a `.env` file with the following variables:

```
REPLICATE_API_TOKEN=your_replicate_key
OPENAI_API_KEY=your_openai_key
SUPABASE_URL=your_supabase_url
SUPABASE_PRIVATE_KEY=your_supabase_key
ANTHROPIC_API_KEY=your_anthropic_key
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
OPENAI_MODEL_ID=gpt-4o
```

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running Locally

1. To run this, you need to navigate to the `src` directory:
```bash
cd src
```
2. Run the FastAPI server:
```bash
uvicorn main:app --reload
```

Currently, we're modifying the routes under `v2/` directory only. 


## API Endpoints

### V1 Endpoints

| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| GET | `/` | Root endpoint, returns greeting | None |
| GET | `/diagrams` | List available diagram types | None |
| POST | `/diagrams/generate` | Generate diagram from text | Body: `GenerateDiagramBody` (type, title, description, source)<br>Header: `X-OpenAI-Key` (optional) |
| POST | `/feedback` | Submit user feedback | Body: `FeedbackBody` (feedback, newFeatures, followUp, email) |
| GET | `/supabase/diagram/{diagram_id}` | Retrieve diagram by ID | Path: `diagram_id` (integer) |
| POST | `/tools/startup-costs` | Calculate startup costs | Body: `StartUpCostsBody` (startupIdea) |

### V2 Endpoints

| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| GET | `/v2/` | Verify V2 API is running | None |
| POST | `/v2/infographic` | Generate SVG infographic | Body: `InfographicRequestBody` (prompt, type)<br>Auth: Required |
| POST | `/v2/illustration` | Generate SVG illustration | Body: `IllustrationRequestBody` (prompt, type)<br>Auth: Required |

## Deployment

### Deploy to Google Cloud Run

```bash
gcloud run deploy flowcraft-api --port 8080 --source .
```

### Updating Environment Variables

1. Edit the `service.yaml` file
2. Update the name under metadata
3. Run:
```bash
gcloud run services replace service.yaml
```

## Local Development with Docker

Build and run with Docker Compose:
```bash
docker-compose up --build
```

## Architecture

FlowCraft is built with:
- FastAPI for the API framework
- OpenAI API for v1 diagram generation
- Anthropic Claude API for v2 infographics and illustrations
- Supabase for database and authentication
- Google Cloud Run for deployment

## License

MIT