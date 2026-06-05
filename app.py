from fastapi import (
    FastAPI,
    File,
    UploadFile,
    Form,
    Request
)

from fastapi.responses import (
    HTMLResponse
)

from fastapi.templating import (
    Jinja2Templates
)

from fastapi.staticfiles import (
    StaticFiles
)

from model_utils import (
    predict_disease
)

from rag_utils import (
    get_answer
)

from query_mapper import (
    map_query
)

from prompt_template import (
    prompt_template
)

from history import (
    save_chat_history
)

app = FastAPI()

templates = Jinja2Templates(
    directory="templates"
)

app.mount(
    "/static",
    StaticFiles(
        directory="static"
    ),
    name="static"
)


@app.get(
    "/",
    response_class=
    HTMLResponse
)
async def home(
    request: Request
):
    return (
        templates
        .TemplateResponse(
            request=request,
            name="index.html"
        )
    )


@app.post("/predict")
async def predict(
    file: UploadFile = File(None),
    disease: str = Form(None),
    question: str = Form(...)
):

    confidence = None

    if file:

        contents = (
            await file.read()
        )

        predicted_disease, confidence = (
            predict_disease(
                contents
            )
        )

    else:

        if disease is None:
            return {
                "error":
                "Please upload image first."
            }

        predicted_disease = disease

    question = map_query(
        predicted_disease,
        question
    )

    answer = get_answer(
        predicted_disease,
        question,
        prompt_template
    )

    save_chat_history(
        predicted_disease,
        question,
        answer
    )

    return {
        "predicted_disease":
        predicted_disease,

        "confidence":
        confidence,

        "question":
        question,

        "answer":
        answer
    }
