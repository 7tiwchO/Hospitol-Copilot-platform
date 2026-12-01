# Intégrité des trames IoT (V3)

Ce document décrit le mécanisme de signature et de protection anti-rejeu appliqué aux trames IoT et simulateur (`contracts/integrity.py` et `dashboard/app/ingest/integrity.py`).

## Principe

Lorsque la variable `EDGE_HMAC_KEY` est définie (clé partagée de 32 octets en hexadécimal ou base64 URL entre le serveur et les émetteurs edge/simulateur), la plateforme passe en mode **`enforced`**. Sans clé, elle fonctionne en mode **`demo`** (trames acceptées avec statut `unverified` et avertissement visible).

Chaque message signé inclut dans son payload JSON :
- `seq` : entier strictement croissant par émetteur (`{source}@{room}`), initialisé à l'horodatage courant en millisecondes au démarrage ;
- `ts` : horodatage ISO 8601 UTC déjà requis par les contrats ;
- `sig` : condensat **HMAC-SHA256** en hexadécimal minuscule calculé sur :
  ```text
  topic + "\n" + canonical_json(payload_sans_sig)
  ```
  avec `canonical_json(obj) = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)` encodé en UTF-8.

## Règles de vérification (`dashboard/app/ingest/integrity.py`)

Une trame est rejetée si :
1. **`unsigned`** : `seq` ou `sig` absent ou mal typé ;
2. **`bad_signature`** : la signature HMAC-SHA256 ne correspond pas (comparaison en temps constant `hmac.compare_digest`) ;
3. **`stale`** : `ts` a plus de `FRAME_MAX_AGE_S` secondes (`30` s par défaut) ou est en avance de plus de `FRAME_MAX_FUTURE_S` secondes (`5` s par défaut) — d'où l'importance de la synchronisation NTP sur le Raspberry Pi ;
4. **`replay`** : `seq <= last_seq` pour le même émetteur, sauf si l'émetteur est resté silencieux plus de `FRAME_MAX_AGE_S` secondes (tolérance au redémarrage d'un nœud edge).

En HTTP (`POST /api/ingest`), un lot totalement rejeté retourne `401 Unauthorized`. En MQTT, la trame est journalisée puis ignorée. Les métriques temps réel sont exposées sur `GET /api/integrity`.

## Messages exemptés

Les commandes descendantes (`hackcure/room/{room}/cmd/{equipment}` hors `cmd/ack`), les ordres `hackcure/sim/scenario` et les messages internes `via="virtual"` sont exemptés.
