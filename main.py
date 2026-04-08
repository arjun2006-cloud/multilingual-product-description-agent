from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import GenerateRequest, GenerateResponse, TargetOutput
import asyncio

app = FastAPI(title="Culturally Aware AI Marketing Agent API")

# Configure CORS so the frontend SPA can hit the endpoint
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

MOCK_DATABASE = {
    "Spanish (Spain)": TargetOutput(
        description="Sumérgete en un sonido inigualable. Diseñados con una estética premium y un perfil de audio refinado, ofrecen una experiencia íntima. La cancelación activa de ruido te permite desconectarte y encontrar tu paz, mientras que los materiales de alta calidad aseguran de que luzcan también como suenan.",
        notes="Adoptó un tono elegante y sofisticado ('estética premium', 'experiencia íntima'). En España, los compradores de productos de lujo valoran la calidad del material y la sensación exclusiva del diseño.",
        strategy="Posicionamiento de gama alta. Concentrarse en canales de estilo de vida de lujo.",
        keywords=["Auriculares Premium", "Sonido Exclusivo", "Cancelación de Ruido"]
    ),
    "Japanese": TargetOutput(
        description="妥協のない音質と静寂を体感してください。精密なエンジニアリングによるノイズキャンセリング機能が、深い集中と調和の空間を生み出します。日常に溶け込むミニマルなデザインは、洗練されたプロフェッショナルなあなたに最適です。",
        notes="Emphasized precision, harmony, and minimalism. Used keigo (polite language appropriate for high-value products). Addressed the desire for personal space/concentration which is highly valued in dense urban Japanese environments.",
        strategy="Focus on precision engineering, harmony with daily life, and the 'bubble of silence' for commutes.",
        keywords=["精密 (Precision)", "ノイズキャンセリング (Noise Canceling)", "没入感 (Immersion)"]
    ),
    "French": TargetOutput(
        description="Plongez dans un son inégalé. Conçus avec une esthétique premium et un profil audio raffiné. L'annulation active du bruit vous permet de vous déconnecter en toute tranquillité.",
        notes="Uses a refined and slightly poetic tone appropriate for French luxury markets.",
        strategy="Highlight emotion and sophisticated lifestyle integrations.",
        keywords=["Son Premium", "Anti-bruit", "Luxe"]
    ),
    "German": TargetOutput(
        description="Erleben Sie beispiellosen Klang. Entwickelt mit Premium-Ästhetik und einem raffinierten Audioprofil für ein intimes Erlebnis. Die aktive Geräuschunterdrückung ermöglicht es Ihnen, abzuschalten.",
        notes="Focuses strongly on engineering and the practical benefits of the technology, as German consumers favor data and reliability.",
        strategy="Highlight technical specifications and premium build quality.",
        keywords=["Premium Audio", "Geräuschunterdrückung", "Präzision"]
    )
}

def get_fallback_mock(language: str) -> TargetOutput:
    return TargetOutput(
        description=f"[{language}] Premium wireless headphones with active noise cancellation and long battery life.",
        notes=f"Applied {language} cultural heuristics based on vector database.",
        strategy="Focus on global luxury appeal adapted locally.",
        keywords=["Headphones", "Premium", language]
    )

@app.post("/generate-description", response_model=GenerateResponse)
async def generate_description(request: GenerateRequest):
    """
    Simulates the 5-stage AI Agent pipeline.
    In real production, this would coordinate LangChain / OpenAI API calls.
    """
    # Simulate processing time for agentic thoughts and RAG processing
    # We use asyncio.sleep here though in reality the frontend might just want it instantly 
    # since it does its own step-by-step animation. 
    # Wait, 1 second delay is fine to simulate a quick network hop.
    await asyncio.sleep(1)
    
    results = {}
    for lang in request.languages:
        if lang in MOCK_DATABASE:
            results[lang] = MOCK_DATABASE[lang]
        else:
            results[lang] = get_fallback_mock(lang)
            
    return GenerateResponse(results=results)

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Culturally Aware API is running"}
