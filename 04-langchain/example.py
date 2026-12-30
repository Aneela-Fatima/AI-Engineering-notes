"""A LangChain chain with a fake model (no API key needed)."""
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("Explain {topic} in one line.")
model = FakeListChatModel(responses=["RAG looks things up before answering."])
chain = prompt | model | StrOutputParser()

if __name__ == "__main__":
    print(chain.invoke({"topic": "RAG"}))
