from fastapi import FastAPI , Response
from constants import SUPPORTED_REGIONS

app = FastAPI()


@app.get("/api/player/search?name={name}")
async def search_player(name : str) -> Response:
    ...

@app.get("/api/player")
async def get_player(uid : int , region : SUPPORTED_REGIONS ) -> Response:
    ...    

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app" , port=8000 , host="0.0.0.0")
