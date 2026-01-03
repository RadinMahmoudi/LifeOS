Quick steps to deploy this Django app to Liara

1) Prerequisites
- Install Liara CLI: https://docs.liara.ir/cli
- Create a Liara account and an app name you want to use.
- Ensure you have a production-ready database (Liara offers managed Postgres) and note its DATABASE_URL.

2) Recommended environment variables
- SECRET_KEY (strong secret)
- DEBUG=false
- DATABASE_URL=postgres://user:pass@host:port/dbname
- ALLOWED_HOSTS=<your-app>.liara.run

3) Prepare repo (already done by this PR)
- Added `Procfile` (gunicorn), `Dockerfile`, `entrypoint.sh`, and production settings using WhiteNoise and dj-database-url.
- Added requirements: gunicorn, whitenoise, dj-database-url, psycopg2-binary.

4) Create the app on Liara & set env vars
- liara login
- liara apps create <your-app-name>
- liara env set SECRET_KEY="<your secret>" --app <your-app-name>
- liara env set DEBUG=false --app <your-app-name>
- liara env set DATABASE_URL="<your-database-url>" --app <your-app-name>
- liara env set ALLOWED_HOSTS="<your-app>.liara.run" --app <your-app-name>

5) Deploy (Docker-based)
- liara deploy --app <your-app-name>
  (Liara will build the Docker image using the provided Dockerfile)

6) Post-deploy
- The container will run `entrypoint.sh` which runs migrations and collectstatic, then starts gunicorn.
- Verify logs: `liara logs --app <your-app-name>`
- If you need to create a superuser: `liara run python manage.py createsuperuser --app <your-app-name>`

Notes & Troubleshooting
- If your app needs persistent storage for media files, configure an object storage / S3-compatible provider and set MEDIA_URL accordingly.
- If you prefer not to use Docker you can use Buildpacks if Liara supports Python buildpacks; Docker is the most deterministic path.

If you want, I can: create the Liara app and run the deploy for you (you'll need to give me Liara CLI access token or run the liara commands locally and paste the output).

Local Docker testing

- Build the image locally:
  docker build -t lifeos .

- Run the container (example):
  docker run -e SECRET_KEY="your-secret" -e DEBUG=false -e DATABASE_URL="postgres://..." -p 8000:8000 lifeos

- Visit http://localhost:8000 to verify the site runs and static files are served.

Makefile helper (available in repo):
- make docker-build
- make docker-run

Let me know whether you want me to actually run the Liara deploy step for you (I can if you grant a temporary Liara API token or run the commands locally and share the output).