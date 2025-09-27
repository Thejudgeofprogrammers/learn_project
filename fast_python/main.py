import fastapi
import os

app = fastapi.FastAPI()

@app.get("/")
def main():
    return {"message": "Hello world"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(port=os.getenv("PORT"), host=os.getenv("HOST"))
