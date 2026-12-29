# Modelo voluntário de diário
Use dados fictícios ao testar. JSON local, nunca publique dados reais. Campos: registered_at e event_at (ISO 8601 com offset), outcome (pending, matched, unmatched, unclear), note (opcional, não necessário). O registro prévio deve ser anterior ao evento para ser contado como prospectivo; uma data autodeclarada não comprova integridade. Não há salvamento automático.
Exemplo:
```json
[{"registered_at":"2026-01-01T12:00:00Z","event_at":"2026-01-05T12:00:00Z","outcome":"unclear"}]
```
