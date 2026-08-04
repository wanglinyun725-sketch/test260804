# test260804

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/hello-world` | Runs the hello world script and returns its message |

Response:

```json
{"message": "Hello, World!"}
```

## Scripts

`app/scripts/hello_world.py` prints the greeting and can also be run directly:

```bash
python -m app.scripts.hello_world
```
