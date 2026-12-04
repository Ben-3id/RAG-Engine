from sentence_transformers import SentenceTransformer
from ..embedding_interface import EmbeddingModel
from typing import List

class BAAI(EmbeddingModel):
    def __init__(self , embed_model):

        self.model = SentenceTransformer(embed_model ,
        device="cpu" ,
        similarity_fn_name='dot' ,
            )
        self.model_id = embed_model 
        self.model.encode(["warm up"] )

    def get_client(self):
        return self.client

    def get_ModelName(self):
        return self.model_id

    def embedding_chunks(self , texts:str) -> List[float]:
        result = self.model.encode(
            texts , 
            normalize_embeddings=True
            )
        return result
    
    def embedding_query(self , texts:str) -> List[float]:
        result = self.model.encode(
            texts , 
            normalize_embeddings=True
            )
        return result

