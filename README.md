# Create a Virtual env
`
    py -3 -m venv <name>
`

### Activate venv in terminal
`
    venv\Scripts\activate.bat
`

### install fastapi
`
    pip install "fastapi[standard]"
`

### Upgrade Pip
`
    python.exe -m pip install --upgrade pip
`

### Install the libraries:
`
    pip install -r requiremnts.txt
`

### Run the FastAPI Server:
- option1:
`
    fastapi dev main.py
`
- option2:
`
    uvicorn main:app --reload
`

### install the psycopg2
`
    pip install psycopg2
`

### install sqlalchemy
`
    pip install sqlalchemy
`

### install passlib
`
    pip install "passlib[bcrypt]"
`

### install python-jose

`
pip install python-jose[cryptography]
`
### install alembic
`
    pip install alembic
`