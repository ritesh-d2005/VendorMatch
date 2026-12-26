
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from backend.extraction.schemas import VendorQuotation

load_dotenv()


# Initialize Groq LLM
llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        max_retries=2
    )


# Configure structured output
structured_llm = llm.with_structured_output(
    VendorQuotation
)


# Create extraction prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert procurement quotation analyst.

        Extract quotation information from the provided text.

        Rules:
        1. Extract only information explicitly present.
        2. Never invent missing values.
        3. Use None for missing optional fields.
        4. Extract all products and services.
        5. Preserve technical specifications.
        6. Do not calculate prices yourself.
        """
    ),
    (
        "human",
        "Extract the quotation details from this text:\n\n{text}"
    )
])


# Build LangChain chain
quotation_extraction_chain = prompt | structured_llm


def extract_quotation(text: str) -> VendorQuotation:
    return quotation_extraction_chain.invoke({
        "text": text
    })
