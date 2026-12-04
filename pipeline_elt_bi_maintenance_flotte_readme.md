# Pipeline ELT & BI — Maintenance de Flotte (`fleet-bi-elt`)

## Présentation du projet

Ce projet met en place un pipeline **ELT (Extract, Load, Transform)** conteneurisé et une couche d'analyse **Business Intelligence (BI)** dédiés à la maintenance de flotte de véhicules.

Il permet de transformer un volume important d'enregistrements de maintenance (`250 000` lignes brutes) en tables nettoyées puis en indicateurs synthétiques et taux de risque exploitables pour l'analyse et la visualisation dans **Power BI**.

## Objectifs

* **Centraliser et fiabiliser les données :** stocker les données brutes sans altération dans PostgreSQL (`fleet_bi_db`), puis appliquer des transformations SQL reproductibles via `dbt-core` (`dbt-postgres`).

* **Structurer une architecture ELT en couches :**

  * `raw` (`raw.fleet_maintenance_raw`) : **250 000** lignes brutes ingérées.

  * `cleaned` (`cleaned.stg_fleet_maintenance`) : **250 000** lignes nettoyées et normalisées.

  * `business_ready` (`business_ready.fct_maintenance_summary` et `business_ready.mart_maintenance_risk_rates`) : **3** lignes agrégées par catégorie / niveau de risque.

* **Automatiser l'orchestration :** piloter l'exécution du pipeline via **Apache Airflow** (DAG `fleet_maintenance_dbt_elt`) sur une infrastructure conteneurisée avec **Docker Compose**.

* **Fournir une restitution BI claire :** connecter **Power BI** aux tables de la couche `business_ready` afin d'observer les indicateurs de maintenance et de risque.

## Stack technique

* **Conteneurisation :** Docker & Docker Compose

* **Orchestration :** Apache Airflow (`fleet_maintenance_dbt_elt`), CeleryExecutor / Redis

* **Transformation de données :** `dbt-core` et `dbt-postgres`

* **Base de données relationnelle :** PostgreSQL (`fleet_bi_db`) et inspection via pgAdmin 4

* **Restitution décisionnelle :** Power BI

## Installation et démarrage

1. **Vérifier l'environnement :** assurez-vous que **Docker Desktop** est démarré et placez-vous dans le dossier du projet :

   ```
   cd C:\Users\Pc\desktop\fleet-bi-elt
   
   ```

2. **Configurer les variables d'environnement :** créez votre fichier `.env` (ou vérifiez vos paramètres de connexion PostgreSQL / Airflow / dbt) sans laisser de secrets sensibles en clair dans les fichiers partagés.

3. **Démarrer les services Docker :**

   ```
   docker compose up -d
   docker ps --filter "name=fleet-"
   
   ```

   *(Lors du premier démarrage ou de l'installation des dépendances, patientez jusqu'à ce que les conteneurs soient `healthy`.)*

## Exécution du pipeline et vérification

1. **Déclencher et suivre le DAG dans Airflow :**

   * Ouvrez l'interface Airflow sur `http://localhost:8081`.

   * Activez le DAG `fleet_maintenance_dbt_elt` si nécessaire, puis cliquez sur **Trigger DAG** et vérifiez que les tâches passent au statut `success`.

2. **Vérifier les schémas et volumes dans pgAdmin 4 :**
   Connectez-vous à `fleet_bi_db` et exécutez dans l'outil de requête :

   ```
   SELECT table_schema,
          table_name,
          (xpath('/row/cnt/text()', query_to_xml(
              format('SELECT count(*) AS cnt FROM %I.%I', table_schema, table_name),
              false, true, ''
          )))[1]::text::bigint AS row_count
   FROM information_schema.tables
   WHERE table_schema IN ('raw', 'cleaned', 'business_ready', 'public')
   ORDER BY table_schema, table_name;
   
   ```

   Vous devez retrouver **250 000** lignes pour `raw.fleet_maintenance_raw` et `cleaned.stg_fleet_maintenance`, ainsi que **3** lignes pour `business_ready.fct_maintenance_summary` et `business_ready.mart_maintenance_risk_rates`.

3. **Consulter les tables `business_ready` et actualiser Power BI :**

   ```
   SELECT * FROM business_ready.fct_maintenance_summary;
   SELECT * FROM business_ready.mart_maintenance_risk_rates;
   
   ```

   Ouvrez ensuite votre rapport **Power BI** lié à `fleet_bi_db` et cliquez sur **Actualiser** pour vérifier que les visuels reflètent les données à jour.