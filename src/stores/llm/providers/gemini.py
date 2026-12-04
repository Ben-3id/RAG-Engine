from google import genai
from ..generator_interface import GenerateModel 
import litellm

class Gemini(GenerateModel):

    def __init__(self , api:str , model_id:str , system_instruction:str , streaming:bool = False):
        self.api = api
        self.model_id = model_id
        self.stream = streaming
        self.system_instruction = system_instruction
        self.client = genai.Client(api_key=self.api)
        self.async_client = genai.Client(api_key=self.api).aio


    def get_client(self):
        return self.async_client

    def get_ModelName(self):
        return self.model_id

    def generate_text(self, prompt:str , previous_interaction_id:str = None):
        
        stream = self.client.interactions.create(
            input= prompt , 
            model= self.model_id,
            system_instruction= self.system_instruction ,
            stream= self.stream ,
            previous_interaction_id = previous_interaction_id  )

        if self.stream:
            for even in stream:
                if even.event_type == 'step.delta':
                    for e in even.delta:
                        if e[0] == 'text':
                            yield e[1]

        else:   return stream.output_text

    def eval_generate_text(self, prompt:str , previous_interaction_id:str = None):

        text = []
        
        stream = self.client.models.generate_content(
            contents= prompt , 
            model= self.model_id )
        
        # async for even in stream:
        #     if even.event_type == 'step.delta':
        #         for e in even.delta:
        #             if e[0] == 'text':
        #                 text.append( e[1])
        return stream.text