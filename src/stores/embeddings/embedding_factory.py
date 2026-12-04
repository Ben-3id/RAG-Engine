from .providers import Cohere , BAAI
from .embeddings_enum import EmbeddingEnum
from .embedding_loader import check_path ,check_model_exsits
import os
class EmbeddingFactory:
    def __init__(self , config):
        self.config = config
        pass

    def create(self, provider ):
        
        check_path(self.config)
        check_model_exsits(self.config)

        if provider == EmbeddingEnum.COHERE.value:
            return Cohere(  self.config.COHERE_API,
                            self.config.COHERE_EMBED_MODEL_ID)
        elif provider == EmbeddingEnum.BAAI.value:
            return BAAI(
                os.path.join(
                     self.config.LOCAL_MODELS_PATH,
                     self.config.MODEL_ID
                )   
            )