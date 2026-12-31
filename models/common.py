from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


class AllowExtraBaseModel(BaseModel):
    model_config = ConfigDict(extra="allow")


class AllowExtraStrBaseModel(BaseModel):
    # pyrefly: ignore [bad-override-mutable-attribute]
    __pydantic_extra__: dict[str, str] = Field(init=False)

    model_config = ConfigDict(extra="allow")


class ErrorOccurred(BaseModel, validate_assignment=True):
    # don't allow the value to be below zero, if we subtract is because we already increased it otherwise it's a bug
    # thus it can't ever be below zero
    number_of_errors: int = Field(default=0, ge=0)


class FrozenModel(BaseModel):
    model_config = ConfigDict(frozen=True)


class FrozenModelWithExtra(AllowExtraBaseModel):
    model_config = ConfigDict(frozen=True, extra="allow")
