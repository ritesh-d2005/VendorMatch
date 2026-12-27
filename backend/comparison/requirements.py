
from pydantic import BaseModel, Field


class ProductRequirement(BaseModel):

    item_name: str

    quantity: int

    required_specifications: list[str] = Field(
        description="Technical specifications required by the company"
    )


class PurchaseRequirement(BaseModel):

    products: list[ProductRequirement]
