
from pydantic import BaseModel, Field
from typing import Optional


class QuotationItem(BaseModel):
    item_name: str = Field(
        description="Name of the product or service"
    )

    quantity: float = Field(
        description="Quantity requested or quoted"
    )

    unit_price: float = Field(
        description="Price per unit before taxes"
    )

    total_price: Optional[float] = Field(
        default=None,
        description="Total price for this item before taxes"
    )

    specifications: Optional[str] = Field(
        default=None,
        description="Technical specifications of the item"
    )


class VendorQuotation(BaseModel):
    vendor_name: str = Field(
        description="Name of the vendor or supplier"
    )

    items: list[QuotationItem] = Field(
        description="List of products or services quoted"
    )

    tax_percentage: Optional[float] = Field(
        default=None,
        description="Applicable tax percentage"
    )

    delivery_days: Optional[int] = Field(
        default=None,
        description="Number of days required for delivery"
    )

    payment_terms: Optional[str] = Field(
        default=None,
        description="Payment conditions mentioned by the vendor"
    )

    additional_charges: Optional[float] = Field(
    default=None,
    description="Total amount of additional charges such as shipping or installation, as a numeric value"
)
