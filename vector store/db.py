import os
from langchain_community.vectorstores import Chroma
from langchain_mistralai import MistralAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

doc = [
    Document(page_content="Python is widely used in artificial intelligence.", metadata={"source": "sample.txt"}),
    Document(page_content="Panda is used for data analysis in Python", metadata={"source": "sample2.txt"}),
    Document(page_content="Neural network is used in deep learning", metadata={"source": "sample3.txt"})
]


embedding_model = MistralAIEmbeddings(model="mistral-embed", api_key=os.getenv("MISTRAL_API_KEY"))

vectorstores = Chroma.from_documents(documents=doc, embedding=embedding_model, persist_directory="croma_db")  

result = vectorstores.similarity_search("what is used for data analysis", k=2)

for i in result:
    print(i.page_content)
    print(i.metadata)

retriever = vectorstores.as_retriever()
doc = retriever.invoke("expain neural network")

for d in doc:
    print(d.page_content)
    print(d.metadata)