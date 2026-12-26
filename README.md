# Morocco Data Intelligence

Plateforme de collecte, de traitement et d'analyse de données économiques sur le Maroc.

**Statut : en cours de développement.** Le client de collecte de la Banque mondiale est en place.

## Disponible aujourd'hui

- Récupération d'un indicateur économique du Maroc via l'API de la Banque mondiale
- Parcours de toutes les pages de résultats
- Délai d'attente et gestion des erreurs HTTP

## Installation

```bash
git clone https://github.com/marou-va/morocco-data-intelligence.git
cd morocco-data-intelligence
pip install -r requirements.txt
```

## Exemple

```python
from app.services.world_bank import WorldBankClient

client = WorldBankClient()
data = client.fetch_all_pages("NY.GDP.PCAP.CD")  # PIB par habitant
print(data[:3])
```

## Structure

```
app/services/world_bank.py   # Client de l'API Banque mondiale
tests/test_world_bank.py     # Script de vérification manuelle
```

## Prochaine étape

- Exposer les données avec une API FastAPI

## Licence

MIT
