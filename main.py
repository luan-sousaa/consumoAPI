from pydantic import BaseModel ,Field
import os
from fastapi import FastAPI, HTTPException, Path
from typing import Union
import httpx


class CepModel(BaseModel):
    estado: str = Field(validation_alias=("state"))
    cidade: str = Field(validation_alias=("city"))
    bairro: str = Field(validation_alias=("neighborhood"))
    rua: str = Field(validation_alias=("street"))

app = FastAPI()

@app.get("/ceps/{cep_id}")
async def consultar_cep(cep_id: str = Path(..., pattern=r"^\d{8}$", title="O CEP a ser consultado", description="Apenas números, exatamente 8 dígitos")) -> CepModel:
    url = f"https://brasilapi.com.br/api/cep/v2/{cep_id}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        if response.status_code == 404:
            raise HTTPException(status_code=404, detail="CEP não encontrado")
        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Erro ao consultar API externa")
        data = response.json()
        return data