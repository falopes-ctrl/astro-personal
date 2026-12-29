# Fontes e limites de licença
Repositórios são referências, não código incorporado. O pacote contém os scripts originais do plugin e extensões próprias; nenhuma biblioteca ou livro de terceiros redistribuído. A edição pública não empacota arquivos de efemérides; a instalação local opcional usa fontes oficiais verificadas. Uso privado local não é autorização para publicação, serviço remoto ou relicenciamento. Se distribuir código que vincula Swiss/PySwissEph, revisar obrigações AGPL e titularidade ou obter licença profissional aplicável; não assumir que a licença profissional da Swiss cobre o wrapper Python AGPL. Não publicar nem declarar licença para o código autoral do usuário sem autorização.
- Swiss Ephemeris: https://www.astro.com/swisseph/swephprg.pdf e https://github.com/aloistr/swisseph — dupla licença AGPL-3.0 ou profissional; Swiss com arquivos verificados (DE441) ou Moshier, explicitamente informado.
- PySwissEph: https://github.com/astrorigin/pyswisseph/blob/master/LICENSE.txt — AGPL. Dependência local não empacotada.
- Skyfield: https://github.com/skyfielders/python-skyfield/blob/master/LICENSE — MIT; integrado opcionalmente para comparação com DE440s na versão 2.3.
- Astropy: https://github.com/astropy/astropy/blob/main/docs/license.rst — BSD 3 cláusulas; candidato a transformação de coordenadas, não integrado.
- Astro-Calc: https://github.com/schneita-droid/astro-calc — serviço AGPL-3.0 e schema MIT, referência arquitetural, não utilizado.
- Kerykeion: https://github.com/g-battaglia/kerykeion — referência gráfica, não integrado; licença AGPL-3.0 no repositório consultado. Versões recentes anunciam LibEphemeris e JPL; verificar versão e backend efetivo antes de comparar.
- JPL Horizons: https://ssd.jpl.nasa.gov/horizons/ — efemérides independentes, verificar parâmetros e condições; sem envio de dados natais; Horizons remoto não integrado. O confronto local usa DE440s/Skyfield.
- IANA TZ: https://www.iana.org/time-zones — base de fusos históricos, Python zoneinfo local; verificar versão do banco e mudanças.
## Bibliografia orientadora
Somente referências bibliográficas, não acervo digital, não afirmar consulta integral ou reproduzir textos:
Robert Hand, Planets in Transit; Stephen Arroyo, Astrology, Psychology and the Four Elements; Liz Greene, Saturn: A New Look at an Old Devil; Howard Sasportas, The Twelve Houses; Steven Forrest, The Inner Sky; Chris Brennan, Hellenistic Astrology; Demetra George, Ancient Astrology in Theory and Practice; Bernadette Brady, Predictive Astrology; John Frawley, The Horary Textbook; Martin Schulman, Karmic Astrology; Dane Rudhyar, The Astrology of Personality; Robert Pelletier, Planets in Aspect.
Separar astrologia moderna/psicológica, tradicional/helenística, horária e cármica; não misturar regras incompatíveis, nem transformar simbolismo em afirmações científicas. Horária e cármica são referências interpretativas, não módulos de cálculo validados.

## Dependências opcionais de consulta documental (2.2)
PyMuPDF 1.26.6: metadados do pacote instalado indicam licenciamento duplo GNU AGPL 3.0 ou comercial Artifex; instalado separadamente, não redistribuído. Tesseract é executável local opcional, não incluído. A edição pública mantém a licença AGPL-3.0-only e não contém arquivos de livros modernos. Verifique requisitos e licenças das dependências de sua instalação.
