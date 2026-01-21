from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    # return "Hello World"
    return {'data': {'name': 'shreenivas', 'age': '22', 'b-group': 'b+'}}

@app.get("/about")
def about():
    return {'data': {'title': 'The About Page', 'description': 'This is the description data of about page.'}}