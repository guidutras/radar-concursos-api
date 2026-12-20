
from flask_openapi3 import APIBlueprint, Tag
from sqlalchemy import select, or_, func
from database import Session
from models import Concurso
from schemas import (
    ConcursoSchema,
    ConcursoResponseSchema,
    ConcursoIdSchema,
    ConcursoFiltroSchema,
    ConcursoListaSchema,
    ResumoSchema,
    MensagemSchema,
    ErroSchema
)

tag = Tag(
    name="Concursos",
    description="Operações de gerenciamento de concursos públicos."
)

api = APIBlueprint("concursos", __name__, abp_tags=[tag])

def serializar(concurso):
    return ConcursoResponseSchema.model_validate(
        concurso
    ).model_dump(mode="json")

@api.post(
    "/concurso",
    summary="Cadastrar concurso",
    responses={
        201: ConcursoResponseSchema,
        422: None
    }
)
def cadastrar_concurso(body: ConcursoSchema):
    """Cadastra um novo concurso público."""

    with Session() as session:
        concurso = Concurso(**body.model_dump())

        session.add(concurso)
        session.commit()

        return serializar(concurso), 201

@api.get(
    "/concursos",
    summary="Listar concursos",
    responses={200: ConcursoListaSchema}
)
def listar_concursos(query: ConcursoFiltroSchema):
    """Lista concursos e permite aplicar filtros opcionais."""

    with Session() as session:
        consulta = select(Concurso)

        if query.busca:
            termo = f"%{query.busca}%"
            consulta = consulta.where(
                or_(
                    Concurso.orgao.ilike(termo),
                    Concurso.cargo.ilike(termo)
                )
            )

        if query.status:
            consulta = consulta.where(
                Concurso.status == query.status
            )

        if query.remuneracao_minima is not None:
            consulta = consulta.where(
                Concurso.remuneracao >= query.remuneracao_minima
            )

        if query.lotacao:
            consulta = consulta.where(
                Concurso.lotacao.ilike(f"%{query.lotacao}%")
            )

        consulta = consulta.order_by(Concurso.id.desc())

        concursos = session.scalars(consulta).all()

        return {
            "concursos": [
                serializar(concurso) for concurso in concursos
            ]
        }, 200

@api.get(
    "/concurso/<int:id>",
    summary="Consultar concurso",
    responses={
        200: ConcursoResponseSchema,
        404: ErroSchema
    }
)
def consultar_concurso(path: ConcursoIdSchema):
    """Consulta os dados de um concurso pelo seu ID."""

    with Session() as session:
        concurso = session.get(Concurso, path.id)

        if concurso is None:
            return {"erro": "Concurso não encontrado."}, 404

        return serializar(concurso), 200

@api.put(
    "/concurso/<int:id>",
    summary="Atualizar concurso",
    responses={
        200: ConcursoResponseSchema,
        404: ErroSchema
    }
)
def atualizar_concurso(
    path: ConcursoIdSchema,
    body: ConcursoSchema
):
    """Atualiza os dados de um concurso existente."""

    with Session() as session:
        concurso = session.get(Concurso, path.id)

        if concurso is None:
            return {"erro": "Concurso não encontrado."}, 404

        for campo, valor in body.model_dump().items():
            setattr(concurso, campo, valor)

        session.commit()

        return serializar(concurso), 200

@api.delete(
    "/concurso/<int:id>",
    summary="Excluir concurso",
    responses={
        200: MensagemSchema,
        404: ErroSchema
    }
)
def excluir_concurso(path: ConcursoIdSchema):
    """Exclui um concurso pelo seu ID."""

    with Session() as session:
        concurso = session.get(Concurso, path.id)

        if concurso is None:
            return {"erro": "Concurso não encontrado."}, 404

        session.delete(concurso)
        session.commit()

        return {"mensagem": "Concurso excluído com sucesso."}, 200

@api.get(
    "/resumo",
    summary="Obter resumo dos concursos",
    responses={200: ResumoSchema}
)
def obter_resumo():
    """Retorna a quantidade de concursos por status."""

    with Session() as session:
        consulta = (
            select(Concurso.status, func.count(Concurso.id))
            .group_by(Concurso.status)
        )

        contagem = dict(session.execute(consulta).all())

        return {
            "total": sum(contagem.values()),
            "previstos": contagem.get("Previsto", 0),
            "inscricoes_abertas": contagem.get(
                "Inscrições abertas", 0
            ),
            "inscricoes_encerradas": contagem.get(
                "Inscrições encerradas", 0
            ),
            "finalizados": contagem.get("Finalizado", 0)
        }, 200