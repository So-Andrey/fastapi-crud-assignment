"""
Модуль, содержащий базовые схемы.
Module containing base schemas.
"""

import uuid
from typing import Generic, TypeVar

from pydantic import AliasGenerator, BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel
from datetime import datetime, timezone


class CreateBaseModel(BaseModel):
    """
    Контракт для создания моделей.
    Contract for model creation schemas.
    """

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID | None = None


class UpdateBaseModel(BaseModel):
    """
    Контракт обновления моделей.
    Contract for model update schemas.
    """

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID


class StatusOkSchema(BaseModel):
    """
    Схема успешного результата.
    Successful result schema.
    """

    status: str = 'ok'


class PaginationSchema(BaseModel):
    """
    Схема пагинации с помощью limit и offset.
    Pagination schema using limit and offset.
    """

    limit: int
    offset: int


T = TypeVar('T')


class PaginationResultSchema(BaseModel, Generic[T]):
    """
    Схема результата пагинации.
    Pagination result schema.
    """

    objects: list[T]
    count: int
    

class InputApiSchema(BaseModel):
    """
    Входная API схема.
    Input API schema.
    """

    model_config = ConfigDict(
        alias_generator=AliasGenerator(
            validation_alias=to_camel,
        )
    )


class OutputApiSchema(BaseModel):
    """
    Выходная API схема.
    Output API schema.
    """

    model_config = ConfigDict(
        alias_generator=AliasGenerator(
            serialization_alias=to_camel,
        )
    )

class TimestampMixin(BaseModel):
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),  # Используем timezone-aware datetime.
        # Use timezone-aware datetime.
        description="Дата и время создания / Creation datetime"
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),  # Используем timezone-aware datetime.
        # Use timezone-aware datetime.
        description="Дата и время последнего обновления / Last update datetime"
    )

    def update_timestamp(self):
        self.updated_at = datetime.now(timezone.utc)
