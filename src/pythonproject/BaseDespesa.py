from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator

# Classe em Python
# Base para as categorias que vão ser de da área de Despesas
class CategoriaDespesa(str, Enum):
    alimentacao =  "alimentacao"
    transporte = "transporte"
    moradia = "moradia"
    lazer = "lazer"
    saude = "saude"
    outros = "outros"

# Modelo da despesa ao ser criada
class DespesaBase(BaseModel):
        descricao: str = Field(..., min_length=1, max_length=100)
        valor: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
        categoria: CategoriaDespesa = CategoriaDespesa.outros
        data: date = Field(default_factory=date.today)

# Funcao Create para criar a despesa
class DespesaCreate(DespesaBase):
    pass

# Funcao Update para atualizar alguma informacao da despesa
class DespesaUpdate(BaseModel):
    descricao: Optional[str] = Field(None, min_length=3, max_length=100)
    valor: Optional[Decimal] = Field(None, gt=0, max_digits=10, decimal_places=2)
    categoria: Optional[CategoriaDespesa] = None
    data: Optional[date] = None

# Funcao Read para ler uma Despesa
class DespesaRead(DespesaBase):
    id: int
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)  # permite criar a partir de objetos ORM

