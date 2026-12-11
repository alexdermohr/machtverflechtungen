# Organisation Gehlen – direkte Beziehungen

**12 quellengebundene Beziehungen** mit Organisation Gehlen als Ausgangs- oder Zielakteur. Die Ansicht zeigt **nur unmittelbare Relationen**; sie beweist weder gemeinsame Steuerung noch Beziehungen zwischen den übrigen dargestellten Akteuren.

[Alle Fokusansichten](network-graph.md) · [Vollständige Relationstabelle](network.md)

<a href="../atlas/#focus=ORG-DE-ORGANISATION-GEHLEN">Diesen Akteur interaktiv im Forschungsatlas erkunden</a>.

```mermaid
flowchart LR
    N_ORG_DE_ORGANISATION_GEHLEN["Organisation Gehlen"]
    N_ORG_DE_BND["Bundesnachrichtendienst"]
    N_ORG_DE_ORGANISATION_GEHLEN -->|"wurde 1956 in den BND überführt"| N_ORG_DE_BND
    N_PER_DE_REINHARD_GEHLEN["Reinhard Gehlen"]
    N_PER_DE_REINHARD_GEHLEN -->|"leitete"| N_ORG_DE_ORGANISATION_GEHLEN
    N_ORG_US_CIA["Central Intelligence Agency"]
    N_ORG_US_CIA -->|"übernahm 1949 die amerikanische Aufsicht und Unterstützung"| N_ORG_DE_ORGANISATION_GEHLEN
    N_PER_DE_EMIL_AUGSBURG["Emil Augsburg"]
    N_PER_DE_EMIL_AUGSBURG -->|"war nach seiner SS-/RSHA-Tätigkeit im Gehlen-Netz beschäftigt"| N_ORG_DE_ORGANISATION_GEHLEN
    N_ORG_DE_SPD["Sozialdemokratische Partei Deutschlands (SPD)"]
    N_ORG_DE_ORGANISATION_GEHLEN -->|"spähte nach archivgestützter Forschung die politische Opposition aus"| N_ORG_DE_SPD
    N_ORG_US_CIG["Central Intelligence Group (CIG)"]
    N_ORG_US_CIG -->|"bezeichnete Operation Rusty 1947 als potenzielle Widerstandsgruppe und empfahl Auflösung"| N_ORG_DE_ORGANISATION_GEHLEN
    N_PER_DE_ROLF_KAUKA["Rolf Kauka"]
    N_PER_DE_ROLF_KAUKA -->|"Bundesarchiv nennt eine mögliche Informantentätigkeit ab 1950 unter der Bezeichnung BND; wegen der institutionellen Chronologie ist die Zuordnung zur Vorgängerorganisation eine Recherchehypothese. Keine eingesehene Quellenverpflichtung."| N_ORG_DE_ORGANISATION_GEHLEN
    N_PER_DE_KURT_WEISS_BND["Kurt Weiß (Winterstein)"]
    N_PER_DE_KURT_WEISS_BND -->|"Eintritt 1952 laut BND-Edition S. 15 Fn. 41; historische Funktion vor BND-Gründung"| N_ORG_DE_ORGANISATION_GEHLEN
    N_PER_DE_HANS_GLOBKE["Hans Globke"]
    N_PER_DE_HANS_GLOBKE -->|"Meinl/Krüger S.56 berichten Gespräche Gehlens mit Globke im Frühjahr 1950 zur späteren Übernahme in den deutschen Staatsdienst. Kein Beleg einer bereits beschlossenen Überführung zu diesem Datum."| N_ORG_DE_ORGANISATION_GEHLEN
    N_ORG_DE_FWH_DIENST_1950_1953["Friedrich-Wilhelm-Heinz-Dienst (1950–1953)"]
    N_ORG_DE_ORGANISATION_GEHLEN -->|"Meinl/Krüger S.60–63 und bpb beschreiben Konkurrenz der Nachrichtendienststrukturen. Politischer Kontroll- und Personalwettbewerb, keine Gleichsetzung beider Dienste oder monokausale Zuschreibung aller Verfahren."| N_ORG_DE_FWH_DIENST_1950_1953
    N_ORG_DE_ORGANISATION_GEHLEN -->|"Meinl/Krüger S.60 Fn.92 nennen FWH-Ausgabenansätze 364.000 DM 1951 und 700.000 DM 1953 (ca.200 Beschäftigte) gegenüber Gehlen-Etat ca.20 Mio.DM und ca.3500 Beschäftigten 1954. Verschiedene Jahre und Kategorien, keine gleichzeitige Abschlussrechnung oder CIA-Einzelzahlung."| N_ORG_DE_FWH_DIENST_1950_1953
    N_PER_DE_GERHARD_GRAF_VON_SCHWERIN["Gerhard Graf von Schwerin"]
    N_ORG_DE_ORGANISATION_GEHLEN -->|"Searle S.33–35 berichtet Personalopposition und Drohungen aus Gehlen-nahen Kreisen, nicht nachgewiesenen direkten Auftrag Gehlens; Keßelring S.27–28 betont gescheiterte Polizeiplanung/öffentliche Kritik/alliierte Konflikte und Verbleib Oster/Heinz. FRUS belegt zeitgleiche außenpolitische Differenzen, keinen Entlassungsbefehl. Entlassungsursache umstritten."| N_PER_DE_GERHARD_GRAF_VON_SCHWERIN
```

## Quellen und Evidenz

| Relation | Richtung und anderer Akteur | Befund | Evidenz | Quellen |
|---|---|---|---|---|
| [REL-DE-GEHLEN-001](network.md#rel-de-gehlen-001) | → Bundesnachrichtendienst | wurde 1956 in den BND überführt | stark gestützt | [SRC-DE-BPB-BND-2026](../quellen/index.md#src-de-bpb-bnd-2026) |
| [REL-DE-GEHLEN-004](network.md#rel-de-gehlen-004) | ← Central Intelligence Agency | übernahm 1949 die amerikanische Aufsicht und Unterstützung | stark gestützt | [SRC-DE-BPB-BND-2026](../quellen/index.md#src-de-bpb-bnd-2026), [SRC-US-NSA-GEHLEN-2005](../quellen/index.md#src-us-nsa-gehlen-2005) |
| [REL-DE-GEHLEN-008](network.md#rel-de-gehlen-008) | ← Central Intelligence Group (CIG) | bezeichnete Operation Rusty 1947 als potenzielle Widerstandsgruppe und empfahl Auflösung | belegt | [SRC-US-CIG-RUSTY-DOC45-19470606](../quellen/index.md#src-us-cig-rusty-doc45-19470606) |
| [REL-DE-GEHLEN-005](network.md#rel-de-gehlen-005) | ← Emil Augsburg | war nach seiner SS-/RSHA-Tätigkeit im Gehlen-Netz beschäftigt | stark gestützt | [SRC-US-NARA-IWG-GEHLEN-2001](../quellen/index.md#src-us-nara-iwg-gehlen-2001) |
| [REL-DE-GEHLEN-FWH-BUDGET-COMPARISON-1951-1954](network.md#rel-de-gehlen-fwh-budget-comparison-1951-1954) | → Friedrich-Wilhelm-Heinz-Dienst (1950–1953) | Meinl/Krüger S.60 Fn.92 nennen FWH-Ausgabenansätze 364.000 DM 1951 und 700.000 DM 1953 (ca.200 Beschäftigte) gegenüber Gehlen-Etat ca.20 Mio.DM und ca.3500 Beschäftigten 1954. Verschiedene Jahre und Kategorien, keine gleichzeitige Abschlussrechnung oder CIA-Einzelzahlung. | stark gestützt | [SRC-DE-MEINL-KRUEGER-HEINZ-1994](../quellen/index.md#src-de-meinl-krueger-heinz-1994) |
| [REL-DE-GEHLEN-FWH-SERVICE-RIVALRY](network.md#rel-de-gehlen-fwh-service-rivalry) | → Friedrich-Wilhelm-Heinz-Dienst (1950–1953) | Meinl/Krüger S.60–63 und bpb beschreiben Konkurrenz der Nachrichtendienststrukturen. Politischer Kontroll- und Personalwettbewerb, keine Gleichsetzung beider Dienste oder monokausale Zuschreibung aller Verfahren. | stark gestützt | [SRC-DE-MEINL-KRUEGER-HEINZ-1994](../quellen/index.md#src-de-meinl-krueger-heinz-1994), [SRC-DE-BPB-NACHRICHTENDIENSTE-TEIL-I](../quellen/index.md#src-de-bpb-nachrichtendienste-teil-i) |
| [REL-DE-GEHLEN-SCHWERIN-PERSONNEL-CONFLICT-1950](network.md#rel-de-gehlen-schwerin-personnel-conflict-1950) | → Gerhard Graf von Schwerin | Searle S.33–35 berichtet Personalopposition und Drohungen aus Gehlen-nahen Kreisen, nicht nachgewiesenen direkten Auftrag Gehlens; Keßelring S.27–28 betont gescheiterte Polizeiplanung/öffentliche Kritik/alliierte Konflikte und Verbleib Oster/Heinz. FRUS belegt zeitgleiche außenpolitische Differenzen, keinen Entlassungsbefehl. Entlassungsursache umstritten. | plausibel | [SRC-DE-SEARLE-SCHWERIN-2012](../quellen/index.md#src-de-searle-schwerin-2012), [SRC-DE-KESSELRING-UHK-GEHLEN-2014](../quellen/index.md#src-de-kesselring-uhk-gehlen-2014), [SRC-US-FRUS-1950-IV-D367](../quellen/index.md#src-us-frus-1950-iv-d367), [SRC-US-FRUS-1950-IV-D390](../quellen/index.md#src-us-frus-1950-iv-d390), [SRC-DE-BARCH-BUNDESGENDARMERIE-BW9-3110](../quellen/index.md#src-de-barch-bundesgendarmerie-bw9-3110) |
| [REL-DE-GLOBKE-GEHLEN-TRANSFER-CONSULTATION-1950](network.md#rel-de-globke-gehlen-transfer-consultation-1950) | ← Hans Globke | Meinl/Krüger S.56 berichten Gespräche Gehlens mit Globke im Frühjahr 1950 zur späteren Übernahme in den deutschen Staatsdienst. Kein Beleg einer bereits beschlossenen Überführung zu diesem Datum. | stark gestützt | [SRC-DE-MEINL-KRUEGER-HEINZ-1994](../quellen/index.md#src-de-meinl-krueger-heinz-1994) |
| [REL-DE-BND-DYNAMIT-015](network.md#rel-de-bnd-dynamit-015) | ← Kurt Weiß (Winterstein) | Eintritt 1952 laut BND-Edition S. 15 Fn. 41; historische Funktion vor BND-Gründung | stark gestützt | [SRC-DE-BND-MFG-DYNAMIT-2014](../quellen/index.md#src-de-bnd-mfg-dynamit-2014) |
| [REL-DE-GEHLEN-002](network.md#rel-de-gehlen-002) | ← Reinhard Gehlen | leitete | stark gestützt | [SRC-DE-BPB-BND-2026](../quellen/index.md#src-de-bpb-bnd-2026) |
| [REL-DE-KAUKA-005](network.md#rel-de-kauka-005) | ← Rolf Kauka | Bundesarchiv nennt eine mögliche Informantentätigkeit ab 1950 unter der Bezeichnung BND; wegen der institutionellen Chronologie ist die Zuordnung zur Vorgängerorganisation eine Recherchehypothese. Keine eingesehene Quellenverpflichtung. | plausibel | [SRC-DE-BARCH-KAUKA-RECHERCHELEITFADEN](../quellen/index.md#src-de-barch-kauka-rechercheleitfaden) |
| [REL-DE-GEHLEN-007](network.md#rel-de-gehlen-007) | → Sozialdemokratische Partei Deutschlands (SPD) | spähte nach archivgestützter Forschung die politische Opposition aus | stark gestützt | [SRC-DE-BPB-HENKE-INLAND-2014](../quellen/index.md#src-de-bpb-henke-inland-2014), [SRC-DE-BPB-HENKE-GEHEIME-2019](../quellen/index.md#src-de-bpb-henke-geheime-2019) |
