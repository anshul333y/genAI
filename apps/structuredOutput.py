from dotenv import load_dotenv
from initModel import llm
from pydantic import BaseModel, Field

llm = llm()

load_dotenv()

text = "Hello, My name is Anshul Yadav, Email is anshul333y@gmail.com"

res = llm.invoke(f"Please give me only name and email from this text: {text}")
print(type(res.content))


class ResponseStructure(BaseModel):
    name: str = Field(description="Complete Name")
    email: str = Field(description="Email Address")


structured_llm = llm.with_structured_output(ResponseStructure)

res = structured_llm.invoke(
    f"Please give me only name and email from this text: {text}"
)

assert isinstance(res, ResponseStructure)
print(type(res.model_dump()))


class Movies(BaseModel):
    title: str = Field(description="Movie Title")
    year: int = Field(description="Movie Released Year.")


class AllMoviews(BaseModel):
    movies: list[Movies]


movie_llm = llm.with_structured_output(AllMoviews)

res = movie_llm.invoke("Give me three Sci-Fi movie")
print(type(res))
print(res)
