# from the python/ folder
uv venv
.venv\Scripts\activate        # Windows
uv pip install -e .

# copy and fill in your env vars
copy .env.example .env

# run
python run.py

# run with hot reload
## make sure .venv command run
uvicorn run:app --host 0.0.0.0 --port 3000 --reload

# or (recommended) use the bundled runner
python run.py
