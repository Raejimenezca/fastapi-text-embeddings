
from models import RequestModel, ResponseModel


class TEmbeddingsService:

    def call_text_embeddings(self, request: RequestModel) -> str:
        concat_resp = ""
        for i in request.body.embeddings:
            concat_resp = concat_resp + " " + i

        
        resp: ResponseModel = {
            "status": "ok",
            "code": 200,
            "message": concat_resp
        }
        return resp