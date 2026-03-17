from fastapi import APIRouter

router = APIRouter()

quiz = [
{
"question":"2 + 2 = ?",
"options":["2","4","6"],
"answer":"4"
},
{
"question":"Earth is a ?",
"options":["planet","star","galaxy"],
"answer":"planet"
}
]

@router.get("/quiz")
def get_quiz():
    return quiz