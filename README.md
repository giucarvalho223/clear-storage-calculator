# Calculadora de Armazenamento para Equipamentos CFTV e MDVR

## Descrição

Este programa é uma calculadora de espaço de armazenamento para equipamentos de vídeo monitoramento (CFTV) e MDVRs. Com base na resolução, qualidade, quantidade de canais, horas gravadas por dia e dias de retenção, a ferramenta estima o espaço necessário para armazenar as gravações em dispositivos como cartões SD.

---

## Funcionalidades

- Seleção de resolução (ex: CIF, 720p, 1080p, etc)  
- Seleção de qualidade (níveis de 1 a 8, onde 1 é melhor e 8 pior)  
- Definição da quantidade de câmeras (1 a 12)  
- Definição de horas de gravação diárias (até 24 horas)  
- Definição de dias de retenção do vídeo  
- Exibição do resultado do espaço estimado em MB, GB e TB  
- Interface gráfica simples e amigável com logo e fundo personalizados  

---

## Requisitos

- Python 3.x  
- Bibliotecas Python:  
  - `tkinter` (geralmente já vem com Python)  
  - `Pillow` (para manipulação de imagens)  

---

## Como usar (executar o script)

1. Certifique-se de ter o Python instalado no seu computador.  
2. Instale a biblioteca Pillow, se ainda não tiver:  

   ```bash
   pip install pillow
   ```  

3. Coloque os arquivos `calculadora_espaco.py`, `fundo.png` e `logo.png` na mesma pasta.  
4. Execute o script:  

   ```bash
   python calculadora_espaco.py
   ```  

---

## Como gerar o arquivo executável (.exe)

Para gerar um arquivo `.exe` único que pode ser enviado para clientes sem necessidade de instalar Python ou bibliotecas:

1. Instale o PyInstaller, se ainda não tiver:  

   ```bash
   pip install pyinstaller
   ```  

2. Na pasta do projeto, rode o comando:  

   ```bash
   pyinstaller --onefile --windowed --add-data "fundo.png;." --add-data "logo.png;." calculadora_espaco.py
   ```  

3. O `.exe` será gerado dentro da pasta `dist`.  
4. Envie o `.exe` sozinho para o cliente, ele já conterá as imagens embutidas.  

---

## Observações

- O programa usa uma tabela de bitrates fixa para as resoluções e qualidades atuais (CIF a 1080p, qualidades 1 a 8).  
- Para novas resoluções (3MP, 4MP, etc), estamos aguardando dados do fornecedor para incluir no cálculo.  
- A qualidade 1 corresponde à melhor qualidade e a 8 à pior qualidade.  

---

## Contato

Para dúvidas ou sugestões, entre em contato com:  
Giuliano Carvalho - engenharia4@clearcftv.com.br  |  35 3771 4013
