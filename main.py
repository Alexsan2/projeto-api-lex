from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, TarefaDB
from schemas import Tarefa, TarefaCriar

# Cria as tabelas no banco de dados se elas não existirem
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Lex - Gestão de Tarefas")

# Função para pegar a conexão com o banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- ROTAS DA API ---

@app.get("/")
def home():
    return {"mensagem": "API Lex online e pronta para os testes!"}

# 1. ROTA PARA LISTAR (GET)
@app.get("/tarefas", response_model=list[Tarefa])
def listar_tarefas(db: Session = Depends(get_db)):
    return db.query(TarefaDB).all()

# 2. ROTA PARA CRIAR (POST)
@app.post("/tarefas", response_model=Tarefa)
def criar_tarefa(tarefa: TarefaCriar, db: Session = Depends(get_db)):
    nova_tarefa = TarefaDB(titulo=tarefa.titulo, descricao=tarefa.descricao)
    db.add(nova_tarefa)
    db.commit()
    db.refresh(nova_tarefa)
    return nova_tarefa

# 3. ROTA PARA DELETAR (DELETE)
@app.delete("/tarefas/{tarefa_id}")
def deletar_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    # Busca a tarefa no banco pelo ID
    tarefa_no_banco = db.query(TarefaDB).filter(TarefaDB.id == tarefa_id).first()
    
    # Se não encontrar, retorna erro
    if not tarefa_no_banco:
        raise HTTPException(status_code=404, detail=f"Tarefa com ID {tarefa_id} não encontrada.")

    # Se encontrar, deleta
    db.delete(tarefa_no_banco)
    db.commit()
    return {"mensagem": f"Tarefa {tarefa_id} deletada com sucesso!"}