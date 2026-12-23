from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class MachineInput(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        allow_inf_nan=False
    )

    product_type: Literal["L", "M", "H"]

    air_temperature: float = Field(gt=0)
    process_temperature: float = Field(gt=0)
    rotational_speed: int = Field(gt=0)
    torque: float = Field(ge=0)
    tool_wear: int = Field(ge=0)