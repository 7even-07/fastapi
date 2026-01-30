from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
from datetime import datetime
import uvicorn


app = FastAPI()

@app.get("/")
def index(limit, published: bool, third_para: Optional[str] = None):
    # return "Hello World"
    if published != True:
        return {'data': {'name': 'shreenivas', 'age': '22', 'b-group': 'b+'}}
    return {'data': f"The limit of the query is {limit} and publish value is {published} and third parameter is {third_para}"}

@app.get("/blogs/{id}")
def blog_item(id):
    return {'data': f'The blog id is : {id}'}

@app.get("/about")
def about():
    return {'data': {'title': 'The About Page', 'description': 'This is the description data of about page.'}}


# Post
class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]
    date: datetime

@app.post("/blog")
def create_blog(blog: Blog):
    return {"data": f"The name of the blog is {blog.title}, body is {blog.body} and its created on {blog.date}"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9000)