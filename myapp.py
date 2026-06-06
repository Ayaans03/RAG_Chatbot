from pinecone import Pinecone, ServerlessSpec
from pinecone.exceptions import PineconeException
from dotenv import load_dotenv
import os
import logging

logger = logging.getLogger(__name__)
load_dotenv()


pc = Pinecone(api_key=os.getenv('PINECONE_KEY'))
logging.info(f"{pc} i can read env variable")

index_name = "developer-quickstart-py"

if not pc.has_index(index_name):
    pc.create_index_for_model(
        name= index_name,
        cloud="aws",
        region="us-east-1",
        embed={
            "model": "llama-text-embed-v2",
            "field_map": {"chuck_text":"chuck_text"}
        }
    )

records = [
        {
            "_id": "rec1",
            "chuck_text": "Apples are a great source of dietary fiber, which supports digestion and helps maintain a healthy gut.",
            "category": "digestive system", 
        },
        {
            "_id": "rec2",
            "chuck_text": "Apples originated in Central Asia and have been cultivated for thousands of years, with over 7,500 varieties available today.",
            "category": "cultivation",
        },
        {
            "_id": "rec3",
            "chuck_text": "Rich in vitamin C and other antioxidants, apples contribute to immune health and may reduce the risk of chronic diseases.",
            "category": "immune system",
        },
        {
            "_id": "rec4",
            "chuck_text": "The high fiber content in apples can also help regulate blood sugar levels, making them a favorable snack for people with diabetes.",
            "category": "endocrine system",
        },
    ]

dense_index = pc.Index(host=os.getenv("INDEX_HOST"))

# try:
#     dense_index.upsert_records(namespace="example-namespace",records=records)
# except PineconeException as e:
#     print(f"Pinecone error: {e}")
# except Exception as e:
#     print(f"Unexpected error: {e}")

# stats = dense_index.describe_index_stats()
# print(stats)

# try:
#     query = "Which vitamins does an apple have"

#     results = dense_index.search(
#         namespace="example-namespace",
#         query={
#             "top_k":10,
#             "inputs": {
#                 'text': query
#             }
#         },

#         rerank={
#             "model": "bge-reranker-v2-m3",
#             "top_n":10,
#             "rank_fields":["chuck_text"]
#         }
#     )

#     for hit in results['result']['hits']:
#         # print(hit)
#         print(f"id: {hit['id']:<5} | score: {round(hit['score'],2):<5} | category: {hit['fields']['category']:<10} | text: {hit['fields']['chuck_text']:<50}")

# except PineconeException as e:
#     print(f"Pinecone Error: {e}")
# except Exception as e:
#     print(f"{e}")

pc.delete_index(index_name)