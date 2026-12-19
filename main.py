# Assignment 2 - Question 1: Add Two Numbers
from fastapi import FastAPI

app = FastAPI()

# GET because we are only reading inputs and calculating, not saving anything
@app.get("/add")
def add(a: int, b: int):
    # a and b are typed as int, so FastAPI converts "2" -> 2 before we add
    return {"sum": a + b}