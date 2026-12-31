#ベースイメージ
FROM python:3.12-slim

#作業ディレクトリ
WORKDIR /app


#依存関係のコピー(ホストのrequirements.txtをコンテナに配置)
COPY requirements.txt .

#パッケージの導入(キャッシュは肥大化防止のため、捨てる)
RUN pip install --no-cache-dir -r requirements.txt

#ホストのappをコンテナにコピー
COPY app ./app

CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000","--reload"]