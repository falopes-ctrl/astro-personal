---
name: ciclos-e-sinastria
description: Use para revolução solar, progressões secundárias, sinastria, mapas compostos e comparação simbólica de ciclos pessoais.
---
# Ciclos e relações
Revolução solar: localizar o instante em que longitude tropical aparente do Sol em trânsito iguala a natal, em torno do aniversário; usar bisseção com diferença angular assinada. Perguntar/localizar cidade em que a pessoa estará no retorno, pois casas dependem do local, sem assumir residência. Se desconhecido, calcular instante e omitir casas do retorno ou indicar hipótese. 
Progressões secundárias: declarar convenção um dia após nascimento para cada ano tropical de vida, calcular JD natal + idade em anos tropicais; evitar afirmar casas progredidas se a técnica não foi especificada. 
Sinastria: calcular dois mapas com consentimento para uso dos dados fornecidos, não transmitir a terceiros. Comparar aspectos cruzados, sobreposição de casas se horário confiável, e temas de convivência; não produzir índice determinista de compatibilidade. Composto: pontos médios pelo arco curto, declarar convenção e ambiguidades em oposição exata. 
Usar Swiss Ephemeris ou Kerykeion, verificar API da versão instalada. Estas técnicas têm protocolo de cálculo, mas não são módulos executáveis dedicados na v1; calcular sob demanda em Python ou declarar impossibilidade. Não afirmar que resultado foi testado sem execução. 

## Motor v2
Use `astro2.py solar-return|progressions|synastry|returns`. Local do retorno é opcional e separado do natal. Progressões só de planetas, sem casas progredidas. Composto não inclui casas nem ângulos; ponto médio oposto exatamente retorna nulo. Sinastria: orbe 6° fixo padrão, sobreposição de casas quando coordenadas e hora válidas; nenhuma pontuação de afinidade, diagnóstico ou atribuição de intenção alheia. Retornos podem ocorrer várias vezes; delimite intervalo e revele passagens.

2.2: diferencie mapas individuais, aspectos cruzados e contexto factual; use sintese-multiautor e consulta-documental para referências autorizadas. Não use sinastria para afirmar fidelidade, caráter ou destino.
