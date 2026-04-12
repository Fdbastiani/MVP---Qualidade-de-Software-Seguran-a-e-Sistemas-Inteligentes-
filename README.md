## PROJETO: Machine Learning em contexto de análise de dados de saúde para análise classificatória de risco de AVC.

Modelo treinado usando a biblioteca Scikit-Learn em Python através dos algoritmos:

- KNN 
- Árvore de Classificação
- Naive Bayes
- SVM

Notebook com as etapas do treinamento localizado nesse repositório em api/MachineLearning/notebooks
Uma cópia do dataset utilizado encontra-se localizada na raíz desse repositório (stroke-data.csv), mas também pode ser acessado através de link localizado no notebook. 

Um vídeo de apresentação da aplicação encontra-se em https://youtu.be/4IrP6pMqHiQ

## BACKEND

API RESTful com Flask (micro-framework web em Python) que:
- Carrega o modelo treinado para analisar novos dados
- Testa o modelo automaticamente verificando se atinge as métricas mínimas estabelecidas
- Caso o modelo não seja compatível com o desempenho desejado, o servidor não iniciará.
- Recebe dados informados pelos usuários através de formulario no Frontend
- Salva os dados recebidos em um banco com SQLAlchemy
- Retorna para o Frontend o resultado da classificação pelo modelo

    

Como executar 

Siga os passos abaixo: 

1. Após clonar o repositório, é necessário ir ao diretório raiz, pelo terminal, para poder executar os comandos descritos abaixo
(Por exemplo: pelo VScode, abra um novo terminal no diretório raiz).

> É fortemente indicado o uso de ambientes virtuais do tipo [virtualenv](https://virtualenv.pypa.io/en/latest/installation.html).
(Caso bash: 
Para criar o virtualenv: python -m venv .venv
Após criado, ativar: source ./.venv/Scripts/activate)

2. Instale os requerimentos (dependências/bibliotecas) listados no arquivo requirements.txt  (pip install -r requirements.txt)

3. Executar a API: python app.py   ou    flask run --host 0.0.0.0 --port 5000

## FRONTEND

Interface acessada por index.html onde:

- O usuario pode preencher os campos necessários para a análise dos dados pelo modelo treinado e carregado no backend
- Indicativo claro se os campos são obrigatórios ou não
- A aplicação certifica-se de que todos os campos necessários estão preenchidos e se as entradadas correspondem ao padrão de cada campo
- Em caso de erro no preenchimento, informa o usuário de como proceder para adequar a informação
- Comunicação com o servidor para envio dos dados e recebimento da classificação
- Informa o usuário a conclusão do modelo

  




