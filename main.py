from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from contextlib import asynccontextmanager
import model

app = FastAPI()

@asynccontextmanager
async def lifespan(app: FastAPI):
    model.load_model()
    yield

app = FastAPI(lifespan= lifespan)

class TextInput(BaseModel):
    text: str
    source_lang: str = "English"
    target_lang: str = "Vietnamese"

    @field_validator("text")
    @classmethod
    def check_valid_text(cls, v: str):
        v = v.strip()
        if not v:
            raise ValueError("Text cannot be empty")
        
        return v

@app.get("/")
def root():
    return {
        "app" : "Text translation",
        "description" : "Sends text to a language model and returns a translation.",
        "endpoint" : {
            "GET /" : "System infomation",
            "GET /health" : "System health check",
            "GET /languages" : "See supported languages",
            "POST /predict" : "Translate text"
        },
    }

@app.get("/health")
def get_health():
    return {
        "status" : "ok",
        "model_loaded" : model.model is not None
    }

@app.get("/languages")
def get_support_languages():
    return {
        "supported languages" : list(model.SUPPORTED_LANGUAGES.keys())
    }

@app.post("/predict")
def predict(input: TextInput):
    try:
        result = model.translate(input.text, input.source_lang, input.target_lang)
        return {
            "input" : input.text,
            "result" : result,
            "source_language": input.source_lang,
            "target_language": input.target_lang
        }
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model error: {str(e)}")
    