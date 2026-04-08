# 🌍 Culturally Aware AI Marketing Agent

A modern, full-stack AI-powered application designed to generate multilingual, culturally adapted product descriptions for global markets. This system uses a simulated Agentic Retrieval-Augmented Generation (RAG) pipeline to ensure that translations are not just grammatically correct, but also culturally resonant and marketing-optimized.

## 🚀 Features
- **Agentic Pipeline**: Simulates a 5-step AI reasoning process (Input -> RAG -> Localization -> Tone Optimization -> Output).
- **Dual-Pane SaaS UI**: A beautiful, responsive interface featuring glassmorphism, rich gradients, and dark mode.
- **Multilingual Output**: Evaluate side-by-side localizations for Spanish, Japanese, French, German, and more.
- **Cultural Insights DB**: Explore the underlying vector-based rules that guide the AI's tone and syntax choices.

---

## 🧠 System Architecture & Agent Flow

The following flowchart illustrates the inner workings of the Culturally Aware Agent when a user submits a product description:

```mermaid
graph TD
    A[User Input] -->|Product Details, Tone, Regions| B(Input Processing & Intent Mapping)
    
    subgraph AI Agent Reasoning Pipeline
        B --> C{Query Vector DB for Rules}
        C -->|Retrieve Do's & Don'ts| D[Cultural Context Retrieval]
        
        D --> E[Translation & Syntactic Localization]
        E --> F[Marketing Optimization & Tone Matching]
    end
    
    F --> G[Finalizing Output]
    G --> H[Results Dashboard UI]
    
    subgraph Data Stores
        DB[(ChromaDB simulated)] -.->|Cultural Rules| C
    end
    
    classDef primary fill:#4f46e5,stroke:#312e81,stroke-width:2px,color:#fff;
    classDef secondary fill:#10b981,stroke:#047857,stroke-width:2px,color:#fff;
    classDef neutral fill:#374151,stroke:#1f2937,stroke-width:2px,color:#fff;
    
    class A,H neutral;
    class B,C,D,E,F,G primary;
    class DB secondary;
```

---

## 🛠️ Technology Stack
- **Frontend**: React.js, Tailwind CSS (Zero-dependency Single Page Application via CDN for maximum portability)
- **Backend (Optional/Simulated)**: Python, FastAPI, Pydantic
- **Design Elements**: Lucide Icons, Custom CSS keyframes, Dark Mode

## 💻 How to Run Locally

### Approach 1: Frontend Only (Zero-Install)
Since this app is decoupled for instant use:
1. Simply double-click on `frontend/index.html` in your file explorer.
2. It will open in your default browser perfectly formatted.

### Approach 2: Full-Stack (Requires Python)
If you want to trigger the remote Python APIs:
1. Open a terminal in the `backend/` directory.
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
4. Open the `frontend/index.html` in your browser. The UI will automatically detect the backend and route its Generation requests through your Python server!
