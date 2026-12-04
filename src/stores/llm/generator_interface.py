from abc import ABC  , abstractmethod 
from google.genai import Client


class  GenerateModel(ABC):

    @abstractmethod
    def get_client(self) -> Client:
        pass

    @abstractmethod
    def get_ModelName(self) -> str:
        pass

    @abstractmethod
    def generate_text(self , prompt:str) -> str:
        pass