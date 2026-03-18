from fastapi import APIRouter,status, HTTPException
from Todo_Model import Todo 
import json

router = APIRouter(prefix="/api/v1", tags=["ToDos"])

todos = []

file = open("db.json", "r")
data = file.read()
todos = json.loads(data)
file.close()

def save_file():
    file = open("db.json", "w")
    str_data = json.dumps(todos)
    file.write(str_data)
    file.close()

@router.post("/create",status_code=status.HTTP_201_CREATED)
def createView(data:Todo):

    new_data = dict(data)
    new_data['id'] = len(todos)+1
    todos.append(new_data)
    save_file()

    return{
        "msg":"Todo Created"
    }


@router.get("/", status_code=status.HTTP_200_OK)
def getAllTodos():
    return todos


@router.get("/{id}", status_code=status.HTTP_200_OK)
def getTodoById(id:int):
    if id > len(todos) or len(todos) == 0:
        raise HTTPException(400, "Todos Out of Range")
    data = list(filter(lambda todo: todo['id'] ==id, todos))
    if not data:
        raise HTTPException(404, "Todo Not Found")
    save_file()
    return data[0]


@router.delete("/{id}", status_code=status.HTTP_200_OK)
def deleteTodoById(id:int):
    if id >len(todos) or len(todos) ==0:
        raise HTTPException(400, "Todos Out of Range")
    
    is_deleted = False
    i = 0
    while i < len(todos):
        todo = todos[i]
        if todo['id'] == id:
            is_deleted = True
            del todos[i]
            break
        i += 1
    if not is_deleted:
        raise HTTPException(404, "Todo Not Found")
    else:
        save_file()
        return{
            "message": "Todo Deleted"
        }
    

@router.put("/{id}", status_code=status.HTTP_200_OK)
def updateTodoById(id:int, data:Todo): 

    if len(todos) == 0:
        raise HTTPException(400, "Todos Out of Range")

    found = False
    for todo in todos:
        if todo['id'] == id:
            todo['title'] = data.title
            todo['desc'] = data.desc
            todo['isComplete'] = data.isComplete if data.isComplete is not None else todo['isComplete']
            found = True
            break
    if not found:
        raise HTTPException(404, "Todo Not Found")
    save_file()
    return {
        "message": "Todo Updated"
    }
    

@router.patch("/{id}", status_code=status.HTTP_200_OK)
def toggleTodoById(id:int, data:Todo): 

    if id >len(todos) or len(todos) ==0:
        raise HTTPException(400, "Todos Out of Range")
    
    is_update = False
    i = 0
    while i < len(todos):
        todo = todos[i]
        if todo['id'] == id:
            is_update = True
            todos[i]['isComplete'] = not todos[i]['isComplete']
            break
        i += 1
    if not is_update:
        raise HTTPException(404, "Todo Not Found")
    else:
        save_file()
        return{
            "message": "Todo Updated"
        }