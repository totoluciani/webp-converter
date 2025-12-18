from fastapi import FastAPI
import uvicorn
from router import convert_to_webp

app = FastAPI(title="webp converter - API")
          
app.include_router(convert_to_webp.router)

@app.get("/")
async def api():
    return "webp converter - Working!"

if __name__ == "__main__":
    uvicorn.run(app)
