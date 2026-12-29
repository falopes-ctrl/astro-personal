---
name: precisao-astronomica
description: Use para validar posições planetárias, verificar efemérides, comparar casas e avaliar incertezas de horário natal.
---
# Precisão astronômica (2.3)
Use os scripts em ../mapa-natal/scripts. Verifique Python, PySwissEph, presença e integridade de arquivos com `python precision23.py status`. Se necessário e autorizado, execute `python precision23.py setup` (rede somente para dados públicos, sem dados natais). `--swiss-only` não baixa DE440s. Em ambiente sem rede/use local, indique caminhos de arquivos já baixados com ASTRO_EPHE_DIR ou --ephe-dir. Não reporte um download ou cálculo não realizado.
- Em astro2.py, --backend auto seleciona Swiss se os três arquivos íntegros estão disponíveis; caso contrário Moshier explícito nos metadados. --backend swiss exige dados íntegros; rejeita fallback em calc_ut.
- `validate --at 2000-01-01T12:00 --tz UTC`: comparação de dez longitudes geocêntricas aparentes com Skyfield/DE440s (instalação opcional). Mesmo instante TT calculado com delta T Swiss; delta T Skyfield informado separadamente, baricentros de Marte a Plutão. Limiar padrão 1 segundo de arco. Reporte status, máximo, diferenças por corpo. Sem kernel ou dependência, status unavailable. Não extrapole o teste de uma data para todo o intervalo; não valida casas, asteroides, trânsitos completos ou astrologia.
- `sensitivity --birth 2000-01-01T12:00 --tz UTC --lat 0 --lon 0 --uncertainty-min 5`: amostras a cada minuto, sinais/casas estáveis ou instáveis. Não é retificação e não garante comportamento entre amostras. Se hora desconhecida, omita casas natais.
- `houses --birth 2000-01-01T12:00 --tz UTC --lat 0 --lon 0`: Placidus, signos inteiros e casas iguais em paralelo. Não misture interpretações. Não implemente uma substituição silenciosa se Placidus falhar.
- Para revolução solar, confirme cidade do retorno ou identifique hipótese; hora e localização reais não ficam gravadas no plugin. Nunca envie dados natais a serviços de terceiros.
Consulte ../astro-orquestrador/references/precisao23.md para instalação, limites e fontes. Astrologia permanece interpretação simbólica, sem evidência de poder preditivo.
