import json
from fastapi import FastAPI, HTTPException

app = FastAPI()
FILE = "students.json"

def load():                                              # read JSON file
    with open(FILE) as f:
        return json.load(f)

def save(data):                                          # write JSON file
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def find(data, id):                                      # find student by id
    for s in data:
        if s["id"] == id:
            return s
    raise HTTPException(404, "Student not found")        # 404 error


@app.get("/students")                                    # GET all
def get_all():
    return load()

@app.get("/students/{id}")                               # GET one
def get_one(id: int):
    return find(load(), id)

@app.post("/students", status_code=201)                  # POST add
def add(student: dict):
    if not {"name", "course", "marks"} <= student.keys():
        raise HTTPException(400, "name, course and marks are required")
    data = load()
    student["id"] = max(s["id"] for s in data) + 1 if data else 1
    data.append(student)
    save(data)
    return student

@app.put("/students/{id}")                               # PUT update
def update(id: int, new: dict):
    data = load()
    s = find(data, id)
    s.update({k: v for k, v in new.items() if k != "id"})  # id cannot change
    save(data)
    return s

@app.delete("/students/{id}")                            # DELETE remove
def delete(id: int):
    data = load()
    s = find(data, id)
    data.remove(s)
    save(data)
    return {"message": f"Student {id} deleted"}

#  python -m uvicorn lab_5:app --reload
# http://127.0.0.1:8000/docs