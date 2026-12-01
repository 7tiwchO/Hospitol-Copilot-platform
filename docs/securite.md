# Architecture de Sécurité et Conformité (V3)

Ce document résume les mécanismes de sécurité implémentés dans la plateforme (`dashboard/app/auth.py`, `privacy.py`, `crypto.py`, `audit.py`, `serve.py`, `ingest/integrity.py`).

## 1. Contrôle d'accès (RBAC) et Authentification
- Authentification par **JWT HS256** stocké en cookie `HttpOnly` (`hackcure_token`, expiration par défaut `720` min) ou en-tête `Authorization: Bearer`.
- Hâchage des mots de passe avec **bcrypt**.
- **7 rôles** (`pharmacist`, `receptionist`, `nurse`, `duty_doctor`, `general_doctor`, `psychiatrist`, `owner`) contrôlés côté serveur via `auth.require(...)`.

## 2. Privacy by Design & Pseudonymisation
- **`PSEUDONYMIZE_OUTBOUND=1`** (actif par défaut) : `privacy.outbound()` remplace les noms/prénoms par le pseudonyme patient (`PAT-0001`) et réduit `birth_date` à l'année avant tout envoi vers Anthropic, n8n, Telegram ou les journaux (`LogFilter`).
- **`IdentityGuard`** : Middleware ASGI et filtrage WebSocket réservant l'identité nominative aux rôles dotés de `view_identity` (ex. le rôle `pharmacist` ne reçoit que le pseudonyme).

## 3. Chiffrement au repos (`AES-256-GCM`)
- Génération de clé : `scripts/make-key --write` (32 octets en base64 URL).
- Champs chiffrés via `EncryptedStr` (`enc:v1:` + nonce 12 octets + texte chiffré + tag GCM 16 octets) : `Patient.first_name`, `Patient.last_name`, `MedicalRecordEntry.content`, `PsychQuestionnaire.answers_json`.
- Sans clé, la plateforme démarre en mode démo avec avertissement ; si des données chiffrées sont lues sans la bonne clé, elles s'affichent `🔒 chiffré` sans écrasement.

## 4. Chiffrement en transit (`TLS 1.3`) & MQTT TLS
- **HTTPS (`HTTPS=true`)** : `dashboard/serve.py` impose `ssl.TLSVersion.TLSv1_3` minimum et génère au besoin un certificat auto-signé via `scripts/make_cert.py`.
- **MQTT sur TLS** : Configurable dans `edge/config/room101.yaml` et `.env` (`MQTT_TLS=1`, port `8883`, `MQTT_CA_FILE`).

## 5. Non-répudiation (`AuditLog`) & Intégrité IoT
- `ClientIpMiddleware` capture l'adresse IP client (incluant `X-Forwarded-For`) pour chaque action tracée dans `AuditLog` (consultations dossier, lectures FHIR, signatures, décisions SADM, connexions).
- Voir [`docs/integrite-trames.md`](integrite-trames.md) pour la protection HMAC-SHA256 des trames IoT.
