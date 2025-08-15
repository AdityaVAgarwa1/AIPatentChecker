import os
from crewai import Agent, LLM
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from pydantic import BaseModel
from langchain.tools import BaseTool
from langchain_community.llms import Ollama

# Initialize LLM and Vector DB - Use CrewAI's LLM wrapper
crew_llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
# Keep LangChain Ollama for the search tool
ollama_llm = Ollama(model="llama3:latest", base_url="http://localhost:11434")
embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
vector_db = Chroma(persist_directory="data/patent_db", embedding_function=embedding_function)

# Define the RAG tool for legal semantic search
class LegalSemanticSearchTool:
    def __init__(self, db):
        self.db = db
        # A specific prompt for legal analysis
        self.prompt = PromptTemplate(
            template="You are a legal expert. Use the following context to answer a question about patent claims. Context: {context}\nQuestion: {question}",
            input_variables=["context", "question"]
        )

    def search(self, query):
        qa_chain = RetrievalQA.from_chain_type(
            llm=ollama_llm,
            chain_type="stuff",
            retriever=self.db.as_retriever(),
            verbose=True,
            chain_type_kwargs={"prompt": self.prompt}
        )
        return qa_chain.run(query)

legal_search_tool = LegalSemanticSearchTool(db=vector_db)
web_search_tool = DuckDuckGoSearchRun()



class MyAgent(Agent):
    def __init__(self, role: str, goal: str, backstory: str, llm=None, tools=None, allow_delegation=False, verbose=False):
        super().__init__(
            role=role,
            goal=goal,
            backstory=backstory,
            llm=llm,
            tools=tools,
            allow_delegation=allow_delegation,
            verbose=verbose
        )



# Define the Product Similarity Analysis Agents
product_analyst_agent = MyAgent(
    role="Product Feature Analyst",
    goal="""Analyze a new product description and break it down into a list of its core technical features and characteristics.""",
    backstory="""You are a meticulous product analyst with a deep understanding of technology. You can read a product
                 description and translate it into a clear list of technical components, functions, and key characteristics.""",
    llm=crew_llm,
    allow_delegation=False,
    verbose=True
)

similarity_search_agent = MyAgent(
    role="Product Similarity Analyst",
    goal="""Search the patent database to find existing products or patents that are similar to the given product features.""",
    backstory="""You are an expert at finding similarities between products and existing patents. You can analyze
                 product features and identify which existing products or patents have similar characteristics.""",
    llm=crew_llm,
    allow_delegation=False,
    verbose=True
)

comparison_analyst_agent = MyAgent(
    role="Product Comparison Analyst",
    goal="""Compare the new product features with similar existing products and provide detailed analysis of similarities and differences.""",
    backstory="""You are a senior product analyst with extensive experience in comparing products. Your job is to
                 provide a clear, detailed comparison showing what similarities exist and how the new product differs.""",
    llm=crew_llm,
    allow_delegation=False,
    verbose=True
)
