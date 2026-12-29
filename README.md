# Astro Personal 2.2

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

O arquivo `plugin.json` e as 22 habilidades destinam-se a clientes compatíveis com o formato de plugins de agentes. A publicação neste GitHub não equivale à aprovação ou disponibilização no diretório de plugins do ChatGPT. Os atalhos como `/mapa`, `/carreira`, `/sinastria` e `/ano` são instruções conversacionais, não endpoints ou comandos registrados no ChatGPT.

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
- `skills/`: 22 especialidades interpretativas e instruções.
- [Comandos](skills/astro-orquestrador/references/comandos.md)
- [Auditoria e limitações](skills/astro-orquestrador/references/auditoria.md)
- [Fontes e bibliografia](skills/astro-orquestrador/references/fontes.md)

## Limitações importantes
A implementação usa Moshier via PySwissEph; Quíron exige arquivos Swiss não incluídos. Eclipses globais não indicam visibilidade local; astrocartografia e eleição usam amostragens. Não há validação independente completa nem garantia de previsão astrológica. O projeto não inclui bibliotecas de terceiros, efemérides proprietárias ou obras protegidas.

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
