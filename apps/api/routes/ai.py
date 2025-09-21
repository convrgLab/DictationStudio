"""AI routes."""

import httpx
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from apps.api.db import get_db
from apps.api.schemas.ai import RefineIn, RefineOut, SummarizeIn, SummarizeOut, TranslateIn, TranslateOut, ExtractTagsIn, ExtractTagsOut, ChatIn, ChatOut
from apps.api.deps import get_api_key
from apps.api.config import settings

router = APIRouter()


async def call_ollama(prompt: str, system_prompt: str = None) -> str:
    """Call Ollama LLM API."""
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            payload = {
                "model": settings.llm_model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": settings.llm_temperature,
                    "num_predict": settings.llm_max_tokens
                }
            }
            
            if system_prompt:
                payload["system"] = system_prompt
            
            response = await client.post(f"{settings.ollama_url}/api/generate", json=payload)
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "").strip()
            
    except httpx.RequestError as e:
        raise HTTPException(status_code=503, detail={"error": {"code": "llm_unavailable", "message": f"LLM service unavailable: {str(e)}"}})
    except Exception as e:
        raise HTTPException(status_code=500, detail={"error": {"code": "llm_error", "message": f"LLM processing error: {str(e)}"}})


@router.post("/refine", response_model=RefineOut)
async def refine_text(
    refine_in: RefineIn,
    api_key: str = Depends(get_api_key)
):
    """Refine and improve text using AI."""
    if not refine_in.text.strip():
        raise HTTPException(status_code=400, detail={"error": {"code": "empty_text", "message": "Text cannot be empty"}})
    
    system_prompt = f"""You are a professional text editor. Your task is to refine and improve the provided text while maintaining its original meaning and intent.

Guidelines:
- Fix grammar and spelling errors
- Improve sentence structure and flow
- Enhance clarity and readability
- Maintain the original tone and style
- Keep the same length and structure
- Do not add new information not present in the original text

Return only the refined text without any explanations or additional commentary."""
    
    prompt = f"Please refine this text:\n\n{refine_in.text}"
    
    try:
        refined_text = await call_ollama(prompt, system_prompt)
        return RefineOut(
            text=refined_text
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail={"error": {"code": "processing_error", "message": "Failed to refine text"}})


@router.post("/summarize", response_model=SummarizeOut)
async def summarize_text(
    summarize_in: SummarizeIn,
    api_key: str = Depends(get_api_key)
):
    """Summarize text using AI."""
    if not summarize_in.text.strip():
        raise HTTPException(status_code=400, detail={"error": {"code": "empty_text", "message": "Text cannot be empty"}})
    
    target_words = summarize_in.words or 50  # Default to 50 words if not specified
    
    system_prompt = f"""You are a professional summarizer. Your task is to create a concise summary of the provided text.

Guidelines:
- Extract the main points and key information
- Maintain the original meaning and context
- Keep the summary clear and well-structured
- Aim for approximately {target_words} words
- Do not add information not present in the original text

Return only the summary without any explanations or additional commentary."""
    
    prompt = f"Please summarize this text in approximately {target_words} words:\n\n{summarize_in.text}"
    
    try:
        summary = await call_ollama(prompt, system_prompt)
        return SummarizeOut(
            summary=summary
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail={"error": {"code": "processing_error", "message": "Failed to summarize text"}})


@router.post("/translate", response_model=TranslateOut)
async def translate_text(
    translate_in: TranslateIn,
    api_key: str = Depends(get_api_key)
):
    """Translate text using AI."""
    if not translate_in.text.strip():
        raise HTTPException(status_code=400, detail={"error": {"code": "empty_text", "message": "Text cannot be empty"}})
    
    system_prompt = f"""You are a professional translator. Your task is to translate the provided text to {translate_in.to}.

Guidelines:
- Maintain the original meaning and context
- Preserve the tone and style of the original text
- Ensure natural and fluent translation
- Keep formatting and structure intact
- Do not add or omit information

Return only the translated text without any explanations or additional commentary."""
    
    prompt = f"Please translate this text to {translate_in.to}:\n\n{translate_in.text}"
    
    try:
        translated_text = await call_ollama(prompt, system_prompt)
        return TranslateOut(
            text=translated_text
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail={"error": {"code": "processing_error", "message": "Failed to translate text"}})


@router.post("/extract_tags", response_model=ExtractTagsOut)
async def extract_tags(
    extract_in: ExtractTagsIn,
    api_key: str = Depends(get_api_key)
):
    """Extract relevant tags from text using AI."""
    if not extract_in.text.strip():
        raise HTTPException(status_code=400, detail={"error": {"code": "empty_text", "message": "Text cannot be empty"}})
    
    system_prompt = f"""You are a professional content analyzer. Your task is to extract relevant tags from the provided text.

Guidelines:
- Extract 3-10 relevant tags that describe the main topics, themes, or concepts
- Use concise, descriptive keywords
- Avoid overly generic tags
- Focus on the most important and distinctive elements
- Return tags as a comma-separated list

Return only the tags without any explanations or additional commentary."""
    
    prompt = f"Please extract relevant tags from this text:\n\n{extract_in.text}"
    
    try:
        tags_response = await call_ollama(prompt, system_prompt)
        # Parse the response to extract individual tags
        tags = [tag.strip() for tag in tags_response.split(',') if tag.strip()]
        tags = tags[:10]  # Limit to 10 tags max
        
        return ExtractTagsOut(
            tags=tags
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail={"error": {"code": "processing_error", "message": "Failed to extract tags"}})


@router.post("/chat", response_model=ChatOut)
async def chat(
    chat_in: ChatIn,
    api_key: str = Depends(get_api_key)
):
    """Chat with AI assistant."""
    if not chat_in.messages or not chat_in.messages[-1].content.strip():
        raise HTTPException(status_code=400, detail={"error": {"code": "empty_message", "message": "Message cannot be empty"}})
    
    # Get the last user message
    last_message = chat_in.messages[-1].content
    
    # Build context-aware system prompt
    system_prompt = """You are a helpful AI assistant for Dictation Studio, a transcription and document management application. You help users with:

- Text editing and refinement
- Document organization
- Transcription assistance
- Content analysis
- General productivity tasks

Be helpful, accurate, and concise in your responses. If asked about features not yet implemented, acknowledge the limitation and suggest alternatives."""
    
    # Add document context if provided
    if chat_in.context and chat_in.context.doc_id:
        system_prompt += f"\n\nYou are currently helping with document ID: {chat_in.context.doc_id}"
    
    if chat_in.context and chat_in.context.selection:
        system_prompt += f"\n\nThe user has selected this text: {chat_in.context.selection}"
    
    try:
        response = await call_ollama(last_message, system_prompt)
        return ChatOut(
            reply=response,
            citations=None  # Could add document citations if needed
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail={"error": {"code": "processing_error", "message": "Failed to process chat message"}})
