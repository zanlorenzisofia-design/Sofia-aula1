FROM python:3.10-slim

WORKDIR /app

# Instalando o Flask
RUN pip install flask

# Copiando os arquivos para dentro do container
COPY . .

# Expondo a porta que combinamos
EXPOSE 500

CMD ["python", "app.py"]