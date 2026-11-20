from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from numpy import np 
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

embeddings = OpenAIEmbeddings(model='', dimensions=300)

documents = [
    "Virat Kolhi is an indian cricketer known for his aggressive batting and leadership",
    "MS dhoni is former indian capton famous for his calm demeanor and finishing skills",
    "Sachin Tendulkar, also known as God of Cricket holds many batting records",
    "Rohit Sharma is known for his elegant batting skills and record breaking double centuries",
    "Jasprit Bumra is an Indian fast bowler known for his unorthodox action and yorkers"
]

query = 'tell me about virat kolhi'

doc_emd = embeddings.embed_documents(documents)
query_emd = embeddings.embed_query(query)

scores = cosine_similarity([query_emd], doc_emd)[0]
index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]

print(documents[index])