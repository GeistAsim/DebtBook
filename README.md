# DebtBook
DebtBook is an open source personal account book that record the persons debt or debtors.

## Project Structure
```
DebtBook
├── backend
│   ├── app
│   │   ├── app.py
│   │   ├── auth.py
│   │   ├── database
│   │   │   ├── crud.py
│   │   │   ├── db.py
│   │   │   ├── __init__.py
│   │   │   └── tables.py
│   │   ├── get.py
│   │   ├── __init__.py
│   │   ├── model
│   │   │   ├── __init__.py
│   │   │   └── model.py
│   │   ├── post.py
│   │   ├── put.py
│   │   ├── schema
│   │   │   ├── __init__.py
│   │   │   └── schema.py
│   │   └── user.py
│   ├── main.py
│   └── requirements.txt
└── frontend
    ├── index.html
    ├── package.json
    ├── package-lock.json
    ├── public
    │   ├── favicon.svg
    │   └── icons.svg
    ├── README.md
    ├── src
    │   ├── App.css
    │   ├── App.jsx
    │   ├── assets
    │   │   ├── hero.png
    │   │   ├── react.svg
    │   │   └── vite.svg
    │   ├── index.css
    │   └── main.jsx
    └── vite.config.js
```

## Get source code
```
git clone https://github.com/GeistAsim/DebtBook.git
cd DebtBook/
```

## Prerequisites
#### Tools needed
- Python
- Node.js
- SQL DataBase
- Docker (Optional)

#### Envirnment variable
.env file in both backend & frontend folders

### backend .env
```
# Authentication Secrets
SECRET_KEY=
ALGORITHM=
ACCESS_TOKEN_EXPIRE_MINUTES=

# Server Configurations
SERVER_PORT=8000
SERVER_HOST=0.0.0.0
SERVER_RELOAD=True

DATABASE_URL="sqlite:///test.db"

# frontend server connection
self_connect=http://localhost:5173
local_connect=
global_connect=
```

### frontend .env
```
VITE_API=
```

## Running
### Server
```
cd backend/
python -m venv venv
source venv/bin/activate       # Linux
.\venv\Scripts\Activate.ps1    # Windows PowerShell 7
python main.py
```

### Server with Docker
```
cd backend/
docker-compose build --no-cache
docker-compose up -d
```

### UI/UX
```
cd frontend/
npm i
npm run dev
```

### License
License added soon....
