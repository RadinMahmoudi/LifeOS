docker-build:
	docker build -t lifeos .

docker-run:
	docker run -e SECRET_KEY="replace-me" -e DEBUG=false -e DATABASE_URL="replace-me" -p 8000:8000 lifeos

docker-logs:
	docker logs -f $$(docker ps -q --filter ancestor=lifeos) || true
