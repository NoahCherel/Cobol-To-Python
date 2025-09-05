# Tests Golden Master pour le Programme COBOL Banking

## 1. Tests du Menu Principal (main.cob)

### Tests de Navigation Menu
- **Test 1.1** : Affichage du menu initial
  - Entrée : Démarrage du programme
  - Sortie attendue : Menu avec options 1-4

- **Test 1.2** : Choix menu invalide
  - Entrée : `5`
  - Sortie attendue : "Invalid choice, please select 1-4."

- **Test 1.3** : Choix menu invalide (caractère)
  - Entrée : `a`
  - Sortie attendue : "Invalid choice, please select 1-4."

- **Test 1.4** : Sortie du programme
  - Entrée : `4`
  - Sortie attendue : "Exiting the program. Goodbye!"

## 2. Tests des Opérations Bancaires (operations.cob)

### Tests Consultation Solde (Option 1)
- **Test 2.1** : Consultation solde initial
  - Entrée : `1`
  - Sortie attendue : "Current balance: 1000.00"

- **Test 2.2** : Consultation solde après crédit
  - Pré-condition : Solde modifié à 1500.00
  - Entrée : `1`
  - Sortie attendue : "Current balance: 1500.00"

### Tests Crédit Compte (Option 2)
- **Test 2.3** : Crédit montant valide
  - Entrée : `2` puis `100.50`
  - Sortie attendue : "Enter credit amount: " puis "Amount credited. New balance: 1100.50"

- **Test 2.4** : Crédit montant entier
  - Entrée : `2` puis `200`
  - Sortie attendue : "Enter credit amount: " puis "Amount credited. New balance: 1200.00"

- **Test 2.5** : Crédit montant zéro
  - Entrée : `2` puis `0`
  - Sortie attendue : "Enter credit amount: " puis "Amount credited. New balance: 1000.00"

- **Test 2.6** : Crédit montant avec centimes
  - Entrée : `2` puis `0.01`
  - Sortie attendue : "Enter credit amount: " puis "Amount credited. New balance: 1000.01"

- **Test 2.7** : Crédit gros montant
  - Entrée : `2` puis `99999.99`
  - Sortie attendue : "Enter credit amount: " puis "Amount credited. New balance: 100999.99"

### Tests Débit Compte (Option 3)
- **Test 2.8** : Débit montant valide
  - Entrée : `3` puis `50.25`
  - Sortie attendue : "Enter debit amount: " puis "Amount debited. New balance: 949.75"

- **Test 2.9** : Débit montant égal au solde
  - Pré-condition : Solde = 1000.00
  - Entrée : `3` puis `1000.00`
  - Sortie attendue : "Enter debit amount: " puis "Amount debited. New balance: 0.00"

- **Test 2.10** : Débit montant supérieur au solde
  - Pré-condition : Solde = 1000.00
  - Entrée : `3` puis `1500.00`
  - Sortie attendue : "Enter debit amount: " puis "Insufficient funds for this debit."

- **Test 2.11** : Débit montant zéro
  - Entrée : `3` puis `0`
  - Sortie attendue : "Enter debit amount: " puis "Amount debited. New balance: 1000.00"

- **Test 2.12** : Débit avec centimes
  - Entrée : `3` puis `0.01`
  - Sortie attendue : "Enter debit amount: " puis "Amount debited. New balance: 999.99"

## 3. Tests de Validations et Cas Limites

### Tests Montants Invalides
- **Test 3.1** : Crédit montant négatif
  - Entrée : `2` puis `-100`
  - Comportement à documenter (erreur ou traitement spécial)

- **Test 3.2** : Débit montant négatif
  - Entrée : `3` puis `-50`
  - Comportement à documenter

- **Test 3.3** : Montant avec caractères non numériques
  - Entrée : `2` puis `abc`
  - Comportement à documenter

- **Test 3.4** : Montant vide
  - Entrée : `2` puis `[ENTER]`
  - Comportement à documenter

- **Test 3.5** : Montant avec trop de décimales
  - Entrée : `2` puis `100.123`
  - Comportement à documenter (arrondi ou erreur)

### Tests Limites COBOL
- **Test 3.6** : Montant dépassant PIC 9(6)V99
  - Entrée : `2` puis `1000000.00`
  - Comportement à documenter (overflow)

- **Test 3.7** : Solde maximum
  - Pré-condition : Solde = 999999.99
  - Test crédit de 0.01
  - Comportement à documenter

## 4. Tests de Séquences d'Opérations

### Tests Enchainements
- **Test 4.1** : Séquence crédit + consultation
  - Entrées : `2`, `100`, `1`
  - Vérifier cohérence balance

- **Test 4.2** : Séquence débit + consultation  
  - Entrées : `3`, `50`, `1`
  - Vérifier cohérence balance

- **Test 4.3** : Multiples crédits
  - Entrées : `2`, `100`, `2`, `200`, `1`
  - Vérifier solde = 1300.00

- **Test 4.4** : Crédit puis débit
  - Entrées : `2`, `500`, `3`, `200`, `1`
  - Vérifier solde = 1300.00

- **Test 4.5** : Débit avec fonds insuffisants puis consultation
  - Entrées : `3`, `2000`, `1`
  - Vérifier que le solde n'a pas changé

## 5. Tests du Module Data (data.cob)

### Tests Persistence
- **Test 5.1** : Lecture initiale
  - Vérifier que le solde initial est 1000.00

- **Test 5.2** : Écriture puis lecture
  - Écrire 1500.00, puis lire
  - Vérifier cohérence

- **Test 5.3** : Multiples écritures
  - Écrire plusieurs valeurs successives
  - Vérifier que seule la dernière est conservée

## 6. Tests de Performance et Robustesse

### Tests Stress
- **Test 6.1** : 100 opérations consécutives
  - Mix de crédits/débits
  - Vérifier cohérence finale

- **Test 6.2** : Très petits montants répétés
  - 1000 crédits de 0.01
  - Vérifier précision décimale

## 7. Tests Formatage et Affichage

### Tests Précision Décimale
- **Test 7.1** : Affichage avec .00
  - Vérifier format "1000.00" et non "1000"

- **Test 7.2** : Affichage avec centimes
  - Vérifier format correct "1000.01"

- **Test 7.3** : Grands nombres
  - Vérifier affichage "999999.99"

## Instructions d'Exécution

1. **Pour chaque test** :
   - Démarrer le programme COBOL avec solde initial 1000.00
   - Exécuter la séquence d'entrées
   - Capturer TOUTE la sortie (menu + résultats)
   - Sauvegarder dans fichier `test_XX_output.txt`

2. **Format des fichiers de sortie** :
   ```
   # Test 2.3 - Crédit montant valide
   # Input: 2, 100.50, 4
   --------------------------------
   Account Management System
   1. View Balance
   2. Credit Account
   3. Debit Account
   4. Exit
   --------------------------------
   Enter your choice (1-4): 
   Enter credit amount: 
   Amount credited. New balance: 1100.50
   [... menu suivant ...]
   ```

3. **Tests de régression** :
   - Exécuter TOUS les tests sur Python
   - Comparer sortie byte-à-byte avec fichiers golden
   - Toute différence = régression