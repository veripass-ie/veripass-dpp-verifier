# Veripass EU Digital Battery Passport — Open Integrity & GS1 Verifier

Independent, zero-dependency Python 3 specification and CLI verifier for **EU Digital Battery Passports** under **Regulation (EU) 2023/1542** (Article 77, Article 78(g), and Annex XIII), maintained by **Cuandeoro Limited** (Dublin, Ireland · CRO 813028).

- **Platform & Annex XIII Documentation (EN):** <https://veripass.ie/batteries/>
- **Free 2027 Scope & EC Guidance v4 Checker (no signup):** <https://veripass.ie/batteries/#checker>
- **Multi-EORI Customs & CBAM 50 t Simulator:** <https://veripass.ie/customs/#cbam-check>
- **Live Public GS1 Digital Link Demo Passport:** <https://dpp.veripass.ie/01/05391234567892/10/DEMO-2027>
- **Canonical Public JSON Endpoint:** <https://dpp.veripass.ie/01/05391234567892/10/DEMO-2027/passport.json>

---

## 1. English — Cryptographic Integrity (Article 78(g) & EC Guidance v4)

Article 78(g) of Regulation (EU) 2023/1542 requires the technical design of the battery passport to ensure **data authentication, reliability, and integrity**. Furthermore, the European Commission's non-binding **Guidance v4 (DG GROW, 19 November 2026)** clarifies that linked compliance documents (points 43 and 47–50) require explicit integrity confirmation across the three statutory access levels of Article 77(2) (`public`, `persons with legitimate interest`, and `notified bodies / market surveillance authorities / Commission`).

Veripass seals every published passport in two verifiable layers using standard IETF/POSIX primitives without vendor lock-in:

1. **Public Canonical Passport Digest (`SHA-256`):** Deterministic UTF-8 JSON (`sort_keys=True`, compact separators `(",", ":")`) of the public Annex XIII Part 1 record served via HTTP content negotiation (`Accept: application/json`) or `/passport.json`.
2. **Full Signed Record Digest (`published_hash`):** The `SHA-256` fingerprint of the complete operator-signed snapshot (including restricted Annex XIII Parts 2, 3, and 4), recorded in the immutable audit log at sign-off.

### Quick Verification (Zero External Dependencies)

Verify from any POSIX terminal with `curl` and `sha256sum`:

```bash
curl -fsS https://dpp.veripass.ie/01/05391234567892/10/DEMO-2027/passport.json | sha256sum
# Expected SHA-256:
# e7a6c91bcb18b444ca7ce9c8f5be010912f5dd63e30f88a2ae40955a1d4d4737  -
```

Or run the included Python 3 verifier (standard library only, Python 3.10+):

```bash
python3 verify_dpp.py
python3 verify_dpp.py https://dpp.veripass.ie/01/05391234567892/10/DEMO-2027/passport.json \
  --expect-sha256 e7a6c91bcb18b444ca7ce9c8f5be010912f5dd63e30f88a2ae40955a1d4d4737
python3 -m unittest -v test_verify_dpp.py
```

### Supported GS1 Digital Link URI Paths (Release 26.0)
- **Model + Batch (`AI 01` + `AI 10`):** `/01/{14-digit-GTIN}/10/{AI-10-batch}`
- **Model + Serial (`AI 01` + `AI 21`):** `/01/{14-digit-GTIN}/21/{AI-21-serial}`
- **Combined Batch + Serial:** `/01/{14-digit-GTIN}/10/{AI-10-batch}/21/{AI-21-serial}`

---

## 2. Español — Verificador Abierto de Integridad SHA-256 y GS1 Digital Link

Especificación técnica abierta y herramienta CLI en Python 3 (sin dependencias externas) para auditar **Pasaportes Digitales de Baterías de la UE** conforme al **Reglamento (UE) 2023/1542** (artículo 77, artículo 78, letra g, y Anexo XIII), mantenida por **Cuandeoro Limited** (Dublín, Irlanda · CRO 813028).

- **Documentación y Plataforma Anexo XIII (ES):** <https://veripass.ie/es/batteries/>
- **Comprobador Gratuito de Alcance 2027 y Guía v4 (sin registro):** <https://veripass.ie/es/batteries/#checker>
- **Portal Multi-EORI de Aduanas y Simulador CBAM 50 t:** <https://veripass.ie/es/customs/#cbam-check>
- **Pasaporte Público Demostrable (28 idiomas):** <https://dpp.veripass.ie/01/05391234567892/10/DEMO-2027?lang=es>

### Qué audita este verificador abierto

1. **Resolución GS1 Digital Link (Release 26.0):** validación matemática del dígito de control Módulo-10 del `GTIN-14` (`AI 01`) y del juego oficial de 82 caracteres `GS1 AI` para lote (`AI 10`) y número de serie (`AI 21`).
2. **Autenticación, fiabilidad e integridad `SHA-256` (art. 78.g):** comprobación byte a byte del documento canónico público `passport.json` en UTF-8 y lectura de la huella `published_hash` del expediente completo firmado por el operador económico.
3. **Alineación con los 42 campos del Anexo XIII y la Guía v4 de la Comisión Europea (19-nov-2026):** separación estricta entre los 28 campos públicos (Parte 1) y los niveles restringidos del artículo 77, apartado 2 (Partes 2, 3 y 4), preservando secretos industriales de cátodo, ánodo, electrolito y desmontaje fuera del JSON público.

### Ejecución rápida desde terminal

```bash
python3 verify_dpp.py
python3 -m unittest -v test_verify_dpp.py
```

---

## License & Corporate Information
Released under the **MIT License** by **Cuandeoro Limited** (CRO 813028 · Office 133, Unit 9, 71 Amiens Street, Dublin 1, D01 X6T8, Ireland · <https://veripass.ie/> · `support@veripass.ie`).
