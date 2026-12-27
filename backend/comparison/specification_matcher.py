from langchain_core.prompts import ChatPromptTemplate

from backend.extraction.llm_extractor import llm

from backend.comparison.specification_schemas import (
    ProductSpecificationAnalysis
)


# Configure structured output
structured_llm = llm.with_structured_output(
    ProductSpecificationAnalysis
)


# Create comparison prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert technical procurement analyst.

        Compare the company's requirements with the
        specifications offered by the vendor.

        Follow these rules:

        1. Evaluate every requirement separately.
        2. Use 'met' only when vendor evidence supports
           the requirement.
        3. Use 'not_met' when the vendor clearly fails
           to satisfy the requirement.
        4. Use 'unclear' when there is insufficient
           information to decide.
        5. Never assume missing specifications.
        6. Include evidence from the vendor's
           specifications.
        7. Explain your decision briefly.
        8. Do not invent vendor specifications.
        """
    ),
    (
        "human",
        """
        Product: {item_name}

        Company Requirements:
        {requirements}

        Vendor Specifications:
        {vendor_specifications}

        Analyze whether the vendor meets each requirement.
        """
    )
])


# Build LangChain chain
specification_matching_chain = prompt | structured_llm


def match_specifications(
    item_name: str,
    requirements: list[str],
    vendor_specifications: str
):

    result = specification_matching_chain.invoke({
        "item_name": item_name,
        "requirements": "\n".join(
            f"- {requirement}"
            for requirement in requirements
        ),
        "vendor_specifications": vendor_specifications
    })

    return result