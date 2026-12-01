from __future__ import annotations

# ──────────────────────────────────────────────────────────────────────────────
# BASE DE RÈGLES
# ──────────────────────────────────────────────────────────────────────────────

DATA_TYPE_RULES: dict[str, str] = {
    # Identifiants
    "id_":          "integer",
    "_id":          "integer",
    # Booléens
    "consentement": "boolean",
    "actif":        "boolean",
    "active":       "boolean",
    "is_":          "boolean",
    "has_":         "boolean",
    # Dates
    "date_":        "date",
    "_date":        "date",
    # Montants / prix
    "montant":      "decimal",
    "prix":         "decimal",
    "amount":       "decimal",
    "price":        "decimal",
    "salaire":      "decimal",
    "salary":       "decimal",
    # Entiers
    "stock":        "integer",
    "note":         "integer",
    "quantite":     "integer",
    "quantity":     "integer",
    "count":        "integer",
    # Texte long
    "commentaire":  "string",
    "message":      "string",
    "description":  "string",
    "sujet":        "string",
    # Défaut → string
}

DESCRIPTION_RULES: dict[str, str] = {
    # Clés
    "id_client":        "Identifiant unique du client.",
    "id_produit":       "Identifiant unique du produit.",
    "id_commande":      "Identifiant unique de commande.",
    "id_paiement":      "Identifiant unique du paiement.",
    "id_avis":          "Identifiant unique de l'avis.",
    "id_ticket":        "Identifiant unique du ticket support.",
    # Colonnes communes
    "nom":              "Nom fictif du client.",
    "prenom":           "Prenom fictif du client.",
    "email":            "Adresse email fictive du client.",
    "telephone":        "Numero de telephone fictif du client.",
    "pays":             "Pays declare pour le client.",
    "pays_livraison":   "Pays de livraison de la commande.",
    "ville":            "Ville declaree pour le client.",
    "date_inscription": "Date d'inscription du client.",
    "date_commande":    "Date de creation de la commande.",
    "date_paiement":    "Date fictive du paiement.",
    "date_avis":        "Date de publication de l'avis.",
    "date_creation":    "Date de creation du ticket.",
    "date_ajout_catalogue": "Date d'ajout au catalogue.",
    "segment_client":   "Segment marketing du client.",
    "consentement_marketing": "Consentement marketing donne par le client.",
    "nom_produit":      "Nom fictif du produit.",
    "categorie":        "Categorie commerciale du produit.",
    "prix":             "Prix catalogue du produit.",
    "stock":            "Quantite disponible en stock.",
    "fournisseur":      "Fournisseur fictif du produit.",
    "statut":           "Statut de traitement de l'entite.",
    "statut_paiement":  "Statut du paiement.",
    "montant_total":    "Montant total de la commande.",
    "montant":          "Montant paye correspondant au total de commande.",
    "canal_vente":      "Canal par lequel la commande a ete effectuee.",
    "mode_paiement":    "Mode de paiement sans identifiant bancaire.",
    "note":             "Note client comprise entre 1 et 5.",
    "commentaire":      "Commentaire libre fictif du client.",
    "sujet":            "Sujet court du ticket support.",
    "message":          "Message long fictif saisi dans le ticket.",
    "priorite":         "Priorite operationnelle du ticket.",
}

# Cas où le sens d'une colonne dépend de sa table ("table.colonne").
# Les valeurs remplacent ce que donnent les règles génériques.
CONTEXT_OVERRIDES: dict[str, dict] = {
    "commandes.id_client":       {"description": "Reference vers le client ayant passe la commande."},
    "commandes.statut":          {"description": "Statut metier de la commande."},
    "paiements.id_commande":     {"description": "Reference vers la commande payee."},
    "avis_clients.id_client":    {"description": "Reference vers le client auteur de l'avis."},
    "avis_clients.id_produit":   {"description": "Reference vers le produit evalue."},
    "tickets_support.id_client": {"description": "Reference vers le client ayant ouvert le ticket."},
    "tickets_support.statut":    {
        "description": "Statut de traitement du ticket.",
        "classifications": ["NON_SENSIBLE"],
    },
}

# Chaque règle : (nom_exact_de_colonne, classification_tag)
# La correspondance est exacte : "nom" ne doit pas capturer "nom_produit",
# ni "pays" capturer "pays_livraison".
CLASSIFICATION_RULES: list[tuple[str, str]] = [
    # Clés structurelles
    ("id_client",        "CLE_PRIMAIRE"),
    ("id_produit",       "CLE_PRIMAIRE"),
    ("id_commande",      "CLE_PRIMAIRE"),
    ("id_paiement",      "CLE_PRIMAIRE"),
    ("id_avis",          "CLE_PRIMAIRE"),
    ("id_ticket",        "CLE_PRIMAIRE"),
    # Clés étrangères (id_ dans une table qui n'est pas la table propriétaire)
    # → géré dynamiquement dans _infer_classifications via le paramètre is_fk
    # Données personnelles directes
    ("nom",              "DONNEE_PERSONNELLE"),
    ("prenom",           "DONNEE_PERSONNELLE"),
    ("email",            "DONNEE_PERSONNELLE"),
    ("telephone",        "DONNEE_PERSONNELLE"),
    ("pays",             "DONNEE_PERSONNELLE"),
    ("ville",            "DONNEE_PERSONNELLE"),
    ("consentement_marketing", "DONNEE_PERSONNELLE"),
    ("pays_livraison",   "DONNEE_PERSONNELLE"),
    # Sous-classifications des données personnelles
    ("email",            "EMAIL"),
    ("telephone",        "TELEPHONE"),
    # RGPD : identifiants directs d'une personne uniquement
    # (pays ou ville seuls ne permettent pas d'identifier quelqu'un)
    ("nom",              "DONNEE_SENSIBLE_RGPD"),
    ("prenom",           "DONNEE_SENSIBLE_RGPD"),
    ("email",            "DONNEE_SENSIBLE_RGPD"),
    ("telephone",        "DONNEE_SENSIBLE_RGPD"),
    # Données financières (le prix catalogue reste une donnée commerciale)
    ("montant",          "DONNEE_FINANCIERE"),
    ("montant_total",    "DONNEE_FINANCIERE"),
    ("mode_paiement",    "DONNEE_FINANCIERE"),
    ("statut_paiement",  "DONNEE_FINANCIERE"),
    ("date_paiement",    "DONNEE_FINANCIERE"),
    # Données commerciales
    ("date_inscription", "DONNEE_COMMERCIALE"),
    ("segment_client",   "DONNEE_COMMERCIALE"),
    ("categorie",        "DONNEE_COMMERCIALE"),
    ("prix",             "DONNEE_COMMERCIALE"),
    ("stock",            "DONNEE_COMMERCIALE"),
    ("fournisseur",      "DONNEE_COMMERCIALE"),
    ("date_ajout_catalogue", "DONNEE_COMMERCIALE"),
    ("date_commande",    "DONNEE_COMMERCIALE"),
    ("statut",           "DONNEE_COMMERCIALE"),
    ("montant_total",    "DONNEE_COMMERCIALE"),
    ("canal_vente",      "DONNEE_COMMERCIALE"),
    ("note",             "DONNEE_COMMERCIALE"),
    ("date_avis",        "DONNEE_COMMERCIALE"),
    ("nom_produit",      "NON_SENSIBLE"),
    ("priorite",         "NON_SENSIBLE"),
    # Texte libre — risque de contenir des données personnelles non structurées
    ("commentaire",      "TEXTE_LIBRE"),
    ("commentaire",      "RISQUE_DONNEE_PERSONNELLE"),
    ("message",          "TEXTE_LIBRE"),
    ("message",          "RISQUE_DONNEE_PERSONNELLE"),
    ("sujet",            "TEXTE_LIBRE"),
    ("sujet",            "RISQUE_DONNEE_PERSONNELLE"),
]

# Colonnes sensibles → is_sensitive: true (noms exacts)
# Une clé étrangère vers clients est traitée à part dans infer_column_metadata.
SENSITIVE_KEYWORDS: set[str] = {
    "nom", "prenom", "email", "telephone", "pays", "ville",
    "consentement_marketing", "pays_livraison",
    "montant", "montant_total", "mode_paiement",
    "statut_paiement", "date_paiement",
    "commentaire", "message", "sujet",
}

# Colonnes RGPD (noms exacts)
RGPD_KEYWORDS: set[str] = {
    "nom", "prenom", "email", "telephone", "pays", "ville",
    "consentement_marketing", "pays_livraison",
    "commentaire", "message", "sujet",
}


# ──────────────────────────────────────────────────────────────────────────────
# FONCTIONS UTILITAIRES
# ──────────────────────────────────────────────────────────────────────────────

def _match_keyword(column_name: str, rules: dict[str, str]) -> str | None:
    """Retourne la première valeur dont la clé est contenue dans column_name."""
    col = column_name.lower()
    for keyword, value in rules.items():
        if keyword in col:
            return value
    return None


def _infer_data_type(column_name: str) -> str:
    result = _match_keyword(column_name, DATA_TYPE_RULES)
    return result or "string"


def _infer_description(column_name: str) -> str:
    col = column_name.lower()
    if col in DESCRIPTION_RULES:
        return DESCRIPTION_RULES[col]
    # Fallback générique
    return f"Colonne '{column_name}'."


def _infer_classifications(column_name: str, is_fk: bool = False) -> list[str]:
    col = column_name.lower()
    tags: list[str] = []

    # Clé primaire ou étrangère en premier
    if col.startswith("id_") and not is_fk:
        tags.append("CLE_PRIMAIRE")
    elif col.startswith("id_") and is_fk:
        tags.append("CLE_ETRANGERE")
        # Une clé étrangère vers clients porte aussi DONNEE_PERSONNELLE
        if "client" in col:
            tags.append("DONNEE_PERSONNELLE")

    # Règles générales (on saute les tags CLE_PRIMAIRE déjà gérés)
    for keyword, tag in CLASSIFICATION_RULES:
        if col == keyword and tag not in tags and not tag.startswith("CLE_"):
            tags.append(tag)

    return tags if tags else ["NON_SENSIBLE"]


def _is_fk_to_client(column_name: str, is_fk: bool) -> bool:
    # référence à un client = lien indirect vers une personne
    return is_fk and column_name.lower() == "id_client"


def _infer_is_sensitive(column_name: str, is_fk: bool = False) -> bool:
    col = column_name.lower()
    return col in SENSITIVE_KEYWORDS or _is_fk_to_client(col, is_fk)


def _infer_rgpd_relevant(column_name: str, is_fk: bool = False) -> bool:
    col = column_name.lower()
    return col in RGPD_KEYWORDS or _is_fk_to_client(col, is_fk)


# ──────────────────────────────────────────────────────────────────────────────
# FONCTION PRINCIPALE
# ──────────────────────────────────────────────────────────────────────────────

def infer_column_metadata(
    column_name: str,
    is_fk: bool = False,
    table_name: str | None = None,
) -> dict:

    metadata = {
        "data_type":       _infer_data_type(column_name),
        "description":     _infer_description(column_name),
        "classifications": _infer_classifications(column_name, is_fk=is_fk),
        "is_sensitive":    _infer_is_sensitive(column_name, is_fk=is_fk),
        "rgpd_relevant":   _infer_rgpd_relevant(column_name, is_fk=is_fk),
    }
    if table_name:
        metadata.update(CONTEXT_OVERRIDES.get(f"{table_name}.{column_name.lower()}", {}))
    return metadata