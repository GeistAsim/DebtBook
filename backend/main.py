import os
import uvicorn
from dotenv import load_dotenv
from keep_alive import start_keep_alive

load_dotenv()

serverPort = int(os.getenv("SERVER_PORT"))
serverReload = (os.getenv("SERVER_RELOAD")).capitalize()


def main():
    uvicorn.run(
        app="app.app:app",
        host="0.0.0.0",
        port=serverPort,
        reload=serverReload
    )


if __name__ == "__main__":
    start_keep_alive()
    main()
