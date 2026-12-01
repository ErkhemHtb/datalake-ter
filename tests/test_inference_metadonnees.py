import importlib
import unittest

inference = importlib.import_module("inference.inférence_de_colonne")
infer_column_metadata = inference.infer_column_metadata


class TestInferenceMetadonnees(unittest.TestCase):
    def test_nom_produit_nest_pas_une_donnee_personnelle(self):
        meta = infer_column_metadata("nom_produit")
        self.assertEqual(meta["classifications"], ["NON_SENSIBLE"])
        self.assertFalse(meta["rgpd_relevant"])

    def test_nom_client_est_une_donnee_rgpd(self):
        meta = infer_column_metadata("nom")
        self.assertIn("DONNEE_PERSONNELLE", meta["classifications"])
        self.assertIn("DONNEE_SENSIBLE_RGPD", meta["classifications"])
        self.assertTrue(meta["rgpd_relevant"])

    def test_classifications_non_contradictoires(self):
        for col in ["id_client", "nom", "pays", "prix", "statut", "message"]:
            tags = infer_column_metadata(col)["classifications"]
            if "NON_SENSIBLE" in tags:
                self.assertEqual(tags, ["NON_SENSIBLE"], col)

    def test_id_client_sensible_seulement_comme_cle_etrangere(self):
        cle_primaire = infer_column_metadata("id_client", is_fk=False)
        cle_etrangere = infer_column_metadata("id_client", is_fk=True)
        self.assertEqual(cle_primaire["classifications"], ["CLE_PRIMAIRE"])
        self.assertFalse(cle_primaire["rgpd_relevant"])
        self.assertIn("CLE_ETRANGERE", cle_etrangere["classifications"])
        self.assertTrue(cle_etrangere["rgpd_relevant"])

    def test_statut_depend_de_la_table(self):
        commande = infer_column_metadata("statut", table_name="commandes")
        ticket = infer_column_metadata("statut", table_name="tickets_support")
        self.assertEqual(commande["classifications"], ["DONNEE_COMMERCIALE"])
        self.assertEqual(ticket["classifications"], ["NON_SENSIBLE"])


if __name__ == "__main__":
    unittest.main()
