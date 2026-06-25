from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/repeat")
def repeat_string(the_string: str, count: int = Query(ge=0)) -> str:
    """Repeat the_string count times.

    Example: GET /repeat?the_string=ha&count=3 -> "hahaha"
    """
    print("GET /repeat called")
    return the_string * count


@app.get("/repeat/half")
def repeat_string_half(the_string: str, count: int = Query(ge=0)) -> str:
    """Repeat the_string count // 2 times.

    Example: GET /repeat/half?the_string=ha&count=5 -> "haha"
    """
    print("GET /repeat/half called")
    return the_string * (count // 2)


@app.get("/repeat/third")
def repeat_string_third(the_string: str, count: int = Query(ge=0)) -> str:
    """Repeat the_string count // 3 times.

    Example: GET /repeat/third?the_string=ha&count=7 -> "haha"
    """
    print("GET /repeat/third called")
    return the_string * (count // 3)
