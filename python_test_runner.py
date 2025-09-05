#!/usr/bin/env python3
"""
Golden Master Test Runner
Automatise l'exécution des tests et capture toutes les sorties
Usage: python test_runner.py [--program-type cobol|python] [--output-dir results]
"""

import subprocess
import sys
import os
import datetime
import argparse
from pathlib import Path
import json

class GoldenMasterTestRunner:
    def __init__(self, program_type="cobol", output_dir="golden_master_results"):
        self.program_type = program_type
        self.timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.results_dir = Path(output_dir) / f"{program_type}_{self.timestamp}"
        self.results_dir.mkdir(parents=True, exist_ok=True)
        self.test_results = []
        
    def run_test(self, test_name, input_sequence, description, timeout=30):
        """Exécute un test et capture la sortie"""
        output_file = self.results_dir / f"{test_name}.txt"
        
        print(f"Exécution: {test_name} - {description}")
        
        # Préparer les métadonnées
        metadata = {
            "test_name": test_name,
            "description": description,
            "input_sequence": input_sequence,
        }
        
        # Écrire les métadonnées dans le fichier
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"# Test: {test_name}\n")
            f.write(f"# Description: {description}\n")
            f.write(f"# Input sequence: {repr(input_sequence)}\n")
            f.write("=================================\n\n")
        
        try:
            # Préparer la commande selon le type de programme
            if self.program_type == "cobol":
                cmd = ["./accountsystem"]  # Adapter selon votre exécutable COBOL
            elif self.program_type == "python":
                cmd = ["python3", "src/python/main.py"]  # Adapter selon votre script Python
            else:
                raise ValueError(f"Type de programme non supporté: {self.program_type}")
            
            # Exécuter le programme avec les entrées
            process = subprocess.Popen(
                cmd,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                cwd=Path.cwd()
            )
            
            stdout, _ = process.communicate(input=input_sequence, timeout=timeout)
            exit_code = process.returncode
            
        except subprocess.TimeoutExpired:
            process.kill()
            stdout = "TIMEOUT: Test interrompu après 30 secondes"
            exit_code = 124
        except FileNotFoundError:
            stdout = f"ERREUR: Programme non trouvé - {cmd[0]}"
            exit_code = 127
        except Exception as e:
            stdout = f"ERREUR: {str(e)}"
            exit_code = 1
        
        # Ajouter la sortie au fichier
        with open(output_file, 'a', encoding='utf-8') as f:
            f.write(stdout)
            f.write(f"\n\n# Exit code: {exit_code}\n")
            if exit_code == 124:
                f.write("# Test timed out after 30 seconds\n")
        
        # Enregistrer les résultats
        test_result = {
            **metadata,
            "exit_code": exit_code,
            "output_file": str(output_file),
            "success": exit_code == 0
        }
        self.test_results.append(test_result)
        
        return test_result
    
    def create_input_sequence(self, *inputs):
        """Crée une séquence d'entrées séparées par des retours à la ligne"""
        return '\n'.join(str(inp) for inp in inputs) + '\n'
    
    def run_all_tests(self):
        """Exécute tous les tests définis"""
        print(f"=== Démarrage des tests Golden Master ===")
        print(f"Type de programme: {self.program_type}")
        print(f"Répertoire de sortie: {self.results_dir}")
        print()
        
        # Tests du Menu Principal
        print("--- Tests Menu Principal ---")
        
        self.run_test(
            "test_1_1_menu_initial",
            self.create_input_sequence("4"),
            "Affichage du menu initial et sortie"
        )
        
        self.run_test(
            "test_1_2_choix_invalide_numero",
            self.create_input_sequence("5", "4"),
            "Choix menu invalide - numéro"
        )
        
        self.run_test(
            "test_1_3_choix_invalide_caractere",
            self.create_input_sequence("a", "4"),
            "Choix menu invalide - caractère"
        )
        
        # Tests Consultation Solde
        print("--- Tests Consultation Solde ---")
        
        self.run_test(
            "test_2_1_consultation_solde_initial",
            self.create_input_sequence("1", "4"),
            "Consultation solde initial"
        )
        
        # Tests Crédit
        print("--- Tests Crédit ---")
        
        test_cases_credit = [
            ("test_2_3_credit_montant_valide", ["2", "100.50", "4"], "Crédit montant valide avec décimales"),
            ("test_2_4_credit_montant_entier", ["2", "200", "4"], "Crédit montant entier"),
            ("test_2_5_credit_montant_zero", ["2", "0", "4"], "Crédit montant zéro"),
            ("test_2_6_credit_montant_centimes", ["2", "0.01", "4"], "Crédit montant minimal avec centimes"),
            ("test_2_7_credit_gros_montant", ["2", "99999.99", "4"], "Crédit gros montant"),
        ]
        
        for test_name, inputs, description in test_cases_credit:
            self.run_test(test_name, self.create_input_sequence(*inputs), description)
        
        # Tests Débit
        print("--- Tests Débit ---")
        
        test_cases_debit = [
            ("test_2_8_debit_montant_valide", ["3", "50.25", "4"], "Débit montant valide"),
            ("test_2_9_debit_egal_solde", ["3", "1000.00", "4"], "Débit montant égal au solde"),
            ("test_2_10_debit_superieur_solde", ["3", "1500.00", "4"], "Débit montant supérieur au solde"),
            ("test_2_11_debit_montant_zero", ["3", "0", "4"], "Débit montant zéro"),
            ("test_2_12_debit_centimes", ["3", "0.01", "4"], "Débit avec centimes"),
        ]
        
        for test_name, inputs, description in test_cases_debit:
            self.run_test(test_name, self.create_input_sequence(*inputs), description)
        
        # Tests Cas Limites
        print("--- Tests Cas Limites ---")
        
        test_cases_limits = [
            ("test_3_1_credit_negatif", ["2", "-100", "4"], "Crédit montant négatif"),
            ("test_3_2_debit_negatif", ["3", "-50", "4"], "Débit montant négatif"),
            ("test_3_3_montant_non_numerique", ["2", "abc", "4"], "Montant avec caractères non numériques"),
            ("test_3_4_montant_vide", ["2", "", "4"], "Montant vide"),
            ("test_3_5_trop_decimales", ["2", "100.123", "4"], "Montant avec trop de décimales"),
            ("test_3_6_montant_overflow", ["2", "1000000.00", "4"], "Montant dépassant limites COBOL"), # c'est un cas particulier car cela ne marche pas dans le cobol mais dans le python oui
        ]
        
        for test_name, inputs, description in test_cases_limits:
            self.run_test(test_name, self.create_input_sequence(*inputs), description)
        
        # Tests Séquences
        print("--- Tests Séquences ---")
        
        test_cases_sequences = [
            ("test_4_1_credit_consultation", ["2", "100", "1", "4"], "Séquence crédit puis consultation"),
            ("test_4_2_debit_consultation", ["3", "50", "1", "4"], "Séquence débit puis consultation"),
            ("test_4_3_multiples_credits", ["2", "100", "2", "200", "1", "4"], "Multiples crédits"),
            ("test_4_4_credit_puis_debit", ["2", "500", "3", "200", "1", "4"], "Crédit puis débit"),
            ("test_4_5_debit_insuffisant_consultation", ["3", "2000", "1", "4"], "Débit avec fonds insuffisants puis consultation"),
        ]
        
        for test_name, inputs, description in test_cases_sequences:
            self.run_test(test_name, self.create_input_sequence(*inputs), description)
        
        # Tests avec précision décimale
        print("--- Tests Précision Décimale ---")
        
        test_cases_precision = [
            ("test_7_1_precision_zero_decimal", ["2", "100", "1", "4"], "Vérification format avec .00"),
            ("test_7_2_precision_centimes", ["2", "100.01", "1", "4"], "Vérification format avec centimes"),
        ]
        
        for test_name, inputs, description in test_cases_precision:
            self.run_test(test_name, self.create_input_sequence(*inputs), description)
    
    def generate_summary(self):
        """Génère un fichier de synthèse des résultats"""
        summary_file = self.results_dir / "test_summary.txt"
        json_file = self.results_dir / "test_results.json"
        
        # Fichier texte de synthèse
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write("Golden Master Test Results Summary\n")
            f.write("=================================\n")
            f.write(f"Program Type: {self.program_type}\n")
            f.write(f"Execution Date: {datetime.datetime.now().isoformat()}\n")
            f.write(f"Total Tests: {len(self.test_results)}\n")
            f.write(f"Successful Tests: {sum(1 for r in self.test_results if r['success'])}\n")
            f.write(f"Failed Tests: {sum(1 for r in self.test_results if not r['success'])}\n")
            f.write("\n")
            
            f.write("Test Files Generated:\n")
            f.write("-------------------\n")
            for result in self.test_results:
                filename = Path(result['output_file']).name
                size = Path(result['output_file']).stat().st_size
                status = "✓" if result['success'] else "✗"
                f.write(f"{status} {filename} ({size} bytes)\n")
            
            f.write("\n")
            f.write("Failed Tests (exit code != 0):\n")
            f.write("-----------------------------\n")
            for result in self.test_results:
                if not result['success']:
                    filename = Path(result['output_file']).name
                    f.write(f"{filename} (exit code: {result['exit_code']})\n")
            
            f.write("\n")
            f.write("To compare with other results:\n")
            f.write(f"diff -ru --color=always {self.results_dir} other_results_directory/\n")

        # Fichier JSON pour traitement automatique
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump({
                "summary": {
                    "program_type": self.program_type,
                    "execution_date": datetime.datetime.now().isoformat(),
                    "total_tests": len(self.test_results),
                    "successful_tests": sum(1 for r in self.test_results if r['success']),
                    "failed_tests": sum(1 for r in self.test_results if not r['success']),
                },
                "test_results": self.test_results
            }, f, indent=2, ensure_ascii=False)
        
        print(f"\n=== Tests terminés ===")
        print(f"Résultats sauvegardés dans: {self.results_dir}")
        print(f"Fichier de synthèse: {summary_file}")
        print(f"Données JSON: {json_file}")
        print()
        print("Pour comparer les résultats entre COBOL et Python:")
        print("python test_runner.py --program-type cobol")
        print("python test_runner.py --program-type python")
        print("diff -r golden_master_results/cobol_results/ golden_master_results/python_results/")
    
def main():
    parser = argparse.ArgumentParser(description='Golden Master Test Runner')
    parser.add_argument('--program-type', choices=['cobol', 'python'], default='cobol',
                        help='Type de programme à tester (default: cobol)')
    parser.add_argument('--output-dir', default='golden_master_results',
                        help='Répertoire de sortie (default: golden_master_results)')
    
    args = parser.parse_args()
    
    runner = GoldenMasterTestRunner(args.program_type, args.output_dir)
    runner.run_all_tests()
    runner.generate_summary()

if __name__ == "__main__":
    main()