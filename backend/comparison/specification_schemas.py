
from pydantic import BaseModel, Field
from typing import Literal


class SpecificationCheck(BaseModel):

    requirement: str = Field(
        description="The specification required by the company"
    )

    status: Literal["met", "not_met", "unclear"]

    vendor_evidence: str | None = Field(
        default=None,
        description="Exact evidence from the vendor quotation"
    )

    explanation: str = Field(
        description="Reason for the specification matching result"
    )


class ProductSpecificationAnalysis(BaseModel):

    item_name: str

    checks: list[SpecificationCheck]
