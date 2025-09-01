# Usar uma imagem oficial do Python
FROM python:3.11-slim

# Definir o diretório de trabalho no container
WORKDIR /app

# Copiar o arquivo de dependências
COPY requirements.txt .

# Instalar as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copiar o restante do código da aplicação
COPY ./app /app/

# Expor a porta que o Uvicorn irá rodar
EXPOSE 8000

# Comando para rodar a aplicação
# O host 0.0.0.0 permite que o container seja acessível de fora
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]