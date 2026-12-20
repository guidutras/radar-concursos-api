from datetime import date
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict, model_validator

class ConcursoSchema(BaseModel):
    orgao: str = Field(min_length=1, max_length=150)
    cargo: str = Field(min_length=1, max_length=150)
    remuneracao: Decimal | None = Field(
        default=None, ge=0, max_digits=12, decimal_places=2
    )
    lotacao: str | None = Field(default=None, max_length=150)
    vagas: int | None = Field(default=None, ge=0)

    status: Literal[
        "Previsto",
        "Inscrições abertas",
        "Inscrições encerradas",
        "Finalizado"
    ] = "Previsto"

    inicio_inscricoes: date | None = None
    fim_inscricoes: date | None = None
    data_prova: date | None = None
    link_edital: str | None = Field(default=None, max_length=500)

    @model_validator(mode="after")
    def validar_datas(self):
        if self.inicio_inscricoes and self.fim_inscricoes:
            if self.fim_inscricoes < self.inicio_inscricoes:
                raise ValueError(
                    "O fim das inscrições não pode ser anterior ao início."
                )
        return self

class ConcursoResponseSchema(ConcursoSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int

class ConcursoIdSchema(BaseModel):
    id: int = Field(gt=0)

class ConcursoFiltroSchema(BaseModel):
    busca: str | None = None
    status: str | None = None
    remuneracao_minima: Decimal | None = Field(default=None, ge=0)
    lotacao: str | None = None

class ConcursoListaSchema(BaseModel):
    concursos: list[ConcursoResponseSchema]

class ResumoSchema(BaseModel):
    total: int
    previstos: int
    inscricoes_abertas: int
    inscricoes_encerradas: int
    finalizados: int

class MensagemSchema(BaseModel):
    mensagem: str

class ErroSchema(BaseModel):
    erro: str
