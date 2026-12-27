# Crochet Pattern API

## Setup

Create and activate a virtual environment:

```bash
python3.12 -m venv venv
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Start the Flask application after setting up the environment variables and database:

```bash
flask --app crochet_pattern_api:create_app run
```

## Environment variables

Copy `.env.example` to `.env` if `.env` does not already exist:

```bash
cp .env.example .env
```

Open `.env` and fill in the required values. The `.env` file is ignored by Git to keep private information secure. The `.env.example` file is committed so other developers know which environment variables are needed.

## Migrations

After setting up the virtual environment and environment variables, initialize migrations if the migrations folder does not already exist:

```bash
flask --app crochet_pattern_api:create_app db init
```

When database models are added or changed, create a migration:

```bash
flask --app crochet_pattern_api:create_app db migrate -m "Update database models"
```

Apply existing migrations to set up or update the database:

```bash
flask --app crochet_pattern_api:create_app db upgrade
```
