# Precisão e instalação — Astro Personal 2.3
Python >= 3.10, pyswisseph==2.10.3.2, tzdata; opcional para validação: skyfield==1.55.
No executor local com autorização:
```bash
python -m pip install pyswisseph==2.10.3.2 tzdata skyfield==1.55
python skills/mapa-natal/scripts/precision23.py setup
python skills/mapa-natal/scripts/precision23.py status
python skills/mapa-natal/scripts/astro2.py validate --at 2027-07-01T12:00 --tz UTC --backend swiss
python skills/mapa-natal/scripts/astro2.py asteroids --birth 2000-01-01T12:00 --tz UTC --backend swiss
```
Dados de exemplo fictícios. Setup baixa apenas arquivos astronômicos públicos, sem entradas pessoais. Para diretório externo, defina ASTRO_EPHE_DIR ou passe --ephe-dir nos dois scripts. Nenhum download automático durante cálculos. O modo auto informa Moshier quando Swiss incompleto; verifique files_verified. O strict rejeita ausência/alteração dos arquivos ou backend divergente. Arquivos Swiss nominais 1800–2400; DE440s aproximadamente 1849–2150. Fora do intervalo, não extrapolar; pode retornar erro.
- Swiss: https://github.com/aloistr/swisseph/tree/7311318f62f59e7b91d2021415d80cbcd86579e0/ephe ; arquivo de licença https://github.com/aloistr/swisseph/blob/7311318f62f59e7b91d2021415d80cbcd86579e0/LICENSE ; dual AGPL/profissional. A edição pública permanece AGPL-3.0-only, dependências externas não incorporadas ao código.
- JPL: https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp ; https://ssd.jpl.nasa.gov/planets/eph_export.html . DE440s é um arquivo de dados astronômicos, não um serviço de interpretação. Skyfield: https://github.com/skyfielders/python-skyfield (MIT).
- SHA-256 e tamanhos conferidos em precision23.py. URLs Swiss fixadas ao commit; kernel JPL fixado por hash. Se uma fonte mudar, setup recusa o binário até auditoria explícita.
- Validação é por data: mesmo TT, eclíptica da data, aparente geocêntrica. Usa delta T Swiss para TT comum e reporta o modelo independente Skyfield. Não inclui asteroides, casas, nodos, visibilidade de eclipses, previsão ou eventos sociais. A tolerância não é margem universal de precisão.
- Efemérides são dados não pessoais. Nunca publique PDFs, dados natais, resultados pessoais ou índice privado. Nenhuma telemetria própria. O host de IA tem políticas de dados próprias.
