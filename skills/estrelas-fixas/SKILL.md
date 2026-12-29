---
name: estrelas-fixas
description: "Use para consultar posições e conjunções de estrelas fixas no mapa natal."
---
# Estrelas Fixas
Use astro21.py stars --at ISO --tz UTC --orb 1 [--ephe-path diretório local] quando Swiss Ephemeris e catálogo estiverem disponíveis. Com --chart arquivo JSON de mapa confirmado, calcule conjunções por longitude eclíptica; latitude separada, sem alegar proximidade espacial. Relate estrelas ausentes individualmente, nunca substitua por graus fixos. Nenhum catálogo externo distribuído. Interpretação histórica simbólica, sem veredictos.

O mapa deve conter meta.birth_utc e a data de cálculo precisa coincidir com essa época (até um segundo); não compare longitudes de épocas distintas.
