# import os
# import json
# import numpy as np
# import tensorflow as tf
# from datetime import datetime
# from fastapi import FastAPI, File, UploadFile, Form
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing import image
# from history import save_chat_history
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_chroma import Chroma
# from langchain_groq import ChatGroq
# from langchain_core.prompts import PromptTemplate


# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates
# from fastapi.staticfiles import StaticFiles
# from fastapi import Request
# # ==========================================
# # FastAPI App
# # ==========================================
# app = FastAPI()

# templates = Jinja2Templates(directory="templates")

# app.mount(
#     "/static",
#     StaticFiles(directory="static"),
#     name="static"
# )

# # ==========================================
# # Load DL Model
# # ==========================================
# model = load_model(
#     "skin_model_65acc.keras",
#     compile=False
# )

# print("CNN model loaded!")

# # ==========================================
# # Load Class Names
# # ==========================================
# with open("class_names.json", "r") as f:
#     class_names = json.load(f)

# # ==========================================
# # GROQ API KEY
# # ==========================================
# os.environ["GROQ_API_KEY"] = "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"

# # ==========================================
# # Embeddings
# # ==========================================
# embedding = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )

# # ==========================================
# # Chroma DB
# # ==========================================
# db = Chroma(
#     persist_directory="./chroma__db",
#     embedding_function=embedding
# )

# print("ChromaDB loaded!")

# # ==========================================
# # LLM
# # ==========================================
# llm = ChatGroq(
#     groq_api_key=os.environ["GROQ_API_KEY"],
#     model_name="llama-3.1-8b-instant"
# )

# # ==========================================
# # Prompt Template
# # ==========================================
# template = """
# You are a professional skin disease assistant.

# STRICT RULES (MUST FOLLOW):

# 1. Answer ONLY using the provided context.
# 2. NEVER use outside medical knowledge.
# 3. NEVER make assumptions.
# 4. If information is missing, say EXACTLY:

# I'm sorry. I could not find this information in the provided medical data.

# 5. Keep answers VERY SHORT.
# 6. Maximum 3-5 lines only.
# 7. Use simple English.
# 8. Give direct answers.
# 9. Do NOT explain too much.
# 10. Avoid long paragraphs.
# 11. If user asks yes/no type question,
# answer directly first.
# 12. For symptoms, treatment, causes, medicines, precautions use numbered points.


# Disease:
# {disease}

# Retrieved Medical Context:
# {context}

# Patient Question:
# {question}

# Format Example:

# Treatment for Psoriasis:

# 1. Topical Therapy
# Creams and moisturizers help reduce dryness.

# 2. Phototherapy
# UV light treatment may help control symptoms.

# 3. Medicines
# Medicines are used for severe cases.

# Now answer properly:
# """
# prompt_template = PromptTemplate(
#     input_variables=[
#         "disease",
#         "context",
#         "question"
#     ],
#     template=template
# )

# # ==========================================
# # Home Route
# # ==========================================
# # @app.get("/")
# # def home():
# #     return {
# #         "message": "Skin Disease AI API Running!"
# #     }

# @app.get("/", response_class=HTMLResponse)
# async def home(request: Request):
#     return templates.TemplateResponse(
#         request=request,
#         name="index.html"
#     )

# # ==========================================
# # Predict + Chat Route
# # ==========================================
# @app.post("/predict")
# async def predict(
#     file: UploadFile = File(None),
#     disease: str = Form(None),
#     question: str = Form(...)
# ):

#     predicted_disease = None
#     confidence = None

#     # ======================================
#     # First Time Image Upload
#     # ======================================
#     if file is not None:

#         contents = await file.read()

#         temp_path = "temp.jpg"

#         with open(temp_path, "wb") as f:
#             f.write(contents)

#         # Image preprocessing
#         img = image.load_img(
#             temp_path,
#             target_size=(224, 224)
#         )

#         img_array = image.img_to_array(
#             img
#         )

#         img_array = (
#             tf.keras.applications
#             .efficientnet
#             .preprocess_input(
#                 img_array
#             )
#         )

#         img_array = np.expand_dims(
#             img_array,
#             axis=0
#         )

#         # CNN prediction
#         predictions = model.predict(
#             img_array,
#             verbose=0
#         )[0]

#         top_idx = np.argmax(
#             predictions
#         )

#         predicted_disease = (
#             class_names[top_idx]
#         )

#         confidence = round(
#             float(
#                 predictions[top_idx]
#                 * 100
#             ),
#             2
#         )

#     # ======================================
#     # Multiple Questions
#     # ======================================
#     else:

#         if disease is None:

#             return {
#                 "error":
#                 "Please upload image first."
#             }

#         predicted_disease = disease

#     # ======================================
#     # Smart Query Mapping
#     # ======================================
#     query_lower = question.lower()

#     if any(word in query_lower for word in [
#         "cure",
#         "treat",
#         "treatment",
#         "medicine",
#         "medication"
#     ]):
#         question = (
#             f"What is treatment of "
#             f"{predicted_disease}?"
#         )

#     elif any(word in query_lower for word in [
#         "symptom",
#         "sign",
#         "problem"
#     ]):
#         question = (
#             f"What are symptoms of "
#             f"{predicted_disease}?"
#         )

#     elif any(word in query_lower for word in [
#         "cause",
#         "why"
#     ]):
#         question = (
#             f"What causes "
#             f"{predicted_disease}?"
#         )

#     elif query_lower in [
#         "what is this",
#         "what is that",
#         "tell me about it"
#     ]:
#         question = (
#             f"What is "
#             f"{predicted_disease}?"
#         )

#     # ======================================
#     # Retriever
#     # ======================================
#     retriever = db.as_retriever(
#         search_kwargs={
#             "k": 3,
#             "filter": {
#                 "disease":
#                 predicted_disease
#             }
#         }
#     )

#     docs = retriever.invoke(
#         question
#     )

#     context = "\n\n".join([
#         doc.page_content[:500]
#         for doc in docs
#     ])

#     # ======================================
#     # Prompt
#     # ======================================
#     prompt = prompt_template.format(
#         disease=predicted_disease,
#         context=context,
#         question=question
#     )

#     try:

#         response = llm.invoke(
#             prompt
#         )
#         save_chat_history(
#             predicted_disease,
#             question,
#             response.content
#         )

#         return {

#             "predicted_disease":
#             predicted_disease,

#             "confidence":
#             confidence,

#             "question":
#             question,

#             "answer":
#             response.content
#         }

#     except Exception as e:

#         return {
#             "error": str(e)
#         }
