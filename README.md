# Astro Personal 2.3

[**English guide**](README.en.md) · [Português do Brasil](#recursos)

Open-source Python tools for natal charts, transits and synastry. Calculate locally, export JSON or SVG, and cross-check planetary longitudes with JPL data. Includes 24 AI assistant skills in Brazilian Portuguese.


**Assistente de astrologia pessoal de código aberto, em português brasileiro, com cálculos astronômicos reproduzíveis e interpretação simbólica responsável.**

O Astro Personal une um motor local de cálculos à organização de habilidades para assistentes de IA. A astrologia é uma tradição simbólica, não uma técnica cientificamente validada de previsão. Não use o projeto como substituto de orientação médica, financeira, jurídica ou profissional.

## Recursos
- Mapas natais tropicais (Placidus quando horário e coordenadas permitem), aspectos, nodos, Lilith média, Parte da Fortuna, dignidades e regências.
- Trânsitos, calendário de aspectos exatos, estações, lunações e eclipses globais.
- Revolução solar, progressões secundárias, retornos planetários, sinastria e mapas compostos.
- Astrocartografia com linhas amostradas e astrologia eletiva por comparação de horários.
- Habilidades interpretativas de carreira, finanças, família, retrospectiva e auditoria.
- SVG esquemático opcional e dados em JSON.

## Instalação local
Requer Python 3.10 ou posterior, PySwissEph e banco de fusos IANA. Dependendo do sistema, a instalação do PySwissEph pode exigir compiladores C/C++.

```bash
git clone https://github.com/falopes-ctrl/astro-personal.git
cd astro-personal
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python skills/mapa-natal/scripts/astro2.py --help
```

Exemplo com dados fictícios:
```bash
python skills/mapa-natal/scripts/astro2.py natal --birth 2000-01-01T12:00 --tz UTC --lat 0 --lon 0
python skills/mapa-natal/scripts/astro2.py eclipses --at 2024-01-01 --end 2025-01-01
python skills/mapa-natal/scripts/test_astro2.py
```

O arquivo `plugin.json` e as 24 habilidades destinam-se a clientes compatíveis com o formato de plugins de agentes. A publicação neste GitHub não equivale à aprovação ou disponibilização no diretório de plugins do ChatGPT. Os atalhos como `/mapa`, `/carreira`, `/sinastria` e `/ano` são instruções conversacionais, não endpoints ou comandos registrados no ChatGPT.

## Novidades da versão 2.3 — precisão e validação
- Motor Swiss com arquivos DE441 verificados por SHA-256; fallback Moshier informado e modo estrito.
- Quíron, Ceres, Palas, Juno, Vesta e Pholus, com casas opcionais e aspectos de 2°.
- Comparação de longitudes planetárias com Skyfield/JPL DE440s no mesmo TT, com delta T dos dois motores informado.
- Teste de sensibilidade do horário natal, comparação Placidus/signos inteiros/casas iguais.
- 48 testes locais aprovados, inclusive 11 novos. Máxima diferença observada nas quatro datas de teste: aproximadamente 0,006 segundo de arco. Não é garantia universal.
 
```bash
python -m pip install -r requirements-precision.txt
python skills/mapa-natal/scripts/precision23.py setup
python skills/mapa-natal/scripts/precision23.py status
python skills/mapa-natal/scripts/astro2.py validate --at 2027-07-01T12:00 --tz UTC --backend swiss
python skills/mapa-natal/scripts/astro2.py asteroids --birth 2000-01-01T12:00 --tz UTC --backend swiss
python skills/mapa-natal/scripts/test_precision23.py
```
O setup explícito baixa ~34 MB de dados públicos, nunca dados natais; os cálculos não fazem chamadas de rede. Sem arquivos, o modo auto informa Moshier; o modo swiss exige os três arquivos íntegros. O kernel JPL e Skyfield são opcionais. Consulte [precisão e fontes](skills/astro-orquestrador/references/precisao23.md). Os binários não estão versionados neste GitHub; baixam-se das fontes oficiais. 
 
## Novidades da versão 2.2
Duas habilidades adicionais: consulta documental e síntese multiautor. Busca lexical local de PDFs fornecidos pelo usuário, por página física, sem persistir texto ou transmitir dados. OCR opcional usa Tesseract e idioma instalado localmente. O projeto público não distribui livros, OCR, índices privados ou dados pessoais.

```bash
python -m pip install -r requirements-documental.txt
python skills/consulta-documental/scripts/biblioteca22.py --pdf arquivo.pdf --query "trânsitos Saturno"
python skills/consulta-documental/scripts/test_biblioteca22.py
```

Para PDF digitalizado, acrescente `--ocr --lang por --start 1 --end 10` se tiver Tesseract com idioma português instalado. Verifique visualmente a página encontrada; busca lexical não é RAG semântico ou leitura integral. Consulte o [protocolo original](skills/sintese-multiautor/references/protocolo-original.md). Os 37 testes locais passaram; a interpretação astrológica permanece simbólica.

## Novidades da versão 2.1
Oito novas habilidades: biblioteca astrológica, interpretação profunda, astrologia psicológica, helenística, estrelas fixas, ciclos de vida, auditoria interpretativa e diário voluntário. As três obras históricas têm links públicos verificados; seis referências modernas estão catalogadas, sem redistribuição dos livros. Consulte o [catálogo](skills/biblioteca-astrologica/references/catalogo.md) e o [guia interpretativo original](skills/biblioteca-astrologica/references/guia-original.md).
 
```bash
python skills/mapa-natal/scripts/astro21.py profection --birth-date 2000-01-01 --at 2026-01-01 --asc-sign 0
python skills/mapa-natal/scripts/astro21.py stars --at 2000-01-01T12:00 --tz UTC
python skills/mapa-natal/scripts/test_astro21.py
```
As estrelas dependem do catálogo Swiss disponível; a versão não distribui esse catálogo. No teste local, Spica disponível; cinco outras estrelas não encontradas, exibidas explicitamente. A função de diário apenas lê arquivo fornecido pelo usuário e não persiste dados. A interpretação não é validada como previsão científica. Foram executados 30 testes locais.
 
## Estrutura
- `skills/mapa-natal/scripts/`: motor, extensões, CLI e testes.
- `skills/`: 24 especialidades interpretativas e instruções.
- [Comandos](skills/astro-orquestrador/references/comandos.md)
- [Auditoria e limitações](skills/astro-orquestrador/references/auditoria.md)
- [Fontes e bibliografia](skills/astro-orquestrador/references/fontes.md)

## Limitações importantes
O motor usa Swiss com arquivos íntegros ou Moshier explicitamente. Quíron e os demais corpos extras requerem Swiss; validação JPL requer Skyfield e o kernel. Eclipses globais não indicam visibilidade local; astrocartografia e eleição usam amostragens. A comparação independente cobre longitudes, não casas, asteroides ou toda data. Não há garantia de previsão astrológica. O GitHub não inclui binários de efemérides, bibliotecas ou obras protegidas.

## Privacidade
Os scripts locais não fazem chamadas de rede. Datas de nascimento, horários, localização e resultados devem ser tratados como dados pessoais. Não envie dados reais em issues, pull requests ou arquivos de teste. Os testes usam dados fictícios. Clientes de IA e seus respectivos serviços possuem políticas de dados próprias.

## Licença e contribuições
O código deste projeto está disponível sob **GNU AGPL-3.0-only**. PySwissEph é dependência externa AGPL; Swiss Ephemeris possui licenciamento dual. Consulte o arquivo [LICENSE](LICENSE) e as [referências de licenciamento](skills/astro-orquestrador/references/fontes.md). Projeto independente, sem afiliação ou endosso de Astrodienst, NASA ou OpenAI.

Pull requests e issues são bem-vindos. Leia [CONTRIBUTING.md](CONTRIBUTING.md) antes de enviar alterações.

**Autor:** Fabio Lopes.

## Informações oficiais
- [Política de privacidade](PRIVACIDADE.md)
- [Termos de uso](TERMOS.md)
- [Suporte](SUPORTE.md)
