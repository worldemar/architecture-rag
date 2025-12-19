docker compose up --detach --build qdrant
docker compose run --build --rm main
docker compose down
