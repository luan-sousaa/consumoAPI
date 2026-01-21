from pydantic import BaseModel ,Field
import os
from fastapi import FastAPI
from typing import Union
import httpx

class CepModel(BaseModel):
    estado: str = Field(validation_alias=("state"))
    cidade: str = Field(validation_alias=("city"))
    bairro: str = Field(validation_alias=("neighborhood"))
    rua: str = Field(validation_alias=("street"))

app = FastAPI()

app.get("/ceps/{cep_id}")
async def ConsultarCep(cep_id: str) -> CepModel:
    url = f"https://brasilapi.com.br/api/cep/v2/{cep_id}"