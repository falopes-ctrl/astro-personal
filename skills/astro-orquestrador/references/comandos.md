# Comandos conversacionais
Todos são atalhos tratados pelo orquestrador, sem servidor ou registro de slash commands no aplicativo.
| Comando | Roteamento |
|---|---|
| /mapa | natal + mapa-natal-avancado |
| /hoje, /semana, /mes, /ano | transits e calendar; horizonte local |
| /carreira | carreira e planejamento |
| /financeiro | dinheiro e reflexão |
| /familia | relações e contexto |
| /sinastria, /composto | synastry, com consentimento |
| /revolucao | solar-return; local do retorno |
| /progressoes | progressions |
| /retorno | returns, planeta e intervalo |
| /eclipses | eclipses |
| /estacoes, /lunacoes | stations, lunations |
| /melhor-data | election, datas factíveis e local do evento |
| /astrocartografia | astrocartography |
| /retrospectiva | retrospectiva, fatos fornecidos |
| /auditoria | audit + fontes e verificação |
| /painel | natal --svg, transits, calendar, resumo |
| /ajuda | lista de comandos |

CLI local: `python astro2.py natal --birth 2000-01-01T12:00 --tz UTC --lat 0 --lon 0 --svg`. Datas de exemplo fictícias. Para modos de intervalo, --at e --end (ISO no fuso indicado). --fast inclui Sol a Vênus e Lua no calendário (máx. 366 dias). Para sinastria use --birth2 --tz2 --lat2 --lon2. Para retorno solar use --year e opcionalmente --return-lat --return-lon. Eleição usa os dois últimos parâmetros para o local do evento. Dados pessoais apenas na sessão, nunca em fixtures, pacote ou APIs externas.

### 2.1
| Comando | Roteamento |
|---|---|
| /biblioteca | biblioteca-astrologica |
| /interpretar | interpretacao-profunda, synthesis |
| /psicologica | astrologia-psicologica |
| /profeccao | astrologia-helenistica, profection |
| /estrelas | estrelas-fixas, stars |
| /ciclos | ciclos-de-vida |
| /revisar | auditoria-interpretativa |
| /diario | diario-astrologico, diary |
São atalhos de conversa, não comandos registrados. CLI adicional: python astro21.py --help.

### 2.2
| Comando | Roteamento |
|---|---|
| /consultar-livro | consulta-documental |
| /interpretacao-integrada | sintese-multiautor |
Atalhos conversacionais, não ferramentas MCP. CLI local opcional: python skills/consulta-documental/scripts/biblioteca22.py --pdf arquivo.pdf --query "trânsitos Saturno" --start 20 --end 40. Requer PyMuPDF; OCR opcional requer Tesseract local.

### 2.3
| Comando | Roteamento |
|---|---|
| /precisao | precision23.py status; astro2.py audit |
| /validar | astro2.py validate |
| /sensibilidade | astro2.py sensitivity |
| /casas | astro2.py houses |
| /asteroides, /quiron | astro2.py asteroids |
