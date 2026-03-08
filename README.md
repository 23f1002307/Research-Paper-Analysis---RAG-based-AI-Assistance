# Intelligent Research Paper Summarization and Query System



\## Overview



This project implements an AI-powered system that allows users to upload a research paper in PDF format and interact with it using natural language queries.



The system generates \*\*section-wise summaries\*\* and answers \*\*context-aware questions\*\* about the research paper. It uses a Retrieval-Augmented Generation (RAG) pipeline that combines document indexing, semantic retrieval, and large language models.



The application includes a simple and accessible user interface built with \*\*Streamlit\*\*, allowing users to upload a PDF and ask questions in a single session.



---



\## Key Features



\- Upload research papers in PDF format

\- Automatically index and process the document

\- Generate summaries of important sections such as:

&nbsp; - Methodology

&nbsp; - Results

&nbsp; - Conclusions

\- Ask questions about the research paper

\- Semantic search using vector embeddings

\- Retrieval-Augmented Generation (RAG) pipeline

\- Evaluation using:

&nbsp; - Faithfulness

&nbsp; - Answer relevance

&nbsp; - Response latency

\- Accessible interface compatible with screen readers



---



\## Technologies Used



| Component | Technology |

|----------|------------|

| User Interface | Streamlit |

| Document Indexing | LlamaIndex |

| Orchestration | LangChain |

| Embeddings | Sentence Transformers |

| Vector Database | FAISS |

| LLM | OpenAI GPT |

| Evaluation | RAGAS |



---



\## System Architecture



The system follows a Retrieval-Augmented Generation pipeline:



PDF Upload  

↓  

Document Loading (LlamaIndex)  

↓  

Semantic Chunking  

↓  

Embedding Generation  

↓  

Vector Storage (FAISS)  

↓  

Retriever  

↓  

LangChain Orchestration  

↓  

OpenAI LLM  

↓  

Answer / Summary Generation



---



\## Project Structure

research-paper-ai

│

├── app.py

├── requirements.txt

├── .env

├── README.md

│

├── data

│ └── temp\_pdf

│

├── src

│ ├── loader.py

│ ├── chunking.py

│ ├── embeddings.py

│ ├── vector\_store.py

│ ├── retrieval.py

│ ├── llm\_chain.py

│ ├── summarizer.py

│ └── evaluation.py

│

└── utils

└── helpers.py

Copy



---



\## Installation Guide



\### 1. Clone the Repository



```bash

git clone https://github.com/your-repo/research-paper-ai.git

cd research-paper-ai

&nbsp;

2\. Create a Virtual Environment (Recommended)

Bash

Copy

python -m venv venv

Activate environment

Windows:

Bash

Copy

venv\\Scripts\\activate

Mac/Linux:

Bash

Copy

source venv/bin/activate

&nbsp;

3\. Install Dependencies

Bash

Copy

pip install -r requirements.txt

&nbsp;

4\. Add OpenAI API Key

Create a .env file in the root directory.

Copy

OPENAI\_API\_KEY=your\_api\_key\_here

&nbsp;

5\. Run the Application

Bash

Copy

streamlit run app.py

The application will open in your browser.

&nbsp;

How to Use the System

Step 1 — Upload a Research Paper

Use the Upload PDF button to upload a research paper.

The system will:

1\. 

Extract text from the document

2\. 

Chunk the document

3\. 

Generate embeddings

4\. 

Build a FAISS vector database

&nbsp;

Step 2 — Ask Questions

Enter a query in the text box such as:

Examples:

Copy

What dataset was used in the experiments?

What is the main contribution of the paper?

Explain the training methodology.

The system retrieves relevant document chunks and generates an answer.

&nbsp;

Step 3 — Generate Section Summaries

Users can generate summaries of key sections:

• 

Methodology

• 

Results

• 

Conclusion

The model retrieves relevant chunks and generates a structured summary.

&nbsp;

Evaluation Metrics

The system is evaluated using three key metrics.

1\. Faithfulness

Measures whether the generated answer is supported by the retrieved context.

High faithfulness means the model avoids hallucinating information.

&nbsp;

2\. Answer Relevance

Measures how well the generated answer responds to the user's question.

&nbsp;

3\. Response Latency

Measures how long the system takes to generate a response.

Latency is calculated using execution time between query submission and response generation.

&nbsp;

Chunking Strategy Analysis

Chunking plays an important role in the RAG pipeline.

Different chunk sizes influence retrieval quality and model performance.

Example experiment:

Chunk Size

Faithfulness

Relevance

Latency

500

Medium

Medium

Fast

800

High

High

Medium

1200

Lower

Medium

Slow

Copy table

These experiments help determine the optimal chunking strategy.

&nbsp;

Accessibility Considerations

The interface is designed to be accessible:

• 

Uses simple Streamlit components

• 

Compatible with screen readers

• 

Minimal visual complexity

• 

Logical interaction flow

