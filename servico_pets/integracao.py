"""Módulo de integração: única porta de saída para falar com outros serviços."""
import time
import requests


class ErroIntegracao(Exception):
    def __init__(self, mensagem, status=503):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def chamar(origem, destino, metodo, url, json=None, timeout=5, tentativas=1):
    """Faz a chamada HTTP. Devolve o JSON da resposta (2xx) ou levanta ErroIntegracao.

    - timeout: tempo limite por tentativa (segundos)
    - tentativas: repete apenas se o serviço estiver fora do ar / lento
    """
    ultimo_erro = "serviço indisponível"
    for n in range(1, tentativas + 1):
        try:
            print(f">>> [{origem}] chamando {destino}: {metodo} {url} (tentativa {n}/{tentativas})", flush=True)
            r = requests.request(metodo, url, json=json, timeout=timeout)
            print(f"<<< [{origem}] {destino} respondeu {r.status_code}", flush=True)
        except requests.exceptions.Timeout:
            ultimo_erro = "tempo limite excedido"
        except requests.exceptions.ConnectionError:
            ultimo_erro = "serviço indisponível (sem conexão)"
        except requests.exceptions.RequestException as e:
            ultimo_erro = f"falha na requisição ({e.__class__.__name__})"
        else:
            return _tratar_resposta(destino, r)
        print(f"!!! [{origem}] falha ao chamar {destino}: {ultimo_erro}", flush=True)
        if n < tentativas:
            time.sleep(0.5)
    raise ErroIntegracao(f"Serviço '{destino}' indisponível: {ultimo_erro}. Tente novamente mais tarde.", 503)


def _tratar_resposta(destino, r):
    try:
        corpo = r.json()
    except ValueError:
        corpo = {}
    if r.ok:
        return corpo
    msg = corpo.get("erro", "erro desconhecido") if isinstance(corpo, dict) else "erro desconhecido"
    if r.status_code in (400, 404, 409, 422):
        raise ErroIntegracao(f"Serviço '{destino}': {msg}", r.status_code)
    raise ErroIntegracao(f"Serviço '{destino}' falhou ({r.status_code}): {msg}", 502)
