# -*- coding: utf-8 -*-
"""Cliente da Graph API da Meta (Facebook/Instagram Ads) — SO LEITURA.

Auth: token permanente de usuario do sistema (env META_ACCESS_TOKEN), gerado no Business
Manager. Conta de anuncios: META_AD_ACCOUNT_ID (act_<numero>); vazio = primeira que o token ve.

Este modulo nao cria, pausa nem altera anuncio: so le conta, campanhas e metricas.
Para testar sem rede: MetaCliente(fixture="arquivo.json") com {"<endpoint>": {...}}.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

import requests

VERSAO_PADRAO = "v21.0"

# acoes que contam como lead (formulario instantaneo, pixel e conversa iniciada no WhatsApp/Direct)
ACOES_LEAD = (
    "lead",
    "onsite_conversion.lead_grouped",
    "offsite_conversion.fb_pixel_lead",
    "onsite_conversion.messaging_conversation_started_7d",
)


class MetaErro(RuntimeError):
    pass


class MetaCliente:
    def __init__(self, fixture: str | None = None):
        self.token = os.getenv("META_ACCESS_TOKEN") or ""
        self.versao = os.getenv("META_API_VERSION") or VERSAO_PADRAO
        self.base = f"https://graph.facebook.com/{self.versao}"
        self.fixture = json.loads(Path(fixture).read_text("utf-8")) if fixture else None
        if not self.token and not self.fixture:
            raise MetaErro("META_ACCESS_TOKEN vazio em config/.env.")
        self._conta = os.getenv("META_AD_ACCOUNT_ID") or ""

    # ------------------------------------------------------------------ baixo nivel
    def get(self, endpoint: str, **params) -> dict:
        if self.fixture is not None:
            return self.fixture.get(endpoint, {"data": []})
        params["access_token"] = self.token
        url = f"{self.base}/{endpoint.lstrip('/')}"
        for tentativa in range(3):
            try:
                r = requests.get(url, params=params, timeout=30)
            except requests.RequestException as e:
                if tentativa == 2:
                    raise MetaErro(f"sem conexao com a Meta: {e}") from e
                time.sleep(2 * (tentativa + 1))
                continue
            corpo = r.json() if r.content else {}
            if r.status_code == 200:
                return corpo
            erro = (corpo or {}).get("error") or {}
            # 4/17/32/613 = limite de chamadas: espera e tenta de novo
            if erro.get("code") in (4, 17, 32, 613) and tentativa < 2:
                time.sleep(10 * (tentativa + 1))
                continue
            raise MetaErro(f"{erro.get('message') or r.text[:200]} (code {erro.get('code')})")
        return {}

    def get_tudo(self, endpoint: str, **params) -> list[dict]:
        """Segue a paginacao (cursor 'after')."""
        itens: list[dict] = []
        while True:
            corpo = self.get(endpoint, **params)
            itens.extend(corpo.get("data") or [])
            depois = ((corpo.get("paging") or {}).get("cursors") or {}).get("after")
            if not depois or not (corpo.get("paging") or {}).get("next"):
                return itens
            params["after"] = depois

    # ------------------------------------------------------------------ consultas
    def contas(self) -> list[dict]:
        return self.get_tudo("me/adaccounts", fields="id,name,account_status,currency")

    def conta_id(self) -> str:
        if not self._conta:
            contas = self.contas()
            if not contas:
                raise MetaErro("o token nao enxerga nenhuma conta de anuncios.")
            self._conta = contas[0]["id"]
        return self._conta if self._conta.startswith("act_") else f"act_{self._conta}"

    def campanhas(self) -> list[dict]:
        return self.get_tudo(f"{self.conta_id()}/campaigns",
                             fields="id,name,status,objective,daily_budget,lifetime_budget")

    def metricas(self, desde: str, ate: str, nivel: str = "campaign") -> list[dict]:
        """Insights por campanha (ou 'account'/'adset'/'ad') entre duas datas AAAA-MM-DD."""
        return self.get_tudo(
            f"{self.conta_id()}/insights",
            level=nivel,
            fields="campaign_id,campaign_name,spend,impressions,reach,clicks,ctr,cpc,actions",
            time_range=json.dumps({"since": desde, "until": ate}),
        )


def leads(linha: dict) -> int:
    """Soma as acoes que contam como lead. Usa a maior, para nao contar o mesmo lead duas vezes
    (a Meta repete o mesmo lead em 'lead' e 'onsite_conversion.lead_grouped')."""
    valores = [int(float(a.get("value") or 0)) for a in linha.get("actions") or []
               if a.get("action_type") in ACOES_LEAD]
    return max(valores, default=0)
