# Simulador Data Center – CDCP – Deploy no Streamlit Cloud

Pasta para publicar o **Simulador Data Center (CDCP)** no [Streamlit Cloud](https://share.streamlit.io).  
Versão completa com 102 perguntas sobre Data Centers.

## Arquivos

| Arquivo | Descrição |
|--------|------------|
| `simulador_datacenter_completo.py` | App principal (defina como **Main file path** no Cloud) |

## Deploy

1. Crie um repositório no GitHub e envie o **conteúdo** desta pasta.
2. No [share.streamlit.io](https://share.streamlit.io): **New app** → repositório → **Main file path:** `simulador_datacenter_completo.py`.
3. Use Python 3.9 ou superior.

## Execução local

```bash
pip install -r requirements.txt
streamlit run simulador_datacenter_completo.py
```

Ou use o `executar_simulador.bat` na pasta onde estiver o `.py` (por exemplo em `C:\Users\walde\`).
