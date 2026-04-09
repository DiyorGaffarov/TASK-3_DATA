from fastapi import APIRouter, FastAPI
from fastapi.responses import PlainTextResponse
import math



app = FastAPI()
router = APIRouter()


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/diyorgaffarov_gmail_com",response_class=PlainTextResponse)
def find_least_common_multiple(x: str, y: str):
        if not x.isdigit() or not y.isdigit():
            return "NaN"
        x = int(x)
        y = int(y)

        return str(math.lcm(x, y))




