from pydantic import BaseModel ,Field
import os
from fastapi import FastAPI, HTTPException, Path
from typing import Union
import httpx


class CambioModel(BaseModel):
    compra: float = Field(alias="bid")
    venda: float = Field(alias="ask")
    variacao: float = Field(alias="pctChange")
    data_hora: str = Field(alias="create_date")
    model_config = {"populate_by_name": True}

    

app = FastAPI()

@app.get("/moedas/{moedas}")
async def consultar_cambio(moedas: str = Path(..., title="As moedas a serem consultadas", description="Formato: MOEDA1-MOEDA2, por exemplo USD-BRL")) -> CambioModel:
    url = f"https://economia.awesomeapi.com.br/json/last/{moedas}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        if response.status_code == 404:
            raise HTTPException(status_code=404, detail="Moeda não encontrada")
        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Erro ao consultar API externa")
        data = response.json()
        chave = moedas.replace("-", "")
        if chave not in data:
            raise HTTPException(status_code=404, detail="par de Moedas não encontrada")
        
        cambio_obj = CambioModel(**data[chave])
        print(f"DADOS RECEBIDOS PARA: {moedas}")
        print(f"Preço de Compra: R$ {cambio_obj.compra}")
        print(f"Preço de Venda:  R$ {cambio_obj.venda}")
        print(f"Variação:        {cambio_obj.variacao}%")
        print(f"Data/Hora:       {cambio_obj.data_hora}")

        return data[chave]