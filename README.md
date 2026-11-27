<div align="center">

<img src="assets/hero.svg" width="100%" alt="Wasif Sohail: Tech Lead, Speech and Agentic AI, DevOps Architect. I build voice agents, the speech models behind them and the infrastructure they run on." />

<p>
  <a href="mailto:wasifsohail66@gmail.com"><img src="assets/btn-email.svg" height="40" alt="Email" /></a>
  <a href="https://linkedin.com/in/wasifsohail"><img src="assets/btn-linkedin.svg" height="40" alt="LinkedIn" /></a>
  <a href="https://wasifsohail.vercel.app"><img src="assets/btn-portfolio.svg" height="40" alt="Portfolio" /></a>
  <a href="https://zeeroai.tech"><img src="assets/btn-zeero.svg" height="40" alt="ZEERO AI" /></a>
</p>
<p>
  <a href="#pipeline"><img src="assets/nav-pipeline.svg" height="40" alt="Jump to pipeline" /></a>
  <a href="#projects"><img src="assets/nav-projects.svg" height="40" alt="Jump to projects" /></a>
  <a href="#stack"><img src="assets/nav-stack.svg" height="40" alt="Jump to stack" /></a>
  <a href="#github-activity"><img src="assets/nav-activity.svg" height="40" alt="Jump to GitHub activity" /></a>
</p>

</div>

## About

I'm a tech lead based in Rawalpindi, working across speech AI, agentic systems and cloud infrastructure. I don't just build AI models. I build AI systems that work in production.

| Role | Organisation |
|---|---|
| Co-Founder | [ZEERO AI](https://zeeroai.tech) |
| Tech Lead | CallRolin |
| AI/ML Engineer | Devrolin |

**Education:** BS Artificial Intelligence, CGPA 3.95 / 4.0

<img src="assets/highlights.svg" width="100%" alt="79.7% mAP@0.5 on weapon detection, 3.95 CGPA out of 4.0, text-to-speech in 2 languages, 8 featured projects" />

<details>
<summary><b>Read me as code</b>: <code>whoami.py</code></summary>

```python
class WasifSohail:
    location  = "Rawalpindi, Pakistan"
    roles     = ["Tech Lead", "DevOps Architect", "Agentic AI Engineer"]
    companies = ["Co-Founder @ ZEERO AI", "Tech Lead @ CallRolin", "AI/ML Engineer @ Devrolin"]

    expertise = {
        "agentic_ai": ["LangChain", "LangGraph", "CrewAI", "AutoGen", "Multi-Agent Systems"],
        "llm_rag":    ["GPT-4o", "Gemini 1.5", "LLaMA", "RAG Pipelines", "Vector DBs"],
        "voice_ai":   ["Voice Agents", "Urdu and Arabic TTS", "Speech Recognition"],
        "cv_nlp":     ["YOLOv8", "MediaPipe", "OpenCV", "Transformers", "BERT", "HuggingFace"],
        "fullstack":  ["Next.js", "FastAPI", "Django", "TypeScript", "Python", "React"],
        "devops":     ["AWS", "GCP", "Docker", "Kubernetes", "GitHub Actions", "CI/CD"],
        "data_ai":    ["Pandas", "Auto-Visualization", "NL-to-SQL"],
    }

    contact  = "wasifsohail66@gmail.com"
    fun_fact = "I automate things so I can focus on harder problems"
```

</details>

<div align="center"><br /><img src="assets/divider.svg" width="100%" alt="" /></div>

## Pipeline

How the pieces of my work fit together in a voice AI system.

```mermaid
flowchart LR
    IN([Caller speaks]) --> STT[Speech-to-text]
    STT --> AG{Agent}
    AG <--> RAG[(RAG and vector DB)]
    AG <--> LLM[LLM]
    AG --> TTS[Urdu and Arabic TTS]
    TTS --> OUT([Caller hears a reply])
    subgraph Platform[Runs on Docker, Kubernetes, AWS and GCP with CI/CD]
        STT
        AG
        RAG
        LLM
        TTS
    end
    classDef edge fill:#2F81F7,stroke:#9CCBFF,stroke-width:2px,color:#FFFFFF
    classDef core fill:#0A101D,stroke:#2F81F7,stroke-width:2px,color:#F2F7FF
    class IN,OUT edge
    class STT,AG,RAG,LLM,TTS core
    style Platform fill:none,stroke:#2F81F7,stroke-width:2px,stroke-dasharray:6 4,color:#2F81F7
    linkStyle default stroke:#2F81F7,stroke-width:2px
```

## Projects

Open a project for details.

### Voice and speech

<details open>
<summary><b>Voice Agent</b> at Devrolin</summary>
<br />

A production-grade AI voice calling agent that handles real-time conversations, intent detection and agentic decision-making for enterprise clients.

</details>

<details>
<summary><b>CallRolin</b>: Urdu and Arabic speech</summary>
<br />

- Urdu and Arabic text-to-speech (V2) engines
- Speech-to-text models
- A localized LLM running locally

**In progress:** CallRolin V2.

</details>

### Agents and AI products

<details>
<summary><b>ZEERO AI</b>: multi-agent system for 3D real-time lectures</summary>
<br />

A multi-agent system that orchestrates AI agents for interactive, immersive 3D lectures.

[Visit zeeroai.tech](https://zeeroai.tech)

</details>

<details>
<summary><b>memoryOS</b>: contextual memory for AI tools</summary>
<br />

An open-source browser extension for contextual memory management.

</details>

<details>
<summary><b>MarketAI</b>: AI marketing platform</summary>
<br />

LLM-powered marketing automation: content for blogs, ads and emails, campaign management, audience segmentation and competitor analysis.

```mermaid
flowchart LR
    A([Campaign brief]) --> B[Next.js dashboard]
    B --> C[FastAPI services]
    C --> D[Llama 3.1 on Groq]
    C --> E[(Supabase)]
    D --> F([Blogs, ads, emails and outreach])
    classDef edge fill:#2F81F7,stroke:#9CCBFF,stroke-width:2px,color:#FFFFFF
    classDef core fill:#0A101D,stroke:#2F81F7,stroke-width:2px,color:#F2F7FF
    class A,F edge
    class B,C,D,E core
    linkStyle default stroke:#2F81F7,stroke-width:2px
```

**Stack:** `Next.js` `FastAPI` `Groq (Llama 3.1)` `Supabase`

[Live site](https://ai-marketting.vercel.app/) | [Code](https://github.com/WasifSohail5/MarketAI)

</details>

<details>
<summary><b>DataFlow AI</b>: ask your dataset questions</summary>
<br />

Upload a dataset, get AI-generated visualisations, ask questions in natural language, and run correlation analysis and outlier detection.

```mermaid
flowchart LR
    A([Dataset upload]) --> B[Next.js app]
    B --> C[FastAPI backend]
    C --> D[LLM chatbot]
    C --> E[Report generator]
    D --> F([Answers])
    E --> G([Charts and reports])
    classDef edge fill:#2F81F7,stroke:#9CCBFF,stroke-width:2px,color:#FFFFFF
    classDef core fill:#0A101D,stroke:#2F81F7,stroke-width:2px,color:#F2F7FF
    class A,F,G edge
    class B,C,D,E core
    linkStyle default stroke:#2F81F7,stroke-width:2px
```

**Stack:** `Next.js` `FastAPI` `Python` `LLM API`

[Demo video](https://drive.google.com/file/d/1V-xpuKjwUmFVJF5T7AZ0YfIrS4IuLRXy/view?usp=sharing) | [Code](https://github.com/WasifSohail5/DataFlow-AI)

</details>

### Computer vision

<details>
<summary><b>Weapon Detection</b>: YOLOv8 with ONNX export</summary>
<br />

Real-time weapon detection for images, video and webcam, extending the research paper [Comprehensive Study on Weapon Detection](https://arxiv.org/pdf/2410.19862). ONNX export prepares the model for edge devices in smart surveillance.

| Precision | Recall | mAP@0.5 |
|---|---|---|
| 76.6% | 82.0% | 79.7% |

```mermaid
flowchart LR
    A([Image, video or webcam]) --> B[YOLOv8]
    B --> C([Detections])
    B --> D[ONNX export]
    D --> E([Edge deployment])
    classDef edge fill:#2F81F7,stroke:#9CCBFF,stroke-width:2px,color:#FFFFFF
    classDef core fill:#0A101D,stroke:#2F81F7,stroke-width:2px,color:#F2F7FF
    class A,C,E edge
    class B,D core
    linkStyle default stroke:#2F81F7,stroke-width:2px
```

**Stack:** `YOLOv8` `PyTorch` `ONNX` `FastAPI` `Next.js`

[Code](https://github.com/WasifSohail5/Weapon-Detection-System)

</details>

### Cloud and infrastructure

<details>
<summary><b>PrismX Extension Host</b>: extension hosting on AWS</summary>
<br />

AWS-deployed hosting infrastructure for a browser extension: cloud deployment, multi-cloud infrastructure management and a production hosting pipeline.

</details>

### More public code

- [Jarvis](https://github.com/WasifSohail5/Jarvis): a voice assistant that uses Llama 3.3 through Azure

<div align="center"><br /><img src="assets/divider.svg" width="100%" alt="" /></div>

## Stack

<img src="assets/stack.svg" width="100%" alt="Stack by layer: product, agents, models, speech, data and platform" />

<details>
<summary><b>Full stack as text</b></summary>
<br />

| Area | Tools |
|---|---|
| Agentic AI | LangChain, LangGraph, CrewAI, AutoGen, n8n, multi-agent systems |
| LLMs and RAG | GPT-4o, Gemini 1.5, LLaMA, RAG pipelines, hybrid search, Pinecone, ChromaDB |
| Voice and speech | Voice agents, Urdu and Arabic TTS, speech recognition, Azure OpenAI |
| Computer vision | YOLOv8, OpenCV, MediaPipe, CNNs, ONNX |
| NLP | Transformers, BERT, HuggingFace, NER, classification |
| Healthcare AI | Disease prediction, patient clustering, medical imaging |
| Data AI | NL-to-insight, NL-to-SQL, auto-visualisation, predictive analytics, Pandas |
| Languages | Python, TypeScript, JavaScript, SQL |
| Frameworks | PyTorch, TensorFlow, Next.js, React, FastAPI, Django |
| Cloud | AWS (Lambda, EKS), GCP, Azure, DigitalOcean |
| DevOps | Docker, Compose, Kubernetes, GitHub Actions, Jenkins, ArgoCD |
| Observability | Logging, metrics, alerting, tracing, performance monitoring |
| Databases | PostgreSQL, MongoDB, Pinecone, ChromaDB |

</details>

## Now building

- Voice Agent system at Devrolin for production AI calling
- ZEERO AI, a multi-agent system for 3D real-time lectures
- CallRolin V2: Urdu and Arabic TTS, STT and local LLMs
- AWS DevOps infrastructure for the PrismX Extension Host
- Advanced RAG with hybrid search and context compression

## GitHub activity

<a href="https://github.com/WasifSohail5">
  <img src="assets/github-stats.svg" width="100%" alt="GitHub activity for the past 12 months: contributions, streaks, repositories, commits, pull requests, issues, stars, followers, languages and most starred repositories" />
</a>

<sub>A GitHub Action in this repository redraws this card every day.</sub>

## Connect

<a href="mailto:wasifsohail66@gmail.com">
  <img src="assets/footer.svg" width="100%" alt="Open to freelance AI, voice AI, research, DevOps consulting and open source. Email wasifsohail66@gmail.com" />
</a>
