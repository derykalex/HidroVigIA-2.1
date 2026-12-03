# HidroVigIA 2.0
UFRA — Sistemas de Informação — Paragominas. Discente: Alex da Silva Oliveira. Orientação pretendida: professor Jear (não confirmada).

## Publicação no GitHub
Extraia o ZIP. No repositório, Add file > Upload files. Envie os **conteúdos** da pasta, não o ZIP nem a pasta externa. Commit changes. Settings > Pages > Deploy from a branch > main > / (root) > Save. Verifique se index.html está na raiz.

## Execução local (Python 3.11)
```
python -m pip install -r requirements.txt
python machine-learning/experiment.py
python -m http.server 8080
```
Abra http://localhost:8080. Em outro terminal, para API local:
```
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8000
```
Documentação API: http://127.0.0.1:8000/docs.
Para teste ESP32 em rede isolada, configure endereço do computador e execute uvicorn com --host 0.0.0.0. Não publique a API sem autenticação/TLS.

## Escopo
Portal, simulador por regras, histórico local, exportação JSON, experimento ML sintético, API SQLite e firmware demonstrativo HTTP. O portal não está conectado à API; não há sensores físicos, sincronização real, MQTT/LoRa, PostgreSQL, mapa ou autenticação implementados. Nenhum resultado certifica potabilidade. Não publique dados pessoais, coordenadas sensíveis ou credenciais. Confirme autoria e autorização de divulgação do projeto anterior antes de tornar público. Licença a definir.

## Versão 2.1
Tema natureza, modo claro/escuro, cenários dinâmicos, mapa esquemático fictício e árvore de decisão treinada em dados sintéticos com inferência no navegador. Atualize o repositório existente enviando os arquivos extraídos. Não há integração física ou mapa geográfico real.
