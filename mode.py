from typing import List
from fastapi import FastAPI
from pydantic import BaseModel, Field

# response_model
app=FastAPI()

class student(BaseModel):
    id:int
    name:str=Field(None,title="name of the student",max_length=50)
    marks:List[int]=[]
    percent_marks:float
class percent(BaseModel):
    id:int
    name:str=Field(None,title="name of the student",max_length=50)
    percent_marks:float 

@app.post("/marks",response_model=percent)
async def get_percent(s1:student):
    s1.percent_marks=sum(s1.marks)/2
    return s1