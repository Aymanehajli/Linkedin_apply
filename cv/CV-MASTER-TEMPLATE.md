# CV master — Aymane Hajli

Deux fichiers :

- **Celui-ci** : mode d’emploi + modules à assembler (5 min / offre).
- **`CV-Aymane-Hajli.html`** : version 1 page prête à exporter en PDF (`Fichier → Imprimer → Enregistrer en PDF`).

Formule **X-Y-Z** (Google) : *accompli **X**, mesuré par **Y**, en faisant **Z***.  
Phrase type : **Verbe + livrable (X) + chiffre ou contrainte (Y) + stack (Z).**

---

## Adapter en 5 minutes

1. Copie le titre **exact** de l’offre dans `{{TITRE}}` (pas « Étudiant »).
2. Prends **3 outils de l’offre que tu as vraiment** → `{{STACK}}`.
3. Remonte le projet le plus proche en premier. Garde **3 puces max** par projet, celles taguées comme l’offre (`DATA` / `ML` / `BACKEND`).
4. Dans Compétences, **colle 5–8 mots de l’offre** seulement s’ils sont vrais. Supprime le reste.
5. Remplis `{{CONTRAT}}`, `{{DL_FRAMEWORK}}` (PyTorch **ou** TensorFlow/Keras), `{{ANGLAIS}}` (B2 ou C1, un seul). Exporte **1 page PDF**.

Ne jamais : inventer un chiffre, ajouter NLP / LLM / React Native / K8s / AWS « pour l’ATS », relabeler un projet école en poste salarié.

---

## Ce qui a été retiré (scan recruteur < 10 s)

| Coupé | Pourquoi ça tique |
|---|---|
| « ÉTUDIANT DEV » en H1 + faute *ARTIFICELLE* | Case « stagiaire faible / pas relisible » |
| Accroche 3e personne, « maîtrise parfaitement », « passionné », « excelle », « innovant » | Spam junior, zéro preuve |
| NLP, Generative AI, Deep Reinforcement Learning, React Native | Compétences sans projet → mensonge au 1er entretien |
| Django / mobile en pilier | Non démontré |
| Docker écrit 2 fois | CV généré / non relu |
| Section « Expériences » pour 3 projets IPSSI | Incohérent avec LinkedIn étudiant |
| Page 2 (formation seule) | Personne ne tourne la page en 10 s |
| Icônes, tags décoratifs | ATS + CV « Canva stagiaire » |
| Langues sans niveau | Ligne morte |

---

## Modules titre (en choisir **un**)

**A — Data (défaut si Spark/Kafka/Airflow dans l’offre)**  
`Data Engineer Junior`  
`Python · Kafka · Spark · Airflow · Docker`

**B — ML / Vision (si OCR, CV, deep learning)**  
`Ingénieur Machine Learning / Computer Vision`  
`Python · OCR · Computer Vision · FastAPI · Docker`

**C — Backend (si API, FastAPI, microservices)**  
`Développeur Backend Python`  
`Python · FastAPI · Docker · PostgreSQL · Redis`

Sous-ligne (toujours) :  
`Master Dev, Big Data & IA — IPSSI Montpellier · {{CONTRAT : Stage | Alternance | CDI junior}} · Montpellier (34)`

---

## Accroche (3 lignes max, 1 seule version)

Remplace uniquement les mots entre `{{ }}`. Pas d’adjectifs.

> Master Dev / Big Data / IA (IPSSI). Je construis des **pipelines data** et des **API d’inférence** : extraction OCR documentaire (PaddleOCR, Airflow), streaming Kafka / Spark, CNN image **58 % → 86 %** d’accuracy. Stack : {{STACK}}. Disponible en {{CONTRAT}}, Montpellier / {{REMOTE : hybride | remote | onsite}}.

---

## Projets — banque de puces X-Y-Z

Garde **3 puces** par projet. Ordre des projets = ordre de l’offre.

Légende : `DATA` `ML` `BACKEND` = à garder si l’offre est sur cette piste.

### 1. DocaTrust — pipeline OCR & documents  
*Projet Master IPSSI · mars 2026*

- `ML` `DATA` Construit un pipeline d’**extraction documentaire** (X) sur PDF et images, avec **contrôle SIRENE / INSEE** (Y), via **PaddleOCR** et **Airflow** en 5 étapes : ingestion → preprocessing → extraction → validation → stockage (Z).
- `BACKEND` `DATA` Exposé le traitement derrière des **API** (X) en **microservices conteneurisés** (Y) avec **FastAPI**, **Node.js / Express** et **Docker** (Z).
- `DATA` `BACKEND` Branché le stockage et le cache (X) sur **PostgreSQL + MinIO + Redis** (Y/Z) pour séparer données structurées, fichiers et accès rapides.
- `ML` *[option][Y]* Traité **{{N_DOCS}} documents** / réduit le temps d’extraction de **{{T_MANUEL}} à {{T_AUTO}}** — *à remplir seulement si tu as le chiffre.*

### 2. Monitoring crypto temps réel  
*Projet Master IPSSI · janvier 2026*

- `DATA` Mis en place un pipeline **streaming** (X) sur flux **Binance** en continu (Y) avec **Kafka** et **Spark Structured Streaming** (Z).
- `DATA` Couvert **batch + temps réel** (X) par une **architecture Lambda** (Y) avec stockage **HDFS** (Z).
- `DATA` `ML` Ajouté la **détection d’anomalies / volatilité** (X) **sur le stream** (Y), pas en batch a posteriori (Z).
- `BACKEND` Branché un **dashboard temps réel** (X) pour suivre le flux (Y) en **Flask + Chart.js** (Z).

### 3. Classification d’images — 120 races  
*Projet Master IPSSI · août 2025*

- `ML` Porté l’**accuracy** d’un CNN de **58 % à 86 %** (Y) sur **120 classes** (X) par **transfer learning MobileNetV2**, data augmentation et fine-tuning sous **{{DL_FRAMEWORK}}** (Z).
- `BACKEND` `ML` Servi le modèle en **API d’inférence** (X) pour de la prédiction à la demande (Y) avec **Flask** (Z).
- `ML` Industrialisé le **preprocessing** images (X) (normalisation, augmentation, dataset) (Y/Z) avant entraînement.

---

## Compétences — 4 lignes, pas de nuage

**Toujours (preuve projet) :**  
Python · SQL / PostgreSQL · FastAPI · Flask · Docker · REST API · Git

**Bloc Data (offre data / big data) :**  
Apache Airflow · Apache Kafka · Apache Spark / PySpark · Spark Structured Streaming · ETL / pipelines · HDFS · architecture Lambda · MinIO · Redis

**Bloc ML (offre IA / vision) :**  
Computer Vision · OCR / PaddleOCR · Deep Learning · Transfer Learning · CNN · MobileNetV2 · scikit-learn · {{DL_FRAMEWORK}}

**Bloc Backend (offre API / Python) :**  
FastAPI · Flask · Node.js / Express · microservices · Docker Compose · Redis · PostgreSQL

**Uniquement si l’offre le demande ET que tu l’as utilisé :**  
React · Django · Chart.js

**Interdit tant que pas de projet :**  
NLP · LLM · Generative AI · Reinforcement Learning · React Native · Kubernetes · AWS / GCP / Terraform

---

## Formation (page 1, sinon invisible)

**Master Développement, Big Data et Intelligence Artificielle**  
IPSSI Montpellier · nov. 2024 – nov. 2026

**Licence Sciences et Techniques — Informatique**  
FST Beni Mellal (Maroc) · 2020 – 2024

## Langues

Français (natif) · Anglais ({{ANGLAIS : B2 ou C1}}) · Arabe (natif)

## Ligne contact (une seule)

Aymane HAJLI · Montpellier (34000) · hajliaymane@gmail.com · +33 6 67 58 24 00 · {{LinkedIn}} · {{GitHub}}

---

## Version envoyable par défaut (hybride)

C’est le texte de `CV-Aymane-Hajli.html`. Change le titre + la 1re ligne de compétences dès que l’offre est claire.

**À remplir avant le 1er envoi :** LinkedIn, GitHub, PyTorch **ou** Keras/TensorFlow, niveau d’anglais, type de contrat.
