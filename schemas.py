from pydantic import BaseModel

class TarefaBase(BaseModel):
    titulo: str
    descricao: str

class TarefaCriar(TarefaBase):
    pass

class Tarefa(TarefaBase):
    id: int
    concluida: bool

    class Config:
        from_attributes = True