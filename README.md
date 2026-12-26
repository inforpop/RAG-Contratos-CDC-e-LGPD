# ⚖️ RAG Contratos: CDC e LGPD

Consulte uma cláusula ou anexe um contrato em PDF e veja indícios de desacordo com o Código de Defesa do Consumidor, a LGPD e, nos aluguéis, a Lei do Inquilinato.

## 📞 Meus Contatos
- 🌐 [www.inforpop.com](https://www.inforpop.com)
- 📱 WhatsApp: [55 21 99961-8643](https://wa.me/5521999618643)
- ✉️ inforpop@hotmail.com
- 🔗 LinkedIn: [Pedro Paulo Ribeiro](https://www.linkedin.com/in/pedro-paulo-ribeiro-pcd-1451498/)

## 🏠 Por que a Lei do Inquilinato?
O STJ entende que o CDC não se aplica ao contrato entre locador e locatário regido pela Lei nº 8.245/1991. Conferir aluguel pelo CDC daria resultado errado.

## ▶️ Rodar no computador
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                    # abra http://localhost:5000
```
Há três contratos fictícios para teste na pasta `exemplos`.

## 📚 Texto literal das leis (recomendado)
A base vem com resumos de artigos. Para baixar a redação oficial do Planalto:
```bash
python atualizar_leis.py
```
Reinicie o app depois. Rode de novo quando uma das leis mudar.

## 🔍 PDF digitalizado (opcional)
```bash
sudo apt install tesseract-ocr tesseract-ocr-por
pip install -r requirements-ocr.txt
```

## 🖥️ Publicar na VPS (Ubuntu 24.04)
O exemplo usa a pasta `/var/www/rag-cdc-lgpd`, a porta 8020 e o subdomínio `contratos.inforpop.com`. Troque se já estiverem em uso.
```bash
cd /var/www/rag-cdc-lgpd
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python atualizar_leis.py
sudo chown -R www-data:www-data /var/www/rag-cdc-lgpd
```
`/etc/systemd/system/ragcontratos.service`
```ini
[Unit]
Description=RAG Contratos
After=network.target
[Service]
User=www-data
WorkingDirectory=/var/www/rag-cdc-lgpd
ExecStart=/var/www/rag-cdc-lgpd/.venv/bin/gunicorn app:app --workers 1 --threads 4 --timeout 120 -b 127.0.0.1:8020
Restart=always
[Install]
WantedBy=multi-user.target
```
`/etc/nginx/sites-available/ragcontratos`
```nginx
server {
    listen 80;
    server_name contratos.inforpop.com;
    client_max_body_size 10M;
    location / {
        proxy_pass http://127.0.0.1:8020;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 120;
    }
}
```
```bash
sudo ln -s /etc/nginx/sites-available/ragcontratos /etc/nginx/sites-enabled/
sudo systemctl daemon-reload && sudo systemctl enable --now ragcontratos
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d contratos.inforpop.com
```

## ☁️ Heroku
```bash
heroku create
git push heroku main
```

## 🧠 Como funciona
1. O texto é extraído em memória e dividido em cláusulas. Nada é gravado.
2. O sistema identifica o tipo de contrato e quais leis se aplicam.
3. Regras em `rag/regras.py` procuram cláusulas problemáticas e citam os artigos.
4. A busca recupera os artigos ligados ao texto.
   - 💻 **Clássica:** TF-IDF e similaridade do cosseno.
   - ⚛️ **Quântica:** LSA com 64 amplitudes (6 qubits), teste SWAP e Grover, simulados em NumPy. Não há hardware quântico nem ganho de velocidade.
5. A resposta é montada com os artigos e as regras, sem modelo de linguagem externo, sem chave de API e sem custo por uso.

## 💚 Pix
O valor e os dados podem ser trocados pelas variáveis `PIX_CHAVE`, `PIX_VALOR`, `PIX_NOME` e `PIX_CIDADE`.

## ✅ Testes
```bash
python -m unittest testes.teste_app
```

## ⚠️ Limites
Triagem automática. Pode deixar passar problemas ou apontar algo válido no caso concreto. Não substitui advogado, Defensoria Pública ou Procon.
