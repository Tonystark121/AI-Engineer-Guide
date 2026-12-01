
from langchain_community.document_loaders import TextLoader
from langchain_anthropic import ChatAnthropic
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.chains import RetrievalQA

# 1. Load documents
loader = TextLoader("docs.txt", encoding="utf-8")
documents = loader.load()

# 2. Split documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = text_splitter.split_documents(documents)

# 3. Initialize embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 4. Create FAISS vector store
vectorStore = FAISS.from_documents(
    documents=docs,
    embedding=embeddings
)

# 5. Create retriever
retriever = vectorStore.as_retriever(
    search_kwargs={"k": 4}
)

# 6. Initialize Claude
model = ChatAnthropic(
    model="claude-3-5-sonnet-latest",
    temperature=0.7
)

# 7. Create Retrieval QA chain
qa_chain = RetrievalQA.from_chain_type(
    llm=model,
    retriever=retriever,
    chain_type="stuff"
)

# 8. Ask question
query = "What are the key takeaways from the documents?"

answer = qa_chain.invoke({"query": query})

# 9. Print result
print("\nGenerated Report:\n")
print(answer["result"])