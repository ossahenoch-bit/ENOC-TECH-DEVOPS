\# ENOC TECH – SYSTEM MANAGEMENT \& DEVOPS



\## 1. Présentation du projet



ENOC TECH est un projet académique de mise en place d'un environnement de gestion et de surveillance système intégrant les pratiques DevOps.



Le projet utilise Python pour automatiser certaines tâches d'administration système, de surveillance des disques, de diagnostic réseau et de génération de rapports.



Git et GitHub assurent le contrôle de version, tandis que GitHub Actions automatise les tests du projet.



\## 2. Objectifs du projet



\- Automatiser certaines tâches d'administration système.

\- Collecter les informations du système informatique.

\- Surveiller l'espace disque disponible.

\- Vérifier la connectivité réseau et le fonctionnement DNS.

\- Générer des rapports système.

\- Enregistrer les événements avec le système de logging.

\- Automatiser les tests avec Python.

\- Mettre en place un pipeline CI avec GitHub Actions.



\## 3. Technologies utilisées



\- Python 3.13

\- Git

\- GitHub

\- GitHub Actions

\- Windows

\- Ubuntu (environnement CI)

\- CMD (Invite de commandes)



\## 4. Fonctionnalités principales



| Module | Fonction |

|---|---|

| system\_check.py | Informations système |

| disk\_monitor.py | Surveillance du disque |

| network\_check.py | Diagnostic réseau et DNS |

| system\_report.py | Génération de rapports |

| run\_all.py | Exécution centralisée des outils |



\## 5. Tests automatisés



Le projet utilise le module `unittest` de Python.



Commande d'exécution :



`python -m unittest discover -s tests -v`



Résultat validé localement : 7 tests réussis.



\## 6. Intégration continue (CI)



GitHub Actions exécute automatiquement :



1\. La récupération du dépôt.

2\. La configuration de Python 3.13.

3\. La vérification de la syntaxe Python.

4\. L'exécution des tests automatisés.

5\. L'exécution du programme principal.



Le workflow est déclenché lors des push et des Pull Requests sur les branches `main` et `develop`.



\## 7. Structure du projet



```text

ENOC-TECH-DEVOPS/

│

├── .github/

│   └── workflows/

│       └── python-ci.yml

│

├── reports/

│   └── .gitkeep

│

├── scripts/

│   ├── system\_check.py

│   ├── disk\_monitor.py

│   ├── network\_check.py

│   ├── system\_report.py

│   └── run\_all.py

│

├── tests/

│   └── test\_system.py

│

├── docs/

├── .gitignore

└── README.md

```



\## 8. Exécution du projet



Depuis le répertoire principal :



`python scripts/run\_all.py`



Pour lancer les tests :



`python -m unittest discover -s tests -v`



\## 9. Gestion du code source



Le projet utilise deux branches principales :



\- `main` : version stable.

\- `develop` : branche de développement.



Les modifications sont suivies avec Git et synchronisées sur GitHub.



\## 10. Auteur



\*\*ENOC TECH\*\*



Projet académique – DevOps



Année : 2026
