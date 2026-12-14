# Historische Olympische Datenanalyse (End-to-End Portfolio-Projekt)

End-to-End-Datenanalyseprojekt von der Datenbereinigung mit **Python** über die relationale Datenbankmodellierung in **PostgreSQL / SQL** bis hin zum interaktiven Reporting in **Power BI** auf Basis historischer Olympischer Spiele.

---

## 1. Projektübersicht & Methodik
* **Datenbereinigung & EDA (`olympics_analysis.py` -> `olympics_cleaned.csv`):** Bereinigung fehlender Werte, Entfernung von Duplikaten und Aufbereitung der Daten für die relationale Modellierung.
* **Relationale Datenmodellierung (`Olympics_DB.sql` & `Olympics_ERD.png`):** Normalisierung des Datensatzes in ein relationales 5-Tabellen-Schema (`Countries`, `Sports`, `Events`, `Athletes`, `Participation`) mit Primär- und Fremdschlüsseln sowie analytischen SQL-Abfragen.
* **Reporting & Erkenntnisse (`Olympics_Dashboard.pbix` / `Olympische_Datenanalyse_Bericht.pdf`):** Entwicklung interaktiver KPIs und Trendanalysen nach Epochen, Nationen, Sportarten und Geschlechterverteilung.

---

## 2. Datenbankschema (ERD)
![Entity-Relationship-Diagramm](Olympics_ERD.png)

---

## 3. Power BI Dashboard
![Power BI Dashboard Vorschau](Olympics_Dashboard.png)

---

## 4. Methodische Hinweise & Datenlimitationen
* **Team- vs. Einzelmedaillen:** Da der Datensatz auf Athletenebene aufgebaut ist, wird bei Mannschaftssportarten (z. B. Fußball oder Staffelläufen) pro teilnehmendem Athleten eine Medaille gezählt – dies weicht vom offiziellen Nationen-Medaillenspiegel ab.
* **Historische Erweiterung der Wettbewerbe:** Die Gesamtzahl vergebener Medaillen stieg im Laufe der Jahrzehnte durch neue Disziplinen und Frauenwettbewerbe stark an, weshalb Vergleiche über verschiedene Epochen hinweg immer im historischen Kontext betrachtet werden müssen.
