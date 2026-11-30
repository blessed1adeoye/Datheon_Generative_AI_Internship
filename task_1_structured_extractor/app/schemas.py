# app/schemas.py


from pydantic import BaseModel, Field, ConfigDict


class LineItem(BaseModel):
    """A single product or service on an invoice."""

    model_config = ConfigDict(extra="forbid")

    description: str = Field(
        description="Description of the product or service"
    )
    quantity: float | None = Field(
        default=None,
        description="Quantity purchased, if available"
    )
    unit_price: float | None = Field(
        default=None,
        description="Price per unit, if available"
    )
    amount: float | None = Field(
        default=None,
        description="Total amount for this line item, if available"
    )


class InvoiceData(BaseModel):
    """Validated information extracted from an invoice."""

    model_config = ConfigDict(extra="forbid")

    document_type: str = Field(default="invoice")
    invoice_number: str | None = None
    issue_date: str | None = None
    due_date: str | None = None

    vendor_name: str | None = None
    customer_name: str | None = None

    currency: str | None = None
    subtotal: float | None = None
    tax: float | None = None
    total: float | None = None

    line_items: list[LineItem] = Field(default_factory=list)

    notes: str | None = Field(
        default=None,
        description="Other relevant information found in the invoice"
    )

    missing_fields: list[str] = Field(
        default_factory=list,
        description="Important fields that were not present in the document"
    )


class WorkExperience(BaseModel):
    """A professional experience entry from a résumé."""

    model_config = ConfigDict(extra="forbid")

    job_title: str
    organization: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    responsibilities: list[str] = Field(default_factory=list)


class Education(BaseModel):
    """An education entry from a résumé."""

    model_config = ConfigDict(extra="forbid")

    qualification: str
    institution: str | None = None
    graduation_year: str | None = None


class ResumeData(BaseModel):
    """Validated information extracted from a résumé."""

    model_config = ConfigDict(extra="forbid")

    document_type: str = Field(default="resume")

    full_name: str | None = None
    email: str | None = None
    phone: str | None = None
    location: str | None = None
    professional_summary: str | None = None

    skills: list[str] = Field(default_factory=list)
    work_experience: list[WorkExperience] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)

    certifications: list[str] = Field(default_factory=list)
    missing_fields: list[str] = Field(default_factory=list)
    