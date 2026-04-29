# YoutubeLearning 🎓

A hands-on learning project for **improving AI agent results through data augmentation** from YouTube videos and web content.

## 🎯 Goal

Learn and experiment with techniques to enhance agent performance by ingesting, processing, and grounding responses with content sourced from YouTube videos and websites.

## 🧠 Core Concepts

| Concept | Description |
|---|---|
| **RAG** | Retrieval-Augmented Generation — ground agent responses with retrieved content |
| **YouTube Transcripts** | Extract and chunk video transcripts as a knowledge source |
| **Web Scraping** | Pull structured content from websites to augment agent context |
| **Embeddings** | Encode content into vector space for semantic search |
| **Reranking** | Improve retrieval quality by re-scoring candidate chunks |

## 📁 Project Structure

```
YoutubeLearning/
├── src/
│   ├── agents/          # Agent implementations
│   ├── augmentation/    # Data ingestion & augmentation pipelines
│   └── utils/           # Shared utilities (chunking, embedding, etc.)
├── notebooks/           # Jupyter notebooks for experiments
├── data/
│   ├── raw/             # Raw transcripts and scraped content
│   └── processed/       # Chunked, embedded, indexed content
├── docs/
│   ├── approach.md      # Learning roadmap and technique notes
│   └── resources.md     # Curated YouTube videos and links
├── requirements.txt
└── .gitignore
```

## 🚀 Getting Started

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# 4. Run your first notebook
jupyter notebook notebooks/
```

## 🗺️ Learning Roadmap

See [`docs/approach.md`](docs/approach.md) for the step-by-step learning plan.

See [`docs/resources.md`](docs/resources.md) for curated learning resources.
