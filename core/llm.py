from core.config import llm_provider_api, llm_model, llm_provider

def get_llm():

    if llm_provider == 'google':
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=llm_model,
            api_key=llm_provider_api,
            max_output_tokens=50
        )