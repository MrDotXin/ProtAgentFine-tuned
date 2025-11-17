import os 
import dotenv
dotenv.load_dotenv(dotenv_path='.env', override=True)

class Config:

    def __init__(self, ):
        # openai 
        self.openai_key = os.environ['OPENAI_API_KEY']
        self.openai_base = os.environ['OPENAI_API_BASE']
        
        # embedding
        self.embed_model = os.environ['EMBEDDING_MODEL']
        
        self.hf_token = os.environ['HF_TOKEN']
        
        self.chroma_key = os.environ['CHROMA_KEY']

        self.openai_model = os.environ['OPENAI_MODEL']



config = Config()
