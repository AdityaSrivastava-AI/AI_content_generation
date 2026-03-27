from multiprocessing import context

from fastapi import APIRouter
from app.models.content_model import ContentRequest
from app.services.supabase_service import SupabaseService
from app.services.context_service import ContextService
from app.services.prompt_service import PromptService
from app.services.generation_service import GenerationService
router = APIRouter(prefix="/content", tags=["Content"])


supabase_service = SupabaseService()
context_service = ContextService()
prompt_service = PromptService()
generation_service = GenerationService()

@router.post("/generate")
def generate_content(request: ContentRequest):

    # 1. Fetch data
    analysis_data = supabase_service.get_all_analysis_data(request.job_id)

    # 2. Build context
    context = context_service.build_context(analysis_data)

    # 3. Optimize context
    llm_context = context_service.build_llm_context(context)

    # 4. Build prompt
    final_prompt = prompt_service.build_prompt(
        request.content_type,
        llm_context,
        request
    )

    # 🔥 5. Generate content using Gemini
    output = generation_service.generate(final_prompt)

    return {
        "content": output
    }