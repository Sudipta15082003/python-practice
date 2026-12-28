from fastapi import FastAPI

app = FastAPI()

@app.get("/ask")
def ask(question: str):
    return {"you_asked": "Hello"}
@app.get("/")
def home():
    return{"message":"My App is Working"}