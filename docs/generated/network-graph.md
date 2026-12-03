# Netzwerkdiagramm

**1405 Beziehungen** als grafische Gesamtübersicht. Die [alphabetische Relationstabelle](network.md) zeigt zusätzlich Evidenzstufen und Quellen.

[Interaktiven Forschungsatlas öffnen](atlas.md) — fokussierte, anklickbare Ansicht.

## Direkte Verbindungen im Fokus

Diese Ausschnitte zeigen nur die unmittelbar dokumentierten Beziehungen des gewählten Akteurs. Weitere Beziehungen oder eine gemeinsame Steuerung sind daraus nicht automatisch ableitbar.

- [Atlantik-Brücke](network-focus-atlantik-bruecke.md) — 49 direkte Beziehungen
- [Bilderberg Meetings](network-focus-bilderberg.md) — 10 direkte Beziehungen
- [Organisation Gehlen](network-focus-organisation-gehlen.md) — 8 direkte Beziehungen
- [Bund Deutscher Jugend](network-focus-bdj.md) — 6 direkte Beziehungen
- [BAFISUD](network-focus-bafisud.md) — 5 direkte Beziehungen
- [BIZ / BIS](network-focus-biz.md) — 7 direkte Beziehungen
- [I.G. Farben](network-focus-ig-farben.md) — 6 direkte Beziehungen
- [ENI / Tradinvest](network-focus-tradinvest.md) — 7 direkte Beziehungen
- [M.M.Warburg / Eigentum & Aufsicht](network-focus-warburg-kontrolle.md) — 9 direkte Beziehungen
- [Warburg Pincus / ERISA 1979](network-focus-warburg-pincus-erisa.md) — 2 direkte Beziehungen
- [Döpfner / Springer](network-focus-springer-doepfner.md) — 8 direkte Beziehungen
- [P2 / Loge](network-focus-p2.md) — 3 direkte Beziehungen
- [Rizzoli / Corriere](network-focus-rizzoli.md) — 9 direkte Beziehungen
- [UBS Genf / Bologna 1980](network-focus-ubs-genf-1980.md) — 3 direkte Beziehungen

## Gesamtnetzwerk

```mermaid
flowchart LR
    N_ORG_DE_NI_VERFASSUNGSSCHUTZ["Niedersächsischer Verfassungsschutz"]
    N_CASE_DE_CELLER_LOCH_1978["Celler Loch / Aktion Feuerzauber"]
    N_ORG_DE_NI_VERFASSUNGSSCHUTZ -->|"führte Aktion Feuerzauber durch"| N_CASE_DE_CELLER_LOCH_1978
    N_ORG_DE_ORGANISATION_GEHLEN["Organisation Gehlen"]
    N_ORG_DE_BND["Bundesnachrichtendienst"]
    N_ORG_DE_ORGANISATION_GEHLEN -->|"wurde 1956 in den BND überführt"| N_ORG_DE_BND
    N_PER_DE_REINHARD_GEHLEN["Reinhard Gehlen"]
    N_PER_DE_REINHARD_GEHLEN -->|"leitete"| N_ORG_DE_ORGANISATION_GEHLEN
    N_PER_DE_REINHARD_GEHLEN -->|"erster Präsident"| N_ORG_DE_BND
    N_ORG_DE_TLFV["Thüringer Landesamt für Verfassungsschutz"]
    N_PER_DE_TINO_BRANDT["Tino Brandt"]
    N_ORG_DE_TLFV -->|"führte und bezahlte als V-Mann"| N_PER_DE_TINO_BRANDT
    N_ORG_DE_THS["Thüringer Heimatschutz"]
    N_PER_DE_TINO_BRANDT -->|"setzte Geld und Sachmittel für Aufbau und Funktionieren ein"| N_ORG_DE_THS
    N_ORG_DE_ATLANTIK_BRUECKE["Atlantik-Brücke e.V."]
    N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS["Atlantik-Brücke Young Leaders Program"]
    N_ORG_DE_ATLANTIK_BRUECKE -->|"betreibt"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_MATHIAS_DOEPFNER["Mathias Döpfner"]
    N_ORG_INT_BILDERBERG_MEETINGS["Bilderberg Meetings"]
    N_PER_DE_MATHIAS_DOEPFNER -->|"Teilnehmer 2017"| N_ORG_INT_BILDERBERG_MEETINGS
    N_ORG_DE_AXEL_SPRINGER["Axel Springer SE"]
    N_PER_DE_MATHIAS_DOEPFNER -->|"CEO"| N_ORG_DE_AXEL_SPRINGER
    N_PER_DE_MATTHIAS_NASS["Matthias Naß"]
    N_PER_DE_MATTHIAS_NASS -->|"moderierte NATO-Diskussion"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_DIE_ZEIT["DIE ZEIT"]
    N_PER_DE_MATTHIAS_NASS -->|"Internationaler Korrespondent"| N_ORG_DE_DIE_ZEIT
    N_PER_DE_TINA_HASSEL["Tina Hassel"]
    N_PER_DE_TINA_HASSEL -->|"Gesprächspartnerin bei Deutsch-Amerikanischer Konferenz"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_ARD["ARD"]
    N_PER_DE_TINA_HASSEL -->|"Chefin des Hauptstadtbüros"| N_ORG_DE_ARD
    N_PER_DE_GEORG_MASCOLO["Georg Mascolo"]
    N_PER_DE_GEORG_MASCOLO -->|"Panelteilnehmer Deutsch-Amerikanische Konferenz"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_RECHERCHEVERBUND_NDR_WDR_SZ["Rechercheverbund NDR/WDR/Süddeutsche Zeitung"]
    N_PER_DE_GEORG_MASCOLO -->|"Leiter des investigativen Rechercheverbundes"| N_ORG_DE_RECHERCHEVERBUND_NDR_WDR_SZ
    N_PER_DE_TOM_BUHROW["Tom Buhrow"]
    N_PER_DE_TOM_BUHROW -->|"in Emersons Abschiedsrede direkt angesprochen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_GABOR_STEINGART["Gabor Steingart"]
    N_PER_DE_GABOR_STEINGART -->|"moderierte Gespräch zur US-Präsidentschaftswahl"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_HANDELSBLATT["Handelsblatt"]
    N_PER_DE_GABOR_STEINGART -->|"Vorsitzender der Geschäftsführung der Verlagsgruppe Handelsblatt"| N_ORG_DE_HANDELSBLATT
    N_PER_DE_SVEN_AFHUEPPE["Sven Afhüppe"]
    N_PER_DE_SVEN_AFHUEPPE -->|"als Mitglied bezeichnet"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_SVEN_AFHUEPPE -->|"moderierte Industrie-4.0-Veranstaltung"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_SVEN_AFHUEPPE -->|"Chefredakteur"| N_ORG_DE_HANDELSBLATT
    N_PER_DE_STEFAN_KORNELIUS["Stefan Kornelius"]
    N_PER_DE_STEFAN_KORNELIUS -->|"Gastredner bei Young Leaders-Konferenz"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_SUEDDEUTSCHE_ZEITUNG["Süddeutsche Zeitung"]
    N_PER_DE_STEFAN_KORNELIUS -->|"Ressortleiter Außenpolitik"| N_ORG_DE_SUEDDEUTSCHE_ZEITUNG
    N_PER_DE_KLAUS_DIETER_FRANKENBERGER["Klaus-Dieter Frankenberger"]
    N_PER_DE_KLAUS_DIETER_FRANKENBERGER -->|"Redner bei Deutsch-Amerikanischer Konferenz"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_FAZ["Frankfurter Allgemeine Zeitung"]
    N_PER_DE_KLAUS_DIETER_FRANKENBERGER -->|"Verantwortlicher Redakteur für Außenpolitik"| N_ORG_DE_FAZ
    N_PER_DE_KAI_DIEKMANN["Kai Diekmann"]
    N_PER_DE_KAI_DIEKMANN -->|"Vorstandsmitglied"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_KAI_DIEKMANN -->|"BILD-Chefredakteur und Herausgeber der BILD-Gruppe"| N_ORG_DE_AXEL_SPRINGER
    N_PER_DE_ELMAR_THEVESSEN["Elmar Theveßen"]
    N_PER_DE_ELMAR_THEVESSEN -->|"als Mitglied bezeichnet"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_ZDF["ZDF"]
    N_PER_DE_ELMAR_THEVESSEN -->|"Leiter ZDF-Studio Washington"| N_ORG_DE_ZDF
    N_PER_DE_CLAUS_KLEBER["Claus Kleber"]
    N_PER_DE_CLAUS_KLEBER -->|"als Moderator der Diskussion angekündigt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_MATTHIAS_NASS -->|"Teilnehmer des Young-Leaders-Jahrgangs 1984"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_THEO_KOLL["Theo Koll"]
    N_PER_DE_THEO_KOLL -->|"Teilnehmer des Young-Leaders-Jahrgangs 1988"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_PAUL_BERNHARD_KALLEN["Paul-Bernhard Kallen"]
    N_PER_DE_PAUL_BERNHARD_KALLEN -->|"Teilnehmer des Young-Leaders-Jahrgangs 1991"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_KAI_DIEKMANN -->|"Teilnehmer des Young-Leaders-Jahrgangs 1995"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_JOERG_SCHOENENBORN["Jörg Schönenborn"]
    N_PER_DE_JOERG_SCHOENENBORN -->|"Teilnehmer des Young-Leaders-Jahrgangs 2000"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_JULIA_JAEKEL["Julia Jäkel"]
    N_PER_DE_JULIA_JAEKEL -->|"Teilnehmerin des Young-Leaders-Jahrgangs 2002"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_ELMAR_THEVESSEN -->|"Teilnehmer des Young-Leaders-Jahrgangs 2003"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PER_DE_HUBERT_BURDA["Hubert Burda"]
    N_PER_DE_HUBERT_BURDA -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_JOSEF_JOFFE["Josef Joffe"]
    N_PER_DE_JOSEF_JOFFE -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_DIETER_VON_HOLTZBRINCK["Dieter von Holtzbrinck"]
    N_PER_DE_DIETER_VON_HOLTZBRINCK -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_STEFAN_VON_HOLTZBRINCK["Stefan von Holtzbrinck"]
    N_PER_DE_STEFAN_VON_HOLTZBRINCK -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_FRIEDE_SPRINGER["Friede Springer"]
    N_PER_DE_FRIEDE_SPRINGER -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_MATHIAS_DOEPFNER -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_KAI_DIEKMANN -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_JULIA_JAEKEL -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_THEO_KOLL -->|"im 2003-Faksimile als beitragende Person im Kreis von Mitgliedern und Freunden aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_THOMAS_RABE["Thomas Rabe"]
    N_PER_DE_THOMAS_RABE -->|"bei gemeinsamem Atlantik-Brücke/Bertelsmann-Format dokumentiert"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_LIZ_MOHN["Liz Mohn"]
    N_PER_DE_LIZ_MOHN -->|"erhielt den XIV. Vernon A. Walters Award"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_ULRICH_WILHELM["Ulrich Wilhelm"]
    N_PER_DE_ULRICH_WILHELM -->|"Gastredner beim World-Young-Leaders-Treffen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_PETER_FREY["Peter Frey"]
    N_PER_DE_PETER_FREY -->|"Redner beim Frankfurt Luncheon zum Fernsehen in der digitalen Öffentlichkeit"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_JOERG_SCHOENENBORN -->|"Gesprächspartner des US-Botschafters Philip D. Murphy"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_KLAUS_DIETER_FRANKENBERGER -->|"gab eine Einführung bei der 79. Sitzung des Arbeitskreises USA"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_JOERG_QUOOS["Jörg Quoos"]
    N_PER_DE_JOERG_QUOOS -->|"Gesprächspartner einer von der Atlantik-Brücke organisierten Journalistenreise"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_INGO_ZAMPERONI["Ingo Zamperoni"]
    N_PER_DE_INGO_ZAMPERONI -->|"Teilnehmer eines Working Lunch mit Admiral James G. Stavridis"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_THOMAS_ROTH["Thomas Roth"]
    N_PER_DE_THOMAS_ROTH -->|"in der Dokumentation der Deutsch-Amerikanischen Konferenz 2015 aufgeführt"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_THEO_SOMMER["Theo Sommer"]
    N_PER_DE_THEO_SOMMER -->|"Gesprächspartner einer von der Atlantik-Brücke organisierten Journalistenreise"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_CLAUS_KLEBER -->|"hielt die XX. Karl-Heinz-Beckurts-Gedächtnisrede"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_THOMAS_EBELING["Thomas Ebeling"]
    N_PER_DE_THOMAS_EBELING -->|"Teilnehmer 2016"| N_ORG_INT_BILDERBERG_MEETINGS
    N_PER_DE_THEO_SOMMER -->|"früheres deutsches Steering-Committee-Mitglied; regelmäßige Teilnahme laut Interview von 2007"| N_ORG_INT_BILDERBERG_MEETINGS
    N_PER_DE_HUBERT_BURDA -->|"Teilnehmer der Bilderberg-Konferenz 2007"| N_ORG_INT_BILDERBERG_MEETINGS
    N_PER_DE_JOSEF_JOFFE -->|"Teilnehmer der Bilderberg-Konferenz 2006"| N_ORG_INT_BILDERBERG_MEETINGS
    N_PER_DE_MATTHIAS_NASS -->|"Teilnehmer der Bilderberg-Konferenz 2012"| N_ORG_INT_BILDERBERG_MEETINGS
    N_ORG_INT_TRILATERAL_COMMISSION["The Trilateral Commission"]
    N_PER_DE_KLAUS_DIETER_FRANKENBERGER -->|"in der Mitgliederliste der Trilateral Commission geführt"| N_ORG_INT_TRILATERAL_COMMISSION
    N_PER_DE_ERICH_SCHMIDT_EENBOOM["Erich Schmidt-Eenboom"]
    N_ORG_DE_BND -->|"Ausschussmehrheit bewertete die Observationen 1993 bis 1996 wegen Dauer und Intensität als unverhältnismäßig und rechtswidrig"| N_PER_DE_ERICH_SCHMIDT_EENBOOM
    N_PER_DE_VOLKER_FOERTSCH["Volker Foertsch"]
    N_CASE_DE_MEDIEN_NACHRICHTENDIENST_CROSSLAYER["Deutsche Medien: nachrichtendienstliche Eingriffe und verdeckte Finanzierung"]
    N_PER_DE_VOLKER_FOERTSCH -->|"Ausschuss stellte fest, dass er Einfluss auf Medienberichterstattung nahm; offenbar ohne Kenntnis und Billigung der BND-Hausleitung"| N_CASE_DE_MEDIEN_NACHRICHTENDIENST_CROSSLAYER
    N_ORG_DE_BND -->|"Sondervotum zitiert Foertsch/Schäfer zu Kontakt mit Mascolo, um BND-schädliche Veröffentlichungen verhindern zu können"| N_PER_DE_GEORG_MASCOLO
    N_ORG_US_CIA["Central Intelligence Agency"]
    N_ORG_INT_CONGRESS_CULTURAL_FREEDOM["Congress for Cultural Freedom"]
    N_ORG_US_CIA -->|"CIA-Hausgeschichte beschreibt den Congress for Cultural Freedom als verdeckte CIA-Operation"| N_ORG_INT_CONGRESS_CULTURAL_FREEDOM
    N_ORG_DE_DER_MONAT["Der Monat"]
    N_ORG_INT_CONGRESS_CULTURAL_FREEDOM -->|"laut Forschung wurden Zuschüsse aus CIA-Mitteln über den Congress an Der Monat geleitet"| N_ORG_DE_DER_MONAT
    N_ORG_DE_BND -->|"Ausschuss stellte in Einzelfällen Versuche fest, Journalisten von Veröffentlichungen abzuhalten; keine Anhaltspunkte für vom BND lancierte Zeitungsbeiträge"| N_CASE_DE_MEDIEN_NACHRICHTENDIENST_CROSSLAYER
    N_ORG_DE_HH_FINANZVERWALTUNG["Hamburger Finanzverwaltung"]
    N_ORG_DE_MM_WARBURG["M. M. Warburg & CO"]
    N_ORG_DE_HH_FINANZVERWALTUNG -->|"forderte Cum-Ex-Steuererstattungen 2020 vollständig zurück"| N_ORG_DE_MM_WARBURG
    N_PER_DE_OLAF_SCHOLZ["Olaf Scholz"]
    N_PER_DE_CHRISTIAN_OLEARIUS["Christian Olearius"]
    N_PER_DE_OLAF_SCHOLZ -->|"Treffen am 10. November 2017 (Inhalt nicht dokumentiert)"| N_PER_DE_CHRISTIAN_OLEARIUS
    N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ["West-Berliner Landesamt für Verfassungsschutz"]
    N_PER_DE_PETER_URBACH["Peter Urbach"]
    N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ -->|"führte Urbach als Quelle im Umfeld der frühen Mahler-Baader-Meinhof-Gruppe; Nollau beschrieb den Informationswert 1972"| N_PER_DE_PETER_URBACH
    N_PER_DE_GUNDOLF_KOEHLER["Gundolf Köhler"]
    N_ORG_DE_WSG_HOFFMANN["Wehrsportgruppe Hoffmann"]
    N_PER_DE_GUNDOLF_KOEHLER -->|"Briefkontakt ab 1976 und zwei Übungen; kein bis 1980 reichender Kontakt belegt"| N_ORG_DE_WSG_HOFFMANN
    N_ORG_DE_BFV["Bundesamt für Verfassungsschutz"]
    N_CASE_DE_NSU_AKTEN_2011["NSU: Quellenführung, Operation Rennsteig und Aktenvernichtung 2011"]
    N_ORG_DE_BFV -->|"vernichtete nach der NSU-Aufdeckung mehrere V-Mann-Akten"| N_CASE_DE_NSU_AKTEN_2011
    N_PER_DE_ANDREAS_TEMME["Andreas Temme"]
    N_ORG_DE_LFV_HESSEN["Landesamt für Verfassungsschutz Hessen"]
    N_PER_DE_ANDREAS_TEMME -->|"war Mitarbeiter und V-Mann-Führer"| N_ORG_DE_LFV_HESSEN
    N_CASE_DE_NSU_YOZGAT_2006["NSU-Mord an Halit Yozgat: Andreas Temme, Quellenschutz und Ermittlungen"]
    N_ORG_DE_LFV_HESSEN -->|"verweigerte Aussagegenehmigungen für V-Personen im Zuge der Kasseler Mordermittlungen"| N_CASE_DE_NSU_YOZGAT_2006
    N_PER_DE_HANS_LANGEMANN["Hans Langemann"]
    N_PER_DE_WALTER_H_JONAS["Walter H. Jonas"]
    N_PER_DE_HANS_LANGEMANN -->|"veranlasste laut Minderheitenbericht 1977 drei Überweisungen über 17.000 DM für Jonas, davon 4.000 DM auf das von-Corneli-Konto"| N_PER_DE_WALTER_H_JONAS
    N_PER_DE_ARISTIDE_BRUNELLO["Aristide Brunello"]
    N_PER_DE_HANS_LANGEMANN -->|"überwies laut Minderheitenbericht 1978/1979 in drei Zuwendungen insgesamt 14.500 DM auf das Brunello-Konto"| N_PER_DE_ARISTIDE_BRUNELLO
    N_PER_DE_HANS_C_STAUFFENBERG["Hans C. Freiherr von Stauffenberg"]
    N_PER_DE_HANS_C_STAUFFENBERG -->|"waren laut Minderheitenbericht beide für das Brunello-Konto verfügungsberechtigt"| N_PER_DE_ARISTIDE_BRUNELLO
    N_PER_DE_HANS_C_STAUFFENBERG -->|"war laut Minderheitenbericht später anstelle Langemanns neben Jonas für dessen Konto verfügungsberechtigt"| N_PER_DE_WALTER_H_JONAS
    N_PER_DE_MANFRED_ROEDER["Manfred Roeder"]
    N_ORG_DE_DEUTSCHE_AKTIONSGRUPPEN["Deutsche Aktionsgruppen"]
    N_PER_DE_MANFRED_ROEDER -->|"leitete laut archivalischer Rekonstruktion die Anschlagsgruppe 1980"| N_ORG_DE_DEUTSCHE_AKTIONSGRUPPEN
    N_ORG_DE_DEUTSCHE_BUERGERINITIATIVE["Deutsche Bürgerinitiative"]
    N_PER_DE_MANFRED_ROEDER -->|"als Akteur der Deutschen Bürgerinitiative und ihrer berichteten Konteneingänge 1979/80 genannt"| N_ORG_DE_DEUTSCHE_BUERGERINITIATIVE
    N_PER_DE_HEINZ_LEMBKE["Heinz Lembke"]
    N_PER_DE_HEINZ_LEMBKE -->|"Kontakt zur Deutschen Bürgerinitiative laut Bundesregierung 1981"| N_ORG_DE_DEUTSCHE_BUERGERINITIATIVE
    N_PER_DE_ODFRIED_HEPP["Odfried Hepp"]
    N_PER_DE_HEINZ_LEMBKE -->|"Kontakt laut Bundestagsauskunft vom 25.11.1981"| N_PER_DE_ODFRIED_HEPP
    N_ORG_DE_DEUTSCH_RUSS_GEMEINSCHAFTSWERK["Deutsch-Russisches Gemeinschaftswerk"]
    N_PER_DE_MANFRED_ROEDER -->|"bei Gründung am 20.02.1993 laut Untersuchungsausschuss zum zweiten Vorsitzenden gewählt"| N_ORG_DE_DEUTSCH_RUSS_GEMEINSCHAFTSWERK
    N_ORG_DE_BUNDESWEHR["Bundeswehr"]
    N_ORG_DE_BUNDESWEHR -->|"überließ laut Ausschussbericht 1994 drei ausgesonderte Fahrzeuge und Werkzeuge unentgeltlich"| N_ORG_DE_DEUTSCH_RUSS_GEMEINSCHAFTSWERK
    N_PER_DE_MANFRED_ROEDER -->|"hielt laut Untersuchungsausschuss am 24.01.1995 Vortrag an der Führungsakademie"| N_ORG_DE_BUNDESWEHR
    N_PER_DE_NGUYEN_NGOC_CHAU["Nguyễn Ngọc Châu"]
    N_PER_DE_NGUYEN_NGOC_CHAU -->|"wurde am 22.08.1980 Opfer des Brandanschlags der Deutschen Aktionsgruppen in Hamburg-Billbrook"| N_ORG_DE_DEUTSCHE_AKTIONSGRUPPEN
    N_PER_DE_DO_ANH_LAN["Đỗ Anh Lân"]
    N_PER_DE_DO_ANH_LAN -->|"wurde Opfer des Brandanschlags am 22.08.1980; starb neun Tage später"| N_ORG_DE_DEUTSCHE_AKTIONSGRUPPEN
    N_ORG_DE_BDJ["Bund Deutscher Jugend"]
    N_ORG_DE_BDJ_TD["Technischer Dienst des Bundes Deutscher Jugend"]
    N_ORG_DE_BDJ -->|"Bundestagsausschuss bewertete 1953 die personelle und ideelle Überschneidung als weitgehend"| N_ORG_DE_BDJ_TD
    N_ORG_DE_BMG["Bundesministerium für gesamtdeutsche Fragen (1952)"]
    N_ORG_DE_BMG -->|"10.000 DM Bundeszuwendung für das BDJ-Pfingsttreffen 1952"| N_ORG_DE_BDJ
    N_ORG_DE_BMI["Bundesministerium des Innern (1952–1953)"]
    N_ORG_DE_BMI -->|"6.000 DM aus BMI-Mitteln für den BDJ, laut Egidi 21.10.1952"| N_ORG_DE_BDJ
    N_ORG_DE_BFV -->|"BfV hatte laut Egidi seit September 1951 Berichte über TD-Übungen bei Wald-Michelbach"| N_ORG_DE_BDJ_TD
    N_ORG_US_US_ARMY_GERMANY["US-amerikanische Armeestellen in Deutschland (1952)"]
    N_ORG_US_US_ARMY_GERMANY -->|"Hoegner berichtete Ausbildung und Unterstützung des TD durch US-Armeestellen, nicht durch die US-Zivilverwaltung"| N_ORG_DE_BDJ_TD
    N_ORG_DE_STOSSTRUPP_BZ["Stoßtrupp gegen bolschewistische Zersetzung"]
    N_ORG_DE_DHS["Deutscher Heimatschutz (Erlangen, 1951–1953)"]
    N_ORG_DE_STOSSTRUPP_BZ -->|"Hoegner bezeichnete den Deutschen Heimatschutz am 29.10.1952 als Unterorganisation des eigenständigen Stoßtrupps"| N_ORG_DE_DHS
    N_ORG_DE_STOSSTRUPP_BZ -->|"Laut Hoegner waren führende Funktionäre des Stoßtrupps zugleich Funktionäre des BDJ"| N_ORG_DE_BDJ
    N_ORG_US_CIC["U.S. Counter Intelligence Corps (CIC)"]
    N_ORG_DE_DHS -->|"Bayerische Ermittler ordneten 1952 eine bei DHS-Werbung genannte Referenznummer einer CIC-Dienststelle zu"| N_ORG_US_CIC
    N_ORG_DE_HE_LANDESREGIERUNG["Hessische Landesregierung"]
    N_ORG_DE_HE_LANDESREGIERUNG -->|"Verbot des BDJ im hessischen Landesgebiet am 8. Januar 1953"| N_ORG_DE_BDJ
    N_ORG_DE_BY_MINISTERRAT["Bayerischer Ministerrat"]
    N_ORG_DE_BY_MINISTERRAT -->|"Bayerischer Ministerratsbeschluss 13.01.1953 gegen den Stoßtrupp; Vollzug gesondert nachprüfen"| N_ORG_DE_STOSSTRUPP_BZ
    N_ORG_DE_BY_MINISTERRAT -->|"Bayerischer Ministerratsbeschluss 13.01.1953 gegen den Deutschen Heimatschutz"| N_ORG_DE_DHS
    N_ORG_DE_BY_MINISTERRAT -->|"Bayerischer Ministerrat erklärte am 20.01.1953 den TD zur verfassungswidrigen Organisation, BDJ-Entscheidung vertagt"| N_ORG_DE_BDJ_TD
    N_ORG_DE_BUNDESANWALTSCHAFT["Bundesanwaltschaft (1952–1953)"]
    N_CASE_DE_BDJ_TD_1950S["Technischer Dienst des Bundes Deutscher Jugend"]
    N_ORG_DE_BUNDESANWALTSCHAFT -->|"Laut bayerischem Ministerratsprotokoll 20.01.1953 erwog der Bundesanwalt eine Verfahrenseinstellung"| N_CASE_DE_BDJ_TD_1950S
    N_ORG_DE_FRANKFURT_GSTA["Generalstaatsanwaltschaft Frankfurt am Main (1952–1953)"]
    N_ORG_DE_FRANKFURT_GSTA -->|"Laut bayerischem Ministerratsprotokoll beantragte die Generalstaatsanwaltschaft Frankfurt eine Voruntersuchung"| N_CASE_DE_BDJ_TD_1950S
    N_ORG_US_OPC["Office of Policy Coordination (OPC)"]
    N_ORG_US_OPC -->|"CIA-Projektbericht vom 24.01.1951 beschreibt OPC-Subvention des BDJ, nach außen als private und industrielle Geldgeberbeiträge dargestellt"| N_ORG_DE_BDJ
    N_ORG_DE_LFV_BRANDENBURG["Landesamt für Verfassungsschutz Brandenburg"]
    N_PER_DE_CARSTEN_SZCZEPANSKI["Carsten Szczepanski (Piatto)"]
    N_ORG_DE_LFV_BRANDENBURG -->|"Führte Piatto 1994–2000 als Informanten; sein formalrechtlicher V-Mann-Verpflichtungsstatus ist davon getrennt"| N_PER_DE_CARSTEN_SZCZEPANSKI
    N_ORG_GB_NSM_1990S["National Socialist Movement (britische C18-Abspaltung)"]
    N_PER_DE_CARSTEN_SZCZEPANSKI -->|"PSF 2224 der staatlich geführten Quelle wurde laut Parlament als deutsche Kontaktstelle des britischen NSM beworben; keine MI5-Kante"| N_ORG_GB_NSM_1990S
    N_ORG_DE_COMBAT18_2013["Combat 18 Deutschland (Vereinsstruktur ab 2013)"]
    N_PER_GB_WILLIAM_BROWNING["William Wilf Browning"]
    N_ORG_DE_COMBAT18_2013 -->|"BVerwG berücksichtigte 2020 regelmäßige Kontakte zu William Browning, keine britische Dienstanweisung"| N_PER_GB_WILLIAM_BROWNING
    N_ORG_US_CIA -->|"übernahm 1949 die amerikanische Aufsicht und Unterstützung"| N_ORG_DE_ORGANISATION_GEHLEN
    N_PER_DE_EMIL_AUGSBURG["Emil Augsburg"]
    N_PER_DE_EMIL_AUGSBURG -->|"war nach seiner SS-/RSHA-Tätigkeit im Gehlen-Netz beschäftigt"| N_ORG_DE_ORGANISATION_GEHLEN
    N_PER_DE_HEINZ_FELFE["Heinz Felfe"]
    N_PER_DE_HEINZ_FELFE -->|"arbeitete im Dienst und zugleich als sowjetischer Doppelagent"| N_ORG_DE_BND
    N_ORG_DE_SPD["Sozialdemokratische Partei Deutschlands (SPD)"]
    N_ORG_DE_ORGANISATION_GEHLEN -->|"spähte nach archivgestützter Forschung die politische Opposition aus"| N_ORG_DE_SPD
    N_ORG_US_CIG["Central Intelligence Group (CIG)"]
    N_ORG_US_CIG -->|"bezeichnete Operation Rusty 1947 als potenzielle Widerstandsgruppe und empfahl Auflösung"| N_ORG_DE_ORGANISATION_GEHLEN
    N_PRG_DE_ATLANTIK_BRUECKE_NEW_BRIDGE["Atlantik-Brücke New Bridge Program"]
    N_ORG_DE_ATLANTIK_BRUECKE -->|"betreibt New Bridge Program (New Bridge to Germany seit 2021)"| N_PRG_DE_ATLANTIK_BRUECKE_NEW_BRIDGE
    N_ORG_US_HALLE_FOUNDATION["The Halle Foundation"]
    N_ORG_US_HALLE_FOUNDATION -->|"bewilligte 47.525 USD für New Bridge 2022; keine ausgezahlte Summe nachgewiesen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_US_HALLE_FOUNDATION -->|"bewilligte 40.000 USD für New Bridge 2023; keine ausgezahlte Summe nachgewiesen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_JOACHIM_HERZ_STIFTUNG["Joachim Herz Stiftung"]
    N_ORG_DE_JOACHIM_HERZ_STIFTUNG -->|"fördert New Bridge to the U.S. und gemeinsam mit ERP New Bridge to Germany; Einzelbetrag offen"| N_PRG_DE_ATLANTIK_BRUECKE_NEW_BRIDGE
    N_PRG_US_CIA_KMMANLY["CIA/OPC-Projekt KMMANLY"]
    N_ORG_US_OPC -->|"führte laut CIA-Akten das übergeordnete verdeckte Einflussprojekt"| N_PRG_US_CIA_KMMANLY
    N_PRG_US_CIA_QKSNITCH["CIA-Teilprojekt QKSNITCH"]
    N_PRG_US_CIA_KMMANLY -->|"umfasste das GfW-Teilprojekt QKSNITCH"| N_PRG_US_CIA_QKSNITCH
    N_ORG_DE_GFW_1952["Gesellschaft für Wehrkunde (historischer Verein)"]
    N_PRG_US_CIA_QKSNITCH -->|"CIA-Abschlussbericht beziffert die projektbezogene Förderung auf insgesamt 240.858 DM; Einzelbuchungen und Anlage D offen"| N_ORG_DE_GFW_1952
    N_ORG_DE_DSZ_1952["Deutsche Soldaten-Zeitung (1952/53)"]
    N_PRG_US_CIA_KMMANLY -->|"CIA-Monatsberichte schildern verdeckte Unterstützung und redaktionelle Leitlinien"| N_ORG_DE_DSZ_1952
    N_ORG_DE_EWK_1952["Europäische Wehr-Korrespondenz (1952)"]
    N_PRG_US_CIA_KMMANLY -->|"CIA-Monatsbericht dokumentiert drei Auflagen zu je 5.000 und behauptet acht Zeitungsnachdrucke; Redaktionen unbekannt"| N_ORG_DE_EWK_1952
    N_ORG_DE_WWR_1952["Wehrwissenschaftliche Rundschau (1952)"]
    N_PRG_US_CIA_KMMANLY -->|"CIA-Monatsbericht beschreibt die finanzierte Publikation und Weiterverteilung"| N_ORG_DE_WWR_1952
    N_PER_DE_WILHELM_CLASSEN["Wilhelm Classen"]
    N_ORG_DE_STIFTERVERBAND_1952["Stifterverband für die Deutsche Wissenschaft (1952/53)"]
    N_PER_DE_WILHELM_CLASSEN -->|"laut CIA-QKSNITCH-Abschlussbericht Mittelsmann einer verdeckten Weiterleitung, nicht unabhängig bankgeprüft"| N_ORG_DE_STIFTERVERBAND_1952
    N_ORG_DE_STIFTERVERBAND_1952 -->|"CIA berichtet eine verdeckte Geldweiterleitung an das Münchner GfW-Konto; originale Kontoauszüge offen"| N_ORG_DE_GFW_1952
    N_ORG_DE_BUNDESPRESSEAMT_1953["Presse- und Informationsamt der Bundesregierung (1953)"]
    N_ORG_DE_WWR_1952 -->|"laut CIA-Monatsbericht 300 Exemplare des zwölfseitigen Nachdrucks an das Bundespresseamt verteilt"| N_ORG_DE_BUNDESPRESSEAMT_1953
    N_PER_DE_OTTO_LENZ["Otto Lenz"]
    N_PER_DE_OTTO_LENZ -->|"CIA-Bericht Februar 1953 nennt erneute Zusage von 10.000 DM monatlich; Auszahlung nicht nachgewiesen"| N_ORG_DE_DSZ_1952
    N_ORG_DE_BUNDESPRESSEAMT_1953 -->|"heutige GSP beschreibt einen Finanzierungsvertrag von Januar 1953; Originalvertrag und Auszahlungen noch ungeprüft"| N_ORG_DE_GFW_1952
    N_ORG_US_WASHINGTON_POST_COMPANY["The Washington Post Company (historischer Rechtsträger)"]
    N_ORG_US_AMERICAN_FRIENDS_BILDERBERG["American Friends of Bilderberg Inc."]
    N_ORG_US_WASHINGTON_POST_COMPANY -->|"Form 990-PF Schedule B: Unternehmenszahlung 25.000 USD im Steuerjahr 2008; PDF-Spenderzeile bildseitig noch nicht unabhängig bestätigt"| N_ORG_US_AMERICAN_FRIENDS_BILDERBERG
    N_ORG_US_WASHINGTON_POST_COMPANY -->|"Form 990-PF Schedule B: Unternehmenszahlung 25.000 USD im Steuerjahr 2009; PDF-Spenderzeile bildseitig noch nicht unabhängig bestätigt"| N_ORG_US_AMERICAN_FRIENDS_BILDERBERG
    N_PER_US_DONALD_E_GRAHAM["Donald E. Graham"]
    N_PER_US_DONALD_E_GRAHAM -->|"2010er Steuererklärung nennt Donald Graham als individuellen Geldgeber von 25.000 USD; Namensidentität mit SEC-CEO nicht eindeutig codiert"| N_ORG_US_AMERICAN_FRIENDS_BILDERBERG
    N_PER_US_DONALD_E_GRAHAM -->|"Chairman und CEO laut SEC Form 10-K 2010"| N_ORG_US_WASHINGTON_POST_COMPANY
    N_PER_US_PETER_THIEL["Peter Thiel"]
    N_PER_US_PETER_THIEL -->|"NCCS-Version des IRS Schedule B 2025: namentliche Zuwendung 1.000.000 USD"| N_ORG_US_AMERICAN_FRIENDS_BILDERBERG
    N_PER_US_ALEXANDER_KARP["Alexander Karp"]
    N_PER_US_ALEXANDER_KARP -->|"NCCS-Version des IRS Schedule B 2025: namentliche Zuwendung 500.000 USD"| N_ORG_US_AMERICAN_FRIENDS_BILDERBERG
    N_PER_GB_JOHN_MICKLETHWAIT["John Micklethwait"]
    N_PER_GB_JOHN_MICKLETHWAIT -->|"Director in der US-Form-990-PF-Organliste 2025; keine eigene Geldzuwendung daraus abgeleitet"| N_ORG_US_AMERICAN_FRIENDS_BILDERBERG
    N_PER_GB_JOHN_MICKLETHWAIT -->|"Auf offizieller Bilderberg-Steering-Committee-Seite am 29.10.2026 genannt; konkrete Berufungsdaten offen"| N_ORG_INT_BILDERBERG_MEETINGS
    N_ORG_US_BLOOMBERG_LP["Bloomberg L.P."]
    N_PER_GB_JOHN_MICKLETHWAIT -->|"Editor-in-Chief von Bloomberg, laut offizieller Bilderberg-Gremienliste am 29.10.2026"| N_ORG_US_BLOOMBERG_LP
    N_PER_US_PETER_THIEL -->|"Originalbild Form 990-PF 2010, Schedule B Part I Position 5: namentlich Peter Thiel, 50.000 USD; keine individuelle Ausweisnummer"| N_ORG_US_AMERICAN_FRIENDS_BILDERBERG
    N_ORG_GB_BILDERBERG_CHARITY_272706["The Bilderberg Association (Charity 272706, historisch)"]
    N_ORG_GB_BILDERBERG_CHARITY_272706 -->|"Bilanz 2013er UK-Konferenz: £459.839 Aufwendungen, davon £320.000 Security und £139.839 Organisation; konkrete Empfänger offen"| N_ORG_INT_BILDERBERG_MEETINGS
    N_ORG_GB_HERTFORDSHIRE_POLICE["Hertfordshire Constabulary"]
    N_ORG_GB_HOME_OFFICE["UK Home Office"]
    N_ORG_GB_HERTFORDSHIRE_POLICE -->|"FOI 29091: £527.762 Sonderförderung für Op Discuss/Bilderberg 2013/14 beantragt; Decision Pending, keine Auszahlung nachgewiesen"| N_ORG_GB_HOME_OFFICE
    N_PER_GB_JOHN_SAWERS["Sir John Sawers"]
    N_ORG_GB_NEWBRIDGE_ADVISORY_LTD_11853148["Newbridge Advisory Limited (11853148)"]
    N_PER_GB_JOHN_SAWERS -->|"Director seit Unternehmensgründung am 28.02.2019, Companies House"| N_ORG_GB_NEWBRIDGE_ADVISORY_LTD_11853148
    N_ORG_GB_BILDERBERG_UK_LTD_12988319["The Bilderberg Association UK Limited (12988319)"]
    N_PER_GB_JOHN_SAWERS -->|"Director seit 02.11.2020; 2023 ebenfalls durch BP-AGM-Governancebericht bestätigt"| N_ORG_GB_BILDERBERG_UK_LTD_12988319
    N_PER_GB_SUSAN_JEAN_MINTON_BEDDOES["Susan Jean Minton Beddoes (Zanny Minton Beddoes)"]
    N_PER_GB_SUSAN_JEAN_MINTON_BEDDOES -->|"Susan Jean Minton Beddoes: Director seit 02.11.2020 laut Companies House"| N_ORG_GB_BILDERBERG_UK_LTD_12988319
    N_ORG_GB_THE_ECONOMIST["The Economist"]
    N_PER_GB_SUSAN_JEAN_MINTON_BEDDOES -->|"Zanny Minton Beddoes als Economist-Chefredakteurin; Zuordnung zur Register-Namensform Susan Jean stark gestützt"| N_ORG_GB_THE_ECONOMIST
    N_PER_GB_SUSAN_JEAN_MINTON_BEDDOES -->|"Als Zanny Minton Beddoes in aktueller offizieller Steering-Liste; Startdatum und exakte amtliche Identitätskennung offen"| N_ORG_INT_BILDERBERG_MEETINGS
    N_ORG_GB_NEWBRIDGE_2022_SPONSOR_UNKNOWN["Newbridge Advisory (Sponsorbezeichnung im Lammy-Register 2022)"]
    N_PER_GB_DAVID_LAMMY["David Lammy"]
    N_ORG_GB_NEWBRIDGE_2022_SPONSOR_UNKNOWN -->|"Parlamentsakte: 'Newbridge Advisory' erstattet am 08.06.2022 £5.669,57 für Bilderberg-Flug und Unterkunft; konkrete Ltd-Firmennummer im Sponsoreneintrag fehlt"| N_PER_GB_DAVID_LAMMY
    N_ORG_GB_BILDERBERG_2022_SPONSOR_UNKNOWN["Bilderberg Association (Sponsorbezeichnung im Lammy-Register 2022)"]
    N_ORG_GB_BILDERBERG_2022_SPONSOR_UNKNOWN -->|"2022er 'Bilderberg Association': geschätzte £536,58 für Transfers und Mahlzeiten, kein Geldtransfer; juristischer Sponsor unbestimmt"| N_PER_GB_DAVID_LAMMY
    N_PER_GB_DAVID_LAMMY -->|"Bilderberg-Konferenz Washington, 02.–05.06.2022, im House-of-Commons-Register erklärt"| N_ORG_INT_BILDERBERG_MEETINGS
    N_ORG_GB_COMMONS_STANDARDS_COMMISSIONER["Parliamentary Commissioner for Standards (House of Commons)"]
    N_ORG_GB_COMMONS_STANDARDS_COMMISSIONER -->|"2022: verspätete Bilderberg-Reiseangabe verletzt Paragraph 14 Commons Code; unbeabsichtigt, geringes Gewicht, per Rectification erledigt"| N_PER_GB_DAVID_LAMMY
    N_PER_GB_JOHN_SAWERS -->|"Companies House PSC: seit 02.11.2020 mehr als 25 bis höchstens 50 Prozent Stimmrechte sowie Recht auf Bestellung und Abberufung von Directors"| N_ORG_GB_BILDERBERG_UK_LTD_12988319
    N_PER_GB_SUSAN_JEAN_MINTON_BEDDOES -->|"Companies House PSC: seit 02.11.2020 mehr als 25 bis höchstens 50 Prozent Stimmrechte sowie Recht auf Bestellung und Abberufung von Directors"| N_ORG_GB_BILDERBERG_UK_LTD_12988319
    N_ORG_IT_BANCO_AMBROSIANO_SPA_1979["Banco Ambrosiano S.p.A. (Mailand; historische Gesellschaft)"]
    N_ORG_INT_INTERALPHA_BANKENKOOPERATION["Inter-Alpha Group (Gruppo di Banche Inter-Alpha)"]
    N_ORG_IT_BANCO_AMBROSIANO_SPA_1979 -->|"Februar/März 1979 als Mitglied des Inter-Alpha-Bankenverbunds im eigenen historischen Werbeinserat benannt; unabhängiger Rechtsstatus der Banken"| N_ORG_INT_INTERALPHA_BANKENKOOPERATION
    N_ORG_NL_NEDERLANDSCHE_MIDDENSTANDSBANK["Nederlandsche Middenstandsbank N.V. (NMB)"]
    N_ORG_NL_NEDERLANDSCHE_MIDDENSTANDSBANK -->|"NMB Amsterdam im Banco-Ambrosiano-Inserat 1979 ausdrücklich als selbständiges Inter-Alpha-Mitglied aufgeführt"| N_ORG_INT_INTERALPHA_BANKENKOOPERATION
    N_ORG_UY_BANCO_FINANCIERO_SUDAMERICANO["Banco Financiero Sudamericano (BAFISUD)"]
    N_ORG_NL_NEDERLANDSCHE_MIDDENSTANDSBANK -->|"NMB-Mehrheitserwerb im März 1983; Carrió zitiert 78,79 Prozent Aktien und N$ 1 nominellen Anteilspreis, Bank 1984 beansprucht inzwischen 100 Prozent"| N_ORG_UY_BANCO_FINANCIERO_SUDAMERICANO
    N_ORG_UY_BANCO_CENTRAL_URUGUAY["Banco Central del Uruguay (BCU)"]
    N_ORG_UY_BANCO_CENTRAL_URUGUAY -->|"BCU-Kauf von Problemforderungen: Carrió nennt Vertrag 09.01.1984 über rund 93,7 Mio. USD nach seiner Umrechnung; Vaz/Banda nennen rund 106 Mio. USD Nominalforderungen 1982/83; Beträge nicht als identisch bewiesen"| N_ORG_UY_BANCO_FINANCIERO_SUDAMERICANO
    N_ORG_FR_CREDIT_COMMERCIAL_DE_FRANCE_SA["Crédit Commercial de France S.A. (Paris)"]
    N_ORG_FR_CREDIT_COMMERCIAL_DE_FRANCE_SA -->|"Crédit Commercial de France S.A. Paris als selbständige Mitgliedsbank im Banco-Ambrosiano-Inserat 1979 benannt; nicht die spätere Schweizer Aktiehalterin"| N_ORG_INT_INTERALPHA_BANKENKOOPERATION
    N_ORG_CH_CREDIT_COMMERCIAL_DE_FRANCE_SUISSE_SA["Crédit Commercial de France (Suisse) S.A. (Genf)"]
    N_ORG_FR_CREDIT_COMMERCIAL_DE_FRANCE_SA -->|"Banca d'Italia bezeichnet den Genfer Rechtsträger Crédit Commercial de France (Suisse) S.A. ausdrücklich als schweizerische Tochter der französischen Bank; direkte Stimmrechtsquote nicht veröffentlicht"| N_ORG_CH_CREDIT_COMMERCIAL_DE_FRANCE_SUISSE_SA
    N_ORG_LU_BANCO_AMBROSIANO_HOLDING_SA["Banco Ambrosiano Holding S.A. (Luxemburg)"]
    N_ORG_IT_BANCO_AMBROSIANO_SPA_1979 -->|"Banco-Ambrosiano-Eigeninserat 1979 listet die Luxemburger Holding in gesonderter Rubrik Controllate; nicht als Inter-Alpha-Mitglied"| N_ORG_LU_BANCO_AMBROSIANO_HOLDING_SA
    N_ORG_BS_BANCO_AMBROSIANO_OVERSEAS["Banco Ambrosiano Overseas (Nassau; vormals Cisalpine Overseas Bank)"]
    N_ORG_LU_BANCO_AMBROSIANO_HOLDING_SA -->|"Banca-d'Italia-Inspektionsmaterial bezeichnet den Banco Ambrosiano Overseas Nassau (früher Cisalpine Overseas) als von der Luxemburger Ambrosiano-Holding kontrolliert; Eigentumsregister nicht separat eingesehen"| N_ORG_BS_BANCO_AMBROSIANO_OVERSEAS
    N_ORG_BS_BANCO_AMBROSIANO_OVERSEAS -->|"Banca d'Italia: Cisalpine/Banco Ambrosiano Overseas Nassau hielt etwa 1978 und noch im geschilderten Interbankenkontext Juni 1980 5,5 Prozent am Kapital von BAFISUD Montevideo; Minderheit ist keine belegte Mehrheitskontrolle"| N_ORG_UY_BANCO_FINANCIERO_SUDAMERICANO
    N_ORG_PA_BAFISUD_CORPORATION_SA["BAFISUD Corporation S.A. (Panama)"]
    N_ORG_UY_BANCO_FINANCIERO_SUDAMERICANO -->|"Die Bankaufsicht nennt BAFISUD Corporation Panama eine mit BAFISUD Montevideo verbundene Finanzgesellschaft; Eigentumsquote, Treuhandgeber und effektiver Finanzierer blieben ungeklärt"| N_ORG_PA_BAFISUD_CORPORATION_SA
    N_ORG_IT_LA_CENTRALE_FINANZIARIA_SPA["La Centrale Finanziaria S.p.A. (Mailand)"]
    N_ORG_IT_BANCO_AMBROSIANO_SPA_1979 -->|"Banca d'Italia nennt La Centrale als Finanzgesellschaft des Ambrosiano-Umfelds; kein hier separat ermittelter direkter 100-Prozent-Beteiligungsvertrag"| N_ORG_IT_LA_CENTRALE_FINANZIARIA_SPA
    N_ORG_IT_LA_CENTRALE_FINANZIARIA_SPA -->|"September/Oktober 1978: La Centrale verkauft 4,5 Mio. Credito-Varesino-Aktien (12,5 Prozent des Varesino-Kapitals) für laut Banca d'Italia 26,6 Mrd. Lire; der tatsächliche Geldgeber hinter der Panama-Gesellschaft ist unbekannt"| N_ORG_PA_BAFISUD_CORPORATION_SA
    N_ORG_IT_CREDITO_VARESINO_SPA["Credito Varesino S.p.A. (Varese)"]
    N_ORG_PA_BAFISUD_CORPORATION_SA -->|"4,5 Mio. Aktien entsprechend 12,5 Prozent des Credito-Varesino-Kapitals auf BAFISUD Corporation Panama 1978 indossiert; Banca d'Italia hält treuhänderische Namenshaltung für möglich"| N_ORG_IT_CREDITO_VARESINO_SPA
    N_ORG_PA_BAFISUD_CORPORATION_SA -->|"31.03.1981: 44 Zertifikate Nr. 00204-00247 zu je 100.000 Credito-Varesino-Aktien (4,4 Mio.) auf Schweizer CCF umgeschrieben; deren Brief vom 01.04. behauptet fehlendes Finanzgeschäft, nicht unabhängig geprüft"| N_ORG_CH_CREDIT_COMMERCIAL_DE_FRANCE_SUISSE_SA
    N_ORG_CH_CREDIT_COMMERCIAL_DE_FRANCE_SUISSE_SA -->|"Schweizer CCF ab 31.03.1981 eingetragene Halterin von 4,4 Mio. Credito-Varesino-Aktien; im Laufe 1981/82 teilweise veräußert; wirtschaftlicher Auftraggeber nicht identifiziert"| N_ORG_IT_CREDITO_VARESINO_SPA
    N_ORG_IT_CREDITO_VARESINO_SPA -->|"Zwei unterschiedliche Credito-Varesino-Interbankeinlagen bei BAFISUD: 200.000 USD ab 20.06.1980 (3 Monate) und 300.000 USD ab 25.09.1980 bis 29.12.1980; keine zeitgleiche 500.000-USD-Position ableitbar"| N_ORG_UY_BANCO_FINANCIERO_SUDAMERICANO
    N_ORG_INT_BCCI["BCCI-Gruppe (Bank of Credit and Commerce International)"]
    N_ORG_AN_CCAH["Credit and Commerce American Holdings N.V. (CCAH)"]
    N_ORG_INT_BCCI -->|"verdeckte wirtschaftliche Beteiligung über Treuhänder; 1998 gerichtlich auf 61,156 % der CCAH-Anteile rekonstruiert, 1991 Fed-Mindestbefund 25 %"| N_ORG_AN_CCAH
    N_ORG_US_FIRST_AMERICAN_BANKSHARES["First American Bankshares"]
    N_ORG_AN_CCAH -->|"CCAH war die Mutterholding von First American Bankshares; Beteiligung nicht als unmittelbares BCCI-Eigentum der Bank ausweisen"| N_ORG_US_FIRST_AMERICAN_BANKSHARES
    N_ORG_US_TREASURY["U.S. Department of the Treasury"]
    N_ORG_US_CIA -->|"Senatsrekonstruktion: CIA-Erkenntnisse zum BCCI-/First-American-Eigentum Anfang 1985 an Treasury-Nachrichtendienstkontakte; Originalmemorandum fehlt"| N_ORG_US_TREASURY
    N_ORG_US_OCC["Office of the Comptroller of the Currency (OCC)"]
    N_ORG_US_CIA -->|"US-Senat rekonstruierte OCC als Empfänger früher CIA-Erkenntnisse zu BCCIs verdecktem US-Bankeigentum; tatsächliche Weiterverarbeitung ungeklärt"| N_ORG_US_OCC
    N_ORG_US_FEDERAL_RESERVE["Federal Reserve System (US-Bankaufsicht)"]
    N_ORG_US_FEDERAL_RESERVE -->|"29.07.1991 formelle Aufsichtsverfahren wegen verheimlichter CCAH-Beteiligungen angekündigt; angestrebte 200 Mio. USD Geldbuße nicht mit Zahlung gleichsetzen"| N_ORG_INT_BCCI
    N_ORG_US_DOJ["U.S. Department of Justice"]
    N_ORG_US_DOJ -->|"US-Justiz gab Dezember 1991 BCCI-Schuldbekenntnisvereinbarung bekannt; Gericht nahm am 24.01.1992 Schuldbekenntnisse von vier Gesellschaften an"| N_ORG_INT_BCCI
    N_PER_DE_HERMANN_SCHMITZ["Hermann Schmitz (1881–1960)"]
    N_ORG_DE_IG_FARBEN["I.G. Farbenindustrie AG (historischer Konzern)"]
    N_PER_DE_HERMANN_SCHMITZ -->|"1925 Finanz- und Auslandschef, 1935 bis 1945 Vorstandsvorsitzender; nicht jede Einzelentscheidung persönlich zurechenbar"| N_ORG_DE_IG_FARBEN
    N_PER_DE_AUGUST_VON_KNIERIEM["August von Knieriem (1887–1978)"]
    N_PER_DE_AUGUST_VON_KNIERIEM -->|"laut Nürnberger Protokoll Unterzeichner der beiden I.G.-Verträge NI-10550 und NI-10430 vom 09.11.1929"| N_ORG_DE_IG_FARBEN
    N_ORG_US_STANDARD_OIL_NEW_JERSEY["Standard Oil Company of New Jersey (historisch)"]
    N_ORG_DE_IG_FARBEN -->|"09.11.1929 Four-Party Agreement und Division of Fields Agreement über Patente, Technologien und Geschäftsfelder; durch Nürnberger Prozessakten dokumentiert"| N_ORG_US_STANDARD_OIL_NEW_JERSEY
    N_PER_DE_HERMANN_SCHMITZ -->|"unterzeichnete laut Prozessprotokoll 1929 als I.G.-Vertreter die Standard-Oil-Vertragsdokumente; kein privates Finanzierungsverhältnis daraus abgeleitet"| N_ORG_US_STANDARD_OIL_NEW_JERSEY
    N_PER_DE_AUGUST_VON_KNIERIEM -->|"war laut Prozessprotokoll 1929 im Namen von IG Farben Mitunterzeichner des Standard-IG-Vertrags und der Geschäftsfeld-Abgrenzung"| N_ORG_US_STANDARD_OIL_NEW_JERSEY
    N_ORG_CH_IG_CHEMIE_INTERHANDEL["IG Chemie Basel / Interhandel (historische Schweizer Holding)"]
    N_ORG_DE_IG_FARBEN -->|"1928/29 Gründung und durch Optionen, Dividenden- und Vorzugsstimmrechte wirksame IG-Bindung; laut UEK im Mai 1940 bedingungslos aufgehoben"| N_ORG_CH_IG_CHEMIE_INTERHANDEL
    N_PER_DE_HERMANN_SCHMITZ -->|"als IG-Finanzchef Initiator der Gründung der Basler Finanzholding 1928/29, laut unabhängiger Schweizer Expertenkommission"| N_ORG_CH_IG_CHEMIE_INTERHANDEL
    N_ORG_US_GAF_HISTORIC["General Aniline & Film Corporation (GAF, historisch)"]
    N_ORG_CH_IG_CHEMIE_INTERHANDEL -->|"hielt US-Chemiefabriken, ab 1939 zu General Aniline & Film zusammengefasst; 1942 in den USA beschlagnahmt"| N_ORG_US_GAF_HISTORIC
    N_ORG_CH_SBG_HISTORIC["Schweizerische Bankgesellschaft (SBG, historisch)"]
    N_ORG_CH_SBG_HISTORIC -->|"seit 1961 alleinige Kontrolle laut UEK, 1967 Fusion mit Interhandel; keine Fortsetzung deutschen IG-Eigentums daraus abgeleitet"| N_ORG_CH_IG_CHEMIE_INTERHANDEL
    N_ORG_INT_BIS["Bank für Internationalen Zahlungsausgleich (BIZ/BIS)"]
    N_PER_DE_HERMANN_SCHMITZ -->|"US National Archives führen Schmitz im historischen BIZ-Verwaltungsrat; genaue Amtsjahre und Beschlüsse nicht daraus ermittelt"| N_ORG_INT_BIS
    N_ORG_DE_DRESDNER_BANK_1933["Dresdner Bank (historische Bank, Frankfurt 1933)"]
    N_ORG_DE_IG_FARBEN -->|"Schreiben IG-Farben-Bankabteilung vom 27.02.1933 wies die Dresdner Bank zur Zahlung von 400.000 Reichsmark an"| N_ORG_DE_DRESDNER_BANK_1933
    N_ORG_DE_DELBRUECK_SCHICKLER_1933["Delbrück, Schickler & Co. (historisches Bankhaus)"]
    N_ORG_DE_DRESDNER_BANK_1933 -->|"laut Nürnberger Exhibit NI-391 400.000 RM für das Nationale-Treuhand-Konto bei Delbrück, Schickler & Co. als Zahlung angewiesen"| N_ORG_DE_DELBRUECK_SCHICKLER_1933
    N_PRG_DE_NATIONALE_TREUHAND_1933["Konto Nationale Treuhand (Wahlkampffonds 1933)"]
    N_ORG_DE_DELBRUECK_SCHICKLER_1933 -->|"Bankhaus als Empfänger für das Konto Nationale Treuhand bezeichnet; Konto der Wahlkampffinanzierung im Februar 1933"| N_PRG_DE_NATIONALE_TREUHAND_1933
    N_ORG_DE_ANORGANA["Anorgana GmbH (historische IG-Farben-Gesellschaft)"]
    N_PER_DE_AUGUST_VON_KNIERIEM -->|"laut eigener Aussage ab Frühjahr 1940 Aufsichtsratsmitglied, 1943er Protokoll NI-7377 behandelt; konkrete Produktionsweisungen nicht belegt"| N_ORG_DE_ANORGANA
    N_ORG_US_DOD["U.S. Department of Defense"]
    N_PRG_UA_BIOSAFETY_COOP["USA–Ukraine: biologische Gefahrenabwehr und Laborsicherheit (historisches Kooperationsprogramm)"]
    N_ORG_US_DOD -->|"US-Verteidigungsministerium erklärte am 09.06.2022, es habe über zwei Jahrzehnte 46 ukrainische Labor-, Gesundheits- und Diagnostikstellen bei Biosicherheit/Krankheitsüberwachung unterstützt; ukrainischer Betrieb laut US-Angabe, kein SARS-CoV-2-Transferbeleg"| N_PRG_UA_BIOSAFETY_COOP
    N_ORG_GB_COUNCIL_OF_STATE_1649["Englischer Council of State (1649)"]
    N_PER_GB_ANTONIO_FERNANDES_CARVAJAL["António Fernandes Carvajal (gest. 1659)"]
    N_ORG_GB_COUNCIL_OF_STATE_1649 -->|"1649 erhielt Carvajal laut archivnaher Edition als einer von fünf Londoner Kaufleuten einen staatlichen Getreideliefervertrag für die Armee; keine belegte Finanzierung der Hinrichtung Karls I."| N_PER_GB_ANTONIO_FERNANDES_CARVAJAL
    N_PER_GB_OLIVER_CROMWELL["Oliver Cromwell (1599–1658)"]
    N_ORG_GB_PROTECTORATE_1653["Englisches Protektorat unter Oliver Cromwell (1653–1658)"]
    N_PER_GB_OLIVER_CROMWELL -->|"Am 16.12.1653 als Lord Protector eingesetzt; keine aus dem Amt allein ableitbare Weisung über einzelne Handelsverträge"| N_ORG_GB_PROTECTORATE_1653
    N_ORG_GB_PROTECTORATE_1653 -->|"Im Juli 1655 erhielten Carvajal und seine zwei Söhne laut Wolf-Edition im Protektorat einen Denization-Status; keine bewiesene Gegenleistung für die Hinrichtung von 1649"| N_PER_GB_ANTONIO_FERNANDES_CARVAJAL
    N_PER_DE_FRIEDRICH_MERZ["Friedrich Merz"]
    N_ORG_US_ATLANTIK_BRUECKE_FRIENDS_EIN202174611["Friends of the Atlantik-Bruecke Ev Inc (New York, EIN 20-2174611)"]
    N_PER_DE_FRIEDRICH_MERZ -->|"IRS-abgeleitete 2021er US-990-EZ-Auswertung nennt Friedrich Merz als Director des rechtlich eigenständigen US-Friends-Vereins; Originalzeile hier nicht bildgeprüft, laut 2022er Erfassung bis Mai 2022; keine heutige Funktion belegt"| N_ORG_US_ATLANTIK_BRUECKE_FRIENDS_EIN202174611
    N_PER_DE_WALTHER_FUNK["Walther Funk (1890–1960)"]
    N_PER_DE_WALTHER_FUNK -->|"BIZ-Jahresbericht 1939: Reichsbankpräsident Walther Funk war ex-officio Verwaltungsrat; kein Beleg einer individuellen BIZ-Goldweisung daraus"| N_ORG_INT_BIS
    N_PER_DE_KURT_VON_SCHROEDER["Kurt Freiherr von Schröder (1889–1966)"]
    N_PER_DE_KURT_VON_SCHROEDER -->|"1939 ausdrücklich im BIZ-Verwaltungsrat gelistet; seine separate SS-Finanzvermittlung 1943 ist damit nicht als BIZ-Beschluss bewiesen"| N_ORG_INT_BIS
    N_PER_DE_EMIL_PUHL["Emil Puhl (1889–1962)"]
    N_PER_DE_EMIL_PUHL -->|"BIZ-Jahresbericht 1939 nennt Emil Puhl nur unter Stellvertreter, nicht unter ordentlichen Verwaltungsräten"| N_ORG_INT_BIS
    N_PER_DE_WALTHER_FUNK -->|"Funk berief laut 9. BIZ-Jahresbericht nach Übernahme des Reichsbankpräsidiums 1939 den IG-Farben-Chef Schmitz anstelle von Paul Reusch in den BIZ-Verwaltungsrat; kein Beleg eines gemeinsamen SS-Zahlungsentscheids"| N_PER_DE_HERMANN_SCHMITZ
    N_ORG_DE_REICHSBANK_HISTORIC["Deutsche Reichsbank (historisch, 1933–1945)"]
    N_PER_DE_WALTHER_FUNK -->|"Funk wurde im Januar 1939 Reichsbankpräsident, im selben Bericht als BIZ-Mitglied von Amts wegen bezeichnet"| N_ORG_DE_REICHSBANK_HISTORIC
    N_PER_DE_EMIL_PUHL -->|"Puhl 1939 kommissarischer Reichsbank-Stellvertreter, am 08.08.1940 formell Vizepräsident; von seinem BIZ-Stellvertretermandat getrennt"| N_ORG_DE_REICHSBANK_HISTORIC
    N_ORG_GB_BANK_OF_ENGLAND_HISTORIC["Bank of England (historische Kontenfunktion 1939)"]
    N_ORG_GB_BANK_OF_ENGLAND_HISTORIC -->|"Bei der Bank of England geführtes BIZ-Goldkonto: tschechoslowakisches Zentralbankgold wurde im März 1939 nach unter Zwang erteilter Anweisung auf ein Reichsbankkonto umgebucht; keine freiwillige Schenkung"| N_ORG_INT_BIS
    N_ORG_INT_BIS -->|"BIZ veranlasste März 1939 nach deutscher Besetzung Prags die Umbuchung tschechoslowakischer Goldreserven von ihrem Bank-of-England-Konto zur Reichsbank; BIS erkennt die später festgestellte Nötigung an"| N_ORG_DE_REICHSBANK_HISTORIC
    N_ORG_DE_REICHSBANK_HISTORIC -->|"BIS-Archivrekonstruktion: von der Reichsbank stammende Goldzahlungen 1939–45 enthielten ca. 3,7 Tonnen später als geraubtes belgisches/niederländisches Notenbankgold ermittelte Reserven; BIS restituierte 1948, nicht mit Melmer-Opfergold gleichgesetzt"| N_ORG_INT_BIS
    N_ORG_CH_SNB_HISTORIC["Schweizerische Nationalbank (SNB, historische Goldgeschäfte)"]
    N_ORG_DE_REICHSBANK_HISTORIC -->|"UEK: Reichsbank lieferte während des Kriegs Gold im Wert von 1,6–1,7 Mrd. CHF an SNB; 1,2 Mrd. auf SNB-Eigenrechnung, übriges teils Depotgold; nicht jede Lieferung war Raubgold"| N_ORG_CH_SNB_HISTORIC
    N_PRG_DE_HIMMLER_SONDERKONTO_S_1943["Sonderkonto S des Himmler-Freundeskreises (1943)"]
    N_PER_DE_KURT_VON_SCHROEDER -->|"Schröders Schreiben an Himmler EC-453 vom 21.09.1943 übermittelte eine Sonderkonto-S-Beitragsliste von insgesamt 1.100.000 RM; getrennte Einzelkontobelege liegen hier nicht vor"| N_PRG_DE_HIMMLER_SONDERKONTO_S_1943
    N_ORG_DE_IG_FARBEN -->|"EC-453 weist für 1943 über Bütefisch und Hermann Schmitz 100.000 RM der IG Farben als beim Sonderkonto S eingegangenen Beitrag aus; kein unabhängig eingesehener Einzelbankbeleg und keine belegte konkrete Verwendung"| N_PRG_DE_HIMMLER_SONDERKONTO_S_1943
    N_PER_DE_HEINRICH_HIMMLER["Heinrich Himmler (1900–1945)"]
    N_PRG_DE_HIMMLER_SONDERKONTO_S_1943 -->|"Schröders Brief EC-453: 1943 auf Sonderkonto S gesammelte 1,1 Mio. RM für besondere Aufgaben Himmlers bereitgestellt; konkreter Endverwendungsnachweis offen"| N_PER_DE_HEINRICH_HIMMLER
    N_ORG_DE_DEST_SS_HISTORIC["Deutsche Erd- und Steinwerke GmbH (DEST, SS-Betrieb)"]
    N_PER_DE_WALTHER_FUNK -->|"Ministerien-Urteil: Funk bewilligte 1939 einen 8-Mio.-RM-DEST-Finanzierungsrahmen und unterzeichnete am 19.05.1941 weiteren 8-Mio.-RM-Kreditauftrag; Kreditrahmen nicht mit vollständiger Auszahlung gleichgesetzt"| N_ORG_DE_DEST_SS_HISTORIC
    N_ORG_DE_DEGO_HISTORIC["Deutsche Golddiskontbank (DEGO, historisch)"]
    N_ORG_DE_DEGO_HISTORIC -->|"1939 laut Ministerien-Urteil: 8 Mio. RM aus Mitteln des Reichswirtschaftsministeriums bei der DEGO als Sicherheit für DEST-Finanzierung deponiert, nicht Nachweis des ganzen ausgezahlten Darlehens"| N_ORG_DE_DEST_SS_HISTORIC
    N_PER_DE_OSWALD_POHL["Oswald Pohl (1892–1951)"]
    N_PER_DE_EMIL_PUHL -->|"Puhl berichtet 1946 über heimlich organisierte Reichsbank-Annahme von SS-Gold, KZ-Opfer-Schmuck, Zahngold und Devisen nach Abstimmung mit Oswald Pohl; Tribunal verurteilte Puhl wegen wissender Verwertung unter Count 5, nicht wegen Tötungen"| N_PER_DE_OSWALD_POHL
    N_ORG_IT_ENI_1978["Ente Nazionale Idrocarburi (ENI, historisch 1978–1982)"]
    N_ORG_BS_TRADINVEST_ENI["Tradinvest Bank and Trust Company of Nassau Ltd. (ENI)"]
    N_ORG_IT_ENI_1978 -->|"ENI-Originalauskunft 1982 benennt Tradinvest Nassau als eigene Finanztochter; Darlehensentscheidungen formal durch deren Verwaltungsrat, nicht unmittelbar der ENI-Giunta zugeschrieben"| N_ORG_BS_TRADINVEST_ENI
    N_ORG_NI_AMBROSIANO_MANAGUA["Ambrosiano Group Banco Comercial S.A., Managua"]
    N_ORG_BS_TRADINVEST_ENI -->|"ENI-Unterlagen: 31.05.1979 12,5 Mio. USD-Darlehen an Ambrosiano Managua, am 30.10.1979 in 6,5 Mio. Andino und 6 Mio. Overseas umverteilt; dies sind keine drei addierbaren Darlehenszahlungen"| N_ORG_NI_AMBROSIANO_MANAGUA
    N_ORG_PE_AMBROSIANO_ANDINO["Banco Ambrosiano Andino S.A., Lima"]
    N_ORG_BS_TRADINVEST_ENI -->|"1979er Tradinvest-Darlehensposition aus 12,5 Mio. USD an Managua laut ENI-Abrechnung auf 6,5 Mio. USD für Banco Ambrosiano Andino Lima aufgeteilt, keine zusätzliche zweite 6,5-Mio.-Auszahlung"| N_ORG_PE_AMBROSIANO_ANDINO
    N_ORG_BS_TRADINVEST_ENI -->|"1979er Tradinvest-Darlehensposition aus 12,5 Mio. USD an Managua laut ENI-Abrechnung zu 6 Mio. USD auf Ambrosiano Overseas Nassau umgeordnet; Umverteilung ist kein dritter Zahlungseingang"| N_ORG_BS_BANCO_AMBROSIANO_OVERSEAS
    N_ORG_BS_TRADINVEST_ENI -->|"Teodori-P2-Minderheitsbericht 1984 führt getrennt von der 6-Mio.-Umverteilung einen Tradinvest-Overseas-Vertrag über 25 Mio. USD vom 31.05.1979 und eine Valuta 11.06.1979 auf; vollständiges Bankjournal hier nicht geprüft"| N_ORG_BS_BANCO_AMBROSIANO_OVERSEAS
    N_ORG_BS_TRADINVEST_ENI -->|"ENI-Dokumente und Teodori-Tabelle: eigenständiger Andino-Vertrag 01.12.1980 über 50 Mio. USD Nominalanleihe, angegebene Auszahlung 08.12.1980; ENI-Risikoposition 48 Mio., kein Beleg für spätere PSI-Zahlung"| N_ORG_PE_AMBROSIANO_ANDINO
    N_PER_INT_PIERRE_W_SIEGENTHALER["Pierre W. Siegenthaler"]
    N_PER_INT_PIERRE_W_SIEGENTHALER -->|"ENI-Originalunterlagen nennen Pierre W. Siegenthaler in Tradinvest-Verwaltungsratslisten 1979 und 1980; Teilnahme an konkreter Abstimmung oder Sondervorteil nicht einzeln belegt"| N_ORG_BS_TRADINVEST_ENI
    N_PER_INT_PIERRE_W_SIEGENTHALER -->|"Banca-d'Italia-Inspektionsanhang 1978 führt Pierre W. Siegenthaler als Präsidenten der Cisalpine Overseas Bank Nassau; Amtszeit nach 1978 bedarf gesonderter Prüfung"| N_ORG_BS_BANCO_AMBROSIANO_OVERSEAS
    N_PER_INT_PIERRE_W_SIEGENTHALER -->|"Banca-d'Italia-Inspektionsanhang 1978 nennt Siegenthaler als Secretary von Ambrosiano Group Banco Comercial Managua; keine persönliche Zahlungsausführung daraus bewiesen"| N_ORG_NI_AMBROSIANO_MANAGUA
    N_ORG_IT_MAE_1982["Italienisches Außenministerium (Ministero degli Affari Esteri, 1982)"]
    N_PER_INT_PIERRE_W_SIEGENTHALER -->|"Italienisches Ministerialdekret 30.06.1982 benennt Siegenthaler bereits als ehrenamtlichen Konsularagenten in Nassau mit begrenzten Befugnissen; keine nachgewiesene Nutzung des Amtes für Ambrosiano-Kredite"| N_ORG_IT_MAE_1982
    N_ORG_BS_BANCO_AMBROSIANO_OVERSEAS -->|"P2-Minderheitsbericht 1984 beschreibt für 1980 einen mit 'Sudam' verbundenen 21-Mio.-USD-Kredit Overseas Nassau zu BAFISUD Corporation; Zeuge Botta erinnerte Nassau/Managua. Vertrag, Valuta, Identität letzter Begünstigter und PSI-Endzahlung nicht durch Bankkonto belegt"| N_ORG_PA_BAFISUD_CORPORATION_SA
    N_ORG_DE_LANDESREGIERUNG_BRANDENBURG["Landesregierung Brandenburg (Aktenzugangsverfahren 2003/04)"]
    N_PER_DE_KERSTIN_KAISER_NICHT["Kerstin Kaiser-Nicht"]
    N_ORG_DE_LANDESREGIERUNG_BRANDENBURG -->|"Innenministerium verweigerte am 06.11.2003 PKK-Mitglied Kerstin Kaiser-Nicht Akteneinsicht im Fall Toni S.; VerfGBbg 6/04 stellte am 09.12.2004 wegen fehlender einzelfallbezogener Abwägung eine Verletzung von Art. 56 Abs. 3 LV fest; keine automatische Herausgabe angeordnet"| N_PER_DE_KERSTIN_KAISER_NICHT
    N_PER_DE_HEINZ_VIETZE["Heinz Vietze"]
    N_ORG_DE_LANDESREGIERUNG_BRANDENBURG -->|"Innenministerium verweigerte am 06.11.2003 auch Heinz Vietze Akteneinsicht; VerfGBbg 6/04 bestätigte 2004 die Verweigerung für den nicht zur PKK gehörenden Abgeordneten als verfassungsgemäß"| N_PER_DE_HEINZ_VIETZE
    N_ORG_DE_VERFG_BRANDENBURG["Verfassungsgericht des Landes Brandenburg"]
    N_ORG_DE_VERFG_BRANDENBURG -->|"Urteil VfGBbg 6/04 vom 09.12.2004: unzureichend begründete Verweigerung gegenüber Kaiser-Nicht verfassungswidrig; Ablehnung gegenüber Vietze hatte Bestand; keine Beurteilung der NaBe-Warnkette oder eines 2003er Strafurteils"| N_ORG_DE_LANDESREGIERUNG_BRANDENBURG
    N_PER_DE_CHRISTIAN_K_2001["Christian K. (anonymisierte Quelle Brandenburg, 2001)"]
    N_ORG_DE_LFV_BRANDENBURG -->|"Brandenburger grünes Sondervotum 2019 beschreibt Christian K. 2001 als LfV-Quelle; vor der Durchsuchung 17.02. sollte sein Quellenführer warnen; ob die Nennung des konkreten Termins behördlich angeordnet wurde, blieb streitig"| N_PER_DE_CHRISTIAN_K_2001
    N_PER_DE_SVEN_SCH_2001["Sven Sch. (anonymisierter Adressat einer Warnung, 2001)"]
    N_PER_DE_CHRISTIAN_K_2001 -->|"Laut grünem Sondervotum/rekonstruierter TKÜ warnte Christian K. Sven Sch. am 06.02.2001 15:54 vor einer für 17.02. geplanten Durchsuchung; diese wurde auf 07.02. vorgezogen. Originalmitschnitt und tatsächlicher Beweismittelverlust hier nicht nachgewiesen"| N_PER_DE_SVEN_SCH_2001
    N_PER_DE_KARLHEINZ_SCHREIBER["Karlheinz Schreiber"]
    N_PER_DE_WALTHER_LEISLER_KIEP["Walther Leisler Kiep (1926–2016)"]
    N_PER_DE_KARLHEINZ_SCHREIBER -->|"Bundestagsbericht 14/9300 rekonstruiert Schreibers Bitte vom 20.02.1991 an CDU-Schatzmeister Kiep, vor der Entscheidung über Fuchs-Spürpanzer an Saudi-Arabien politisch bei Kohl einzuwirken; keine nachgewiesene Atlantik-Brücke-Briefkopfverwendung 1991"| N_PER_DE_WALTHER_LEISLER_KIEP
    N_PER_DE_KARLHEINZ_SCHREIBER -->|"Schreiber bat Kiep mit Schreiben vom 23.04.1993 als Bear-Head/Thyssen-Lobbyist, Kohl um politische Unterstützung des kanadischen TH-495-Vorhabens zu ersuchen; kein erfolgreicher Beschaffungsauftrag aus dieser Anfrage belegt"| N_PER_DE_WALTHER_LEISLER_KIEP
    N_PER_DE_HELMUT_KOHL["Helmut Kohl (1930–2017)"]
    N_PER_DE_WALTHER_LEISLER_KIEP -->|"Kiep leitete am 27.04.1993 Schreibers TH-495-Vorstoß auf Briefkopf der Atlantik-Brücke an Kohl weiter (eigene Zeugenaussage). Brief vom 28.05.1993 verweist auf eine von Kohl vorgelesene Stellungnahme; keine vereinsseitige Autorisierung oder erfolgreiches Rüstungsgeschäft dadurch bewiesen"| N_PER_DE_HELMUT_KOHL
    N_PER_DE_WALTHER_LEISLER_KIEP -->|"Atlantik-Brücke-Jahresbericht zum 30.06.2009 trägt die Unterschrift Walther Leisler Kieps als Ehrenvorsitzendem; nicht gleichbedeutend mit einem Vorstandsbeschluss über seinen TH-495-Lobbybrief von 1993"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PER_DE_KARLHEINZ_SCHREIBER -->|"Bundestags-Untersuchungsausschuss Drs. 14/9300 nennt Schreiber im Zusammenhang mit den frühen 1990er Jahren Mitglied der Atlantik-Brücke; Höhe eines Vereinsbeitrags oder Vorstandsvollmacht nicht nachgewiesen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_THYSSEN_1991["Thyssen-Konzern (historisch, 1991–1993)"]
    N_ORG_PA_ATG_1991["A.T.G. (panamaische Gesellschaft, 1991)"]
    N_ORG_DE_THYSSEN_1991 -->|"Bundestagsausschuss Drs. 14/9300 S. 374 stellte 11 Mio. DM Thyssen-Zufluss vom 02.08.1991 auf A.T.G.-Schweizer Bankkonto fest, aus Saudi-Arabien-Geschäft für 36 Fuchs-Spürpanzer; nicht 11 Mio. DM Vereinszuwendung"| N_ORG_PA_ATG_1991
    N_ORG_PA_ATG_1991 -->|"Bundestagsbericht 14/9300 bezeichnet Schreiber als wirtschaftlich Berechtigten hinter der panamaischen A.T.G. mit Konto beim Schweizerischen Bankverein; keine rechtliche Eigentümerschaft von Atlantik-Brücke oder CDU an der A.T.G. daraus abgeleitet"| N_PER_DE_KARLHEINZ_SCHREIBER
    N_PER_DE_KARLHEINZ_SCHREIBER -->|"Bundestagsbericht 14/9300 S. 374 stellt Übergabe von 1 Mio. DM in bar durch Schreiber an CDU-Schatzmeister Kiep am 26.08.1991 in St. Margrethen fest; dies ist derselbe CDU-Parteispendevorgang, keine unabhängige Atlantik-Brücke-Spende"| N_PER_DE_WALTHER_LEISLER_KIEP
    N_ORG_DE_CDU_1991["Christlich Demokratische Union Deutschlands (CDU, 1991)"]
    N_PER_DE_WALTHER_LEISLER_KIEP -->|"Bundestagsbericht: 1 Mio. DM aus dem Schreiber/Thyssen-Geldweg gelangten 1991 über Kiep und den Treuhänder Weyrauch verdeckt zur CDU. Identisch mit der Schreiber-Kiep-Bargeldübergabe, nicht erneut zu addieren und keine nachgewiesene Vereinszuwendung"| N_ORG_DE_CDU_1991
    N_ORG_DE_AUSWAERTIGES_AMT_2008["Auswärtiges Amt (Sponsor 2008/09)"]
    N_ORG_DE_AUSWAERTIGES_AMT_2008 -->|"Atlantik-Brücke-Jahresbericht Juni 2008–Juni 2009 nennt das Auswärtige Amt ausdrücklich unter den Sponsoren; konkrete Haushaltsstelle, Zahlbetrag und Gegenleistungen im Beleg offen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_DEUTSCHE_BANK_2008["Deutsche Bank (Sponsor im Atlantik-Brücke-Jahresbericht 2008/09)"]
    N_ORG_DE_DEUTSCHE_BANK_2008 -->|"Atlantik-Brücke-Jahresbericht 2008/09 nennt Deutsche Bank als Sponsor; Betrag, Rechtsform der Unterstützung und konkrete Gegenleistung nicht angegeben"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_DZ_BANK_2008["DZ BANK (Sponsor 2008/09)"]
    N_ORG_DE_DZ_BANK_2008 -->|"Jahresbericht Atlantik-Brücke 2008/09 nennt DZ BANK ausdrücklich unter acht Sponsoren, ohne individuellen Betrag oder Zweckvertrag"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_MM_WARBURG -->|"Atlantik-Brücke-Jahresbericht 2008/09 nennt M. M. Warburg Bank unter den Sponsoren; Sponsorennennung beweist keinen bezifferten Geldtransfer oder Einfluss auf konkrete Politikentscheidungen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_BUNDESBANK_2008["Deutsche Bundesbank (Sponsor 2008/09)"]
    N_ORG_DE_BUNDESBANK_2008 -->|"Jahresbericht Atlantik-Brücke 2008/09 nennt Deutsche Bundesbank als Sponsor; genaue Unterstützungsart und Betrag sowie heutige Förderung nicht daraus ableitbar"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_VOLKSWAGEN_2008["Volkswagen (Sponsor 2008/09)"]
    N_ORG_DE_VOLKSWAGEN_2008 -->|"Atlantik-Brücke bezeichnet Volkswagen im historischen Jahresbericht 2008/09 ausdrücklich als Sponsor; kein dokumentierter Einzelbetrag oder Kauf politischer Entscheidungen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_STIFTUNG_VAN_MEETEREN["Stiftung van Meeteren (Sponsor 2008/09)"]
    N_ORG_DE_STIFTUNG_VAN_MEETEREN -->|"Atlantik-Brücke-Jahresbericht 2008/09 nennt Stiftung van Meeteren als Sponsor; Stiftungsbewilligung und individueller Geldfluss nicht ausgewiesen"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_BERTELSMANN_STIFTUNG_2008["Bertelsmann Stiftung (Sponsor 2008/09)"]
    N_ORG_DE_BERTELSMANN_STIFTUNG_2008 -->|"Bertelsmann Stiftung wird in der Sponsorenliste des Atlantik-Brücke-Jahresberichts 2008/09 genannt, ohne ausgewiesenen Förderbetrag und ohne Beleg einer konkreten Einflussanweisung"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_DE_DEUTSCHE_BANK_2008 -->|"Atlantik-Brücke-Jahresbericht 2008/09 S. 82–83: XVII. Expertengespräch mit U.S. European Command und Bundeswehrführung am 16.09.2008 auf Einladung der Deutschen Bank in ihrer Berliner Hauptstadtrepräsentanz; Gastgeberrolle ist kein Beleg einer Waffenbeschaffungsentscheidung"| N_ORG_DE_ATLANTIK_BRUECKE
    N_PRG_DE_AB_JOURNALISTS_1983_1992["Atlantik-Brücke-Journalistenreisen für US-Medienschaffende 1983–1992"]
    N_ORG_DE_ATLANTIK_BRUECKE -->|"Pechels Brief vom 23.01.1992 als Atlantik-Brücke-Kuratoriumsmitglied beschreibt seit 1983 organisierte US-Journalistenreisen mit laut Organisator 121 Teilnehmenden bis 1991; vollständige Namens- und Artikelprüflisten liegen hier nicht vor"| N_PRG_DE_AB_JOURNALISTS_1983_1992
    N_ORG_DE_ZEIT_STIFTUNG_1991["ZEIT-Stiftung Ebelin und Gerd Bucerius (Förderbericht 1991)"]
    N_ORG_DE_ZEIT_STIFTUNG_1991 -->|"ZEIT-Stiftungs-Chronik führt für 1991 eine Unterstützung des Atlantik-Brücke-Journalistenreiseprogramms über 10.000 DM auf; nicht mit Zahlungen von Bosch oder GMF zu addieren, die im Brief ohne Betrag erwähnt werden"| N_PRG_DE_AB_JOURNALISTS_1983_1992
    N_ORG_DE_ROBERT_BOSCH_STIFTUNG["Robert Bosch Stiftung"]
    N_ORG_DE_ROBERT_BOSCH_STIFTUNG -->|"Pechel nennt die Robert Bosch Stiftung im reproduzierten Schreiben vom Januar 1992 als Förderer des Atlantik-Brücke-Journalistenreiseprogramms; Einzeljahr, Geldsumme und tatsächlicher Zahlungslauf nicht dokumentiert"| N_PRG_DE_AB_JOURNALISTS_1983_1992
    N_ORG_US_GMF_2012["German Marshall Fund of the United States (GMF)"]
    N_ORG_US_GMF_2012 -->|"Pechel nennt German Marshall Fund 1992 als Förderer des Atlantik-Brücke-Journalistenreiseprogramms; der Betrag und das genaue Zuwendungsjahr dieser historischen Förderung sind nicht beziffert und nicht mit IRS-Grants von 2012 gleichzusetzen"| N_PRG_DE_AB_JOURNALISTS_1983_1992
    N_PER_DE_PETER_E_PECHEL["Peter E. Pechel"]
    N_PER_DE_PETER_E_PECHEL -->|"Peter E. Pechel nennt sich im am 23.01.1992 reproduzierten Schreiben Mitglied des Kuratoriums der Atlantik-Brücke; seine Angaben zu Teilnehmerzahlen bleiben Organisatorberichte"| N_ORG_DE_ATLANTIK_BRUECKE
    N_ORG_US_ACG_2012["American Council on Germany (ACG)"]
    N_ORG_US_GMF_2012 -->|"GMF meldete in IRS Form 990 Schedule I für 2012 50.000 USD Geldzuschuss an American Council on Germany (EIN 13-1889074), Zweck Transatlantic Dialogue; keine direkte Atlantik-Brücke-Zahlung aus dieser Zeile"| N_ORG_US_ACG_2012
    N_ORG_US_AICGS_2012["American Institute for Contemporary German Studies (AICGS)"]
    N_ORG_US_GMF_2012 -->|"GMF Form 990 Schedule I 2012 nennt 50.000 USD Geldzuschuss an AICGS (EIN 52-1309525), Zweck Transatlantic Dialogue; getrennt vom gleich hohen ACG-Zuschuss"| N_ORG_US_AICGS_2012
    N_ORG_US_FORMER_CONGRESS_MEMBERS_2012["U.S. Association of Former Members of Congress"]
    N_ORG_US_GMF_2012 -->|"GMF Form 990 Schedule I 2012 nennt 90.000 USD Geldzuschuss an U.S. Association of Former Members of Congress (EIN 54-0883744) für Transatlantic Dialogue; keine Zahlung an deutsches Journalistenreiseprogramm hieraus abgeleitet"| N_ORG_US_FORMER_CONGRESS_MEMBERS_2012
    N_PRG_US_ARTHUR_BURNS_FELLOWSHIP_2012["Arthur Burns Fellowship (2012, US-Steuerfall)"]
    N_ORG_US_GMF_2012 -->|"GMF Form 990 Schedule I 2012 erfasst 20.000 USD Geldzuschuss an Arthur Burns Fellowship (EIN 54-1629976) für Transatlantic Dialogue; kein Beleg einer inhaltlich beauftragten journalistischen Veröffentlichung"| N_PRG_US_ARTHUR_BURNS_FELLOWSHIP_2012
    N_PER_IT_LICIO_GELLI["Licio Gelli (1919–2015)"]
    N_ORG_IT_LOGGIA_P2_1970_1981["Loggia massonica Propaganda 2 (P2, historisch)"]
    N_PER_IT_LICIO_GELLI -->|"Der P2-Untersuchungsbericht 1984 beschreibt Licio Gelli als maßgeblichen Leiter der historischen Loge; daraus folgt kein individueller Beweis für jeden bei Rizzoli untersuchten Bankvorgang oder für Anschlagsweisungen"| N_ORG_IT_LOGGIA_P2_1970_1981
    N_ORG_IT_RIZZOLI_EDITORE_1975_1984["Rizzoli Editore S.p.A. (Verlagsgruppe historisch 1975–1984)"]
    N_ORG_IT_LOGGIA_P2_1970_1981 -->|"Die Anselmi-Kommission beschreibt für 1975–1981 Gelli und Ortolani als Koordinatoren eines Finanzierungs- und Einflussmechanismus im Rizzoli-Konzern; dies ist ihr Befund, kein hier unabhängig bewiesener Einzelbefehl an Journalisten"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_ORG_IT_CORRIERE_DELLA_SERA_1980["Corriere della Sera (italienische Zeitung, 1980)"]
    N_ORG_IT_RIZZOLI_EDITORE_1975_1984 -->|"Historische Rizzoli-Verlagsgruppe als Trägerin des Corriere della Sera; die Anselmi-Kommission bewertet den finanziellen Druck und die redaktionelle Einwirkung im konkreten historischen Zeitraum, nicht eine ständige Weisung an jeden Artikel"| N_ORG_IT_CORRIERE_DELLA_SERA_1980
    N_PER_IT_ANGELO_RIZZOLI["Angelo Rizzoli (1943–2013)"]
    N_PER_IT_ANGELO_RIZZOLI -->|"Angelo Rizzoli als historischer Verlagsvertreter an der Kapital- und Sanierungsstruktur beteiligt; Originalvertrag vom 18.09.1980 und Paraphengutachten nennen ihn unter den beteiligten Personen"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_PER_IT_BRUNO_TASSAN_DIN["Bruno Tassan Din"]
    N_PER_IT_BRUNO_TASSAN_DIN -->|"Bruno Tassan Din wird von der P2-Kommission als Generaldirektor der Rizzoli-Gruppe und Beteiligter an der Vereinbarung 1980 aufgeführt; die Rolle belegt keine einzelne Kontotransaktion"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_PER_IT_UMBERTO_ORTOLANI["Umberto Ortolani (1913–2002)"]
    N_PER_IT_UMBERTO_ORTOLANI -->|"Nach Anselmi-Mehrheitsbericht trat Umberto Ortolani 1978 in den Rizzoli-Verwaltungsrat ein; diese Organrolle beweist allein keine konkrete Auslandszahlung"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_PER_IT_ROBERTO_CALVI["Roberto Calvi (1920–1982)"]
    N_PER_IT_ROBERTO_CALVI -->|"Die parlamentarische P2-Untersuchung beschreibt Roberto Calvi als Bankmanager und Finanzierungsakteur im Banco-Ambrosiano-Komplex; seine Signatur 1980 ist von einem separat ausgezahlten Kredit zu unterscheiden"| N_ORG_IT_BANCO_AMBROSIANO_SPA_1979
    N_ORG_IT_AMBROSIANO_BANKS_1980["Banken des Banco-Ambrosiano-Konzerns (historisch 1980)"]
    N_ORG_IT_AMBROSIANO_BANKS_1980 -->|"Anselmi-Bericht 1984, gedruckte S. 122: Banken des Ambrosiano-Verbunds gewährten Rizzoli Editore Finanzierung über 22,5 Milliarden Lire zur Rückzahlung älterer Agnelli-Verpflichtungen. Einzelbank und tatsächliche Valuta hier nicht durch separate Bankbelege geprüft"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_ORG_IT_LA_CENTRALE_FINANZIARIA_SPA -->|"Die Anselmi-Kommission schildert im Rizzoli-Sanierungsprozess eine auf La Centrale Finanziaria S.p.A. lautende 40-Prozent-Aktienposition; der genaue Vollzug jeder wirtschaftlichen Eigentümerstufe ist nur mit Aktienbuch und Treuhandverträgen prüfbar"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_ORG_IT_LOGGIA_P2_1970_1981 -->|"Anselmi-Bericht 1984 bezeichnet die von Gelli und Ortolani betriebene Bestellung des Chefredakteurs Di Bella sowie redaktionelle Einwirkungen als Teil des P2-Einflusses; Beweisrang parlamentarische Bewertung, keine nachgewiesene Steuerung jedes Corriere-Beitrags"| N_ORG_IT_CORRIERE_DELLA_SERA_1980
    N_DOC_IT_RIZZOLI_P2_AGREEMENT_1980["Rizzoli-P2-Sanierungsvereinbarung vom 18.09.1980 (Reperto 1/C)"]
    N_PER_IT_LICIO_GELLI -->|"Original Sanierungsvereinbarung vom 18.09.1980 und Perrella-Gutachten ordnen die Paraphen Licio Gelli zu; intern abweichende Januar-Angaben im Gutachten, September durch Vertragsdatum und Dezembernachtrag gestützt; kein Kontobeleg"| N_DOC_IT_RIZZOLI_P2_AGREEMENT_1980
    N_PER_IT_UMBERTO_ORTOLANI -->|"Perrella-Gutachten ordnet Umberto Ortolani zu den fünf Paraphierenden des Sanierungsdokuments 18.09.1980; die Unterschrift bedeutet keinen unabhängig verifizierten späteren Mitteltransfer"| N_DOC_IT_RIZZOLI_P2_AGREEMENT_1980
    N_PER_IT_ROBERTO_CALVI -->|"Originalvertrag 18.09.1980 und Paraphengutachten führen Roberto Calvi als Beteiligten; vertragliche Mitwirkung und finanzielle Auszahlung sind zwei unterschiedliche Beweisfragen"| N_DOC_IT_RIZZOLI_P2_AGREEMENT_1980
    N_PER_IT_ANGELO_RIZZOLI -->|"Angelo Rizzoli wurde vom Originalvertrag und Sachverständigen den Paraphen des Sanierungsentwurfs vom 18.09.1980 zugeordnet; ohne damit die tatsächliche Durchführung der geplanten Aktienverteilung zu behaupten"| N_DOC_IT_RIZZOLI_P2_AGREEMENT_1980
    N_PER_IT_BRUNO_TASSAN_DIN -->|"Original-Paraphenbefund zu Bruno Tassan Din auf Sanierungsvereinbarung vom 18.09.1980; November-/Dezember-Umsetzung und gezahlte Kautionssumme nicht aus der Paraphe selbst abgeleitet"| N_DOC_IT_RIZZOLI_P2_AGREEMENT_1980
    N_DOC_IT_RIZZOLI_P2_AGREEMENT_1980 -->|"Reperto 1/C: Rizzoli-Sanierungsplan 18.09.1980 mit vorgesehenem Aktienmodell 40/10,2/40/9,8 Prozent und geplantem Premio; Nachtrag 18.12.1980 verlängerte bis 31.03.1981, ohne vollständigen Nachweis aller Geld- und Eigentumsübertragungen"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_DOC_IT_RIZZOLI_CARACCIOLO_SCALFARI_PACT_1979["Pressevereinbarung Rizzoli–Caracciolo–Scalfari vom 05.07.1979"]
    N_PER_IT_ANGELO_RIZZOLI -->|"Unterzeichnete Rizzoli–Caracciolo–Scalfari-Pressevereinbarung vom 05.07.1979 benennt Angelo Rizzoli als Partei; die Vereinbarung über nicht-feindliche Darstellung ersetzt keinen Nachweis der späteren redaktionellen Durchführung"| N_DOC_IT_RIZZOLI_CARACCIOLO_SCALFARI_PACT_1979
    N_PER_IT_BRUNO_TASSAN_DIN -->|"Bruno Tassan Din ist auf dem 05.07.1979 unterzeichneten Pressevertrag als Rizzoli-Vertreter beteiligt; der gezeichnete Wortlaut belegt keine von Gelli vermittelte Banco-Ambrosiano-Zusage"| N_DOC_IT_RIZZOLI_CARACCIOLO_SCALFARI_PACT_1979
    N_PER_IT_CARLO_CARACCIOLO["Carlo Caracciolo (1925–2008)"]
    N_PER_IT_CARLO_CARACCIOLO -->|"Carlo Caracciolo unterzeichnete am 05.07.1979 eine verlagsübergreifende Pressekooperationsvereinbarung; seine spätere Aussage 1983 über bestrittenen Vollzug und fehlende Gelli-Kontakte ist davon getrennt"| N_DOC_IT_RIZZOLI_CARACCIOLO_SCALFARI_PACT_1979
    N_PER_IT_EUGENIO_SCALFARI["Eugenio Scalfari (1924–2022)"]
    N_PER_IT_EUGENIO_SCALFARI -->|"Eugenio Scalfari war 1979 Vertragsunterzeichner. In seiner Aussage vom 13.05.1981 bestritt er, dass Bankzugangs- und Wettbewerbsverbotszusätze aus einer Gelli-Notiz Teil des unterzeichneten Endtextes waren"| N_DOC_IT_RIZZOLI_CARACCIOLO_SCALFARI_PACT_1979
    N_DOC_IT_RIZZOLI_CARACCIOLO_SCALFARI_PACT_1979 -->|"Unterzeichneter Vertrag 05.07.1979 regelt gegebenenfalls gemeinsame Presseinvestitionen, Konsultationen und Bemühen um objektive nicht-feindliche Berichterstattung zwischen Verlagen; unbewiesene redaktionelle Weisung und bestrittene Banco-Ambrosiano-Zusatzklausel nicht als Vertragsinhalt modelliert"| N_ORG_IT_RIZZOLI_EDITORE_1975_1984
    N_ORG_DE_BMWI_2019["Bundesministerium für Wirtschaft und Energie (BMWi, 2019)"]
    N_PRG_DE_ERP_TRANSATLANTIK_2019["Deutsches Programm für transatlantische Begegnung (ERP-Sondervermögen)"]
    N_ORG_DE_BMWI_2019 -->|"ERP-Wirtschaftsplangesetz 2019 Titel 681 03-029: BMWi bewilligt im Einvernehmen mit interministeriellem Ausschuss; Bundesansatz 3,6 Mio. EUR für das gesamte Transatlantik-Begegnungsprogramm, weder ACG-Bewilligung noch tatsächlich ausgezahlter ACG-Betrag"| N_PRG_DE_ERP_TRANSATLANTIK_2019
    N_PRG_DE_ERP_TRANSATLANTIK_2019 -->|"ACG-Jahresbericht 2018 gedruckte S. 19 führt European Recovery Program – Transatlantic Program in Kategorie '$50,000 and above' als Institutional/Grant Support (blauer Punkt); Kategoriebetrag ist kein geprüfter Kontotransfer und keinem einzelnen Projekt zugeordnet"| N_ORG_US_ACG_2012
    N_PRG_US_ACG_CITIES_2019["ACG Transatlantic Cities of Tomorrow – Digitalization and Future of Work (2019)"]
    N_PRG_DE_ERP_TRANSATLANTIK_2019 -->|"ACG nennt für das 2019er Transatlantic Cities of Tomorrow-Programm in USA (29.04.–04.05.) und Deutschland (30.06.–06.07.) Unterstützung über das Bundes-ERP-Programm des BMWi; beide Reisen gehören zu einem Förderprogramm, nicht zu zwei nachgewiesenen Bundesüberweisungen"| N_PRG_US_ACG_CITIES_2019
    N_ORG_US_ACG_2012 -->|"ACG organisierte laut zwei offiziellen Eigenberichten 2019 das Austauschprogramm mit 16 Teilnehmenden bei einer USA-Reise Ende April/Anfang Mai und einem Gegenbesuch in Deutschland Anfang Juli; Teilnehmerzahl nicht doppelt als 32 individuelle Personen gezählt"| N_PRG_US_ACG_CITIES_2019
    N_PRG_US_ACG_CITIES_2019 -->|"ACG-Gegenbesuchsbericht 2019 beschreibt Delegationskontakt mit Vertretern des BMWi zu Digitalisierung und Industrie 4.0 in Berlin; kein Nachweis einer Gesetzesänderung, Förderentscheidung im Gespräch oder individuellen Gegenleistung"| N_ORG_DE_BMWI_2019
    N_ORG_DE_BDI_2019["Bundesverband der Deutschen Industrie (BDI, 2019)"]
    N_PRG_US_ACG_CITIES_2019 -->|"ACG berichtet einen Berliner Austausch der 16-köpfigen Delegation mit Vertretern des Bundesverbands der Deutschen Industrie zur Digitalisierungsstrategie 2019; kein belegter Lobbyerfolg oder gemeinsam formulierter Gesetzestext"| N_ORG_DE_BDI_2019
    N_PER_DE_MARJA_LIISA_VOELLERS_2019["Marja-Liisa Völlers (Bundestagsabgeordnete 2019)"]
    N_PER_DE_MARJA_LIISA_VOELLERS_2019 -->|"Die damalige Bundestagsabgeordnete Marja-Liisa Völlers diskutierte laut ACG-Projektbericht im Juli 2019 mit Austauschdelegierten die Modernisierung beruflicher Bildung in digitalisierter Arbeitswelt; kein Nachweis einer dadurch ausgelösten parlamentarischen Initiative"| N_PRG_US_ACG_CITIES_2019
    N_PRG_US_ACG_WARBURG_2018["ACG Eric M. Warburg Chapters – ERP-finanzierte Rednertouren (2018)"]
    N_PRG_DE_ERP_TRANSATLANTIK_2019 -->|"ACG-Jahresbericht 2018, gedruckte S. 9: ERP Program for Transatlantic Encounters unterstützte ausdrücklich zehn Rednertouren der Warburg-Chapters-Reihe Restoring Trust Through Dialogue; mehr als 70 Chapters-Veranstaltungen sind keine 70 ERP-finanzierten Reisen"| N_PRG_US_ACG_WARBURG_2018
    N_ORG_US_ACG_2012 -->|"ACG-Jahresbericht 2018 dokumentiert eigene Eric-M.-Warburg-Chapters mit 21 regionalen Gruppen und zehn ERP-geförderten Speaker Tours. Nennung eines einzelnen Referenten auf derselben Seite beweist keine persönliche öffentliche Zahlung"| N_PRG_US_ACG_WARBURG_2018
    N_ORG_CH_UBS_GENEVA_1980["Union de Banques Suisses (UBS Genf, historische Kontoführung 1980/81)"]
    N_ORG_CH_UBS_GENEVA_1980 -->|"UBS Genf bestätigte im am 11.05.1981 veröffentlichten Rechtshilfe-Originalbrief Licio Gelli als Inhaber der Kontenkennungen 596.757.K.J. 60 T und 525.779.X.S. 60 R; keine Anschlagsfinanzierungs-Zweckbindung durch diese Kontoinhabernennung"| N_PER_IT_LICIO_GELLI
    N_PER_IT_MARCO_CERUTI_1980["Marco Ceruti (historischer UBS-Kontoinhaber)"]
    N_ORG_CH_UBS_GENEVA_1980 -->|"UBS Genf nannte Marco Ceruti im Originalbrief 11.05.1981 als Kontoinhaber 525.366.B.W. 60 A und 525.367.B.X. 60 D, die laut Brief geschlossen waren; diese Kontokennungen nicht ohne Stammblatt mit anderen Bukada-/Tortuga-Formaten gleichsetzen"| N_PER_IT_MARCO_CERUTI_1980
    N_ORG_PE_AMBROSIANO_ANDINO -->|"Bologna-Gerichtstext im 2024er Domani-Auszug rekonstruiert 20 Mio. USD aus Banco Ambrosiano Andino an UBS Genf ab 22.08.1980, also NACH dem Anschlag 02.08.1980. 15 Mio. USD gelten darin als Teilmenge, nicht zusätzliche Zahlung; endgültige Anschlagsfinanzierung hieraus nicht bewiesen"| N_ORG_CH_UBS_GENEVA_1980
    N_DOC_IT_DOCUMENTO_BOLOGNA_1982["Documento Bologna (bei Licio Gelli 1982 sichergestellte Banknotiz)"]
    N_PER_IT_LICIO_GELLI -->|"Laut öffentlich reproduziertem Bellini-Gerichtstext wurde das später als documento Bologna bezeichnete gefaltete Bankdokument bei Gellis Festnahme am 13.09.1982 in Genf aus seiner Brieftasche sichergestellt und am 18.02.2019 erneut archivisch erhoben; Dokumentbesitz ist nicht der Nachweis einer konkreten Bombenfinanzierungsanweisung"| N_DOC_IT_DOCUMENTO_BOLOGNA_1982
    N_ORG_IT_PROCURA_GENERALE_BOLOGNA_2024["Procura Generale della Repubblica Bologna (2024)"]
    N_ORG_IT_PROCURA_GENERALE_BOLOGNA_2024 -->|"Generalstaatsanwaltschaft Bologna berichtete am 27.01.2024 über die erstinstanzliche Zuschreibung einer Anschlagsfinanzierungsrolle an Licio Gelli und kennzeichnet die Deutung des documento Bologna als Anschlagsbuchhaltung ausdrücklich als eigene Auffassung; kein neuer persönlicher Schuldspruch wegen des Anschlags"| N_PER_IT_LICIO_GELLI
    N_PER_IT_FEDERICO_UMBERTO_DAMATO["Federico Umberto D'Amato (1919–1996)"]
    N_ORG_IT_PROCURA_GENERALE_BOLOGNA_2024 -->|"Amtlicher Bericht der Generalstaatsanwaltschaft 2024 bezeichnet Federico Umberto D'Amato im Bellini-Prozess als mutmaßlichen Empfänger einer 850.000-USD-Position des documento Bologna; individuelle Kontogutschrift und Verfügungsberechtigung an Originalbanken hier nicht nachgewiesen; keine persönliche neue Verurteilung"| N_PER_IT_FEDERICO_UMBERTO_DAMATO
    N_PER_IT_ROBERTO_CALVI -->|"Bellini-Gerichtsurteil diskutiert und verweist auf Mailänder Bankrotturteil 1992: Calvi soll rund 20 Mio. USD in Erwartung unzulässigen Einflusses auf seine Gerichtsverfahren Gelli zur Verfügung gestellt haben; Alternative zur gewöhnlichen Anwaltsgebühr und keine durch diesen Absatz nachgewiesene identische Finanzierung des Bologna-Anschlags"| N_PER_IT_LICIO_GELLI
    N_PER_IT_LICIO_GELLI -->|"Bellini-Erstinstanzurteil Druck-S. 751 deutet die im Dokument MC vermerkte Position über 1 Mio. USD Bargeld für Marco Ceruti auf 20.–30.07.1980 als auffälligen VOR-Anschlags-Vorgang; Original-Kassenbeleg und tatsächlicher Bombenfinanzierungszweck bleiben ungeklärt"| N_PER_IT_MARCO_CERUTI_1980
    N_ORG_DE_BUNDESREGIERUNG_1975["Bundesregierung der Bundesrepublik Deutschland (1975)"]
    N_PRG_US_MCCLOY_FUND_1975["John J. McCloy Fund for German-American Exchanges (1975)"]
    N_ORG_DE_BUNDESREGIERUNG_1975 -->|"Bundesregierung der Bundesrepublik stellte nach Scheels öffentlicher Erklärung im Weißen Haus vom 16.06.1975 einen Kapitalstock von 1.000.000 USD für den John-J.-McCloy-Austauschfonds bereit; ACG bestätigte 2025 die Zuwendung. Kein selbst eingesehener individueller Zahlungs- oder Verwendungs-Kontoauszug"| N_PRG_US_MCCLOY_FUND_1975
    N_PRG_US_MCCLOY_FUND_1975 -->|"Das 1-Mio.-USD-Fondsvorhaben wurde am 16.06.1975 ausdrücklich unter dem Dach des American Council on Germany (ACG) angesiedelt; die Organisation beschreibt 2025 dessen institutionelle Annahme. Einzelne Publikationsausgaben nicht dadurch bewiesen"| N_ORG_US_ACG_2012
    N_PER_US_JOHN_J_MCCLOY["John J. McCloy (1895–1989)"]
    N_PER_US_JOHN_J_MCCLOY -->|"Präsident Gerald Fords Daily Diary für 16.06.1975 nennt John J. McCloy ausdrücklich Chairman of the Board des American Council on Germany; Vorstandsfunktion allein belegt keine individuelle Weisung an publizierende Journalisten"| N_ORG_US_ACG_2012
    N_PER_DE_WALTER_SCHEEL["Walter Scheel (1919–2016)"]
    N_PER_DE_WALTER_SCHEEL -->|"Bundespräsident Walter Scheel stellte den John-J.-McCloy-Fonds am 16.06.1975 im Weißen Haus öffentlich vor, benannte 1 Mio. USD staatliches Fondsvermögen und die Zwecke Nachwuchsaustausch, Konferenzen und Publikationen; Scheel war nicht Privatspender"| N_PRG_US_MCCLOY_FUND_1975
    N_PER_US_GERALD_FORD["Gerald R. Ford (1913–2006)"]
    N_PER_US_GERALD_FORD -->|"US-Präsident Gerald Ford war laut seinem Tageskalender am 16.06.1975 von 13:01 bis 13:20 Uhr Gastgeber der Rose-Garden-Zeremonie für den von der Bundesrepublik bereitgestellten Fonds; die Gastgeberrolle beweist keine Auswahl einzelner Austauschstipendien"| N_PRG_US_MCCLOY_FUND_1975
    N_ORG_US_ACG_2012 -->|"ACG-Geschichte und Zetsches Archivstudie dokumentieren den gemeinsamen Start der American-German Young Leaders Conference 1973 durch ACG und Atlantik-Brücke in Hamburg; dies war zwei Jahre VOR der McCloy-Bundesdotierung 1975"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_ORG_US_FORD_FOUNDATION_1973["Ford Foundation (historische Förderakten 1973)"]
    N_ORG_US_FORD_FOUNDATION_1973 -->|"Zetsche (2016), S. 172 FN 157, weist unter Rockefeller Archive Center Ford Foundation Grant Files 1239, ACG & 7300512 eine TEILförderung der ersten ACG/Atlantik-Brücke-Young-Leaders-Konferenz vom 27.–30.06.1973 nach; Original Grant Action Form und Fördersumme hier nicht selbst eingesehen"| N_PRG_DE_ATLANTIK_BRUECKE_YOUNG_LEADERS
    N_PRG_US_ACG_MCCLOY_FELLOWSHIPS_1976["ACG McCloy Fellowships (Beginn 1976)"]
    N_ORG_US_ACG_2012 -->|"ACG-Jahresbericht 2017 datiert Beginn der McCloy Fellowships auf 1976; geförderte Austauschberufe einschließlich Journalismus, Recht, Gewerkschaften und Kommunalverwaltung. Direkter Geldtransfer aus dem 1975er Fonds in ein einzelnes Stipendium nicht vorgelegt"| N_PRG_US_ACG_MCCLOY_FELLOWSHIPS_1976
    N_ORG_DE_WARBURG_FMWV_2013["Familie Max Warburg Vermögensverwaltung KG (FMWV)"]
    N_ORG_DE_WARBURG_MWB1_2023["1. Max Warburg Beteiligungsgesellschaft mbH (MWB 1)"]
    N_ORG_DE_WARBURG_FMWV_2013 -->|"EuG T-366/23 Rn. 4: 2013 gingen 87,5 % des MWB-1-Kapitals zugunsten der Kinder auf FMWV über; ein anonymisierter Altinhaber behielt 12,5 % Kapital und über Golden Share 51 % Stimmen, außerdem Pooling/Nießbrauch. Keine Gleichsetzung von 87,5 % Kapital mit 87,5 % Stimmen oder aktuelle 2026er Quote"| N_ORG_DE_WARBURG_MWB1_2023
    N_ORG_DE_WARBURG_GRUPPE_2023["M.M.Warburg & CO Gruppe GmbH (Eigentumsstand im EuG-Verfahren 2023)"]
    N_ORG_DE_WARBURG_MWB1_2023 -->|"EuG T-366/23 Rn. 5: MWB 1 hielt laut Urteil für den 2023er Sachstand 40,24 % Kapital an der Warburg-Gruppe; weiterer 41,25-%-Block im Urteil nicht namentlich bezeichnet. Keine ungeprüfte Aktualisierung auf 2026"| N_ORG_DE_WARBURG_GRUPPE_2023
    N_ORG_DE_WARBURG_GRUPPE_2023 -->|"EuG T-366/23 Rn. 6: Die Finanzholding Warburg-Gruppe hielt zum entscheidungserheblichen historischen Sachstand 2023 unmittelbar 100 % des Kapitals von M.M.Warburg & CO (AG & Co.) KGaA; nicht als unveränderte 2026er Registerlage behauptet"| N_ORG_DE_MM_WARBURG
    N_ORG_DE_MARCARD_STEIN_2023["Marcard, Stein & Co AG (Warburg-Tochter 2023)"]
    N_ORG_DE_MM_WARBURG -->|"EuG T-366/23 Rn. 6: Marcard, Stein & Co AG war zum Stand der EZB-Entscheidung vom 05.05.2023 100-%-Tochter der Warburg-Bank; 2026er Veräußerungsankündigung nicht als bereits vollzogener Verkauf oder fortbestehendes Eigentum interpretiert"| N_ORG_DE_MARCARD_STEIN_2023
    N_ORG_DE_WARBURG_HYPO_2023["M.M.Warburg & CO Hypothekenbank AG (historische Beteiligung 2023)"]
    N_ORG_DE_MM_WARBURG -->|"EuG T-366/23 Rn. 6: 60-%-Beteiligung der Warburg-Bank an der Hypothekenbank im historischen Verfahren; Verkauf am 03.11.2022 vereinbart, zum 01.06.2023 wirksam. Keine über diesen Zeitpunkt fortdauernde Warburg-Eigentümerschaft"| N_ORG_DE_WARBURG_HYPO_2023
    N_ORG_DE_BAFIN_2023["Bundesanstalt für Finanzdienstleistungsaufsicht (BaFin, im Verfahren 2023)"]
    N_ORG_DE_BAFIN_2023 -->|"EuG T-366/23 Rn. 2: BaFin beaufsichtigte das im Verfahren als weniger bedeutend eingestufte Kreditinstitut Warburg unmittelbar; der 2023er Zuständigkeitsbefund ist keine Feststellung einer strafbaren Gegenleistung"| N_ORG_DE_MM_WARBURG
    N_ORG_EU_ECB_2023["Europäische Zentralbank (EZB)"]
    N_ORG_EU_ECB_2023 -->|"EuG T-366/23 Rn. 2: Die EZB übte beim weniger bedeutenden Warburg-Kreditinstitut 2023 mittelbare Aufsicht aus; von der direkten BaFin-Aufsicht und der gesonderten Erwerbsuntersagung zu unterscheiden"| N_ORG_DE_MM_WARBURG
    N_ORG_DE_WARBURG_MWB1_2023 -->|"EuG T-366/23 Rn. 9: Im Rahmen der BaFin-Prüfung 2019 vereinbarte MWB 1 zwei seit Februar 2020 eingesetzte Bevollmächtigte zur Ausübung der Stimmrechte an der Warburg-Gruppe. Kein Beleg, dass die Vollmachten unverändert bis 2026 fortbestanden oder kapitalrechtliche Anteile übertrugen"| N_ORG_DE_WARBURG_GRUPPE_2023
    N_ORG_EU_ECB_2023 -->|"EZB-Beschluss vom 05.05.2023 untersagte laut EuG T-366/23 Rn. 1 und 19–23 einen geplanten qualifizierten indirekten Erwerb einer Beteiligung am Warburg-Institut; die Übertragung des Golden Share an die Ehefrau war nur beabsichtigt, keine vollzogene Eigentumsübertragung"| N_ORG_DE_MM_WARBURG
    N_ORG_EU_GENERAL_COURT_2025["Gericht der Europäischen Union (EuG, Urteil 19.11.2025)"]
    N_ORG_EU_GENERAL_COURT_2025 -->|"EuG T-366/23 wies am 19.11.2025 die Klage gegen den EZB-Erwerbsbeschluss vom 05.05.2023 ab; laut amtlichem InfoCuria-Register ist das am 27.01.2026 eingelegte Rechtsmittel C-39/26 P am 21.11.2026 noch anhängig. Keine letztinstanzliche Bestätigung, neue Eigentumsübertragung oder persönliche Straftat daraus ableiten"| N_ORG_EU_ECB_2023
    N_DOC_DE_SPRINGER_VINKULIERUNG_2006["Vinkulierungsvereinbarung Döpfner–Brilliant–Springer–Warburg vom 31.07./04.08.2006"]
    N_ORG_DE_MM_WARBURG -->|"Axel-Springer-Originalgeschäftsbericht 2006 S. 37 nennt M.M.Warburg & Co. KGaA neben Döpfner, Brilliant 310. GmbH und Axel Springer AG als Partei der Vinkulierungsvereinbarung vom 31.07./04.08.2006. Dies belegt den Vertragskontakt, NICHT individuelle Kredithöhe, Auszahlung oder redaktionelle Weisung"| N_DOC_DE_SPRINGER_VINKULIERUNG_2006
    N_PER_DE_MATHIAS_DOEPFNER -->|"Mathias Döpfner ist laut Axel-Springer-Geschäftsbericht 2006 namentliche Partei des 31.07./04.08.2006 geschlossenen vierseitigen Aktien-Vinkulierungsvertrags mit Brilliant 310. GmbH, Axel Springer AG und M.M.Warburg & Co.; Bankkreditkonditionen daraus nicht ersichtlich"| N_DOC_DE_SPRINGER_VINKULIERUNG_2006
    N_ORG_DE_BRILLIANT_310_2006["Brilliant 310. GmbH (im Springer-Vertrag 2006)"]
    N_ORG_DE_BRILLIANT_310_2006 -->|"Brilliant 310. GmbH ist im Axel-Springer-Originalgeschäftsbericht 2006 als beteiligte Gesellschaft an der am 31.07./04.08.2006 geschlossenen Vinkulierungsvereinbarung genannt; der Vertrag regelt mittelbare und unmittelbare Aktienverfügungen unter Zustimmungsvorbehalt"| N_DOC_DE_SPRINGER_VINKULIERUNG_2006
    N_ORG_DE_AXEL_SPRINGER -->|"Axel Springer AG war laut eigenem Geschäftsbericht 2006 Partei des Vinkulierungsvertrags mit Döpfner, Brilliant 310. GmbH und Warburg; direkte und indirekte Verfügungen über die betroffenen Namensaktien verlangten ihre satzungsgemäße Zustimmung. Kein Vertrag über redaktionelle Entscheidungen"| N_DOC_DE_SPRINGER_VINKULIERUNG_2006
    N_PER_DE_MATHIAS_DOEPFNER -->|"Axel-Springer-Mitteilung 20.07.2006 nennt mittelbaren Erwerb von 680.000 damaligen Namensaktien zu je 77 EUR (2 %), Kaufpreis rechnerisch 52,36 Mio. EUR; andere Größe als der 2023 journalistisch berichtete rund 60-Mio.-EUR-Kredit. Der Emittent nennt keine Darlehenssumme"| N_ORG_DE_AXEL_SPRINGER
    N_PER_DE_FRIEDE_SPRINGER -->|"Axel-Springer-Geschäftsbericht 2012 gedruckte S. 57 dokumentiert, dass Friede Springer Döpfner am 14.08.2012 insgesamt 1.978.800 Aktien schenkte; keine Übertragung des gesamten Stimmrechtspools und kein Beleg einer bankbezogenen Gegenleistung"| N_PER_DE_MATHIAS_DOEPFNER
    N_DOC_DE_SPRINGER_VOTING_POOL_2012["Axel-Springer-Stimmrechtspool (2012, 52.826.967 Aktien)"]
    N_PER_DE_MATHIAS_DOEPFNER -->|"Döpfner trat laut Geschäftsbericht 2012 am 14.08.2012 nach der Schenkung von 1.978.800 Aktien dem von Friede Springer und Friede Springer GmbH & Co KG getragenen Pool bei; 52.826.967 poolgebundene Aktien sind NICHT Döpfners persönliche Eigentumsaktien"| N_DOC_DE_SPRINGER_VOTING_POOL_2012
    N_PER_DE_FRIEDE_SPRINGER -->|"Der Axel-Springer-Geschäftsbericht 2012 nennt Friede Springer und Friede Springer GmbH & Co. KG als Parteien des Stimmrechtspools, dem Döpfner am 14.08.2012 beitrat; keine Warburg-Bankbeteiligung an diesem späteren Poolvertrag belegt"| N_DOC_DE_SPRINGER_VOTING_POOL_2012
    N_DOC_DE_SPRINGER_VOTING_POOL_2012 -->|"Axel Springer 2012 gedruckte S. 57: Poolvereinbarung umfasste 52.826.967 stimmberechtigte Aktien. Poolmitglieder stimmen in der Hauptversammlung gemäß Poolbeschlüssen, auch wenn sie intern dagegen votierten; Aggregat nicht als unmittelbarer persönlicher Döpfner- oder Warburg-Aktienbesitz ausgeben"| N_ORG_DE_AXEL_SPRINGER
    N_ORG_DE_BRILLIANT_310_2006 -->|"Axel-Springer-Jahresbericht 2006 S. 115 dokumentiert Brilliant 310. GmbHs gemeldeten Erwerb von 680.000 Stückaktien am 13.07.2006 für 104,10 EUR je Aktie. Gesondert meldete der Emittent am 20.07.2006 Döpfners mittelbaren Erwerb von 680.000 Aktien zu 77 EUR; verschiedene gemeldete Rechtsvorgänge und Bewertungsgegenstände nicht ohne Transaktionsakten gleichsetzen oder Aktien zweimal addieren"| N_ORG_DE_AXEL_SPRINGER
    N_PER_DE_MATHIAS_DOEPFNER -->|"Axel-Springer-Jahresbericht 2006 S. 115 nennt Mathias Döpfner zugleich als Vorstandsvorsitzenden der Springer AG und Geschäftsführer von Brilliant 310. GmbH; historische Organrolle belegt nicht, dass er sämtliche Kaufpreis- oder Kreditbedingungen persönlich vereinbarte"| N_ORG_DE_BRILLIANT_310_2006
    N_ORG_US_WARBURG_PINCUS_1978["Warburg Pincus / E.M. Warburg & Co. (US-Investmenthaus, 1978)"]
    N_ORG_US_NVCA_1973["National Venture Capital Association (NVCA, 1973)"]
    N_ORG_US_WARBURG_PINCUS_1978 -->|"Warburg Pincus bezeichnet sich in der eigenen heutigen Firmengeschichte als Gründungsmitglied der National Venture Capital Association 1973. Diese Eigenangabe belegt keine individuelle Mitautorenschaft an der späteren US-ERISA-Regel von 1979"| N_ORG_US_NVCA_1973
    N_ORG_US_DOL_ERISA_1979["U.S. Department of Labor (ERISA-Pensionsaufsicht 1978–1979)"]
    N_ORG_US_WARBURG_PINCUS_1978 -->|"Warburg Pincus erklärt retrospektiv, 1978 Gespräche mit dem U.S. Department of Labor zur Öffnung von Pensionsanlagen für alternative Vermögensklassen mit angeführt zu haben. Das ist eine Firmen-Selbstaussage, keine unabhängig verifizierte Teilnehmerliste, Übernahme eines Wortlautentwurfs oder persönliche Bestechung"| N_ORG_US_DOL_ERISA_1979
    N_DOC_US_DOL_ERISA_PROPOSAL_1978["US-DOL-ERISA-Regelungsentwurf vom 25.04.1978 (43 FR 17480)"]
    N_ORG_US_DOL_ERISA_1979 -->|"Die DOL-Endbegründung im Federal Register 44 FR 37222 bestätigt die öffentliche Ankündigung des Regelungsentwurfs 29 CFR 2550.404a-1 am 25.04.1978 (43 FR 17480); namentliche Warburg-Pincus-Eingaben oder konkrete Entwurfsübernahmen daraus nicht gesichert"| N_DOC_US_DOL_ERISA_PROPOSAL_1978
    N_DOC_US_DOL_ERISA_RULE_1979["ERISA-Investment-Prudence-Verordnung 29 CFR 2550.404a-1 (1979)"]
    N_ORG_US_DOL_ERISA_1979 -->|"Das U.S. Department of Labor veröffentlichte am 26.06.1979 die finale ERISA-Treuhänder-Anlageauslegung unter 29 CFR 2550.404a-1, wirksam am 23.07.1979. Die Amtsbegründung berücksichtigt branchenweite Stellungnahmen, benennt Warburg Pincus aber nicht als alleinigen Urheber"| N_DOC_US_DOL_ERISA_RULE_1979
    N_PRG_US_ERISA_PENSION_PLANS_1979["ERISA-betroffene US-Pensionspläne (historisch 1979)"]
    N_DOC_US_DOL_ERISA_RULE_1979 -->|"Die am 23.07.1979 wirksame DOL-Regel bewertet Anlagesorgfalt im Kontext des gesamten Pensionsportfolios. Weder risikoreiche Unternehmensanteile noch alternative Anlagen sind allein wegen ihrer Anlageklasse per se unzulässig; dies ist KEINE generelle Erlaubnis beliebiger Private-Equity-Investments"| N_PRG_US_ERISA_PENSION_PLANS_1979
    N_DOC_US_FED_PRIVATE_EQUITY_1995["Federal Reserve Staff Study 168 – The Economics of the Private Equity Market (1995)"]
    N_ORG_US_FEDERAL_RESERVE -->|"Eine unter dem Dach des Federal Reserve System publizierte Staff Study 168 (Dezember 1995) analysiert Struktur und regulatorischen Wandel des Private-Equity-Markts. Die Autorenmeinungen sind keine automatische amtliche Billigung sämtlicher Schlussfolgerungen durch den Gouverneursrat"| N_DOC_US_FED_PRIVATE_EQUITY_1995
    N_ORG_US_VENTURE_CAPITAL_PARTNERSHIPS_1979["US-Venture-Capital-Partnerships (ERISA-Kapitalmarkt 1976–1979)"]
    N_PRG_US_ERISA_PENSION_PLANS_1979 -->|"Federal-Reserve-Staff-Studie 1995: VC-Partnerships erhielten von ERISA-Pensionsplänen 1976–1978 jeweils weniger als 5 Mio. USD jährlich, dagegen 50 Mio. USD im ERSTEN HALBJAHR 1979. Unterschiedliche Zeiträume, keine addierbaren Jahressummen und KEIN nachgewiesener individueller Geldfluss zu Warburg Pincus; DOL-Gegenregulierung folgte August 1979"| N_ORG_US_VENTURE_CAPITAL_PARTNERSHIPS_1979
    N_ORG_INT_SHELL_GROUP_1996["Shell (Konzern und Deutschland-Niederlassung, Reisefinanzierung 1996)"]
    N_PER_DE_UDO_ULFKOTTE["Udo Ulfkotte (1960–2017)"]
    N_ORG_INT_SHELL_GROUP_1996 -->|"Shell organisierte und finanzierte nach zeitgenössischer taz-Recherche die Niger-Delta-Reise des FAZ-Korrespondenten Ulfkotte im Oktober 1996 einschließlich Hubschrauberflügen; dies belegt eine Zuwendung, nicht Bestechungsstraftat oder diktierte Berichterstattung"| N_PER_DE_UDO_ULFKOTTE
    N_ORG_INT_SHELL_GROUP_1996 -->|"Nach zeitgenössischer taz-Berichterstattung verwendete Shell Ulfkottes nach der 1996er Reise erschienenen FAZ-Artikel in einem firmeneigenen Werbevideo; daraus ist kein redaktioneller Auftrag und kein ausdrückliches FAZ-Einverständnis ableitbar"| N_ORG_DE_FAZ
    N_ORG_DE_BKA["Bundeskriminalamt (BKA)"]
    N_ORG_DE_BKA -->|"BKA lud Ulfkotte nach der Bundesregierung für eine einzelne ressortübergreifende Mykonos-Gefährdungslagebesprechung am 27.11.1996 als Experten für inneriranische Verhältnisse und ausdrücklich nicht als Pressevertreter ein; keine amtlich bestätigte Übergabe geheimer Verschlusssachen oder Agentenrolle"| N_PER_DE_UDO_ULFKOTTE
    N_ORG_DE_BMVG_PSV_1981_1990["Bundesministerium der Verteidigung (BMVg, Psychologische Verteidigung 1981–1990)"]
    N_ORG_DE_STUDIENGESELLSCHAFT_ZEITPROBLEME_1961_1990["Studiengesellschaft für Zeitprobleme e. V. (Bonn/Bad Godesberg)"]
    N_ORG_DE_BMVG_PSV_1981_1990 -->|"Bundesregierung nennt für 1981–1988 ca. eine Million DM jährlich aus BMVg-Mitteln an die Studiengesellschaft für Zeitprobleme; näherungsweiser Jahreswert, nicht exakt belegte acht Einzelzahlungen und kein BND-Rekrutierungsauftrag"| N_ORG_DE_STUDIENGESELLSCHAFT_ZEITPROBLEME_1961_1990
    N_ORG_DE_BMVG_PSV_1981_1990 -->|"Bundesregierung meldet 1.449.200 DM Gesamtzuwendungen an die Studiengesellschaft vom 01.01.1989 bis August 1990; ein Gesamtwert für 20 Monate und keine Einzeljahreszahlung oder Leistung an Ulfkotte"| N_ORG_DE_STUDIENGESELLSCHAFT_ZEITPROBLEME_1961_1990
    N_ORG_DE_DGFSB_1989_1990["Deutsche Gesellschaft für Sozialbeziehungen e. V. (Bonn, Förderzeitraum 1989–1990)"]
    N_ORG_DE_BMVG_PSV_1981_1990 -->|"Von den für 1989–1990 amtlich gemeldeten 515.171 DM Zuwendungen an sechs andere zivile Organisationen erhielt die Deutsche Gesellschaft für Sozialbeziehungen e. V. 385.000 DM; Studiengesellschaft in dieser Gesamtsumme ausdrücklich nicht enthalten"| N_ORG_DE_DGFSB_1989_1990
    N_PER_DE_WERNER_MARX_CDU_1965_1972["Werner Marx (1924–1985, CDU)"]
    N_PER_DE_WERNER_MARX_CDU_1965_1972 -->|"Werner Marx war laut institutioneller CDU-Biografie erster Vorsitzender der Studiengesellschaft 1965–1972 und zuvor im BMVg-Referat psychologische Kriegsführung tätig; keine persönliche Budgetweisung für Förderungen 1981–1990 nachgewiesen"| N_ORG_DE_STUDIENGESELLSCHAFT_ZEITPROBLEME_1961_1990
    N_PER_DE_UDO_ULFKOTTE -->|"Nur Ulfkottes retrospektive Eigenaussage (2014): Teilnahme an einem SfZ-Seminar am 25.02.1980 in Bonn-Bad Godesberg; keine unabhängig gesicherte Teilnehmerliste, BND-Anwerbung oder individuelle Spesenabrechnung"| N_ORG_DE_STUDIENGESELLSCHAFT_ZEITPROBLEME_1961_1990
    N_ORG_US_ARMY["United States Army"]
    N_ORG_US_PALANTIR_TECH["Palantir Technologies (Unternehmensgruppe)"]
    N_ORG_US_ARMY -->|"Army-OTA 06.03.2024 an Palantir: TITAN-Phase 3 über 178,4 Mio. USD für zehn Prototypen; Auftragswert, keine Auszahlung"| N_ORG_US_PALANTIR_TECH
    N_ORG_US_ARMY -->|"Army-Delivery-Order 31.08.2026 an Palantir über 127 Mio. USD als TITAN-Produktions-/Systemintegrationsauftrag; nicht als ausgezahlter Gewinn behandeln"| N_ORG_US_PALANTIR_TECH
    N_ORG_US_ANDURIL["Anduril Industries"]
    N_ORG_US_ARMY -->|"Army-Delivery-Order 31.08.2026 an Anduril über 65 Mio. USD für TITAN-Hardware-/Shelter-Integration; von Palantir 127 Mio. USD getrennt"| N_ORG_US_ANDURIL
    N_PRG_US_ARMY_TITAN["Tactical Intelligence Targeting Access Node (TITAN)"]
    N_ORG_US_PALANTIR_TECH -->|"Palantir soll laut Army bei der 2026er TITAN-Produktion federführend integrieren; Programmrolle, keine politische Weisung"| N_PRG_US_ARMY_TITAN
    N_ORG_US_ANDURIL -->|"Anduril liefert im TITAN-Produktionsauftrag 2026 insbesondere Hardware-/Shelter-Integration; Auftragssumme gesondert modelliert"| N_PRG_US_ARMY_TITAN
    N_ORG_US_ANDURIL -->|"US Army bestätigt Anduril-Lattice-/Palantir-Foundry-Zusammenarbeit für NGC2 Edge-to-Cloud Data Mesh; ohne ausgewiesene Einzelvergabe"| N_ORG_US_PALANTIR_TECH
    N_ORG_US_RAFT_TECH["Raft"]
    N_PRG_US_ARMY_NGC2["Next Generation Command and Control (NGC2)"]
    N_ORG_US_RAFT_TECH -->|"Army nennt Raft für NGC2 Datenregistrierung/-transformation/-föderation, ohne belegte Einzelvergütung"| N_PRG_US_ARMY_NGC2
    N_ORG_UA_MINDEF["Ministry of Defence of Ukraine"]
    N_ORG_UA_MINDEF -->|"Ukrainisches Verteidigungsministerium und Palantir starteten Brave1-Dataroom-Technologieprojekt mit realen Drohnen-/Gefechtsdaten; kein Projektbetrag genannt"| N_ORG_US_PALANTIR_TECH
    N_PRG_UA_BRAVE1_DATAROOM["Brave1 Dataroom"]
    N_PRG_UA_BRAVE1_DATAROOM -->|"Brave1 Dataroom nutzt Palantir-Software als Basis zum Training/Validieren militärischer KI; keine belegte Datenverkaufssumme"| N_ORG_US_PALANTIR_TECH
    N_ORG_US_ARMY_SETAF_AF["U.S. Army Southern European Task Force, Africa (SETAF-AF)"]
    N_ORG_US_ARMY_SETAF_AF -->|"Army SETAF-AF beschreibt 22.12.2025 offenes Experiment ihrer Public-Affairs-Stelle mit Palantirs Maven Smart System zur Lageauswertung/Narrativkommunikation; kein verdeckter Einfluss belegt"| N_ORG_US_PALANTIR_TECH
    N_ORG_US_PALANTIR_USG["Palantir USG Inc."]
    N_ORG_US_ARMY -->|"Army vergab 17.09.2026 48.094.071 USD Delivery Order an Palantir USG zur Modernisierung des Munitionsmanagements, getrennt von TITAN"| N_ORG_US_PALANTIR_USG
    N_ORG_US_ARMY -->|"USAspending W56KGY25F0090 ab 01.06.2025: Army Intelligence Data Platform AI-Platform-Lizenz, 1.166.666,69 USD obligated laut Register; keine Auszahlung"| N_ORG_US_PALANTIR_USG
    N_ORG_CL_CHRISTIAN_DEMOCRATS_1964["Partido Demócrata Cristiano de Chile (PDC)"]
    N_ORG_US_CIA -->|"CIA finanzierte 1964 verdeckt etwas mehr als die Hälfte des christdemokratischen Präsidentschaftswahlkampfes; Kandidat Frei sollte über Herkunft nicht informiert werden"| N_ORG_CL_CHRISTIAN_DEMOCRATS_1964
    N_PER_US_JOHN_A_MCCONE["John A. McCone"]
    N_PER_US_JOHN_A_MCCONE -->|"John McCone war 29.11.1961–28.04.1965 Director of Central Intelligence; ITT-Vorstandsbrief 1970 bestätigt frühere Leitungsfunktion"| N_ORG_US_CIA
    N_ORG_US_ITT_1970["International Telephone and Telegraph (ITT; 1970)"]
    N_PER_US_JOHN_A_MCCONE -->|"McCone war laut eigenem Brief 14.09.1970 ITT-Director und Mitglied des Executive Committee; Konzern- und Geheimdiensterfahrung hier persönlich verbunden"| N_ORG_US_ITT_1970
    N_ORG_US_CIA -->|"CIA gab 1970 ITT Hinweise auf sichere Kanäle der Anti-Allende-Wahlkampffinanzierung; angebotene 1 Mio. USD über CIA wurden explizit abgelehnt"| N_ORG_US_ITT_1970
    N_PRG_CL_ANTI_ALLENDE_1970["Anti-Allende-Wahlkampf Chile 1970"]
    N_ORG_US_ITT_1970 -->|"ITT leitete 1970 laut Church-Ausschuss mindestens 350.000 USD zur Anti-Allende-Kampagne; CIA beriet Übermittlung, nahm aber die angebotene 1-Mio.-CIA-Durchleitung nicht an"| N_PRG_CL_ANTI_ALLENDE_1970
    N_PRG_CL_CIA_TRACK_II_1970["CIA Track II: Chile 1970"]
    N_ORG_US_CIA -->|"Track II war CIA-seitig für militärische Lösung gegen Allendes Amtsantritt 1970 organisiert, unter Ausschluss von Botschafter und State; nicht Beweis direkter Führung des Putsches 1973"| N_PRG_CL_CIA_TRACK_II_1970
    N_ORG_CL_EL_MERCURIO_1971["El Mercurio (Chile)"]
    N_ORG_US_CIA -->|"CIA-Memo 10.04.1972: 700.000 USD für El Mercurio September 1971 bewilligt/ausgegeben, weitere 300.000 USD bis Januar 1972 bewilligt/ausgegeben; zusätzliche 1972er Bewilligung kein Zahlungsbeleg"| N_ORG_CL_EL_MERCURIO_1971
    N_ORG_CL_MILITARY_JUNTA_1973["Chilenische Militärjunta ab September 1973"]
    N_ORG_US_CIA -->|"Church-Ausschuss dokumentiert nach Putsch 1973 fortgeführtes CIA-Propagandaprogramm zugunsten des Junta-Ansehens; kein direkter Putschbefehl dadurch erwiesen"| N_ORG_CL_MILITARY_JUNTA_1973
    N_PRG_GT_CIA_PBSUCCESS_1954["Operation PBSUCCESS: Guatemala 1954"]
    N_ORG_US_CIA -->|"Operation PBSUCCESS als CIA-geführte verdeckte US-Intervention gegen Regierung Árbenz in Guatemala 1954 offiziell in FRUS dokumentiert"| N_PRG_GT_CIA_PBSUCCESS_1954
    N_ORG_US_UNITED_FRUIT_1952["United Fruit Company (1952)"]
    N_ORG_GT_CASTILLO_ARMAS_GROUP["Gruppe um Carlos Castillo Armas (1952)"]
    N_ORG_US_UNITED_FRUIT_1952 -->|"FRUS-Editorial Note: United Fruit gehörte 1952 zur finanziellen Unterstützergruppe potentieller Rebellen um Castillo Armas; Summe, Überweisungsweg und CIA-Direktzahlung ungeklärt"| N_ORG_GT_CASTILLO_ARMAS_GROUP
    N_ORG_DE_BND -->|"Das Grünen-Sondervotum in BT-Drs 16/13400, S. 963, referiert einen BND-Pressestellenvermerk an den BND-Präsidenten vom 10.11.1997 über den Journalisten Ulfkotte und angeblich bei ihm vorhandene BND-Dokumente (MAT A 374/1, Ordner 42, Bl. 183–186); kein eigener BND-Aktenvolltext oder Beleg der tatsächlichen Aktenübergabe eingesehen"| N_PER_DE_UDO_ULFKOTTE
    N_ORG_DE_ANNETTE_BARTHELT_STIFTUNG["Annette Barthelt-Stiftung e. V."]
    N_ORG_DE_ANNETTE_BARTHELT_STIFTUNG -->|"Annette Barthelt-Stiftung dokumentiert Verleihung ihres staatsbürgerlichen Preises an Udo Ulfkotte am 12.12.2003 im Presse-Club Bonn; unizeit nannte eine angekündigte Dotierung von 6.000 EUR, aber eine individuelle Auszahlung ist nicht geprüft"| N_PER_DE_UDO_ULFKOTTE
    N_PER_DE_GUENTHER_BECKSTEIN["Günther Beckstein"]
    N_PER_DE_GUENTHER_BECKSTEIN -->|"Der damalige bayerische Innenminister Günther Beckstein hielt laut eigener Preisträgerchronik der Annette Barthelt-Stiftung die Laudatio auf Udo Ulfkotte bei der Preisverleihung am 12.12.2003; dokumentierte öffentliche Anerkennung, keine belegte Weisung an journalistische Veröffentlichungen"| N_PER_DE_UDO_ULFKOTTE
    N_ORG_DE_NETZWERK_RECHERCHE_2005["Netzwerk Recherche (Konferenzveranstalter 2005)"]
    N_PRG_DE_NR_INTELLIGENCE_MEDIA_PANEL_2005["Netzwerk Recherche Forum 5: Zwischen Wahrheit und Abhängigkeit (04.06.2005)"]
    N_ORG_DE_NETZWERK_RECHERCHE_2005 -->|"Netzwerk Recherche organisierte die öffentlich angekündigte Jahrestagungsdiskussion 'Zwischen Wahrheit und Abhängigkeit – Zur Kooperation von Geheimdiensten und Journalisten' beim NDR Hamburg am 04.06.2005, Forum 5 (15:45–17:00); keine institutionelle BND-Weisung oder Finanzierung aus Programm ableitbar"| N_PRG_DE_NR_INTELLIGENCE_MEDIA_PANEL_2005
    N_PER_DE_UDO_ULFKOTTE -->|"Originalprogramm führt Udo Ulfkotte als Teilnehmer des öffentlichen Geheimdienste-und-Journalisten-Panels am 04.06.2005; message 1/2006 berichtet rückblickend über ein Instrumentalisierungseingeständnis Ulfkottes auf jener Jahrestagung, aber kein Tonmitschnitt und keine Lokalisierung des Zitats gerade in Forum 5 gesichtet"| N_PRG_DE_NR_INTELLIGENCE_MEDIA_PANEL_2005
    N_PER_DE_ERNST_UHRLAU["Ernst Uhrlau"]
    N_PER_DE_ERNST_UHRLAU -->|"Originalprogramm 2005 listet Ernst Uhrlau für dasselbe öffentlich angekündigte Forum 5 als damaligen Nachrichtendienstkoordinator im Kanzleramt, nicht als 2005 bereits amtierenden BND-Präsidenten; tatsächliche Anwesenheit und ein persönlicher Kontakt zu Ulfkotte ohne Mitschnitt hier nicht eigenständig gesichert"| N_PRG_DE_NR_INTELLIGENCE_MEDIA_PANEL_2005
    N_PER_US_THOMAS_CORCORAN_UFCO_1954["Thomas G. Corcoran (United-Fruit-Verbindung 1954)"]
    N_PER_US_THOMAS_CORCORAN_UFCO_1954 -->|"Thomas Corcoran trat am 22.07.1954 gemeinsam mit Joe Montgomery in einem vertraulichen CIA-Gespräch als United-Fruit-Vertreter auf; kein nachgewiesenes Anstellungsverhältnis oder CIA-Operativbefehl"| N_ORG_US_UNITED_FRUIT_1952
    N_PER_US_JOE_MONTGOMERY_UFCO_1954["Joe Montgomery (United Fruit 1954)"]
    N_PER_US_JOE_MONTGOMERY_UFCO_1954 -->|"Joe Montgomery sprach laut dem CIA-Protokoll vom 22.07.1954 persönlich für die United Fruit Company; die berichtete Einflussnahme auf einen Polizeichef ist nicht unabhängig bestätigt"| N_ORG_US_UNITED_FRUIT_1952
    N_ORG_US_CIA -->|"CIA-Western-Hemisphere-Chef J. C. King protokollierte am 22.07.1954 vertrauliche Gespräche mit United-Fruit-Vertretern Montgomery/Corcoran zu Politik, Personalfragen und US-Kartellklage; keine Unternehmensleitung der CIA belegt"| N_ORG_US_UNITED_FRUIT_1952
    N_PER_US_THOMAS_CORCORAN_UFCO_1954 -->|"CIA-interne Sitzungsnotiz vom 09.06.1954 beschreibt Corcorans Versuche, Informationen zu PBSUCCESS zu erhalten und politischen Druck auszuüben; CIA wies Kontakte ohne DCI-Genehmigung zurück, tatsächlicher Erfolg nicht belegt"| N_ORG_US_CIA
    N_ORG_US_DOJ -->|"US-DOJ reichte am 02.07.1954 tatsächlich Zivilkartellklage gegen United Fruit ein; am 04.02.1958 folgte ein Consent Judgment mit Wettbewerbs-/Entflechtungsauflagen ohne Prozess oder Schuldanerkenntnis, 1978 modifiziert"| N_ORG_US_UNITED_FRUIT_1952
    N_PRG_GT_CIA_SHERWOOD_1954["CIA-gesteuerte Radiostruktur SHERWOOD (Guatemala 1954)"]
    N_ORG_US_CIA -->|"CIA-Planungsdepesche 04.06.1954 ordnet SHERWOOD zu CIA-kontrollierten Medien; Telegramm 27.06.1954 empfiehlt bestimmte UFCO-Bezüge für SHERWOOD; keine generelle Aussage über Ausstrahlung jedes Plans"| N_PRG_GT_CIA_SHERWOOD_1954
    N_PRG_GT_CIA_SHERWOOD_1954 -->|"CIA-Zentrale empfahl 27.06.1954, SHERWOOD solle United Fruit ausdrücklich kritisch darstellen, damit Castillo Armas nicht als Mann des Konzerns gelte. Weist Kommunikationsabsicht nach, nicht tatsächlich erfolgte Sendung"| N_ORG_US_UNITED_FRUIT_1952
    N_PER_US_ROBERT_CUTLER_1953["Robert Cutler (NSC-Sicherheitsberater 1953)"]
    N_ORG_US_OLD_COLONY_TRUST_1953["Old Colony Trust Company (1953)"]
    N_PER_US_ROBERT_CUTLER_1953 -->|"NSC-Protokoll vom 04.06.1953 bezeichnet Robert Cutler als ehemaligen Präsidenten der Old Colony Trust Company; eine konkrete Weisung oder Zahlung im UFCO-Kartellverfahren wird nicht behauptet"| N_ORG_US_OLD_COLONY_TRUST_1953
    N_ORG_US_OLD_COLONY_TRUST_1953 -->|"NSC-Protokoll vom 04.06.1953 benennt Verbindungen Old Colony Trust–United Fruit als Grund für Cutlers Selbstenthaltung; Art, Kapitalanteile und Finanzflüsse sind in der Akte nicht spezifiziert"| N_ORG_US_UNITED_FRUIT_1952
    N_ORG_US_NSC_1953["National Security Council (USA, 1953–1954)"]
    N_ORG_US_NSC_1953 -->|"National Security Council beschloss am 04.06.1953 einjährige Verschiebung der vorbereiteten United-Fruit-Kartellklage mit Auftrag an den Attorney General zur Verhandlung; Präsidentengenehmigung ist ediert"| N_ORG_US_DOJ
    N_ORG_US_STATE_DEPARTMENT_1954["U.S. Department of State (1954)"]
    N_ORG_US_UNITED_FRUIT_1952 -->|"State-Memorandum vom 03.12.1954 beschreibt wiederholte United-Fruit-Bitten um diplomatische Einflussnahme zunächst gegen Klage, dann für günstige Einigung; eine tatsächliche DOJ-Weisung oder erreichte Wirkung ist nicht nachgewiesen"| N_ORG_US_STATE_DEPARTMENT_1954
    N_ORG_US_USAID_CHILE_1967["U.S. Agency for International Development (politische Risikoversicherung Chile, 1967)"]
    N_ORG_US_USAID_CHILE_1967 -->|"CRS-House-Bericht 1973: AID versicherte Ende 1967 u.a. ITT-Risiken in Chile; 0,9 Mrd. USD sind länderweites Quartalsvolumen und keine ITT-Einzelsumme"| N_ORG_US_ITT_1970
    N_ORG_US_OPIC_1971["Overseas Private Investment Corporation (OPIC, USA)"]
    N_ORG_US_USAID_CHILE_1967 -->|"DFC-Nachfolgeregister: AID verwaltete staatliche Risikoversicherung bis OPIC 1971 den Betrieb aufnahm; institutionelle Nachfolge, keine ITT-Einzelzahlung"| N_ORG_US_OPIC_1971
    N_ORG_US_OPIC_1971 -->|"OPIC Board lehnte am 09.04.1973 eine rund 92,5 Mio. USD ITT-Forderung mit behaupteten Vertragsverletzungen ab; streitiger Vorwurf, kein gerichtliches Schuldurteil"| N_ORG_US_ITT_1970
    N_ORG_US_OPIC_1971 -->|"OPIC-Anwalt erklärte im US-Kongress 1976, ein einstimmiges dreiköpfiges Schiedsgericht habe zugunsten ITTs OPIC-Haftung festgestellt; vollständiger Schiedsspruch noch nicht eingesehen"| N_ORG_US_ITT_1970
    N_ORG_US_OPIC_1971 -->|"DFC-FY75-Register: 34.706.917 USD Cash als Teil der ITT-Versicherungsregelung zu Chile; keine Zahlung der zusätzlich garantierten Schuldverschreibungen zu unterstellen"| N_ORG_US_ITT_1970
    N_ORG_US_OPIC_1971 -->|"DFC-FY75-Register: 59.384.614 USD OPIC-Garantie chilenischer Regierungsverpflichtungen im ITT-Vergleich, nicht als sofortige Barzahlung; FRUS-Fußnote nennt abweichend 59.384.697 USD"| N_ORG_US_ITT_1970
    N_ORG_INT_PARIS_CLUB_CHILE_1972["Pariser Club: Gläubigerverhandlungen mit Chile (1972–1975)"]
    N_ORG_CL_ALLENDE_GOVERNMENT_1972["Regierung Salvador Allende (Chile, 1970–1973)"]
    N_ORG_INT_PARIS_CLUB_CHILE_1972 -->|"UNTS 967: Pariser Gläubiger mit Chile am 19.04.1972 Grundsatz zur Konsolidierung von 70% bestimmter Fälligkeiten vereinbart, Bilateralverträge nötig; kein 70%-Schuldenerlass."| N_ORG_CL_ALLENDE_GOVERNMENT_1972
    N_ORG_DE_FRG_CREDITOR_GOVERNMENT_1972_1975["Bundesrepublik Deutschland als Gläubigerstaat Chiles (1972–1975)"]
    N_ORG_DE_FRG_CREDITOR_GOVERNMENT_1972_1975 -->|"Bundesrepublik Deutschland war 1972 und 1974 Gläubigerstaat in multilateralen Verhandlungen zur chilenischen Umschuldung, laut UNTS-Verträgen; keine Weisung an US-Dienststellen daraus ableitbar."| N_ORG_INT_PARIS_CLUB_CHILE_1972
    N_ORG_INT_PARIS_CLUB_CHILE_1972 -->|"Pariser Abkommen 25.03.1974 sah für ausgewählte 1973/74 fällige chilenische Verpflichtungen 80% Umschuldung und IMF-Stand-by-Bedingung vor, nicht pauschalen Schuldenerlass."| N_ORG_CL_MILITARY_JUNTA_1973
    N_ORG_INT_PARIS_CLUB_CHILE_1972 -->|"Laut Kissinger-Memo 28.04.1972 fragten Pariser Gläubiger die chilenische Delegation ausdrücklich, ob ITT unter Entschädigungsregeln falle; keine belegte ITT-Weisung und kein Kausalbeweis für Umschuldungsbeginn."| N_ORG_CL_ALLENDE_GOVERNMENT_1972
    N_ORG_US_BANK_OF_AMERICA_1974["Bank of America (Chile-Kredite und Versicherungsfälle 1970–1978)"]
    N_ORG_CL_PETROQUIMICA_DOW_1974["Petroquímica Dow S.A. (Chile, 1974)"]
    N_ORG_US_BANK_OF_AMERICA_1974 -->|"UNTS 967 Nr. 13947 §8-9 nennt Bank-of-America-Darlehensverträge mit Petroquímica Dow S.A.; betroffene Fälligkeiten 1971–1972 und OPIC-Bezug, keine Eigentumskontrolle nachgewiesen."| N_ORG_CL_PETROQUIMICA_DOW_1974
    N_ORG_CL_INDUSTRIAS_ARAUCO_1974["Industrias de Celulosa Arauco S.A. (Chile, 1974)"]
    N_ORG_US_BANK_OF_AMERICA_1974 -->|"UNTS 967 Nr. 13947 §8-9 nennt Bank-of-America-Darlehensverträge mit Industrias de Celulosa Arauco S.A.; keine Einzelkreditsumme oder spätere Ownership aus diesem Text belegt."| N_ORG_CL_INDUSTRIAS_ARAUCO_1974
    N_ORG_US_OPIC_1971 -->|"US–Chile-Memorandum 17.06.1974 §8–9: OPIC-Zahlung bezüglich Bank-of-America-Industriekrediten für etwa 30.06.1974 vorgesehen; keine verifizierte fristgerechte Auszahlung."| N_ORG_US_BANK_OF_AMERICA_1974
    N_ORG_CL_MILITARY_JUNTA_1973 -->|"UNTS 967 Nr. 13947 §10: Chile erklärte bereits 15.05.1974 1.226.443,63 USD an OPIC überwiesen; separat von ITT FY1975; Vertrag druckt Gesamtbetrag 1 USD unter Summe der Einzelpositionen."| N_ORG_US_OPIC_1971
    N_ORG_US_EXIMBANK_1974["Export–Import Bank of the United States (Chile, 1974)"]
    N_ORG_CL_MILITARY_JUNTA_1973 -->|"US–Chile-Schuldenvertrag 17.06.1974 §10 nennt 12 Mio. USD bereits 15.05.1974 an US Export–Import Bank gezahlt; von OPIC-Zahlung und anderen Kategorien getrennt."| N_ORG_US_EXIMBANK_1974
    N_ORG_US_COMMERCIAL_BANKS_CHILE_1975["US-Geschäftsbanken als berichtete Kreditgeber Chiles (1975)"]
    N_ORG_US_COMMERCIAL_BANKS_CHILE_1975 -->|"US-Botschaft Santiago 04.04.1975 referiert Minister Saez: nicht namentlich genannte US-Banken hielten neue Kurzfristkredite bis Pariser-Club-Vereinbarung zurück; keine individuelle Bankweisung geprüft."| N_ORG_CL_MILITARY_JUNTA_1973
    N_ORG_CL_MILITARY_JUNTA_1973 -->|"US-Botschaft Bonn 06.05.1975: Chilenische Botschaft übergab am 02.05.1975 deutschem Ministerialbeamten Müller-Thuns Forderungs-/Zahlungsplanliste u.a. ITT und OPIC; Anlage liegt nicht vor."| N_ORG_DE_FRG_CREDITOR_GOVERNMENT_1972_1975
    N_PER_INT_BERGE_BALANIAN["Berge Aris Balanian"]
    N_ORG_DE_BND -->|"Neun amtlich bestätigte Gespräche ab September 1992; formeller Quellenstatus offen"| N_PER_INT_BERGE_BALANIAN
    N_ORG_US_STATE_DEPARTMENT["US Department of State"]
    N_ORG_US_STATE_DEPARTMENT -->|"Sanktionsbescheid wirksam ab 09.02.1998; kein Strafurteil"| N_PER_INT_BERGE_BALANIAN
    N_PER_DE_HANS_JOACHIM_ROSE["Hans-Joachim Rose"]
    N_ORG_US_STATE_DEPARTMENT -->|"Adressat der Public Notice 2614; wirksam ab 25.09.1997"| N_PER_DE_HANS_JOACHIM_ROSE
    N_ORG_DE_ROSE_IMPORT_EXPORT["Rose Import-Export GmbH"]
    N_ORG_US_STATE_DEPARTMENT -->|"Weiterer Adressat derselben Public Notice 2614; wirksam ab 25.09.1997"| N_ORG_DE_ROSE_IMPORT_EXPORT
    N_PER_US_SUZANNE_WOOLSEY["Suzanne H. Woolsey"]
    N_PER_US_SUZANNE_WOOLSEY -->|"GMF-Kuratorium 1992–2000"| N_ORG_US_GMF_2012
    N_PER_US_SUZANNE_WOOLSEY -->|"GMF-Kuratorium 2002–2010"| N_ORG_US_GMF_2012
    N_ORG_US_FLUOR["Fluor Corporation"]
    N_PER_US_SUZANNE_WOOLSEY -->|"Verwaltungsratsmandat 2004–2014"| N_ORG_US_FLUOR
    N_ORG_US_IDA["Institute for Defense Analyses"]
    N_PER_US_SUZANNE_WOOLSEY -->|"IDA-Mandat in SEC-Offenlegung 2005"| N_ORG_US_IDA
    N_ORG_US_RMI["Rocky Mountain Institute"]
    N_PER_US_SUZANNE_WOOLSEY -->|"RMI-Mandat in SEC-Offenlegung 2005"| N_ORG_US_RMI
    N_PER_US_JAMES_WOOLSEY["R. James Woolsey"]
    N_PER_US_SUZANNE_WOOLSEY -->|"Öffentlich dokumentiertes Eheverhältnis, Stand 2004"| N_PER_US_JAMES_WOOLSEY
    N_PER_DE_KLAUS_DIETER_FRANKENBERGER -->|"Teilnehmer Brussels Forum 2007 (FAZ)"| N_ORG_US_GMF_2012
    N_PRG_US_GMF_MARSHALL_MEMORIAL["Marshall Memorial Fellowship"]
    N_ORG_US_GMF_2012 -->|"Betreibt Austauschprogramm Marshall Memorial Fellowship"| N_PRG_US_GMF_MARSHALL_MEMORIAL
    N_PRG_US_GMF_JOURNALISM["GMF Journalism Fellowship"]
    N_ORG_US_GMF_2012 -->|"Journalism Fellowship seit 1999, getrennt vom MMF"| N_PRG_US_GMF_JOURNALISM
    N_ORG_US_NATIONAL_FORUM_FOUNDATION["National Forum Foundation"]
    N_ORG_US_GMF_2012 -->|"In externer Programminventur 1990 genannte Förderung; keine Zahlungsabrechnung"| N_ORG_US_NATIONAL_FORUM_FOUNDATION
    N_PER_IR_ALI_FALLAHIAN["Ali Fallahian"]
    N_PER_DE_BERND_SCHMIDBAUER["Bernd Schmidbauer"]
    N_PER_IR_ALI_FALLAHIAN -->|"Eingeräumte Forderung zur Einflussnahme auf Mykonos-Verfahren 1993; laut Schmidbauer sofort zurückgewiesen"| N_PER_DE_BERND_SCHMIDBAUER
    N_ORG_DE_BUNDESKANZLERAMT["Bundeskanzleramt"]
    N_DOC_DE_MYKONOS_ERMITTLUNG_1992["Sperrerklärung im Mykonos-Ermittlungsverfahren (04.12.1992)"]
    N_ORG_DE_BUNDESKANZLERAMT -->|"Sperrerklärung 04.12.1992 und ersetztes BND-Schreiben; keine belegte Verbindung zum späteren Fallahian-Treffen"| N_DOC_DE_MYKONOS_ERMITTLUNG_1992
    N_ORG_DE_THYSSENKRUPP["ThyssenKrupp AG"]
    N_ORG_DE_THYSSENKRUPP -->|"Vom DRPR dokumentierte Einladung von Medienvertretern zu firmenfinanzierten Pressereisen; keine redaktionelle Weisung belegt"| N_ORG_DE_FAZ
    N_ORG_DE_THYSSENKRUPP -->|"Vom DRPR dokumentierte Einladung von Medienvertretern zu firmenfinanzierten Pressereisen; keine redaktionelle Weisung belegt"| N_ORG_DE_SUEDDEUTSCHE_ZEITUNG
    N_ORG_DE_TAGESSPIEGEL["Der Tagesspiegel"]
    N_ORG_DE_THYSSENKRUPP -->|"Vom DRPR dokumentierte Einladung von Medienvertretern zu firmenfinanzierten Pressereisen; keine redaktionelle Weisung belegt"| N_ORG_DE_TAGESSPIEGEL
    N_ORG_DE_RHEINISCHE_POST["Rheinische Post"]
    N_ORG_DE_THYSSENKRUPP -->|"Vom DRPR dokumentierte Einladung von Medienvertretern zu firmenfinanzierten Pressereisen; keine redaktionelle Weisung belegt"| N_ORG_DE_RHEINISCHE_POST
    N_ORG_DE_NRZ["Neue Ruhr / Neue Rhein Zeitung"]
    N_ORG_DE_THYSSENKRUPP -->|"Vom DRPR dokumentierte Einladung von Medienvertretern zu firmenfinanzierten Pressereisen; keine redaktionelle Weisung belegt"| N_ORG_DE_NRZ
    N_ORG_DE_DRPR["Deutscher Rat für Public Relations"]
    N_ORG_DE_DRPR -->|"Ermahnung wegen unverhältnismäßiger Pressereisen; ausdrücklich keine formelle Rüge"| N_ORG_DE_THYSSENKRUPP
    N_PER_DE_JUERGEN_CLAASSEN["Jürgen Claassen"]
    N_PER_DE_JUERGEN_CLAASSEN -->|"Vorstandsmitglied 21.01.2011–31.12.2012; Geschäftsbericht 2011/12 nennt Recht, Compliance, Kommunikation und Politik im selben Ressort"| N_ORG_DE_THYSSENKRUPP
    N_PER_DE_ALEXANDER_WILKE["Alexander Wilke"]
    N_PER_DE_ALEXANDER_WILKE -->|"Kommunikationsverantwortung und Aufarbeitung gegenüber DRPR"| N_ORG_DE_THYSSENKRUPP
    N_ORG_DE_PARK_AVENUE["Park Avenue (Gruner + Jahr)"]
    N_PER_DE_UDO_ULFKOTTE -->|"Zeitgenössisch als Chefreporter bezeichnet; Ausscheiden bis 30.06.2006 berichtet"| N_ORG_DE_PARK_AVENUE
    N_ORG_DE_GRUNER_JAHR["Gruner + Jahr (historischer Verlag)"]
    N_ORG_DE_GRUNER_JAHR -->|"Verlag zur Testausgabe Juni und zum regulären Start Oktober 2005"| N_ORG_DE_PARK_AVENUE
    N_PER_DE_HOLGER_CHRISTMANN["Holger Christmann"]
    N_PER_DE_HOLGER_CHRISTMANN -->|"Von zeitgenössischem Branchenbericht als berufliche Vermittlung zum Magazin Park Avenue beschrieben; kein Geheimdienstbezug belegt"| N_PER_DE_UDO_ULFKOTTE
    N_ORG_US_ANACONDA_COPPER_1972["Anaconda Company (Chile-Kupferbeteiligungen 1972–1977)"]
    N_ORG_US_OPIC_1971 -->|"GAO 1976: OPIC wies September 1972 zwei Anaconda/Chile-Copper-Enteignungsforderungen zusammen ca. 154 Mio USD wegen streitiger Policendeckung zurück; keine akzeptierte Leistung."| N_ORG_US_ANACONDA_COPPER_1972
    N_ORG_CL_CHILE_COPPER_ANACONDA_1972["Chile Copper Company (Anaconda-Tochter, 1972)"]
    N_ORG_US_ANACONDA_COPPER_1972 -->|"GAO-Bilanzbericht benennt Chile Copper Company ausdrücklich als Tochter der Anaconda Company in 1972er gemeinsamen OPIC-Versicherungsforderungen."| N_ORG_CL_CHILE_COPPER_ANACONDA_1972
    N_ORG_CL_MILITARY_JUNTA_1973 -->|"GAO 1976: Chile vereinbarte Juli 1974 mit Anaconda ca. 65 Mio USD Cash und chilenische Schuldscheine Nominalwert 188 Mio USD; nicht mit OPIC-1977-Abwicklung addieren."| N_ORG_US_ANACONDA_COPPER_1972
    N_ORG_US_OPIC_1971 -->|"Dreierschiedsgericht 17.07.1975 bejahte laut US-GAO und Gericht OPIC-Haftung gegenüber Anaconda, bestimmte jedoch noch keinen Zahlbetrag; Ablehnung von 1972 nicht Endstand."| N_ORG_US_ANACONDA_COPPER_1972
    N_ORG_US_DISTRICT_COURT_DC_1976["U.S. District Court for the District of Columbia (Anaconda-Urteil 1976)"]
    N_ORG_US_DISTRICT_COURT_DC_1976 -->|"418 F. Supp. 107 vom 20.07.1976: Gericht wies OPIC-Antrag zur Aufhebung des Anaconda-Schiedsspruchs wegen behaupteter Befangenheit ab; kein Korruptionsbefund gegen Anaconda."| N_ORG_US_OPIC_1971
    N_ORG_US_OPIC_1971 -->|"GAO-Bilanz zum 30.06.1975: 128.659.383 USD Chile-bezogene Eventualgarantien auf von Chile übernommene Entschädigungs-/Schuldverpflichtungen; einschliesslich Zinsen, keine Barauszahlung."| N_ORG_CL_MILITARY_JUNTA_1973
    N_ORG_US_OPIC_1971 -->|"GAO 1977 und DFC FY77: OPIC-Anaconda-Vergleich 31.03.1977, Cashanteil exakt 47.504.034 USD; OPIC erhielt zudem laut GAO ca. 27,5 Mio USD Chile-Notes als Gegenwert, keine Nettoverlustbehauptung."| N_ORG_US_ANACONDA_COPPER_1972
    N_ORG_US_OPIC_1971 -->|"DFC FY77: 47.588.104 USD Garantieanteil von insgesamt 95.092.138 USD im Anaconda-Vergleich; Eventualhaftung auf Chile-Notes, keine sofortige Barauszahlung."| N_ORG_US_ANACONDA_COPPER_1972
    N_ORG_US_OPIC_1971 -->|"DFC FY78: Bank of America/Petrodow II, Chile, Versicherungsart A Unkonvertierbarkeit, exakt 868.642 USD Garantie, 0 USD Cash. Keine Datierung auf im UN-Vertrag geplante Zahlung Juni 1974."| N_ORG_US_BANK_OF_AMERICA_1974
    N_ORG_US_OPIC_1971 -->|"DFC FY78: Bank of America/Arauco III, Chile, Versicherungsart A Unkonvertierbarkeit, exakt 4.397.727 USD Garantie, 0 USD Cash; Kreditprojekt laut UNTS 1974 namentlich zuordenbar, Policenidentität offen."| N_ORG_US_BANK_OF_AMERICA_1974
    N_ORG_INT_OVERSEAS_INVESTMENT_INSURANCE_GROUP_1975["Overseas Investment Insurance Group (OPIC-Mitversicherer 1975)"]
    N_ORG_US_OPIC_1971 -->|"GAO ID-77-24: private Unternehmen in OIIG traten seit 01.01.1975 als Mitversicherer neu ausgestellter OPIC-Policen und als Rückversicherer älterer Verträge auf; keine konkrete Chile-Payout-Zuordnung."| N_ORG_INT_OVERSEAS_INVESTMENT_INSURANCE_GROUP_1975
    N_ORG_GB_LLOYDS_LONDON_1976["Lloyd's of London (OPIC-Rückversicherung 1976)"]
    N_ORG_US_OPIC_1971 -->|"US-GAO ID-77-24 Druckseite 8: OPIC unterhielt 1976 eigenen Rückversicherungsvertrag mit Lloyd's of London, getrennt von OIIG; keine bewiesene Zahlung an Anaconda, ITT oder BoFA."| N_ORG_GB_LLOYDS_LONDON_1976
    N_ORG_DE_THYSSENKRUPP -->|"Geschäftsbericht 2012/13 weist vertraglichen Ausgleich von 3.754.000 EUR aus; keine nachgewiesene unzulässige Gegenleistung"| N_PER_DE_JUERGEN_CLAASSEN
    N_ORG_DE_KPMG_AG["KPMG AG Wirtschaftsprüfungsgesellschaft"]
    N_ORG_DE_THYSSENKRUPP -->|"Vorstandsauftrag zur CMS-Prüfung 2011; Wirksamkeitszeitraum April–September, begrenzter Prüfungsumfang"| N_ORG_DE_KPMG_AG
    N_ORG_DE_BDO_AG["BDO AG Wirtschaftsprüfungsgesellschaft"]
    N_ORG_DE_THYSSENKRUPP -->|"Freiwillige Sonderprüfung 2013: Weiterentwicklung des internen Kontrollsystems, Prüfungsgegenstand 1"| N_ORG_DE_BDO_AG
    N_PER_DE_HANS_JOACHIM_BOECKING["Hans-Joachim Böcking"]
    N_ORG_DE_THYSSENKRUPP -->|"Freiwillige Sonderprüfung 2013: KPMG-Empfehlungen, Investitionscontrolling und Informationswege, Prüfungsgegenstände 2–4"| N_PER_DE_HANS_JOACHIM_BOECKING
    N_ORG_DE_DSW["Deutsche Schutzvereinigung für Wertpapierbesitz e.V."]
    N_ORG_DE_THYSSENKRUPP -->|"Vereinbarung zur freiwilligen Sonderprüfung vom 16.07.2013, nach zuvor abgelehntem Antrag laut Unternehmen"| N_ORG_DE_DSW
    N_PER_DE_CHRISTIAN_STRENGER["Christian Strenger"]
    N_ORG_DE_THYSSENKRUPP -->|"Aktionär als Mitvereinbarungspartner der freiwilligen Sonderprüfung vom 16.07.2013"| N_PER_DE_CHRISTIAN_STRENGER
    N_ORG_US_FEDERAL_FINANCING_BANK_1973["Federal Financing Bank (FFB)"]
    N_ORG_US_OPIC_1971 -->|"FY1977 ca. 36 Mio. USD Zahlungen auf direkte Schadenverbindlichkeiten über Verkauf chilenischer Schuldverschreibungen mit Rückgriff finanziert; keine Zuordnung zu einzelnen Konzernfällen."| N_ORG_US_FEDERAL_FINANCING_BANK_1973
    N_ORG_US_TREASURY -->|"Treasury beaufsichtigte die staatseigene FFB und finanzierte sie nach anfänglicher öffentlicher Finanzierung über Treasury-Kredite; Jahresbericht FY1977 S. 33–35."| N_ORG_US_FEDERAL_FINANCING_BANK_1973
    N_ORG_US_OPIC_1971 -->|"Chile-bezogene OPIC-Eventualgarantien zum 30.09.1977 190,778 Mio. USD und zum 30.09.1978 166,624 Mio. USD; Bestände, keine addierbaren Zahlungen."| N_ORG_CL_MILITARY_JUNTA_1973
    N_ORG_CL_MILITARY_JUNTA_1973 -->|"Forderungen OPIC gegen Chile: 1977 Kapital 130,349 Mio./Zinsen 41,716 Mio.; 1978 Kapital 74,836 Mio./Zinsen 24,197 Mio. USD. Bis Berichtszeitpunkt fällige neu vereinbarte Raten geleistet; keine vollständige Tilgung belegt."| N_ORG_US_OPIC_1971
    N_ORG_GB_LLOYDS_LONDON_1976 -->|"GAO-Aussage 08.09.1977: Lloyd's 12,5 % am Gruppenportfolio, OPIC 74,5 %, übrige private Beteiligung 13 %; individuelle Chile-Policenzuordnung offen."| N_ORG_INT_OVERSEAS_INVESTMENT_INSURANCE_GROUP_1975
    N_ORG_CL_CAP_STEEL_1971["Compañía de Acero del Pacífico (CAP, 1971)"]
    N_ORG_US_BETHLEHEM_STEEL_1971["Bethlehem Steel (Chile-Eisenerzinteressen 1971)"]
    N_ORG_CL_CAP_STEEL_1971 -->|"FRUS 30.03.1971: Vereinbarung über Übernahme chilenischer Eisenerzinteressen, erwartete Entschädigung 20–23 Mio. USD abhängig von Bewertung, 15 Jahresraten ab Juni 1973 zu 5¾ %."| N_ORG_US_BETHLEHEM_STEEL_1971
    N_ORG_US_OPIC_1971 -->|"OPIC garantierte Bethlehem laut FRUS 30.03.1971 mindestens 18 Mio. USD bei Nichterfüllung durch CAP; kein nachgewiesener Garantieabruf."| N_ORG_US_BETHLEHEM_STEEL_1971
    N_ORG_US_OPIC_1971 -->|"OPIC bat Juli 1975 um Neuverhandlung der Chile-Investitionsgarantieregeln; State Department stimmte Verhandlungen zu, Unterzeichnungsfreigabe separat. Kein belegter Vertragsschluss 1975/76."| N_ORG_US_STATE_DEPARTMENT
    N_PER_US_C_FRED_BERGSTEN["C. Fred Bergsten"]
    N_PER_US_C_FRED_BERGSTEN -->|"GAO ID-78-36 Appendix I S. 15 und Appendix II S. 17: C. Fred Bergsten ab 24.05.1977 OPIC-Boardmitglied; kein Nachweis individueller Anordnung der FFB-Transaktion."| N_ORG_US_OPIC_1971
    N_PER_US_C_FRED_BERGSTEN -->|"Assistant Secretary of the Treasury for International Affairs im Jahr 1977, gleichzeitig OPIC-Boardmitglied ab 24.05.; Kongressaussage zur Teilprivatisierung 27.07.1977."| N_ORG_US_TREASURY
    N_ORG_CL_CHAMBER_OF_DEPUTIES["Cámara de Diputados de Chile"]
    N_ORG_CL_ALLENDE_GOVERNMENT_1972 -->|"Oficio 13.794 vom 07.07.1971: Allende/Almeyda ziehen die Genehmigungsvorlage zum US-Investitionsgarantie-Zusatzabkommen vom 03.12.1963 (Boletín 2268) zurück; Kammer stimmt am 13.07.1971 zu. Kein Nachweis damaliger Ratifikation."| N_ORG_CL_CHAMBER_OF_DEPUTIES
    N_ORG_CL_EXOTICA_COPPER_1971["Compañía Minera Exótica (Chile)"]
    N_ORG_CL_CHILE_COPPER_ANACONDA_1972 -->|"DL821: Chile Copper Company hielt historisch 75% an Exótica; keine heutige Beteiligung abgeleitet."| N_ORG_CL_EXOTICA_COPPER_1971
    N_ORG_CL_CORPORACION_DEL_COBRE_1974["Corporación del Cobre (Chile, 1974)"]
    N_ORG_CL_CORPORACION_DEL_COBRE_1974 -->|"DL821: Corporación del Cobre hielt 25% an Exótica; eigene Ansprüche getrennt."| N_ORG_CL_EXOTICA_COPPER_1971
    N_ORG_US_OPIC_1971 -->|"BCCh Acta87 und CRS: 11.890.000 USD Exótica-Eigenkapitalentschädigung bezahlt; Bankkreditdeckung separat bestritten."| N_ORG_CL_CHILE_COPPER_ANACONDA_1972
    N_ORG_CL_CHILE_COPPER_ANACONDA_1972 -->|"DL821: vertragliche Forderungsabtretung an OPIC 06.10.1972; spätere Tilgungen offen."| N_ORG_US_OPIC_1971
    N_ORG_CL_MILITARY_JUNTA_1973 -->|"Vergleich 24.12.1974: 11,25 Mio. Kapital + 2,7 Mio. Zinsen = 13,95 Mio. USD; 4,575 Mio. sofort vorgesehen, 9,375 Mio. Noten; vollständige Zahlung offen."| N_ORG_US_OPIC_1971
    N_ORG_CL_CORPORACION_DEL_COBRE_1974 -->|"Corporación del Cobre war mit Chile und OPIC Vertragspartnerin der Exótica-Vereinbarung; eigene 25%-Ansprüche separat."| N_ORG_US_OPIC_1971
    N_ORG_US_RIGGS_NATIONAL_BANK["Riggs National Bank (Washington, D.C.)"]
    N_ORG_CL_MILITARY_JUNTA_1973 -->|"BCCh 26.12.1974: Zahlungsanweisung Chiles an Riggs bis 31.12. für 4,575 Mio. USD vorgesehen; keine Bankbuchung belegt."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_CL_BANCO_CENTRAL_1974["Banco Central de Chile"]
    N_ORG_CL_BANCO_CENTRAL_1974 -->|"BCCh beschloss Mithaftung für fünf OPIC-Noten à 1,875 Mio. USD, zusammen 9,375 Mio., 8,3% Zins; keine Tilgungsableitung."| N_ORG_US_OPIC_1971
    N_PER_CL_AUGUSTO_PINOCHET["Augusto Pinochet"]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"US-Senatsbericht 2005 identifiziert 28 Riggs-Konten/CDs in Pinochet-Komplex 1979–2004, darunter Konten im Namen von Dritten. Keine Herkunft aus Exótica 1974 nachgewiesen."| N_PER_CL_AUGUSTO_PINOCHET
    N_ORG_CL_ARMED_FORCES_HISTORICAL["Chilenische Streitkräfte (historischer Kontext 1972–2002)"]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"Senatsbericht 2005, IV.B: Riggs hatte langjährige Beziehungen zu chilenischen Militärinstitutionen, stellte 1994 etliche Konten wieder her; Militär und Botschaft zusammen 2002 ca.100 Mio. USD Einlagen. Keine Privatvermögenssumme, keine OPIC-Zahlungsidentität."| N_ORG_CL_ARMED_FORCES_HISTORICAL
    N_ORG_US_OPIC_1971 -->|"DFC FY74 Anaconda Chile 13.640.000 USD Cash, keine Garantie; nicht mit Exótica 11,89 Mio. oder späterer Abwicklung gleichsetzen."| N_ORG_US_ANACONDA_COPPER_1972
    N_ORG_US_OPIC_1971 -->|"DFC FY74 Chile Typ A: 463.207 und 2.633.876 USD Cash, keine Garantien; zweite Zahl Textansicht, letzte Ziffer Faksimile angeschnitten; Policenidentität offen."| N_ORG_US_BANK_OF_AMERICA_1974
    N_ORG_US_OPIC_1971 -->|"DFC FY75 Chile Typ B: 3.010.272 USD Cash, keine Garantie; nicht als Petrodow/Arauco FY78 identifizieren."| N_ORG_US_BANK_OF_AMERICA_1974
    N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971["First National City Bank / Citibank, N.A. (Umbenennung 1976)"]
    N_ORG_US_OPIC_1971 -->|"DFC FY73 Typ B 66.503 USD Cash, CRS 1973 S.75 gerundet 66.500 USD. Keine Identität mit El Mercurio."| N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971
    N_ORG_US_OPIC_1971 -->|"GAO: Chile-Garantiebestand FY82 60,2 Mio. und FY84 9,8 Mio. USD inkl. Zinsen; Differenz keine Barzahlung."| N_ORG_CL_MILITARY_JUNTA_1973
    N_ORG_CL_BANCO_CENTRAL_1974 -->|"Acta1648 Anlage Blatt23: Kontrolle/Registrierung von OPIC-Mitteilungen nach Abkommen 1983/84; keine neue Einzelpolice belegt."| N_ORG_US_OPIC_1971
    N_ORG_US_CHILE_PRIVATE_CREDITOR_BANKS_1971["US-Privatbank-Gläubigerverhandlungen mit Chile (1971–1972)"]
    N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971 -->|"FRUS Dok95: FNCB leitete mit Bank of America 14.12.1971 Zusammenkunft von 43 US-Privatbanken in New York."| N_ORG_US_CHILE_PRIVATE_CREDITOR_BANKS_1971
    N_ORG_US_BANK_OF_AMERICA_1974 -->|"FRUS Dok95: Bank of America leitete mit FNCB 14.12.1971 Zusammenkunft von 43 US-Privatbanken; Einzelverträge nicht identifiziert."| N_ORG_US_CHILE_PRIVATE_CREDITOR_BANKS_1971
    N_ORG_US_STATE_DEPARTMENT -->|"FRUS 12.01.1972: State-Kontakt mit Privatbanken; restriktive Kreditstrategie und Verzögerungsüberlegungen; keine Weisungsausführung belegt."| N_ORG_US_CHILE_PRIVATE_CREDITOR_BANKS_1971
    N_ORG_US_CHILE_CREDITO2_LENDERS_1972["US-Privatbanken des chilenischen Zusatzkredits Crédito 2 (1972)"]
    N_ORG_CL_BANCO_CENTRAL_1974 -->|"Acta87 S.2–3: fünf Ersatznoten zum Zusatzkredit 1972, Plansumme 72.362.886,16 USD; Bankliste fehlt, nicht Exótica-Noten."| N_ORG_US_CHILE_CREDITO2_LENDERS_1972
    N_PER_US_EDWARD_KORRY["Edward M. Korry"]
    N_PER_US_EDWARD_KORRY -->|"Korry bat Washington 16.09.1970 um Lockerung von FNCB-Einziehungsforderungen gegenüber El Mercurio; keine Befolgung belegt."| N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971
    N_PER_US_EDWARD_KORRY -->|"Korry 25.09.1970 nennt BoA bei Vorschlägen wirtschaftlicher Druckmittel; keine Umsetzung/Bankzustimmung nachgewiesen."| N_ORG_US_BANK_OF_AMERICA_1974
    N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971 -->|"CIA/State 23.02. und CIA 10.04.1972 nennen FNCB als Auslandsgläubigerin; Einzelbetrag und OPIC-Identität offen."| N_ORG_CL_EL_MERCURIO_1971
    N_ORG_US_FIRST_WISCONSIN_NATIONAL_BANK_1972["First Wisconsin National Bank (Milwaukee, 1972)"]
    N_ORG_US_FIRST_WISCONSIN_NATIONAL_BANK_1972 -->|"Februar 1972 rund 293.000 USD Schuld bei Bank of Wisconsin; CIA April identifiziert First Wisconsin National Bank; Einziehungslockerung erfolglos."| N_ORG_CL_EL_MERCURIO_1971
    N_ORG_CL_BANCO_CENTRAL_1974 -->|"CIA 10.04.1972: Zentralbankzahlung hing an privater US-Bankenumschuldung und Pariser Abkommen; keine erfolgte Überweisung belegt."| N_ORG_US_FIRST_WISCONSIN_NATIONAL_BANK_1972
    N_ORG_US_STATE_DEPARTMENT -->|"CIA-Vorlage beschreibt erfolglose diplomatische Intervention zur Lockerung der First-Wisconsin-Einziehung."| N_ORG_US_FIRST_WISCONSIN_NATIONAL_BANK_1972
    N_ORG_US_SUN_CHEMICAL_1972["Sun Chemical Company (El-Mercurio-Lieferantin, 1972)"]
    N_ORG_US_SUN_CHEMICAL_1972 -->|"CIA-Akten: US-Lieferkosten ca. 500.000 USD jährlich, Kredit 100.000, Ausweitung auf 300.000 vorgeschlagen, nicht als ausgeführt belegt."| N_ORG_CL_EL_MERCURIO_1971
    N_ORG_US_CIA -->|"CIA-Vorlage 10.04.1972 sah Ablösung der First-Wisconsin-Forderung vor, u.a. durch Beschaffung chilenischer Escudos am Schwarzmarkt. Keine konkret ausgeführte Zahlung oder bewusste CIA-Kooperation der Bank belegt."| N_ORG_US_FIRST_WISCONSIN_NATIONAL_BANK_1972
    N_ORG_US_CIA -->|"CIA 10.04.1972: vorgeschlagene Absicherung zur Ausweitung Lieferantenkredit 100.000 auf 300.000 USD; keine ausgeführte Garantie belegt."| N_ORG_US_SUN_CHEMICAL_1972
    N_ORG_US_40_COMMITTEE_1972["40 Committee (1972)"]
    N_ORG_US_40_COMMITTEE_1972 -->|"965.000 USD Zusatzhilfe gebilligt, einschließlich Schuldendienst und Lieferkredit. Editionsanmerkung Dok108: 11.04.1972; CIA-Rückblick Dok145: 12.04.1972. Keine weitere Auszahlung oder Einzelbankzahlung."| N_ORG_CL_EL_MERCURIO_1971
    N_ORG_US_CITIGROUP_2004["Citigroup Inc. und im Senatsbericht erfasste Vorgänger/Verbundunternehmen (2004)"]
    N_ORG_US_CITIGROUP_2004 -->|"SEC-Prospekt 2004: Citibank, N.A. vollständig im Eigentum von Citicorp, dieses indirekte 100%-Tochter von Citigroup; Bankname seit 01.03.1976. Nicht gleichbedeutend mit identischer Rechtsperson."| N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971
    N_ORG_US_CITIGROUP_2004 -->|"Senatsbericht V.A: 63 US-Konten/CDs 1981–2004 für Pinochet und Familie/verbundene Strukturen; 15 persönliche, 19 Familien-, 29 Offshore-Konten. 1960er-Konto nur Erinnerung, nicht belegt."| N_PER_CL_AUGUSTO_PINOCHET
    N_ORG_US_CITIGROUP_2004 -->|"Senatsbericht V.A dokumentiert am 25.04.1996 403.000 USD von Meritor Investments (Marco Pinochet) über Citi an Pinochet-bezogenes Riggs-Konto. Kein Nachweis OPIC-Herkunft oder Strafbarkeit aller Beteiligten."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_CL_AUGUSTO_PINOCHET_UGARTE_FOUNDATION["Fundación Augusto Pinochet Ugarte (1997)"]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"Riggs spendete 1997 laut Senat 5.000 USD auf Anfrage General Izurietas; Dankschreiben 22.04.1997. Keine nachgewiesene Gegenleistung."| N_ORG_CL_AUGUSTO_PINOCHET_UGARTE_FOUNDATION
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"DOJ 27.01.2005: Riggs bekannte sich schuldig wegen systematischer strafbarer Nichtmeldung verdächtiger Transaktionen bei Pinochet-/Äquatorialguinea-Konten; 16 Mio. USD vereinbarte Geldstrafe. Keine Rückprojektion auf 1974."| N_ORG_US_DOJ
    N_ORG_US_KENNECOTT_COPPER_CORP_1971["Kennecott Copper Corporation / Braden Copper (Chile-Fall)"]
    N_ORG_US_OPIC_1971 -->|"FRUS 29.09.1971 und Anlage 12.01.1972: 85 Mio. USD OPIC-Deckung bei Kennecott, 88 Mio. Kreditforderung umstritten; Deckung keine Auszahlung."| N_ORG_US_KENNECOTT_COPPER_CORP_1971
    N_ORG_US_OPIC_1971 -->|"DFC FY73 Braden Copper/Kennecott: 66.908.494 USD Vergleich/Garantie, 38.709.753 USD später Cash unter Garantie laut Fn.1; nicht addieren, Abrufdatum/Policenidentität offen. CRS 1973 ca.67 Mio. Garantie."| N_ORG_US_KENNECOTT_COPPER_CORP_1971
    N_ORG_US_OPIC_1971 -->|"DFC FY72 Bethlehem: 17.365.721 USD Vergleich/Garantie, 3.076.820 USD später Cash unter Garantie laut Fn.1; nicht addieren, nicht identisch mit 1971 geplanter Mindestdeckung bewiesen."| N_ORG_US_BETHLEHEM_STEEL_1971
    N_ORG_US_OPIC_1971 -->|"DFC Denial Table: Bank of America Chile Typ A, Anspruch 2.913.021 USD, abgelehnt 26.03.1973. Keine Schiedszahlung in Zeile ausgewiesen; keine Identität mit anderen BoA-Policen."| N_ORG_US_BANK_OF_AMERICA_1974
    N_PER_US_PAUL_VOLCKER["Paul A. Volcker (Treasury/OPIC, 1971)"]
    N_PER_US_PAUL_VOLCKER -->|"GAO FY1971 Appendix I/II: Paul Volcker seit 19.01.1971 OPIC-Boardmitglied, gleichzeitig Under Secretary of Treasury for Monetary Affairs. Kein Nachweis individueller Chile-Fallweisung."| N_ORG_US_OPIC_1971
    N_PER_US_PAUL_VOLCKER -->|"GAO FY1971 Appendix II nennt Paul Volcker als Under Secretary of Treasury for Monetary Affairs (Stand 30.06.1971) und OPIC-Boardmitglied."| N_ORG_US_TREASURY
    N_ORG_US_CIA -->|"CIA Dok108, 10.04.1972: Beschaffung chilenischer Escudos am Schwarzmarkt zur Tilgung der First-Wisconsin-Schuld vorgesehen; Decktransaktionen diskutiert. Keine Ausführung oder strafgerichtliche Bewertung belegt."| N_ORG_CL_EL_MERCURIO_1971
    N_ORG_CL_EL_MERCURIO_1971 -->|"CIA Dok108 berichtet, El Mercurio habe bei First Wisconsin den Eindruck einer erfolgten Hinterlegung bei der Zentralbank erweckt, obwohl Mittel fehlten; CIA-Bericht, kein eigenständiges Bank-/Gerichtsdokument."| N_ORG_US_FIRST_WISCONSIN_NATIONAL_BANK_1972
    N_ORG_US_STATE_DEPARTMENT -->|"CIA/State 23.02.1972 diskutierten politische Instrumentalisierung einer möglichen Zeitungseinstellung; NSC 10.04.1972 erwog Pressefreiheitsthema. Keine ausgeführte Schließungsinszenierung belegt."| N_ORG_CL_EL_MERCURIO_1971
    N_PER_US_EDWARD_KORRY -->|"Korry 25.09.1970, Abs.8–14: Kreditbeschränkung, wirtschaftliche Negativpublizistik über Geschäftsleute ohne sichtbare USG, Unternehmensschließung und wirtschaftliche Druckoptionen erwogen; Umsetzung nicht belegt."| N_ORG_CL_ALLENDE_GOVERNMENT_1972
    N_ORG_US_STATE_DEPARTMENT -->|"Anlage 12.01.1972: US-Planung wollte Schuldenerleichterungen politisch begrenzen und Gläubiger schützen, harte Bedingungen, ggf. verzögerte Unterschrift bei zunehmender innerer Unzufriedenheit. Keine pauschale tatsächliche Kreditverweigerung abgeleitet."| N_ORG_CL_ALLENDE_GOVERNMENT_1972
    N_ORG_US_STATE_DEPARTMENT -->|"Anlage 12.01.1972 S.499: State/Defense befürworteten Fortführung noch nicht ausgezahlter 8 Mio. USD Militärkredite im rechtlich möglichen Umfang wegen oppositionellen Potenzials der Streitkräfte; keine neue Auszahlung."| N_ORG_CL_ARMED_FORCES_HISTORICAL
    N_ORG_US_DOD -->|"Anlage 12.01.1972 S.499/511ff: Defense befürwortete mit State Erhalt des FMS-Kreditprogramms für Chile aus politischer Erwägung; 8 Mio. USD ausstehende Auszahlung, keine zusätzliche Summe."| N_ORG_CL_ARMED_FORCES_HISTORICAL
    N_ORG_US_IC_1990S["US Intelligence Community (Wirtschaftsaufklärung 1993–1995)"]
    N_ORG_US_IC_1990S -->|"Wirtschaftsaufklärung für staatliche Entscheidungsträger; SSCI berichtet Juli 1994 über wirtschaftlichen Nutzen"| N_ORG_US_STATE_DEPARTMENT
    N_ORG_US_COMMERCE["US Department of Commerce"]
    N_ORG_US_IC_1990S -->|"Commerce als Nutzer; im Juli 1994 berichtete Vorteile aus Geheimdienstinformationen, Einzelfälle nicht offengelegt"| N_ORG_US_COMMERCE
    N_ORG_US_SSCI["Senate Select Committee on Intelligence (SSCI)"]
    N_ORG_US_STATE_DEPARTMENT -->|"Juli 1994: Darstellung wirtschaftlicher Vorteile in nichtöffentlicher Anhörung"| N_ORG_US_SSCI
    N_ORG_US_COMMERCE -->|"Juli 1994: Darstellung wirtschaftlicher Vorteile in nichtöffentlicher Anhörung"| N_ORG_US_SSCI
    N_PER_US_WILLIAM_STUDEMAN["William O. Studeman"]
    N_PER_US_WILLIAM_STUDEMAN -->|"03.04.1995: Übermittlung koordinierter Intelligence-Community-Antworten zur Anhörung vom 10.01.1995"| N_ORG_US_SSCI
    N_ORG_US_OSAC["Overseas Security Advisory Council (OSAC)"]
    N_ORG_US_STATE_DEPARTMENT -->|"1985 eingerichtetes Forum für Sicherheits- und Informationsaustausch"| N_ORG_US_OSAC
    N_PER_US_JAMES_WOOLSEY -->|"Treffen mit OSAC-Exekutivkomitee 15.11.1993 laut schriftlichem CIA-Nachtrag 03.04.1995"| N_ORG_US_OSAC
    N_ORG_US_NSA["National Security Agency (NSA)"]
    N_ORG_US_NSA -->|"Technische Beratung des Informations-/Technologieschutz-Fachausschusses laut CIA-Antwort April 1995"| N_ORG_US_OSAC
    N_ORG_US_NACIC_1994["National Counterintelligence Center (NACIC, 1994)"]
    N_ORG_US_NACIC_1994 -->|"Technische Beratung des OSAC-Fachausschusses laut CIA-Antwort April 1995"| N_ORG_US_OSAC
    N_ORG_US_FBI["Federal Bureau of Investigation (FBI)"]
    N_ORG_US_IC_1990S -->|"Koordination der Abwehr fremdstaatlich geförderter Wirtschaftsspionage, wechselseitige Warnungen/Briefings laut CIA"| N_ORG_US_FBI
    N_ORG_US_IBM_1992["IBM Corporation (1992)"]
    N_ORG_US_IBM_1992 -->|"IBM-Sicherheitsdirektor Richard E. Mainey als Vizevorsitzender laut Mitgliederliste November 1992; keine spätere Dauer unterstellt"| N_ORG_US_OSAC
    N_ORG_US_CITICORP_1992["Citicorp/Citibank N.A. (1992)"]
    N_ORG_US_CITICORP_1992 -->|"Citicorp/Citibank N.A., eine Vertretung laut Mitgliederliste November 1992; keine spätere Dauer unterstellt"| N_ORG_US_OSAC
    N_ORG_US_BECHTEL_1992["Bechtel Corporation (1992–1996)"]
    N_ORG_US_BECHTEL_1992 -->|"Bechtel-Sicherheitsvertretung laut Mitgliederliste November 1992; keine spätere Dauer unterstellt"| N_ORG_US_OSAC
    N_ORG_US_MCDONNELL_DOUGLAS_1992["McDonnell Douglas (1992–1996)"]
    N_ORG_US_MCDONNELL_DOUGLAS_1992 -->|"McDonnell-Douglas-Vertretung laut Mitgliederliste November 1992; keine spätere Dauer unterstellt"| N_ORG_US_OSAC
    N_ORG_US_BOEING_1993["Boeing (1993–1996)"]
    N_ORG_US_BOEING_1993 -->|"05.08.1993: Unternehmensvertreter Hayden/Blay wünschen Schutz vor fremder Spionage, lehnen Beschaffung fremder Geschäftsgeheimnisse ab"| N_ORG_US_SSCI
    N_ORG_US_TPCC_ADVOCACY["Advocacy Coordinating Network (1993–1994)"]
    N_ORG_US_COMMERCE -->|"Seit November 1993 Exportförderungskoordination mit 17 Behörden laut National Export Strategy"| N_ORG_US_TPCC_ADVOCACY
    N_ORG_US_STATE_DEPARTMENT -->|"Diplomatische Beteiligung an behördenübergreifender Exportförderung 1994"| N_ORG_US_TPCC_ADVOCACY
    N_ORG_US_EXIMBANK_1994["Export–Import Bank of the United States (Exportfinanzierung 1994–1997)"]
    N_ORG_US_EXIMBANK_1994 -->|"EXIM beteiligt sich laut Regierungsbericht an Exportförderungskoordination"| N_ORG_US_TPCC_ADVOCACY
    N_ORG_US_OPIC_1971 -->|"OPIC in Exportförderungskoordination; mögliche SIVAM-Finanzierung ist keine nachgewiesene Auszahlung"| N_ORG_US_TPCC_ADVOCACY
    N_PRG_BR_SIVAM["Sistema de Vigilância da Amazônia (SIVAM)"]
    N_ORG_US_TPCC_ADVOCACY -->|"National Export Strategy nennt diplomatische und kommerzielle Unterstützung der Raytheon-Auswahl"| N_PRG_BR_SIVAM
    N_ORG_US_EXIMBANK_1994 -->|"4.426 Mio. USD EXIM-Finanzierungszusagen zur Unterstützung des Exporteurs/Auftragnehmers FY1994–96; keine Firmenzahlung"| N_ORG_US_BOEING_1993
    N_ORG_US_RAYTHEON_1994["Raytheon Company (SIVAM 1994–2008)"]
    N_ORG_US_EXIMBANK_1994 -->|"1.923 Mio. USD EXIM-Finanzierungszusagen zur Unterstützung des Exporteurs/Auftragnehmers FY1994–96; keine Firmenzahlung"| N_ORG_US_RAYTHEON_1994
    N_ORG_US_EXIMBANK_1994 -->|"938 Mio. USD EXIM-Finanzierungszusagen zur Unterstützung des Exporteurs/Auftragnehmers FY1994–96; keine Firmenzahlung"| N_ORG_US_BECHTEL_1992
    N_ORG_US_EXIMBANK_1994 -->|"745 Mio. USD EXIM-Finanzierungszusagen zur Unterstützung des Exporteurs/Auftragnehmers FY1994–96; keine Firmenzahlung"| N_ORG_US_MCDONNELL_DOUGLAS_1992
    N_ORG_US_EXIMBANK_1994 -->|"530 Mio. USD EXIM-Finanzierungszusagen zur Unterstützung des Exporteurs/Auftragnehmers FY1994–96; keine Firmenzahlung"| N_ORG_US_FLUOR
    N_ORG_SA_GOVERNMENT_1994["Saudi-Arabien (Flugzeugbeschaffung 1994)"]
    N_ORG_SA_GOVERNMENT_1994 -->|"16.02.1994: angekündigte zivile Flugzeugbeschaffung; beide Firmen zusammen knapp 6 Mrd. USD, keine individuelle Zurechnung"| N_ORG_US_BOEING_1993
    N_ORG_SA_GOVERNMENT_1994 -->|"16.02.1994: angekündigte zivile Flugzeugbeschaffung; beide Firmen zusammen knapp 6 Mrd. USD, keine individuelle Zurechnung"| N_ORG_US_MCDONNELL_DOUGLAS_1992
    N_ORG_BR_SENADO_FEDERAL["Senado Federal (Brasilien)"]
    N_ORG_BR_UNION_SIVAM["Brasilianische Union (SIVAM-Verträge)"]
    N_ORG_BR_SENADO_FEDERAL -->|"Resolution 96: 1.288.255.370 USD genehmigter Kredit über Banco do Brasil Grand Cayman, nicht Auszahlungsnachweis"| N_ORG_BR_UNION_SIVAM
    N_ORG_BR_BANCO_DO_BRASIL_CAYMAN_1994["Banco do Brasil S.A., Agência Grand Cayman (1994)"]
    N_ORG_US_EXIMBANK_1994 -->|"Resolution 96 genehmigt Weiterleitung von EXIM-Mitteln durch die Grand-Cayman-Niederlassung"| N_ORG_BR_BANCO_DO_BRASIL_CAYMAN_1994
    N_ORG_BR_BANCO_DO_BRASIL_CAYMAN_1994 -->|"1.288.255.370 USD genehmigte externe Kreditoperation laut Art. 1; keine tatsächliche Zahlung belegt"| N_ORG_BR_UNION_SIVAM
    N_ORG_US_RAYTHEON_1994 -->|"Resolution 97: 239,2 Mio. USD genehmigter Lieferantenkredit, 9 Prozent Festzins nach ursprünglicher Regelung"| N_ORG_BR_UNION_SIVAM
    N_ORG_BR_SENADO_FEDERAL -->|"Resolutionen 96/97 Art. 3: geplanter CCSIVAM-Vertrag mit ESCA/Raytheon-Konsortium als Finanzierungsbedingung; nicht mit späterem Vertrag 01/95 gleichgesetzt"| N_PRG_BR_SIVAM
    N_ORG_US_EXIMBANK_1994 -->|"EXIM-Rückblick: 1994 ca. 1,3 Mrd. USD bewilligt; GAO AP 67303 bestätigt Datum und spätere Kreditänderung"| N_PRG_BR_SIVAM
    N_ORG_US_EXIMBANK_1994 -->|"04.03.1997: 34 Mio. USD Kreditänderung AP 67303, Raytheon-Lieferungen; nicht zusätzlich zur ursprünglichen Gesamtsumme addieren"| N_PRG_BR_SIVAM
    N_ORG_BR_CCSIVAM["Comissão de Coordenação de Implantação do SIVAM (CCSIVAM)"]
    N_DOC_BR_CCSIVAM_RAYTHEON_0195["Vertrag 01/95 – CCSIVAM/Raytheon"]
    N_ORG_BR_CCSIVAM -->|"Vertrag 01/95 CCSIVAM/Raytheon, aus gerichtlicher Wiedergabe identifiziert; vollständiger Vertragsvolltext fehlt"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_US_RAYTHEON_1994 -->|"Vertrag 01/95 mit CCSIVAM; ursprüngliche Aufgabenabgrenzung gerichtlich beanstandet"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_BR_ESCA["ESCA – Engenharia de Controle e Automação S.A."]
    N_ORG_BR_ESCA -->|"Ursprüngliche nationale Integratorin; später nach Vorwürfen des Sozialversicherungsbetrugs aus Vertrag entfernt"| N_PRG_BR_SIVAM
    N_ORG_BR_ATECH_FOUNDATION["Fundação Aplicações de Tecnologias Críticas (ATECH)"]
    N_ORG_BR_ATECH_FOUNDATION -->|"1997 durch Nachträge 9/10 als nationale Integratorin einbezogen (TRF4 2003); spätere strategische Aufgabenabgrenzung im STJ-Urteil 2008"| N_PRG_BR_SIVAM
    N_ORG_BR_UNION_SIVAM -->|"Luftfahrtministerium meldet dem Senat Vertragswirksamkeit ab 25.07.1997 nach geänderten Resolutionen"| N_PRG_BR_SIVAM
    N_ORG_BR_CPI_SIVAM_2002["CPI SIVAM (Câmara dos Deputados)"]
    N_ORG_BR_CPI_SIVAM_2002 -->|"CPI-Abschluss 04.06.2002: Indizien, fehlende Auslandsbankdaten, keine Strafentscheidung"| N_PRG_BR_SIVAM
    N_ORG_BR_MPF["Ministério Público Federal (Brasilien)"]
    N_ORG_BR_CPI_SIVAM_2002 -->|"Abschlussbericht und gesonderte Gegenunterlagen zur Weitergabe an MPF bestimmt; Eingangsbeleg und Verfahrensausgang offen"| N_ORG_BR_MPF
    N_ORG_BR_TRF4["Tribunal Regional Federal da 4ª Região"]
    N_ORG_BR_TRF4 -->|"2003 bestätigt TRF4 die 1997 ausgesprochene Nichtigkeit; spätere Aufhebung durch STJ beachten"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_BR_STJ["Superior Tribunal de Justiça (STJ)"]
    N_ORG_BR_STJ -->|"03.04.2008 REsp 719.548-PR: Vorentscheidung aufgehoben, Verfahren ohne Sachentscheidung beendet; Vermögensschaden nicht nachgewiesen"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_BR_BANCO_DO_BRASIL_SIVAM_1997["Banco do Brasil S.A. (SIVAM, 1997–2006)"]
    N_ORG_BR_BANCO_DO_BRASIL_SIVAM_1997 -->|"Grand-Cayman-Niederlassung des vertraglichen SIVAM-Finanzierers Banco do Brasil"| N_ORG_BR_BANCO_DO_BRASIL_CAYMAN_1994
    N_ORG_US_EXIMBANK_1994 -->|"Vertrag AP067303XX, direktes EXIM-Limit USD1.288.255.370, laut TCU1249/2005; kein Einzelabrufnachweis"| N_ORG_BR_BANCO_DO_BRASIL_CAYMAN_1994
    N_ORG_US_EXIMBANK_1994 -->|"EXIM-garantierte Linie AP067902XX, Limit USD105.046.668,50; Garantie nicht mit direkter Auszahlung gleichgesetzt"| N_ORG_BR_BANCO_DO_BRASIL_CAYMAN_1994
    N_ORG_NL_ABN_AMRO_SIVAM_1997["ABN AMRO Bank (SIVAM-Refinanzierung 1997)"]
    N_ORG_NL_ABN_AMRO_SIVAM_1997 -->|"1997 als einer von drei Kreditgebern genannt, durch endgültigen Prospekt bestätigt; exakte einzelne Tranche nicht dokumentiert"| N_ORG_BR_BANCO_DO_BRASIL_SIVAM_1997
    N_ORG_SE_SVENSK_EXPORTKREDIT_SIVAM_1997["AB Svensk Exportkredit (SEK, SIVAM)"]
    N_ORG_SE_SVENSK_EXPORTKREDIT_SIVAM_1997 -->|"TCU1249/2005: unterzeichneter SEK-Finanzierungsvertrag mit BB Grand Cayman, Limit USD91.025.000"| N_ORG_BR_BANCO_DO_BRASIL_CAYMAN_1994
    N_ORG_BR_BANCO_DO_BRASIL_SIVAM_1997 -->|"Drei Gegenverträge mit der Union; USD1.484.327.038,50 Vertragsvolumen und 1,5 Prozentpunkte jährliche Zinsvergütung laut BCB"| N_ORG_BR_UNION_SIVAM
    N_ORG_BR_BANCO_DO_BRASIL_SIVAM_1997 -->|"Endgültiger Prospekt: ca. USD1,3 Mrd. kumulativ ausgezahlt bis 31.03.2006; keine Empfänger-Einzelabrechnung"| N_ORG_BR_UNION_SIVAM
    N_ORG_BR_UNION_SIVAM -->|"72,1% des stimmberechtigten und gesamten Kapitals am 31.03.2006 laut endgültigem Prospekt"| N_ORG_BR_BANCO_DO_BRASIL_SIVAM_1997
    N_ORG_BR_BCB["Banco Central do Brasil (BCB)"]
    N_ORG_BR_CMN["Conselho Monetário Nacional (CMN)"]
    N_ORG_BR_BCB -->|"Voto305/97 / CMN129/97 empfiehlt 0 statt 100% Risikogewicht für strategische SIVAM-Kredite"| N_ORG_BR_CMN
    N_ORG_BR_CMN -->|"CMN genehmigt 28.08.1997 Risikogewicht 0% für SIVAM; BCB444/97 bestätigt Eigenkapitalentlastung, keine tatsächliche Risikolosigkeit"| N_ORG_BR_BANCO_DO_BRASIL_SIVAM_1997
    N_ORG_US_RAYTHEON_1994 -->|"Raytheon Credit Facility mit Limit USD239,2 Mio. laut TCU1249/2005; tatsächlicher Einzelabruf offen"| N_ORG_BR_UNION_SIVAM
    N_ORG_INT_SIVAM_VENDOR_TRUST_1994["SIVAM Vendor Trust (Kreditgenehmigung 1994)"]
    N_ORG_INT_SIVAM_VENDOR_TRUST_1994 -->|"Resolution95/1994 genehmigt USD48 Mio. SIVAM Vendor Trust; TCU1249/2005 §15 Fn.3 bestätigt den Vertragspartner der Vendor Facility; Einzelabruf offen"| N_ORG_BR_UNION_SIVAM
    N_ORG_BR_SENADO_FEDERAL -->|"Res.37/1996 hebt Art.3/4 der fünf ursprünglichen Kreditresolutionen auf, Fristen +270 Tage und neue Schutz-/Ausschreibungsbedingungen"| N_PRG_BR_SIVAM
    N_ORG_BR_EMBRAER_SIVAM["Embraer (SIVAM-Verträge, 1990er–2005)"]
    N_ORG_BR_EMBRAER_SIVAM -->|"1997 durch dieselben Nachträge 9/10 als Flugzeuglieferantin in Vertrag 01/95 aufgenommen; exakter Tag nicht belegt"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_BR_ATECH_FOUNDATION -->|"1997 durch Nachträge 9/10 in Vertrag 01/95 aufgenommen, nicht erst 2005/2008; exakter Tag nicht belegt"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_BR_TCU["Tribunal de Contas da União (TCU)"]
    N_ORG_BR_CMO["Comissão Mista de Orçamento (CMO)"]
    N_ORG_BR_TCU -->|"TCU ordnet Warnung vor möglicher vorzeitiger Fälligkeit von rund USD1,5 Mrd. bei Nichtzahlung an; kein Nachweis eingetretener Fälligstellung"| N_ORG_BR_CMO
    N_ORG_BR_TCU -->|"TCU dokumentiert Klausel24.1.18 und verknüpfte Default-Klauseln der fünf Finanzierungen, bei qualifiziertem Zahlungsverzug mögliche Kündigung/Fälligstellung"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_BR_UNION_SIVAM -->|"Lei11.199 vom 24.11.2005: R$70 Mio. Zusatzbewilligung; keine Zahlungsabrechnung"| N_PRG_BR_SIVAM
    N_ORG_BR_UNION_SIVAM -->|"CPI2002 S.126 gibt TCU-Prüfung wieder: R$2 Mio. an ESCA 1994–95 für Beratung/Engineering zur Integrationslogik; keine Bestechungsfeststellung"| N_ORG_BR_ESCA
    N_PER_BR_JOSE_ROBERTO_TOSCANO_DANTAS["José Roberto Toscano Dantas"]
    N_ORG_BR_ESCA -->|"TCU48/2001 erörtert ESCA-Vergütung des Rechtsberaters auf Anregung des Ministeriums; spätere Mehrheit sah Schaden/Bereicherung/bösen Glauben nicht nachgewiesen"| N_PER_BR_JOSE_ROBERTO_TOSCANO_DANTAS
    N_ORG_BR_CISCEA["Comissão de Implantação do Sistema de Controle do Espaço Aéreo (CISCEA)"]
    N_PER_BR_JOSE_ROBERTO_TOSCANO_DANTAS -->|"TCU48/2001 dokumentiert längerfristige juristische Tätigkeit für Luftwaffe/CISCEA neben ESCA-Vergütung; zeitliche Aussage auf Prüfakte beschränkt"| N_ORG_BR_CISCEA
    N_ORG_BR_TCU -->|"Technische Prüfung zu Auswahlsitzung 13.09.1993: sechs von neun Beteiligten mit ESCA-Verbindungen; Mehrheit hob 2001 die Ziffern a–c von 87/96 auf; keine strafrechtliche Entscheidung"| N_ORG_BR_ESCA
    N_ORG_BR_TCU -->|"TCU110/96 bezog ESCA in besondere Rechnungsprüfung ein; TCU48/2001 hob 87/96 a–c später auf, kein Strafurteil"| N_ORG_BR_ESCA
    N_ORG_BR_TCU -->|"TCU82/97: umverteilte Teilkosten USD28.475.782, Bezifferung nicht verifiziert; Konsortienüberschneidung im abweichenden Prüfbeitrag, keine bewiesene Absprache"| N_DOC_BR_CCSIVAM_RAYTHEON_0195
    N_ORG_BR_TCU -->|"17.11.1999: TCU850/99 beurteilt Direktvergabe an Embraer/ATECH als regulär; Entscheidung veröffentlicht, übrige Akten vertraulich"| N_ORG_BR_CCSIVAM
    N_ORG_BR_TCU -->|"TCU850/99 Ziff.8.2–8.3: Übermittlung von Entscheidung und Grundlagen an Senatspräsidentschaft sowie Senatoren Valadares/Amorim unter Vertraulichkeit angeordnet"| N_ORG_BR_SENADO_FEDERAL
    N_ORG_BR_SCHAHIN_SIVAM_1999["Schahin (SIVAM-Bauauftrag 1999)"]
    N_ORG_BR_CCSIVAM -->|"Bauauftrag 001/CCSIVAM/99; CCSIVAM gestattete 20.12.1999 ausnahmsweise Zahlung vor vollständigen Abgabennachweisen, laut TCU2001 später nachgereicht"| N_ORG_BR_SCHAHIN_SIVAM_1999
    N_ORG_BR_UNION_SIVAM -->|"PPA-Auswertung 2004, Aktion5523 Flugzeuge: physisch 2003 abgeschlossen, offene Haushaltsverbindlichkeiten R$4,345 Mio. aus 2003, Budget 2004 R$3 Mio.; keine Auszahlung belegt"| N_PRG_BR_SIVAM
    N_PER_CL_INES_LUCIA_PINOCHET["Inés Lucía Pinochet"]
    N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004["Bank of America – Kontenverbund laut Senatsberichten 2005/2010"]
    N_PER_CL_INES_LUCIA_PINOCHET -->|"Drei US-Konten und zeitweise bis zu sechs CDs; Höchststand ca. 420.000 USD (12/2002)."| N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"300.000 USD aus Riggs-London-Scheck am 30.09.2002 auf Konto von Inés Lucía Pinochet bei Bank of America."| N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004
    N_ORG_US_PINEBANK_MIAMI["PineBank (Miami)"]
    N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004 -->|"130.000 USD über Bank-of-America-Schecks an PineBank ab 09.10.2002; keine gesicherte Identität mit dem vorherigen Riggs-Eingang."| N_ORG_US_PINEBANK_MIAMI
    N_ORG_CL_BANKBOSTON_CHILE_2001["BankBoston Chile (2001)"]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"Zwei Riggs-Schecks zu je 50.000 USD am 03.01. und 01.10.2001 bei BankBoston Chile eingelöst."| N_ORG_CL_BANKBOSTON_CHILE_2001
    N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004 -->|"FleetBoston-Erwerb 2004; BankBoston Chile erst dadurch dem späteren Bank-of-America-Verbund zugeordnet."| N_ORG_CL_BANKBOSTON_CHILE_2001
    N_ORG_PT_BANCO_ESPIRITO_SANTO_2005["Banco Espírito Santo (Lissabon, 2005)"]
    N_ORG_US_ESPIRITO_SANTO_BANK_MIAMI["Espírito Santo Bank (Miami)"]
    N_ORG_PT_BANCO_ESPIRITO_SANTO_2005 -->|"Miami-Bank im Senatsbericht 2005 als Tochter von Banco Espírito Santo Lissabon bezeichnet."| N_ORG_US_ESPIRITO_SANTO_BANK_MIAMI
    N_PER_CL_AUGUSTO_PINOCHET -->|"Mindestens sechs Konten/CDs im Pinochet-Komplex und mindestens 3,9 Mio. USD Einlagen 1991–2000 (Senatsuntersuchung)."| N_ORG_US_ESPIRITO_SANTO_BANK_MIAMI
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"Ehemalige Mitarbeiter von Riggs International Banking Corporation (einschließlich früherem Leiter) bei Espírito Santo; Kundenvermittlung im Bericht rekonstruiert."| N_ORG_US_ESPIRITO_SANTO_BANK_MIAMI
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"Ca. 525.000 USD aus einem Riggs-Konto eines Militärangehörigen an Espírito Santo, August 1992 bis August 1994."| N_ORG_US_ESPIRITO_SANTO_BANK_MIAMI
    N_ORG_BS_DELOITTE_TOUCHE_1991["Deloitte & Touche (Bahamas, 1991)"]
    N_ORG_BS_DELOITTE_TOUCHE_1991 -->|"Laut Senatsbericht Vertrag über Dienstleistungen einschließlich Verwaltung der Riggs Bank & Trust Co. (Bahamas)."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"Januar 1991: 1,15 Mio. USD vom Riggs-Gemeinschaftskonto Pinochets/Ehefrau über Bank of Bahamas zugunsten Deloitte & Touche."| N_ORG_BS_DELOITTE_TOUCHE_1991
    N_ORG_BS_DELOITTE_TOUCHE_1991 -->|"Oktober 1991: 1,19 Mio. USD über Deloitte & Touche zugunsten Trilateral International Trading bei Espírito Santo. Herkunftsvermutung des Senats, keine exakte Betragsidentität."| N_ORG_US_ESPIRITO_SANTO_BANK_MIAMI
    N_ORG_US_COUTTS_INTERNATIONAL_1999["Coutts & Co. (USA) International (1999)"]
    N_ORG_US_ESPIRITO_SANTO_BANK_MIAMI -->|"Dezember 1999 ca. 2,3 Mio. USD von drei Espírito-Santo-Konten zugunsten Eastview Finance bei Coutts."| N_ORG_US_COUTTS_INTERNATIONAL_1999
    N_ORG_ES_BANCO_SANTANDER_CENTRAL_HISPANO_2004["Banco Santander Central Hispano (2004)"]
    N_ORG_ES_BANCO_SANTANDER_CENTRAL_HISPANO_2004 -->|"2003 Erwerb des betreffenden internationalen Privatbankgeschäfts von RBS; Übertragung der Konten 2004."| N_ORG_US_COUTTS_INTERNATIONAL_1999
    N_ORG_ES_BANCO_ATLANTICO_1981_2000["Banco Atlántico (1981–2000)"]
    N_ORG_ES_BANCO_ATLANTICO_1981_2000 -->|"Über 5,8 Mio. USD an Pinochet-bezogene Riggs-Konten 1981–2000; Herkunft und Endbegünstigte teilweise ungeklärt."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_OCEAN_BANK_MIAMI["Ocean Bank (Miami)"]
    N_ORG_US_CITIGROUP_2004 -->|"Mindestens fünf Überweisungen von Meritor über Cititrust Bahamas an Ocean Bank, zusammen 349.326 USD (10/2003–06/2004); Gruppenzuordnung retrospektiv."| N_ORG_US_OCEAN_BANK_MIAMI
    N_ORG_CL_BANCO_DE_CHILE_2005["Banco de Chile (einschließlich US-Niederlassung)"]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"36 Riggs-Schecks über zusammen ca. 1,8 Mio. USD bei Banco de Chile in Chile eingelöst (08/2000–08/2003)."| N_ORG_CL_BANCO_DE_CHILE_2005
    N_ORG_US_FEDERAL_RESERVE -->|"Anordnung zur Verbesserung der Geldwäscheprävention, wirksam 01.02.2005."| N_ORG_CL_BANCO_DE_CHILE_2005
    N_ORG_US_FEDERAL_RESERVE -->|"Beendigung der Aufsichtsanordnung am 02.06.2008."| N_ORG_CL_BANCO_DE_CHILE_2005
    N_PER_US_ASHLEY_LEE["R. Ashley Lee"]
    N_PER_US_ASHLEY_LEE -->|"Leitender Riggs-Prüfer; am 08.08.2002 aus Prüfung zurückgezogen. Persönliche Vorwürfe strittig."| N_ORG_US_OCC
    N_PER_US_ASHLEY_LEE -->|"Wechsel aus OCC zu Riggs im Oktober 2002; OIG 2006 berichtet passenden, nicht namentlich identifizierten Ermittlungsabschluss ohne Belege für untersuchte Straftaten."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_OCC -->|"OCC erklärte am 03.06.2004, seit 1997 erkannte BSA-Mängel nicht früh genug förmlich verfolgt zu haben."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_OCC -->|"25 Mio. USD Geldbuße vom 13.05.2004, koordiniert mit FinCEN; insgesamt eine Zahlung von 25 Mio. USD."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_FINCEN["Financial Crimes Enforcement Network (FinCEN)"]
    N_ORG_US_FINCEN -->|"Koordinierte 25-Mio.-USD-Sanktion mit OCC; durch dieselbe einmalige Treasury-Zahlung zu erfüllen, nicht zusätzlich."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_DOJ -->|"US-Staatsanwalt Wainstein bat am 08.08.2004 um Einstellung bestimmter Riggs-bezogener Reviewaktivitäten; allgemeine QMD-Prüfung lief weiter."| N_ORG_US_OCC
    N_DOC_US_PL108_458_SEC6303["Public Law 108–458, Section 6303 (2004)"]
    N_DOC_US_PL108_458_SEC6303 -->|"Befristete Beschäftigungsbeschränkung für bestimmte leitende Prüfer, wirksam zwölf Monate nach Erlass; keine Rückwirkung auf Lee."| N_ORG_US_OCC
    N_ORG_US_RIGGS_NATIONAL_CORPORATION["Riggs National Corporation"]
    N_ORG_US_RIGGS_NATIONAL_CORPORATION -->|"Riggs Bank als Tochtergesellschaft der Riggs National Corporation im Untersuchungszeitraum."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_PER_US_ROBERT_ALLBRITTON["Robert Allbritton"]
    N_PER_US_ROBERT_ALLBRITTON -->|"CEO und Chairman der Holding bis Rücktritt 07.03.2005."| N_ORG_US_RIGGS_NATIONAL_CORPORATION
    N_PER_US_ROBERT_ALLBRITTON -->|"Chairman von Riggs Bank; Rücktritt 07.03.2005."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_PER_US_LAWRENCE_I_HEBERT["Lawrence I. Hebert"]
    N_PER_US_LAWRENCE_I_HEBERT -->|"Bankpräsident und CEO seit Februar 2001; SEC-Mitteilung vom 11.03.2005 nennt ihn weiterhin in dieser Funktion. Ausscheidensdatum nicht belegt."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_ALLBRITTON_COMMUNICATIONS_2004["Allbritton Communications Company (2004)"]
    N_PER_US_LAWRENCE_I_HEBERT -->|"Weitere Leitungsfunktionen bei Allbritton Communications bis Oktober 2004, parallel zur Bankleitung."| N_ORG_US_ALLBRITTON_COMMUNICATIONS_2004
    N_ORG_US_PERPETUAL_CORPORATION_2004["Perpetual Corporation (2004)"]
    N_PER_US_LAWRENCE_I_HEBERT -->|"Präsident der ACC-Mutter Perpetual Corporation 1981–10/2004."| N_ORG_US_PERPETUAL_CORPORATION_2004
    N_ORG_US_PERPETUAL_CORPORATION_2004 -->|"Perpetual Corporation in SEC-Meldung als Muttergesellschaft von ACC bezeichnet."| N_ORG_US_ALLBRITTON_COMMUNICATIONS_2004
    N_ORG_US_ALLBRITTON_COMMUNICATIONS_2004 -->|"506.160 USD 2004 für Büroräume, Veranstaltungslogen und Kontodienstleistungen, nach SEC-8-K; keine redaktionelle Weisung belegt."| N_ORG_US_RIGGS_NATIONAL_CORPORATION
    N_PER_US_STEVEN_B_PFEIFFER["Steven B. Pfeiffer"]
    N_PER_US_STEVEN_B_PFEIFFER -->|"Direktor der Riggs-Holding laut Senatsbericht 2004 seit 1989."| N_ORG_US_RIGGS_NATIONAL_CORPORATION
    N_ORG_US_FULBRIGHT_JAWORSKI_2004["Fulbright & Jaworski (2004)"]
    N_PER_US_STEVEN_B_PFEIFFER -->|"Gleichzeitig Partner von Fulbright & Jaworski laut Senatsbericht 2004."| N_ORG_US_FULBRIGHT_JAWORSKI_2004
    N_ORG_US_FULBRIGHT_JAWORSKI_2004 -->|"Rechtsdienstleistungen für Riggs laut Senatsbericht 2004, keine strafrechtliche Mitwirkung allein daraus."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_GQ_GOVERNMENT_1995_2004["Regierung Äquatorialguineas (1995–2004)"]
    N_ORG_GQ_GOVERNMENT_1995_2004 -->|"Seit 1995 staatliche und amtsträgerbezogene Konten; mehr als 60 Konten/CDs einschließlich Angehöriger, zeitweise 400–700 Mio. USD Einlagen 2003 im Gesamtkomplex."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_GQ_KALUNGA_COMPANY_SA["Kalunga Company S.A."]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"16 Überweisungen aus staatlichem Öleinnahmenkonto, 26.483.982,57 USD (06/2000–12/2003), laut Senatstabelle."| N_ORG_GQ_KALUNGA_COMPANY_SA
    N_ORG_GQ_KALUNGA_COMPANY_SA -->|"Empfängerkonto der 16 Öleinnahmentransfers bei Santander Madrid; Endbegünstigung ungeklärt."| N_ORG_ES_BANCO_SANTANDER_CENTRAL_HISPANO_2004
    N_ORG_INT_APEXSIDE_TRADING_LTD["Apexside Trading Ltd."]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"10 Überweisungen aus Öleinnahmenkonto, 8.105.491,94 USD (2000–2001); neun CCF Luxemburg, eine HSBC Luxemburg."| N_ORG_INT_APEXSIDE_TRADING_LTD
    N_ORG_LU_CREDIT_COMMERCIAL_DE_FRANCE_2000["Crédit Commercial de France (Luxemburg, 2000–2001)"]
    N_ORG_INT_APEXSIDE_TRADING_LTD -->|"Empfängerkonto für neun der zehn Apexside-Überweisungen; Einzelbetrag nicht gesichert."| N_ORG_LU_CREDIT_COMMERCIAL_DE_FRANCE_2000
    N_ORG_LU_HSBC_LUXEMBOURG_2001["HSBC (Luxemburg, 2001)"]
    N_ORG_INT_APEXSIDE_TRADING_LTD -->|"Empfängerkonto für eine der zehn Apexside-Überweisungen; Einzelbetrag nicht gesichert."| N_ORG_LU_HSBC_LUXEMBOURG_2001
    N_ORG_INT_JADINI_HOLDINGS["Jadini Holdings Ltd."]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"Drei Überweisungen 2001–2002 über insgesamt 1.096.677,78 USD; Kontrolle durch Ehefrau des Riggs-Kundenbetreuers laut Bericht."| N_ORG_INT_JADINI_HOLDINGS
    N_PER_GQ_MELCHOR_ESONO_EDJO["Melchor Esono Edjo"]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"499.000 USD an persönliche Konten des damaligen Staatssekretärs 1998–2002 laut Senatsbericht."| N_PER_GQ_MELCHOR_ESONO_EDJO
    N_PER_GQ_TEODORO_OBIANG["Teodoro Obiang Nguema Mbasogo"]
    N_ORG_GQ_ABAYAK_SA["Abayak S.A. (1998–2004)"]
    N_PER_GQ_TEODORO_OBIANG -->|"Kontrolle der Abayak S.A. durch den Präsidenten laut Senatsuntersuchung; vollständige Eigentümerakte offen."| N_ORG_GQ_ABAYAK_SA
    N_ORG_GQ_MOBIL_EQUATORIAL_GUINEA_INC["Mobil Equatorial Guinea Inc. (MEGI)"]
    N_PER_GQ_CONSTANCIA_MANGUE["Constancia Mangue Nsue de Obiang"]
    N_ORG_GQ_MOBIL_EQUATORIAL_GUINEA_INC -->|"Mietverträge 1996–2001 mit Präsidentengattin, im Bericht dokumentierte Einzelzahlungen auf Riggs-Konto."| N_PER_GQ_CONSTANCIA_MANGUE
    N_PER_GQ_CONSTANCIA_MANGUE -->|"Empfang von MEGI-Mietzahlungen auf historisches Riggs-Konto laut Bankunterlagen in Fn. 341."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_GQ_MOBIL_EQUATORIAL_GUINEA_INC -->|"Ab 22.06.2001 Wechsel der Vermieterin von Präsidentengattin zu Abayak S.A."| N_ORG_GQ_ABAYAK_SA
    N_ORG_US_MOBIL_INTERNATIONAL_PETROLEUM["Mobil International Petroleum Corporation (1998)"]
    N_ORG_GQ_MOGE_JOINT_VENTURE["MOGE (Gemeinschaftsunternehmen, 1998)"]
    N_ORG_US_MOBIL_INTERNATIONAL_PETROLEUM -->|"85-%-Beteiligung nach ExxonMobil-Unternehmensantwort im Senatsbericht."| N_ORG_GQ_MOGE_JOINT_VENTURE
    N_ORG_GQ_ABAYAK_SA -->|"15-%-Beteiligung nach ExxonMobil-Unternehmensantwort im Senatsbericht."| N_ORG_GQ_MOGE_JOINT_VENTURE
    N_ORG_GQ_MOGE_JOINT_VENTURE -->|"Ca. 10.500 USD Dividende jährlich 2001–2003 nach Unternehmensantwort."| N_ORG_GQ_ABAYAK_SA
    N_PER_GQ_ARMENGOL_ONDO_NGUEMA["Armengol Ondo Nguema"]
    N_ORG_GQ_SONAVI["Sonavi (Sicherheitsdienst)"]
    N_PER_GQ_ARMENGOL_ONDO_NGUEMA -->|"Sicherheitsgesellschaft im Eigentum des Präsidentenbruders laut Senatsbericht."| N_ORG_GQ_SONAVI
    N_ORG_US_AMERADA_HESS_2004["Amerada Hess (Unternehmensverbund, 2004)"]
    N_ORG_US_AMERADA_HESS_2004 -->|"Ca. 300.500 USD Sicherheitsdienstzahlungen Januar 2000 bis Mai 2004; Hess verwies auf vorgegebene Konditionen."| N_ORG_GQ_SONAVI
    N_ORG_US_EXXONMOBIL_REPORT_2004["ExxonMobil (berichteter Unternehmensverbund 2004)"]
    N_ORG_US_EXXONMOBIL_REPORT_2004 -->|"Zwei getrennte Einheiten: 683.900 USD (08/1997–10/2000) und ca. 26.400 USD (2000–2003); marktübliche Vergütung laut Unternehmensantwort."| N_ORG_GQ_SONAVI
    N_ORG_US_MARATHON_OIL_2004["Marathon Oil (2004)"]
    N_ORG_US_MARATHON_OIL_2004 -->|"Über 611.000 USD Landkaufpreis im Januar 2004 über Abayak an Präsidenten; weiterer ca. 1,4-Mio.-Kauf noch nicht vollzogen (18.06.2004)."| N_ORG_GQ_ABAYAK_SA
    N_ORG_GQ_AMPCO_METHANOL["Atlantic Methanol Production Company (AMPCO)"]
    N_ORG_US_MARATHON_OIL_2004 -->|"45-%-Anteil an Methanol-Gemeinschaftsunternehmen laut Senatsbericht."| N_ORG_GQ_AMPCO_METHANOL
    N_ORG_GQ_GEOGAM["GEOGAM (2004)"]
    N_ORG_GQ_GEOGAM -->|"10-%-Anteil; eigene GEOGAM-Eigentümerstruktur bleibt ungeklärt."| N_ORG_GQ_AMPCO_METHANOL
    N_ORG_GQ_AMPCO_METHANOL -->|"Mehr als 4 Mio. USD Dividenden 2002 bis Mai 2004; keine gesicherte Zurechnung an Präsidentenfamilie."| N_ORG_GQ_GEOGAM
    N_ORG_GQ_ATSIGE["ATSIGE (2000–2004)"]
    N_ORG_GQ_MOGE_JOINT_VENTURE -->|"236.160 USD 2000 bis Mai 2004 an Gesellschaft des Innenministers laut Senatsbericht."| N_ORG_GQ_ATSIGE
    N_PER_US_LAWRENCE_I_HEBERT -->|"Holding-Verwaltungsrat ernannte Hebert am 09.03.2005 zum CEO der Riggs National Corporation, vorbehaltlich der erforderlichen Aufsichtsgenehmigungen; Wirksamkeit nicht durch diese Quelle belegt."| N_ORG_US_RIGGS_NATIONAL_CORPORATION
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE["Teodoro Nguema Obiang Mangue"]
    N_ORG_GQ_SOMAGUI_FORESTAL["Somagui Forestal (historischer Untersuchungszeitraum)"]
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"PSI bezeichnet Somagui als Obiang-Gesellschaft; Urteil Rn.32 bestätigt maßgeblichen Entscheidungseinfluss im historischen Zeitraum."| N_ORG_GQ_SOMAGUI_FORESTAL
    N_ORG_GQ_SOCAGE["Socage (historischer Untersuchungszeitraum)"]
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"PSI bezeichnet Socage als Obiang-Gesellschaft; Urteil Rn.30–32 zur Nutzung von Gesellschaftsmitteln."| N_ORG_GQ_SOCAGE
    N_ORG_GQ_CCEI_BANK_2003_2008["CCEI Bank GE (2003–2008)"]
    N_ORG_GQ_SOMAGUI_FORESTAL -->|"Vier Riggs-Zahlungsaufträge 2003–2004 über CCEI GE, zusammen 3,8 Mio. USD; Teil des gleichen 4,8-Mio.-Transferkomplexes."| N_ORG_GQ_CCEI_BANK_2003_2008
    N_ORG_GQ_SOCAGE -->|"Ein Riggs-Zahlungsauftrag über CCEI GE, 1 Mio. USD am 09.03.2004; Teil derselben fünf Transfers."| N_ORG_GQ_CCEI_BANK_2003_2008
    N_ORG_GQ_CCEI_BANK_2003_2008 -->|"Fünf ausgewiesene Riggs-Überweisungen 2003–04, 4,8 Mio. USD via Citibank; kein zusätzlicher Mittelzufluss pro Zwischenstation."| N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971
    N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971 -->|"Dieselben fünf Überweisungen 4,8 Mio. USD an Obiang-bezogene Riggs-Konten, Quelle Citigroup-Tabelle S.102. Fn.563 widerspricht beim Jahr einer Zeile."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"PSI2010 dokumentiert Riggs-Konten des Präsidentensohns u.a. 2001 und 2003–04; getrennt vom Vater und staatlichem Öleinnahmenkonto."| N_ORG_US_RIGGS_NATIONAL_BANK
    N_ORG_US_SIDLEY_AUSTIN_2006["Sidley Austin (Brown & Wood), 2005–2006"]
    N_ORG_US_SIDLEY_AUSTIN_2006 -->|"Rücküberweisung 19.570.635,18 USD am 24.01.2006 über Citibank, nach im PSI referierter damaliger DOJ-Bestätigung fehlender Sperrgrundlage."| N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971
    N_ORG_US_SOCIETE_GENERALE_NY_2006["Société Générale S.A. (New York, 2006)"]
    N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971 -->|"Zwischenstation derselben Rücküberweisung 19.570.635,18 USD; kein zusätzlicher Zufluss."| N_ORG_US_SOCIETE_GENERALE_NY_2006
    N_ORG_GQ_SOCIETE_GENERALE_DE_BANQUE_2006["Société Générale de Banque – Äquatorialguinea (2006)"]
    N_ORG_US_SOCIETE_GENERALE_NY_2006 -->|"Weiterleitung derselben Rücküberweisung nach EG laut Tabelle S.103."| N_ORG_GQ_SOCIETE_GENERALE_DE_BANQUE_2006
    N_ORG_GQ_SOCIETE_GENERALE_DE_BANQUE_2006 -->|"Empfängerkonto der Rücküberweisung und Ausgangskonto der späteren 14 Überweisungen 2006 laut PSI, keine Mittelidentität allein daraus."| N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE
    N_ORG_US_BEVERLY_HILLS_ESCROW_2001["Beverly Hills Escrow (2001)"]
    N_ORG_US_RIGGS_NATIONAL_BANK -->|"2001 6,2 Mio. USD aus Konto des Präsidentensohns bei Riggs an Beverly Hills Escrow bei UBOC (Bankrückschau 2004)."| N_ORG_US_BEVERLY_HILLS_ESCROW_2001
    N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007["Union Bank of California, N.A. (UBOC)"]
    N_ORG_US_BEVERLY_HILLS_ESCROW_2001 -->|"Empfängerkonto der 6,2-Mio.-USD-Überweisung, kein zweiter Mittelzufluss."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_CM_BEAC_2006["Banque des États de l’Afrique Centrale (BEAC, 2006)"]
    N_ORG_GQ_SOCIETE_GENERALE_DE_BANQUE_2006 -->|"14 Zahlungsaufträge April–Juni 2006 über BEAC/Banque de France/Wachovia; Summe der visuell bestätigten Tabellenzeilen 73.641.999,99 USD (Fn.553 bestätigt gruppierte Summe)."| N_ORG_CM_BEAC_2006
    N_ORG_FR_BANQUE_DE_FRANCE_2006["Banque de France (2006)"]
    N_ORG_CM_BEAC_2006 -->|"Dieselben 14 Zahlungsaufträge 2006 über Banque de France, kein eigenständiges Zahlungsaggregat."| N_ORG_FR_BANQUE_DE_FRANCE_2006
    N_ORG_US_WACHOVIA_BANK_2006["Wachovia Bank, N.A. (historischer Untersuchungszeitraum)"]
    N_ORG_FR_BANQUE_DE_FRANCE_2006 -->|"Korrespondenzbankweg derselben 14 Zahlungsaufträge; keine Addition der wiederholten Streckenbeträge."| N_ORG_US_WACHOVIA_BANK_2006
    N_ORG_US_MCAFEE_TAFT_2006["McAfee & Taft (2006)"]
    N_ORG_US_WACHOVIA_BANK_2006 -->|"Drei ausgewiesene Zahlungen 05./10.04.2006 an Kanzleikonto bei Bank of America, Faksimile-Summe 10,3 Mio. USD; DHS-Anfrage nennt 10.299.950 USD, 50 USD Differenz offen."| N_ORG_US_MCAFEE_TAFT_2006
    N_ORG_US_MCAFEE_TAFT_2006 -->|"Empfängerkonto der drei 2006er Treuhandzahlungen laut PSI; keine zusätzlichen Beträge."| N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004
    N_ORG_US_FIRST_AMERICAN_TITLE_2006["First American Title Company (2006)"]
    N_ORG_US_WACHOVIA_BANK_2006 -->|"Fünf Zahlungen April 2006 je 5.908.400 USD, zusammen 29.542.000 USD laut Tabelle und Fn.553; Immobilienerwerb."| N_ORG_US_FIRST_AMERICAN_TITLE_2006
    N_ORG_US_FIRST_AMERICAN_TRUST_2006["First American Trust, F.S.B. (2006)"]
    N_ORG_US_FIRST_AMERICAN_TITLE_2006 -->|"Empfängerkonto der fünf Immobilienzahlungen laut PSI-Tabelle."| N_ORG_US_FIRST_AMERICAN_TRUST_2006
    N_ORG_INT_INSURED_AIRCRAFT_TITLE_SERVICE_2006["Insured Aircraft Title Service(s) (2006)"]
    N_ORG_US_WACHOVIA_BANK_2006 -->|"Sechs Zeilen Mai–Juni 2006, Summe 33.799.999,99 USD an Flugzeug-Titeldienstleister bei UBS London. Vor endgültiger Mittelabrechnung keine zusätzliche Eigentumsbehauptung."| N_ORG_INT_INSURED_AIRCRAFT_TITLE_SERVICE_2006
    N_ORG_GB_UBS_LONDON_2006["UBS London (2006)"]
    N_ORG_INT_INSURED_AIRCRAFT_TITLE_SERVICE_2006 -->|"Empfängerkonto der sechs in PSI-Tabelle ausgewiesenen Zahlungen bei UBS London."| N_ORG_GB_UBS_LONDON_2006
    N_ORG_INT_FORTIS_BANK_2008["Fortis Bank (in PSI-Tabelle 2008)"]
    N_ORG_GQ_CCEI_BANK_2003_2008 -->|"Zwei weitere Überweisungen 2008 (144.017,99 und 1.458,51 USD) über Fortis an Wachovia, getrennt vom 2006er Komplex."| N_ORG_INT_FORTIS_BANK_2008
    N_ORG_INT_FORTIS_BANK_2008 -->|"Dieselben zwei 2008er Überweisungen, Summe 145.476,50 USD; nicht additiv zur vorigen Kante."| N_ORG_US_WACHOVIA_BANK_2006
    N_ORG_US_BERGER_LAW_OFFICE_2004_2007["Kanzlei Michael Berger (2004–2007)"]
    N_ORG_US_BERGER_LAW_OFFICE_2004_2007 -->|"Historische anwaltliche Treuhandkonten und Zahlungsabwicklung für Obiang, dokumentiert 2004–07; kein Strafurteil gegen Anwalt."| N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004
    N_ORG_US_BEAUTIFUL_VISION_INC_2004["Beautiful Vision, Inc. (2004–2005)"]
    N_ORG_US_BEAUTIFUL_VISION_INC_2004 -->|"Beautiful-Vision-Konten ab 19.10.2004; ausgewiesene größere Einzahlungen zusammen 9.729.321,28 USD, darunter interne Umbuchungen und Immobilienerlöse; Schließungen 2005."| N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"Sole signatory eines Beautiful-Vision-Kontos laut PSI; Bank schloss Konten wegen seiner Verbindung. Vollständige Registerakte offen."| N_ORG_US_BEAUTIFUL_VISION_INC_2004
    N_ORG_US_BERGER_LAW_OFFICE_2004_2007 -->|"Treuhandkonto mit acht EG-Überweisungen ab 24.11.2006 bis 06.06.2007, >1,7 Mio. USD aus Somagui/Obiang laut PSI; kein weiteres Summieren mit Ausgängen."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_US_UNLIMITED_HORIZON_INC_2006["Unlimited Horizon, Inc. (2006–2007)"]
    N_ORG_US_UNLIMITED_HORIZON_INC_2006 -->|"Unlimited-Horizon-Konten ab 2006, Weiterleitungen vom Kanzleikonto; PSI rekonstruiert Schließung 12.06.2007."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_US_UNLIMITED_HORIZON_INC_2006 -->|"Spätere Unlimited-Horizon-Konten; 26.07.2007 dokumentierte Weiterzahlung 199.948,82 USD aus Berger-Konto bei BofA nach Socage-Eingang."| N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971
    N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004 -->|"23.10.2006 Weiterleitung 199.931,17 USD aus Berger-Treuhandkonto an Unlimited Horizon bei UBOC; Eingangs-/Gebühren- und E-Mail-Angaben abweichend."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_US_BOFA_ACCOUNT_GROUP_1993_2004 -->|"26.07.2007 Weiterleitung des Socage-Eingangs 199.948,82 USD an Unlimited Horizon/Citibank; dieselbe Zahlung wie Kontenbeleg, nicht additiv."| N_ORG_US_FIRST_NATIONAL_CITY_BANK_1971
    N_ORG_US_UNIONBANCAL_2007["UnionBanCal Corporation (2007)"]
    N_ORG_US_UNIONBANCAL_2007 -->|"UBOC als vollständig im Eigentum von UnionBanCal laut FinCEN 2007-02 §II."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_JP_MUFG_2007["Mitsubishi UFJ Financial Group (2007)"]
    N_ORG_JP_MUFG_2007 -->|"UnionBanCal mehrheitlich im Eigentum von MUFG laut FinCEN §II; keine Kenntniszurechnung."| N_ORG_US_UNIONBANCAL_2007
    N_ORG_US_DOJ -->|"DPA 17.09.2007, 21,6 Mio. USD vereinbarter Verfall, mexikanischer Wechselhauskomplex; kein Obiang-Strafurteil."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_US_OCC -->|"Parallele OCC-/FinCEN-Bußen durch eine 10-Mio.-USD-Zahlung an OCC zu erfüllen; nicht doppelt zählen."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_US_FINCEN -->|"Koordinierte 10-Mio.-USD-Buße, dieselbe Zahlung an OCC, nicht zusätzliche 10 Mio.; Consent ohne Anerkennung außer Zuständigkeit."| N_ORG_US_UNION_BANK_OF_CALIFORNIA_2007
    N_ORG_US_DOJ -->|"DPA gerichtlich angenommen 17.03.2010; 110 Mio. USD Verfall und 50 Mio. zusätzliche OCC-Buße. Wechselhäuser/Zahlungsdienstleister, nicht Obiang zugerechnet."| N_ORG_US_WACHOVIA_BANK_2006
    N_ORG_US_FINCEN -->|"110 Mio. USD FinCEN-Buße durch denselben Verfall erfüllt, nicht zusätzlich zu 160 Mio. Gesamtvereinbarung."| N_ORG_US_WACHOVIA_BANK_2006
    N_ORG_US_OCC -->|"Zusätzliche 50 Mio. USD im DPA-/OCC-Komplex 2010."| N_ORG_US_WACHOVIA_BANK_2006
    N_ORG_GQ_EDUM["Edum (historischer Untersuchungszeitraum)"]
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"Gerichtsentscheidung vom 28.07.2021 zur früheren Tätigkeit: Urteil 2021 Rn.30–32: Nutzung und Entscheidungseinfluss über Gesellschaftsmittel; alternative Vertrauensmissbrauchsqualifikation 350.037 EUR."| N_ORG_GQ_EDUM
    N_ORG_INT_FOCH_SERVICES_HISTORICAL["Foch services (historischer Rechtsträger laut Urteil)"]
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"Gerichtsentscheidung vom 28.07.2021 zur früheren Tätigkeit: Urteil Rn.30–31: tatsächliche Leitung der Abschirmgesellschaft durch Angeklagten; keine aus Quelle bewiesene Gründungs-/Registergeschichte."| N_ORG_INT_FOCH_SERVICES_HISTORICAL
    N_ORG_GQ_SOMAGUI_FORESTAL -->|"Gerichtsentscheidung vom 28.07.2021 zur früheren Tätigkeit: Rn.31: Foch services laut Berufungsfeststellung Abschirmgesellschaft und Somagui einzige Finanzierungsquelle; keine konkrete US-Transferidentität."| N_ORG_INT_FOCH_SERVICES_HISTORICAL
    N_ORG_FR_COUR_DE_CASSATION["Cour de cassation (Frankreich)"]
    N_ORG_FR_COUR_DE_CASSATION -->|"Kassationsbeschwerde am 28.07.2021 zurückgewiesen; Geldwäscheverurteilung und Einziehung bestätigt; Teilfreispruch für Geldwäsche aus Korruption ausdrücklich erhalten."| N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE
    N_ORG_INT_INTERNATIONAL_COURT_OF_JUSTICE["Internationaler Gerichtshof (IGH)"]
    N_DOC_INT_ICJ_163_2020["IGH-Urteil 163 zum diplomatischen Status (11.12.2020)"]
    N_ORG_INT_INTERNATIONAL_COURT_OF_JUSTICE -->|"Urteil vom 11.12.2020: umstrittenes Pariser Gebäude erwarb keinen Status diplomatischer Missionsräume; keine Verletzung der Wiener Konvention festgestellt."| N_DOC_INT_ICJ_163_2020
    N_DOC_US_OBIANG_CIVIL_SETTLEMENT_2014["US-Zivilvergleich Obiang Mangue vom 10.10.2014"]
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"Zivilvergleich 10.10.2014 über Verwertung bestimmter Vermögenswerte und Beitrag 1 Mio. USD; Verpflichtung nicht mit Erfüllung gleichsetzen."| N_DOC_US_OBIANG_CIVIL_SETTLEMENT_2014
    N_ORG_US_SWEETWATER_MALIBU_LLC["Sweetwater Malibu LLC"]
    N_ORG_US_SWEETWATER_MALIBU_LLC -->|"Vergleichspartei und von Parteien bezeichnete eingetragene Immobilieneigentümerin, §§2–6; keine Identität mit älterem Immobilienvorgang."| N_DOC_US_OBIANG_CIVIL_SETTLEMENT_2014
    N_ORG_US_DOJ -->|"US-Seite: §27 Verfall 10,3 Mio. USD nach Verwertungskosten, Rest zugunsten Bevölkerung, §28 weiterer Beitrag und Verwertung; §30 Rechnungslegung."| N_DOC_US_OBIANG_CIVIL_SETTLEMENT_2014
    N_ORG_INT_UNITED_NATIONS_2021["Vereinte Nationen (Zuwendungsvereinbarung 2021)"]
    N_ORG_US_DOJ -->|"Ankündigung vom 20.09.2021: Zuwendungsvereinbarung 19,25 Mio. USD für Impfprogramm in EG. Tatsächliche Einzahlungen getrennt in REL-RIGGS-POST-2004-054; nicht additiv."| N_ORG_INT_UNITED_NATIONS_2021
    N_ORG_US_MCDI_GLOBAL_HEALTH["Medical Care Development International / MCD Global Health"]
    N_ORG_US_DOJ -->|"Ankündigung 20.09.2021: Vereinbarung über 6,35 Mio. USD für Medikamente und medizinischen Bedarf; spätere Berichte, kein vollständiger Zahlungs-/Ausgabennachweis."| N_ORG_US_MCDI_GLOBAL_HEALTH
    N_PRG_GQ_GOOD_WILL_FUND_2021_2025["Good Will Fund (Äquatorialguinea, 2021–2025)"]
    N_ORG_US_MCDI_GLOBAL_HEALTH -->|"MCD berichtet Good Will Fund 2021–2025, medizinische Lieferungen und Aufbau der Logistik in 19 Distrikten; Eigenauskunft."| N_PRG_GQ_GOOD_WILL_FUND_2021_2025
    N_DOC_INT_ICJ_163_2020 -->|"Der zwischenstaatliche Immunitätsstreit betraf die Immobilie im Zusammenhang mit französischen Ermittlungen gegen den Präsidentensohn; keine Strafverurteilung durch den IGH."| N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE
    N_PER_GQ_TEODORO_NGUEMA_OBIANG_MANGUE -->|"Sohn des Präsidenten Teodoro Obiang Nguema Mbasogo; Verwandtschaft belegt, keine Zurechnung der jeweiligen Geldströme oder Delikte."| N_PER_GQ_TEODORO_OBIANG
    N_ORG_US_FEDERAL_GOVERNMENT["Regierung der Vereinigten Staaten"]
    N_PRG_GQ_MPTF_GNQ00["Equatorial Guinea Multi-Partner Trust Fund (GNQ00)"]
    N_ORG_US_FEDERAL_GOVERNMENT -->|"10 Mio. USD Einzahlung 2021 und 9,225 Mio. USD 2023; kumuliert 19,225 Mio. USD bis 2025. Nicht additiv zur DOJ-Zusage 19,25 Mio.; Differenz 25.000 USD ungeklärt."| N_PRG_GQ_MPTF_GNQ00
    N_ORG_INT_UNDP["United Nations Development Programme (UNDP)"]
    N_PRG_GQ_MPTF_GNQ00 -->|"7.632.981 USD Nettofinanzierung bis 31.12.2025, davon gemeldete Ausgaben 4.670.867 USD; Programm 00129191."| N_ORG_INT_UNDP
    N_ORG_INT_UNICEF["United Nations Children's Fund (UNICEF)"]
    N_PRG_GQ_MPTF_GNQ00 -->|"7.746.761 USD Nettofinanzierung bis 31.12.2025, davon gemeldete Ausgaben 4.356.419 USD; Programm 00129191."| N_ORG_INT_UNICEF
    N_ORG_INT_WHO["World Health Organization (WHO)"]
    N_PRG_GQ_MPTF_GNQ00 -->|"8.190.430 USD Bruttoübertragungen, 4.560.042 USD Rückzahlungen an Fonds, netto 3.630.388 USD bis 31.12.2025; gemeldete Ausgaben 3.630.387 USD."| N_ORG_INT_WHO
    N_ORG_US_DOJ -->|"Terms of Reference August 2021 und Revision Dezember 2025: DOJ formales Mitglied des Lenkungsausschusses des Impf-Fensters; EG-Regierungsvertreter beratend ohne Stimmrecht. Keine Aussage zur tatsächlichen Besetzung oder zu einzelnen Beschlüssen."| N_PRG_GQ_MPTF_GNQ00
    N_ORG_INT_UNDP -->|"UNDP MPTF Office verwaltet Fonds, erhält Einzahlungen und überträgt Mittel nach Ausschussbeschlüssen; 1% Verwaltungsgebühr. Von UNDP als programmumsetzender Organisation unterscheiden."| N_PRG_GQ_MPTF_GNQ00
    N_ORG_DE_INSM["Initiative Neue Soziale Marktwirtschaft (INSM)"]
    N_ORG_DE_HS_2002["H.+S. Unternehmensberatung (München, 2002)"]
    N_ORG_DE_INSM -->|"DRPR dokumentiert Beauftragung der H.+S. mit bezahlten Marienhof-Themenplatzierungen 2002; laut INSM nach wenigen Monaten beendet."| N_ORG_DE_HS_2002
    N_ORG_DE_HS_2002 -->|"H.+S. legte der INSM vor der Platzierung Themenvorschläge und Treatments zur Abstimmung vor; kein Nachweis der Mitwirkung anderer Netzwerke."| N_ORG_DE_INSM
    N_ORG_DE_KW_2002["Kultur + Werbung (K+W, 2002–2005)"]
    N_ORG_DE_HS_2002 -->|"DRPR nennt K+W als Schwesterfirma der H.+S.; genaue Eigentumsquoten nicht ausgewiesen."| N_ORG_DE_KW_2002
    N_ORG_DE_BAVARIA_SONOR_2005["Bavaria Sonor (Placement-Abwicklung 2002–2005)"]
    N_ORG_DE_KW_2002 -->|"Laut DRPR leitete H.+S. über K+W insgesamt 58.670,14 EUR an Bavaria Sonor weiter; ein einziger berichteter Gesamtbetrag, keine unabhängigen Kontoauszüge."| N_ORG_DE_BAVARIA_SONOR_2005
    N_PRG_DE_MARIENHOF_2002["ARD-Serie Marienhof (Placement-Untersuchung 2002–2005)"]
    N_ORG_DE_INSM -->|"INSM räumte acht bezahlte Themenplatzierungen 2002 ein, Clearingstelle nennt sieben. DRPR stellt unzulässige verdeckte Werbung fest; keine politische Wirkungsmessung."| N_PRG_DE_MARIENHOF_2002
    N_ORG_DE_DRPR -->|"Öffentliche Rüge vom 09.05.2006; DRPR würdigt zugleich Aufklärungskooperation und Distanzierung. Keine strafgerichtliche Verurteilung."| N_ORG_DE_INSM
    N_ORG_DE_BAVARIA_FILM_2005["Bavaria Film GmbH (2005)"]
    N_ORG_DE_BAVARIA_FILM_2005 -->|"Bavaria beschreibt ARD-Auftragsproduktionen und vertragliche Trennung von Werbung und Programm; keine pauschale Kenntnis der ARD von Placements."| N_ORG_DE_ARD
    N_ORG_DE_BAVARIA_FILM_2005 -->|"Bavaria veröffentlichte Sonderprüfbefunde: 19 Verträge, 117 realisierte und 76 nicht realisierte Placements bei Marienhof. Alle Auftraggeber, nicht allein INSM."| N_PRG_DE_MARIENHOF_2002
    N_ORG_DE_BAVARIA_SONOR_2005 -->|"Bavaria-Prüfauszug nennt Sonor als Abwicklungsstelle von Placement-Verträgen und Rechnungen. Prüfung beschreibt nicht erkennbare Leistungsart im Buchungssystem; kein Strafurteil."| N_PRG_DE_MARIENHOF_2002
    N_ORG_DE_BR["Bayerischer Rundfunk"]
    N_ORG_DE_BR -->|"Bavaria nennt BR-Vorabendredaktion als abnehmende Redaktion. Prüfauszug entlastet sie hinsichtlich Erkennbarkeit integrierter Themen; keine bewusste Kollaboration festgestellt."| N_PRG_DE_MARIENHOF_2002
    N_ORG_DE_WDR["Westdeutscher Rundfunk"]
    N_ORG_DE_WDR -->|"Bavaria-Erklärung vom 01.07.2005 nennt WDR unter den Gesellschaftern; genaue Quote und Kenntnis von einzelnen Placements daraus nicht ableitbar."| N_ORG_DE_BAVARIA_FILM_2005
    N_ORG_DE_MDR["Mitteldeutscher Rundfunk"]
    N_ORG_DE_MDR -->|"Bavaria-Erklärung vom 01.07.2005 nennt MDR unter den Gesellschaftern; genaue Quote und Kenntnis von einzelnen Placements daraus nicht ableitbar."| N_ORG_DE_BAVARIA_FILM_2005
    N_ORG_DE_SWR["Südwestrundfunk"]
    N_ORG_DE_SWR -->|"Bavaria-Erklärung vom 01.07.2005 nennt SWR unter den Gesellschaftern; genaue Quote und Kenntnis von einzelnen Placements daraus nicht ableitbar."| N_ORG_DE_BAVARIA_FILM_2005
    N_ORG_DE_BR -->|"Bavaria-Erklärung vom 01.07.2005 nennt BR unter den Gesellschaftern; genaue Quote und Kenntnis von einzelnen Placements daraus nicht ableitbar."| N_ORG_DE_BAVARIA_FILM_2005
    N_ORG_DE_SWR -->|"SWR-Revision untersuchte laut Bavaria 2005 die Schnittstelle von abnehmenden Redaktionen und Auftragsproduktion; veröffentlichter Prüfauszug, nicht vollständige Akte."| N_ORG_DE_BAVARIA_FILM_2005
    N_PER_DE_GERHARD_WESSEL["Gerhard Wessel"]
    N_PER_DE_ROLF_KAUKA["Rolf Kauka"]
    N_PER_DE_GERHARD_WESSEL -->|"BND bestätigte enges persönliches Verhältnis zwischen Wessel und Kauka; im Beschluss 6 A 9.19 amtlich protokolliert. Keine festgestellte Agentenrolle."| N_PER_DE_ROLF_KAUKA
    N_PER_DE_GERHARD_WESSEL -->|"In 6 A 9.19 als späterer BND-Präsident bezeichnet; keine Datierung seiner Amtszeit aus diesem Beschluss."| N_ORG_DE_BND
    N_PER_DE_GERHARD_WESSEL -->|"Spionagemuseum berichtet unter Bezug auf Hechelhammer über durch Wessels Kontakte vermittelte Ausbildungsfilmaufträge Mitte der 1950er Jahre. Originalverträge und Beträge fehlen."| N_PER_DE_ROLF_KAUKA
    N_ORG_DE_BUNDESWEHR -->|"Bericht des Spionagemuseums über Ausbildungsfilmaufträge an Kauka Mitte der 1950er Jahre. Kein unabhängig belegter Geldfluss und keine Aussage zu Comicfinanzierung."| N_PER_DE_ROLF_KAUKA
    N_PER_DE_ROLF_KAUKA -->|"Bundesarchiv nennt eine mögliche Informantentätigkeit ab 1950 unter der Bezeichnung BND; wegen der institutionellen Chronologie ist die Zuordnung zur Vorgängerorganisation eine Recherchehypothese. Keine eingesehene Quellenverpflichtung."| N_ORG_DE_ORGANISATION_GEHLEN
    N_DOC_DE_KAUKA_BND_AKTENKOMPLEX["BND-Aktenkomplex Kauka-Verlag"]
    N_ORG_DE_BND -->|"Bescheid vom 01.04.2019 gewährte Teilzugang mit Schwärzungen, lehnte weiteren Zugang ab; Urteil 10 A 1.24, Rn. 2."| N_DOC_DE_KAUKA_BND_AKTENKOMPLEX
    N_ORG_DE_BUNDESKANZLERAMT -->|"Sperrerklärung 28.09.2021 im Archivverfahren, bestätigt am 18.02.2022; Fachsenat bestätigte sie 2024. Keine Feststellung rechtswidriger Vertuschung."| N_DOC_DE_KAUKA_BND_AKTENKOMPLEX
    N_ORG_DE_BVERWG["Bundesverwaltungsgericht"]
    N_ORG_DE_BVERWG -->|"Urteil vom 30.04.2025: teilweise Erledigung, im Übrigen Klageabweisung. Geheimhaltungsgründe gerichtlich geprüft, keine öffentliche Feststellung einzelner Zahlungen oder Agentenverpflichtungen."| N_DOC_DE_KAUKA_BND_AKTENKOMPLEX
    N_PRG_DE_BND_UKRAINE_MEDIENKONTAKTE_2024["BND-Einzelhintergrundgespräche zur Ukraine 2024"]
    N_ORG_DE_BND -->|"Am 25.09.2024 mitgeteilte Zahl von acht Einzelhintergrundgesprächen seit Jahresanfang zur militärischen Situation in der Ukraine. Keine Benennung der Teilnehmer oder Feststellung ihrer Berichterstattungswirkung."| N_PRG_DE_BND_UKRAINE_MEDIENKONTAKTE_2024
    N_ORG_DE_BVERWG -->|"Urteil 25.09.2025 weist Klage ab; Recherchegeheimnis schützt betroffene Medien. Gericht bestätigt keine behauptete politische Steuerungsabsicht."| N_PRG_DE_BND_UKRAINE_MEDIENKONTAKTE_2024
    N_ORG_DE_VERLAG_1BVR257519["Nicht namentlich verifizierter Verlag (1 BvR 2575/19)"]
    N_ORG_DE_VERLAG_1BVR257519 -->|"Nach BND-Angaben übermittelte der Beschwerdeführer am 14.11.2019 die Verfassungsbeschwerde vertraulich; weitergehende Kooperation vom BND bestritten."| N_ORG_DE_BND
    N_ORG_DE_BVERFG["Bundesverfassungsgericht"]
    N_ORG_DE_VERLAG_1BVR257519 -->|"Beschwerde 1 BvR 2575/19 gegen Transparenzurteil 6 A 7.18; am 14.11.2019 nicht zur Entscheidung angenommen laut BVerwG."| N_ORG_DE_BVERFG
    N_ORG_DE_BVERWG -->|"Einstweilige Anordnung zur Auskunft über Beschwerdeführer, Anwälte sowie Einladung bzw. Teilnahme an Hintergrundgesprächen; kein Nachweis eines Gegengeschäfts."| N_ORG_DE_BND
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 27.11.2025 über BND-Angaben vier Termine; kein Nachweis einer konkreten redaktionellen Weisung."| N_ORG_DE_ARD
    N_ORG_DE_NDR["Norddeutscher Rundfunk"]
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 27.11.2025 über BND-Angaben vier Termine; kein Nachweis einer konkreten redaktionellen Weisung."| N_ORG_DE_NDR
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 27.11.2025 über BND-Angaben als Teilnehmermedium benannt; kein Nachweis einer konkreten redaktionellen Weisung."| N_ORG_DE_ZDF
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 27.11.2025 über BND-Angaben als Teilnehmermedium benannt; kein Nachweis einer konkreten redaktionellen Weisung."| N_ORG_DE_SWR
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 27.11.2025 über BND-Angaben als Teilnehmermedium benannt; kein Nachweis einer konkreten redaktionellen Weisung."| N_ORG_DE_BR
    N_ORG_DE_DW["Deutsche Welle"]
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 27.11.2025 über BND-Angaben als Teilnehmermedium benannt; kein Nachweis einer konkreten redaktionellen Weisung."| N_ORG_DE_DW
    N_ORG_DE_BND -->|"Tagesspiegel berichtet am 27.11.2025 über eigene Teilnahme an BND-Gesprächen; konkretes Datum nicht belegt; von Gruppeneinladungen unterscheiden."| N_ORG_DE_TAGESSPIEGEL
    N_PRG_DE_BND_EXTERNE_PRESSERECHTSMANDATE_2013_2025["Externe BND-Mandate in Presserechtsverfahren seit 2013"]
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 16.12.2025 knapp 200.000 EUR für externe Anwälte in elf Verfahren, darunter ein Unterlassungsverfahren; drei Kanzleien. Keine Einzelrechnungen eingesehen."| N_PRG_DE_BND_EXTERNE_PRESSERECHTSMANDATE_2013_2025
    N_ORG_DE_RAUE["Raue (Berlin)"]
    N_ORG_DE_BND -->|"Laut Tagesspiegel-Bericht vom 16.12.2025 meist mandatierte Kanzlei in elf Verfahren; genaue Mandatsdauer und eigener Kostenanteil nicht bekannt."| N_ORG_DE_RAUE
    N_ORG_DE_BUNDESKANZLERAMT -->|"Laut Tagesspiegel-Bericht vom 16.12.2025 regelmäßig bei presserechtlichen Auseinandersetzungen mandatiert; keine Einzelverträge, Laufzeit oder Beträge belegt."| N_ORG_DE_RAUE
    N_ORG_DE_BVERWG -->|"Urteil 10 A 2.24 verpflichtet zur Auskunft über Verfahren, Kanzleien und Summen; weitere Teile der Klage abgewiesen."| N_PRG_DE_BND_EXTERNE_PRESSERECHTSMANDATE_2013_2025
    N_ORG_DE_BILD["Bild"]
    N_ORG_DE_BND -->|"Bild laut Tagesspiegel-Bericht vom 10.11.2023 unter den fünf Medien mit den meisten Einzelhintergrundgesprächen 2019/2020 zusammen; keine Einzelzahl, Rangposition oder redaktionelle Weisung belegt."| N_ORG_DE_BILD
    N_ORG_DE_DER_SPIEGEL["Der Spiegel"]
    N_ORG_DE_BND -->|"Spiegel laut Tagesspiegel-Bericht vom 10.11.2023 unter den fünf Medien mit den meisten Einzelhintergrundgesprächen 2019/2020 zusammen; keine Einzelzahl, Rangposition oder redaktionelle Weisung belegt."| N_ORG_DE_DER_SPIEGEL
    N_ORG_DE_BND -->|"NDR laut Tagesspiegel-Bericht vom 10.11.2023 unter den fünf Medien mit den meisten Einzelhintergrundgesprächen 2019/2020 zusammen; keine Einzelzahl, Rangposition oder redaktionelle Weisung belegt."| N_ORG_DE_NDR
    N_ORG_DE_DIE_WELT["Die Welt"]
    N_ORG_DE_BND -->|"Welt laut Tagesspiegel-Bericht vom 10.11.2023 unter den fünf Medien mit den meisten Einzelhintergrundgesprächen 2019/2020 zusammen; keine Einzelzahl, Rangposition oder redaktionelle Weisung belegt."| N_ORG_DE_DIE_WELT
    N_ORG_DE_BND -->|"Zeit laut Tagesspiegel-Bericht vom 10.11.2023 unter den fünf Medien mit den meisten Einzelhintergrundgesprächen 2019/2020 zusammen; keine Einzelzahl, Rangposition oder redaktionelle Weisung belegt."| N_ORG_DE_DIE_ZEIT
    N_PER_DE_EBERHARD_ZACHMANN["Eberhard Zachmann"]
    N_PER_DE_EBERHARD_ZACHMANN -->|"Zachmann leitete das Berliner LfV zur Amtsleitertagung am 31.01.1975."| N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ
    N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ -->|"UA 1990: BfV-Präsident bei Amtsleitertagung 31.01.1975; bundesweite Unterrichtung über mutmaßliche Hintergründe Schmückers, spätere Wirkung ungeklärt."| N_ORG_DE_BFV
    N_PER_DE_VOLKER_VON_WEINGRABER["Volker von Weingraber"]
    N_PER_DE_VOLKER_VON_WEINGRABER -->|"UA S.23–24: Quelle übergab dem Berliner LfV wesentliches mutmaßliches Tatbeweismittel im Fall Schmücker."| N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ
    N_ORG_DE_STA_BERLIN["Staatsanwaltschaft Berlin"]
    N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ -->|"UA S.23–24,35: wesentliches Beweismittel nicht an Strafverfolgung übergeben; Rechtmäßigkeit umstritten, Projektgruppe kritisiert unterbliebene Untersuchung."| N_ORG_DE_STA_BERLIN
    N_PER_DE_CHRISTIAN_HAIN["Christian Hain (V-Mann Flach)"]
    N_PER_DE_CHRISTIAN_HAIN -->|"UA S.36–38: V-Mann übermittelte Teile der Verteidigerstrategie; tatsächliche Weiterverwertung durch Strafverfolgung ungeklärt."| N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ
    N_PER_DE_ALEXANDER_VON_STAHL["Alexander von Stahl"]
    N_ORG_DE_BERLIN_JUSTIZSENAT["Berliner Senatsverwaltung für Justiz"]
    N_PER_DE_ALEXANDER_VON_STAHL -->|"Senatsdirektor bzw. Staatssekretär 1975–1989."| N_ORG_DE_BERLIN_JUSTIZSENAT
    N_ORG_DE_BGH["Bundesgerichtshof"]
    N_PER_DE_ALEXANDER_VON_STAHL -->|"UA S.35, Anlage 16 bewertet Abklärung möglicher Revisionsgründe 1980 als Einflussnahmeversuch; von Stahl bestritt diese Interpretation."| N_ORG_DE_BGH
    N_ORG_DE_GBA["Generalbundesanwalt beim Bundesgerichtshof"]
    N_PER_DE_ALEXANDER_VON_STAHL -->|"Generalbundesanwalt 1990–1993, keine konkrete Weisung im Nonne-Verfahren aus dieser Rolle ableitbar."| N_ORG_DE_GBA
    N_ORG_DE_STA_BERLIN -->|"Senat bestätigt Ermittlungsverfahren gegen LfV-Verantwortliche ab 03.07.1991; Ausgang offen."| N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ
    N_PER_DE_SIEGFRIED_NONNE["Siegfried Nonne"]
    N_ORG_DE_LFV_HESSEN -->|"Regierung 1992: LfV-Beamte hatten im August 1991 mit Zustimmung Nonnes Zugang zu seinen Räumen vor späterer Beweissicherung."| N_PER_DE_SIEGFRIED_NONNE
    N_ORG_DE_LFV_HESSEN -->|"Amtlich bestätigte Informationsübermittlung am 07.08.1991; zunächst kein gesondertes Verfahren gegen Nonne."| N_ORG_DE_GBA
    N_ORG_DE_LFV_HESSEN -->|"BT-Drs. 13/754 F15: BKA erhielt im Dezember 1991 Teile des LfV-Vorgangs U 2."| N_ORG_DE_BKA
    N_ORG_DE_GBA -->|"Anklage gegen Nonne am 27.06.1994; Verfahren später ohne Schuldspruch eingestellt."| N_PER_DE_SIEGFRIED_NONNE
    N_ORG_DE_OLG_FRANKFURT["Oberlandesgericht Frankfurt am Main"]
    N_ORG_DE_OLG_FRANKFURT -->|"Einstellung nach Kronzeugenregelung am 20.09.1994, amtlich berichtet."| N_PER_DE_SIEGFRIED_NONNE
    N_ORG_DE_STA_WIESBADEN["Staatsanwaltschaft Wiesbaden"]
    N_ORG_DE_GBA -->|"Regierung bestätigt vollständigen Aktenzugang erst nach Abschluss Nonne-Verfahren (1994), begründet mit Untersuchungszweck; tatsächliches Zugangsdatum offen."| N_ORG_DE_STA_WIESBADEN
    N_PER_DE_CHRISTOPH_SEIDLER["Christoph Seidler"]
    N_ORG_DE_BGH -->|"Regierung bestätigt BGH-Beschluss 16.01.1997 zur Haftbefehlsaufhebung; Nonne-Aussage ohne zusätzliche objektive Indizien nicht ausreichend."| N_PER_DE_CHRISTOPH_SEIDLER
    N_PER_DE_ULRICH_SCHMUECKER["Ulrich Schmücker"]
    N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ -->|"UA S.11–12: längerfristige Beziehung seit 1972; Informationsakte Kette, 15.03.1973 Tarnname und Informantenbezeichnung; formeller V-Mann-Status bestritten."| N_PER_DE_ULRICH_SCHMUECKER
    N_PER_DE_MICHAEL_GRUENHAGEN["Michael Grünhagen"]
    N_PER_DE_MICHAEL_GRUENHAGEN -->|"UA S.11–12: Grünhagen war LfV-Ansprechpartner Schmückers; Vorwürfe eines Fluchtplans bestritt er."| N_PER_DE_ULRICH_SCHMUECKER
    N_PER_DE_MICHAEL_GRUENHAGEN -->|"UA S.11: Verfassungsschutzbeamter, Ansprechpartner Schmücker und Führer der Quellen Wien und Flach."| N_ORG_DE_BERLIN_VERFASSUNGSSCHUTZ
    N_PER_DE_ALFRED_HERRHAUSEN["Alfred Herrhausen"]
    N_ORG_DE_GBA -->|"BT-Drs.13/754: Generalbundesanwalt führte Ermittlungen zum Mord an Herrhausen; Auskunft vom 09.03.1995."| N_PER_DE_ALFRED_HERRHAUSEN
    N_ORG_DE_HUK_VERBAND["HUK-Verband (historisch)"]
    N_PER_DE_WERNER_MAUSS["Werner Mauss"]
    N_ORG_DE_HUK_VERBAND -->|"UA: seit 1968 Versicherungsverbandsvertrag, 1981 schriftlich mit Auftrags- und Beendigungsrecht für private Ermittlungsaufträge, nicht für staatliche Strafverfahren."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_SACHVERSICHERER_VERBAND["Verband der Sachversicherer (historisch)"]
    N_ORG_DE_SACHVERSICHERER_VERBAND -->|"UA: seit 1968 Versicherungsverbandsvertrag; schriftlicher Vertrag 05.03.1981 mit Auftragsrecht und Spesenregelung."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_BKA -->|"Bundesregierung bestätigt BKA-Vereinbarungen 1972, 1976 und 1981; UA beschreibt BKA-Koordination privat finanzierter Tätigkeit. Keine hoheitliche Befugnis."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_HUK_VERBAND -->|"UA beschreibt Abrede: Versicherungswirtschaft finanziert, BKA koordiniert Einsätze innerhalb vereinbarter Grenzen."| N_ORG_DE_BKA
    N_ORG_DE_SACHVERSICHERER_VERBAND -->|"UA beschreibt Abrede über privat finanzierte, BKA-koordinierte Einsätze; keine Weisung an Polizei aus Versicherungsvertrag abgeleitet."| N_ORG_DE_BKA
    N_ORG_DE_MANNHEIMER_VERSICHERUNG["Mannheimer Versicherung AG"]
    N_ORG_DE_MANNHEIMER_VERSICHERUNG -->|"UA: bedingtes Erfolgshonorar von 700.000 DM im Fall Düe (05.08.1982); erste 350.000 DM zzgl. MwSt ausgezahlt, weitere Anrechnungen und gesonderte Spesen. Kein Nachweis falscher Beweismittel."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_BKA -->|"Bundesregierung 1990: 174.000 DM Kostenerstattung, 8.946,25 DM für zwei Fälle ohne Zusammenarbeit; weitere 100.941,77 DM und 1.000 CHF (1970–Anfang 1976) mit nicht mehr zuordenbarem Zweck."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_BKA -->|"UA S.162: Verpflichtung nach Verpflichtungsgesetz erst 06.08.1981; keine Amtsträgereigenschaft."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_LKA_NIEDERSACHSEN["Landeskriminalamt Niedersachsen"]
    N_ORG_DE_LKA_NIEDERSACHSEN -->|"UA S.162: Verpflichtungen am 11.03.1982 und 20.10.1983."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_NI_VERFASSUNGSSCHUTZ -->|"UA S.180: Zusammenarbeit Operation Neuland etwa 1974–1978; keine belegte Beteiligung Mauss am tatsächlichen Celler Anschlag."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_BND -->|"Bundesregierung bestätigt Vertrag 31.08.1979 zur Informationsbeschaffung über Terrorismus; kein Fondsvertrag."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_OFD_KOBLENZ["Oberfinanzdirektion Koblenz"]
    N_ORG_DE_BKA -->|"BT-Drs.13/8130 F5: Kontakte im Zusammenhang mit Mauss, laut Regierung zur Grundabdeckung; keine bestätigte unzulässige Steuerbegünstigung."| N_ORG_DE_OFD_KOBLENZ
    N_ORG_DE_FA_ESSEN_SUED["Finanzamt Essen-Süd"]
    N_ORG_DE_BND -->|"BT-Drs.13/8130 F6: Vereinbarung pauschalierter Besteuerung des Honorars aus dem Vertrag 1979; Datum der Steuervereinbarung und Steuersatz nicht genannt."| N_ORG_DE_FA_ESSEN_SUED
    N_ORG_DE_LG_BOCHUM["Landgericht Bochum"]
    N_ORG_DE_LG_BOCHUM -->|"Urteil LG Bochum vom 05.10.2017 im Steuerverfahren 2019 mitsamt Feststellungen aufgehoben; keine rechtskräftige Verurteilung."| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_BGH -->|"BGH 1 StR 347/18: Urteil vom 10.01.2019 hebt landgerichtliches Urteil und Feststellungen auf."| N_ORG_DE_LG_BOCHUM
    N_ORG_DE_OLG_HAMM["Oberlandesgericht Hamm"]
    N_ORG_DE_OLG_HAMM -->|"OLG 4 Ws 143/24 bestätigt Aussetzung des Steuerstrafverfahrens bis Klärung der Besteuerung; keine Feststellung der Fondsherkunft."| N_ORG_DE_LG_BOCHUM
    N_ORG_DE_FG_DUESSELDORF["Finanzgericht Düsseldorf"]
    N_ORG_DE_FG_DUESSELDORF -->|"OLG 4 Ws 143/24: Besteuerungsverfahren 2024 beim FG Düsseldorf anhängig; Mandantenquelle berichtet Erledigung 2025, Originalbeschluss offen."| N_PER_DE_WERNER_MAUSS
    N_ORG_INT_MAUSS_RESERVE_1985["Internationale Reserve (Mauss, behauptete Treuhandkonstruktion 1985)"]
    N_PER_DE_WERNER_MAUSS -->|"1985 errichtete Treuhandreserve laut gerichtlicher Wiedergabe aufgehobener Feststellungen und Recherche; endgültiges Eigentum offen"| N_ORG_INT_MAUSS_RESERVE_1985
    N_PER_DE_BERND_SCHMIDBAUER -->|"Gerichtszeugnis 2017 laut dpa: internationale Reserve, unter anderem USA als behauptete Geldgeber; kein Nachweis konkreter Einzahlungen"| N_ORG_INT_MAUSS_RESERVE_1985
    N_ORG_DE_BUNDESKANZLERAMT -->|"Amtliche Auskunft 18.01.2017: behauptete Existenz erst seit 08.09.2016 bekannt, keine nachvollziehbaren älteren Akten; keine Bestätigung der Fondsstruktur"| N_ORG_INT_MAUSS_RESERVE_1985
    N_PER_PA_GENEROSO_GUERRA["Generoso Guerra"]
    N_PER_PA_GENEROSO_GUERRA -->|"Laut dokumentengestützter Recherche Vertreter der im Vertrag bezeichneten westlichen Sicherheitsbehörden; Originalurkunde offen"| N_ORG_INT_MAUSS_RESERVE_1985
    N_ORG_PA_UBS_1985["UBS Panama (berichtete historische Bankverbindung)"]
    N_ORG_INT_MAUSS_RESERVE_1985 -->|"Bankverbindung laut Recherche 2018 (Artikel schreibt USB); keine selbst eingesehenen Kontoauszüge"| N_ORG_PA_UBS_1985
    N_PER_CO_DARIO_CASTRILLON_HOYOS["Darío Castrillón Hoyos"]
    N_PER_CO_DARIO_CASTRILLON_HOYOS -->|"Schreiben 2013 zur Fondsgeschichte laut Recherche 2018; kein Beleg eigener Einzahlung"| N_ORG_INT_MAUSS_RESERVE_1985
    N_PER_CO_JESUS_EMILIO_JARAMILLO["Jesús Emilio Jaramillo"]
    N_PER_CO_JESUS_EMILIO_JARAMILLO -->|"Beteiligung an Fondsentstehung laut 2018 referiertem Kardinalsschreiben; nicht als Kapitalgeber nachgewiesen"| N_ORG_INT_MAUSS_RESERVE_1985
    N_PER_DE_BERND_SCHMIDBAUER -->|"Kontakt 1998 laut 2013 verfasstem, 2018 referiertem Schreiben"| N_PER_CO_DARIO_CASTRILLON_HOYOS
    N_PER_CO_ERNESTO_SAMPER["Ernesto Samper"]
    N_PER_DE_BERND_SCHMIDBAUER -->|"Gespräch im Zusammenhang mit Friedenssondierungen, bestätigt in BT-Drs. 13/6953"| N_PER_CO_ERNESTO_SAMPER
    N_PER_DE_WERNER_MAUSS -->|"Teilnahme am Gespräch Schmidbauer–Samper amtlich bestätigt"| N_PER_CO_ERNESTO_SAMPER
    N_ORG_DE_BOTSCHAFT_BOGOTA["Deutsche Botschaft Bogotá"]
    N_ORG_DE_BOTSCHAFT_BOGOTA -->|"Ausstellung eines konsularischen Schutzbriefes laut amtlicher Antwort; kein Honorarvertrag daraus ableitbar"| N_PER_DE_WERNER_MAUSS
    N_PER_DE_WERNER_MAUSS -->|"Schreiben vom 05.11.1996 laut amtlicher Antwort unbeantwortet; kein Nachweis fortbestehenden Auftrags"| N_ORG_DE_BND
    N_ORG_DE_BMZ["Bundesministerium für wirtschaftliche Zusammenarbeit und Entwicklung (BMZ)"]
    N_ORG_CO_METRO_MEDELLIN["Metroprojekt Medellín"]
    N_ORG_DE_BMZ -->|"1997 amtlich berichtete Kreditmittel von 100 Mio. DM für das Metroprojekt; Bereitstellungszeitpunkt offen, kein Mauss-Fondsbezug"| N_ORG_CO_METRO_MEDELLIN
    N_PER_ICIJ_BURGHAGEN_11003187["Hermann Alfred Volker Burghagen"]
    N_ORG_PA_TRANSACTA_VALORES["Transacta Valores S.A."]
    N_PER_ICIJ_BURGHAGEN_11003187 -->|"ICIJ-Datensatz: Intermediärrolle, kein Eigentumsnachweis; Gründungsjahr der Gesellschaft 1985, Beginn der Rolle offen"| N_ORG_PA_TRANSACTA_VALORES
    N_ORG_PA_BOREAL_MANAGEMENT["Boreal Management Corp."]
    N_PER_ICIJ_BURGHAGEN_11003187 -->|"ICIJ-Datensatz: Intermediärrolle, kein Eigentumsnachweis; Gründungsjahr der Gesellschaft 1992, Beginn der Rolle offen"| N_ORG_PA_BOREAL_MANAGEMENT
    N_ORG_PA_NOLILANE_NV["Nolilane NV Inc."]
    N_PER_ICIJ_BURGHAGEN_11003187 -->|"ICIJ-Datensatz: Intermediärrolle, kein Eigentumsnachweis; Gründungsjahr der Gesellschaft 2005, Beginn der Rolle offen"| N_ORG_PA_NOLILANE_NV
    N_ORG_PA_ANYSBERG_INTERNATIONAL["Anysberg International Corp."]
    N_PER_ICIJ_BURGHAGEN_11003187 -->|"ICIJ-Intermediärübersicht: Gesellschaftsverbindung; kein Eigentumsnachweis; Gründungsjahr der Gesellschaft 2014, Beginn der Rolle offen"| N_ORG_PA_ANYSBERG_INTERNATIONAL
    N_ORG_PA_MOSSACK_FONSECA["Mossack Fonseca"]
    N_ORG_PA_MOSSACK_FONSECA -->|"Agent im historischen ICIJ-Profil; Gründungsjahr der Gesellschaft 1985, Beginn der Rolle offen"| N_ORG_PA_TRANSACTA_VALORES
    N_ORG_PA_MOSSACK_FONSECA -->|"Agent im historischen ICIJ-Profil; Gründungsjahr der Gesellschaft 1992, Beginn der Rolle offen"| N_ORG_PA_BOREAL_MANAGEMENT
    N_ORG_PA_MOSSACK_FONSECA -->|"Agent im historischen ICIJ-Profil; Gründungsjahr der Gesellschaft 2005, Beginn der Rolle offen"| N_ORG_PA_NOLILANE_NV
    N_PER_DE_WERNER_MAUSS -->|"2016 – NDR/OCCRP ordnen Gesellschaft Mauss bzw. seinem Umfeld zu; Eigentum und Kontoverbindung bestritten"| N_ORG_PA_BOREAL_MANAGEMENT
    N_PER_DE_WERNER_MAUSS -->|"2016 berichtete Zuordnung aus Panama Papers; kein Nachweis persönlicher wirtschaftlicher Berechtigung oder Fondsverbindung"| N_ORG_PA_ANYSBERG_INTERNATIONAL
    N_ORG_AR_REGIERUNGSSTELLEN_1996["Argentinische Regierungsstellen (1996)"]
    N_ORG_AR_REGIERUNGSSTELLEN_1996 -->|"Schmidbauer bestätigte Gespräche mit argentinischen Regierungsstellen im Techint-Fall; keine Zusage konkreter Zahlungen belegt"| N_PER_DE_BERND_SCHMIDBAUER
    N_ORG_AR_TECHINT_1996["Techint (argentinische Firma, 1996)"]
    N_PER_DE_BERND_SCHMIDBAUER -->|"Amtlich bestätigte Teilnahme Techints an Gesprächen mit Schmidbauer und argentinischen Regierungsstellen; finanzielle Vorschläge bestritten"| N_ORG_AR_TECHINT_1996
    N_ORG_AR_TECHINT_1996 -->|"Schmidbauer bestätigte bilaterale Gespräche und berichtete Bitte Techints um Vermittlung; Auftragshonorar und konkrete Zahlungen nicht belegt"| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_MANNESMANN_1995["Mannesmann (historisch, 1995)"]
    N_ORG_DE_MANNESMANN_1995 -->|"Abgestimmte Schreiben im Fall Ruttnig laut Schmidbauer, Mannesmann mit Vollmacht der Angehörigen"| N_ORG_DE_BUNDESKANZLERAMT
    N_ORG_DE_AUSWAERTIGES_AMT_1996["Auswärtiges Amt (historisch, 1995–1996)"]
    N_ORG_DE_MANNESMANN_1995 -->|"Abstimmung des Unternehmensschreibens mit Auswärtigem Amt und Kanzleramt laut Regierungsantwort"| N_ORG_DE_AUSWAERTIGES_AMT_1996
    N_ORG_CO_AUSSENMINISTERIUM["Kolumbianisches Außenministerium"]
    N_ORG_DE_BOTSCHAFT_BOGOTA -->|"Deutsche Botschaft übergab gemeinsam mit österreichischen Vertretern Schreiben Mannesmanns und Schmidbauers an kolumbianisches Außenministerium"| N_ORG_CO_AUSSENMINISTERIUM
    N_ORG_AT_BOTSCHAFT_BOGOTA["Österreichische Botschaft Bogotá"]
    N_ORG_AT_BOTSCHAFT_BOGOTA -->|"Österreichische Botschaftsvertreter wirkten laut Regierungsantwort an Übergabe der Schreiben mit"| N_ORG_CO_AUSSENMINISTERIUM
    N_ORG_DE_BUNDESKANZLERAMT -->|"Anregung des Kanzleramts an das Auswärtige Amt zur Unterstützung des Ehepaars Mauss, F51"| N_ORG_DE_AUSWAERTIGES_AMT_1996
    N_ORG_DE_AUSWAERTIGES_AMT_1996 -->|"Amtliche Weisung an Botschaft Bogotá zur Unterstützung Mauss'; Berichte an AA und Kanzleramt"| N_ORG_DE_BOTSCHAFT_BOGOTA
    N_ORG_DE_BUNDESKANZLERAMT -->|"Schmidbauer 11.12.1996 (PlPr 13/147, S. 13292, F30): Kanzler allgemein über Geiselbefreiung und Friedenssondierungen unterrichtet; Mauss laut Schmidbauer nicht erwähnt, konkrete Einzelweisungen nicht bestätigt; Einzelübermittler und Zeitpunkt offen"| N_PER_DE_HELMUT_KOHL
    N_ORG_DK_FLS_1996["FLS (dänische Firma, 1996)"]
    N_ORG_DK_FLS_1996 -->|"Schmidbauer bestätigte am 29.01.1997 Tätigkeit Mauss' im Auftrag der genannten Unternehmen; behauptete Lösegeldzahlungen nicht bestätigt"| N_PER_DE_WERNER_MAUSS
    N_ORG_DE_PFISTER_GMBH_1996["Pfister GmbH (historisch, 1996)"]
    N_ORG_DE_PFISTER_GMBH_1996 -->|"Schmidbauer bestätigte am 29.01.1997 Tätigkeit Mauss' im Auftrag der in Frage 1 genannten Unternehmen; konkrete Verträge offen"| N_PER_DE_WERNER_MAUSS
    N_ORG_DK_REGIERUNG_1996["Dänische Regierung (1996/97)"]
    N_ORG_DK_REGIERUNG_1996 -->|"Schmidbauer bestätigte am 29.01.1997 Kontakt zur dänischen Regierung im FLS-Fall; Mauss bereits vor Einschalten der Bundesregierung tätig"| N_ORG_DE_BUNDESKANZLERAMT
    N_ORG_US_BOTSCHAFT_BONN_1997["US-Botschaft Bonn (historisch, 1997)"]
    N_PER_DE_BERND_SCHMIDBAUER -->|"Schmidbauer bestätigte am 29.01.1997 vertrauliche Gespräche mit Vertretern der US-Botschaft zu Kolumbien; Besuch und Kartellverhandlungsabsicht bestritten"| N_ORG_US_BOTSCHAFT_BONN_1997
    N_ORG_CO_FISCALIA_DELEGADA_ANTIOQUIA["Fiscalía Delegada ante el Tribunal Superior de Antioquia"]
    N_ORG_CO_FISCALIA_DELEGADA_ANTIOQUIA -->|"EFE berichtet Einstellung des Entführungsverfahrens Mai 1998, aufgehobene Anklage und Ausreisebeschränkung; Originalentscheidung offen"| N_PER_DE_WERNER_MAUSS
    N_PER_DE_WERNER_HOYER["Werner Hoyer"]
    N_PER_DE_BERND_SCHMIDBAUER -->|"Schmidbauer bestätigte zwei- bis dreimalige Information Hoyers zu Sondierungen im Spätsommer; keine Weisung belegt"| N_PER_DE_WERNER_HOYER
    N_PER_CO_CARLOS_VILLAMIL_CHAUX["Carlos Villamil Chaux"]
    N_ORG_CO_METROMED_1996["Metromed (historisch, 1996)"]
    N_PER_CO_CARLOS_VILLAMIL_CHAUX -->|"Semana referiert Beratungstätigkeit seit Mai 1996; Vertrag und Vergütung offen"| N_ORG_CO_METROMED_1996
    N_PER_DE_WERNER_MAUSS -->|"Semana referiert durch Mauss vermittelte Gespräche Villamils mit Schmidbauer; Originalaussage offen"| N_PER_CO_CARLOS_VILLAMIL_CHAUX
    N_ORG_DE_BISCHOFSKONFERENZ["Deutsche Bischofskonferenz"]
    N_ORG_DE_BUNDESKANZLERAMT -->|"Regierungsantwort bestätigt Beteiligung an Sondierungen unter Dach der Bischofskonferenzen 1996, keine Federführung 1998"| N_ORG_DE_BISCHOFSKONFERENZ
    N_ORG_CO_ELN["Ejército de Liberación Nacional (ELN)"]
    N_ORG_DE_BISCHOFSKONFERENZ -->|"Kirchliche Vermittlung des Abkommens 15.07.1998; keine Fondsfinanzierung belegt"| N_ORG_CO_ELN
    N_ORG_CO_BISCHOFSKONFERENZ["Kolumbianische Bischofskonferenz"]
    N_ORG_CO_BISCHOFSKONFERENZ -->|"Kirchliche Vermittlung des Abkommens 15.07.1998; keine Fondsfinanzierung belegt"| N_ORG_CO_ELN
    N_PER_DE_HANS_LANGENDOERFER["Hans Langendörfer"]
    N_PER_DE_HANS_LANGENDOERFER -->|"Accord beschreibt kirchliche Moderation des Friedensprozesses 1998"| N_ORG_CO_ELN
    N_PER_DE_EMIL_STEHLE["Emil Stehle"]
    N_PER_DE_EMIL_STEHLE -->|"Accord beschreibt kirchliche Moderation des Friedensprozesses 1998"| N_ORG_CO_ELN
    N_ORG_DE_SIEMENS_NIXDORF_1996["Siemens Nixdorf AG (historisch, 1996)"]
    N_PRG_CO_PMT_VERGABE_1996["PMT-Vergabeverfahren 1995/96"]
    N_ORG_DE_SIEMENS_NIXDORF_1996 -->|"Teil der gemeinsamen unión temporal im 1996 beendeten Vergabeverfahren; kein Zuschlag belegt"| N_PRG_CO_PMT_VERGABE_1996
    N_ORG_CO_SIEMENS_SA_1996["Siemens SA (Bieter, 1996)"]
    N_ORG_CO_SIEMENS_SA_1996 -->|"Teil der gemeinsamen unión temporal im 1996 beendeten Vergabeverfahren; kein Zuschlag belegt"| N_PRG_CO_PMT_VERGABE_1996
    N_ORG_DE_BUNDESDRUCKEREI_1996["Bundesdruckerei (historisch, 1996)"]
    N_ORG_DE_BUNDESDRUCKEREI_1996 -->|"Teil der gemeinsamen unión temporal im 1996 beendeten Vergabeverfahren; kein Zuschlag belegt"| N_PRG_CO_PMT_VERGABE_1996
    N_ORG_FR_SOFREMI_1996["SOFREMI (Bieter, 1996)"]
    N_ORG_FR_SOFREMI_1996 -->|"Gericht dokumentiert Bewerbung SOFREMIs; kein Zuschlag im beendeten Verfahren"| N_PRG_CO_PMT_VERGABE_1996
    N_ORG_FR_SAGEM_SA_1997["Sagem SA (historisch, 1996/97)"]
    N_ORG_FR_SOFREMI_1996 -->|"In Bewerbung als Subunternehmer benannt, keine tatsächliche Beauftragung belegt"| N_ORG_FR_SAGEM_SA_1997
    N_ORG_CO_IBM_1996["IBM de Colombia (historisch, 1996)"]
    N_ORG_FR_SOFREMI_1996 -->|"In Bewerbung als Subunternehmer benannt, keine tatsächliche Beauftragung belegt"| N_ORG_CO_IBM_1996
    N_ORG_INT_POLAROID_CARIBBEAN_1996["Polaroid Caribbean Corporation (historisch, 1996)"]
    N_ORG_FR_SOFREMI_1996 -->|"In Bewerbung als Subunternehmer benannt, keine tatsächliche Beauftragung belegt"| N_ORG_INT_POLAROID_CARIBBEAN_1996
    N_ORG_CO_UNISYS_1996["Unisys de Colombia SA (historisch, 1996)"]
    N_ORG_CO_UNISYS_1996 -->|"Gericht dokumentiert Bewerbung von Unisys de Colombia"| N_PRG_CO_PMT_VERGABE_1996
    N_ORG_CO_RNEC["Registraduría Nacional del Estado Civil (RNEC)"]
    N_ORG_CO_RNEC -->|"Resoluciones 6121 und 6578 beenden Verfahren; spätere gerichtliche Einschränkung der Begründung"| N_PRG_CO_PMT_VERGABE_1996
    N_ORG_CO_CONSEJO_ESTADO["Consejo de Estado (Kolumbien)"]
    N_ORG_CO_CONSEJO_ESTADO -->|"Sicherheitsbegründung unzureichend belegt, Beendigung wegen Nichterfüllung der Bedingungen aufrechterhalten; keine Fälschung festgestellt"| N_PRG_CO_PMT_VERGABE_1996
    N_ORG_CO_RNEC -->|"Vertrag Nr. 197 zur Modernisierung der Identifikationssysteme"| N_ORG_FR_SAGEM_SA_1997
    N_ORG_CO_CONSORCIO_SAGEM_2005["Consorcio Sagem (Vergabe 2005)"]
    N_ORG_CO_RNEC -->|"Zuschlag gemäß Resolución 5421, COP 366.515.160.231 einschließlich Mehrwertsteuer; kein Zahlungsnachweis"| N_ORG_CO_CONSORCIO_SAGEM_2005
    N_ORG_US_COGENT_2005["Cogent Inc. (historisch, 2005)"]
    N_ORG_US_COGENT_2005 -->|"Erfolglose Tutela gegen Vergabebedingungen; Gericht begründet legitimen IP-Vorsprung; keine generelle Rechtmäßigkeitsfeststellung"| N_ORG_CO_RNEC
    N_ORG_CO_FEDESOFT["Federación Colombiana de la Industria del Software (FEDESOFT)"]
    N_ORG_CO_FEDESOFT -->|"RNEC gibt am 01.11.2005 positives Gutachten zu Vergabebedingungen wieder; Quellcode fehlt, Lizenzen laut Verband ausreichend für Konkurrenz"| N_ORG_CO_RNEC
    N_ORG_FR_SAGEM_2005["Sagem (AFIS-Rechteinhaber, 2005)"]
    N_ORG_FR_SAGEM_2005 -->|"Laut Gutachtenwiedergabe 01.11.2005 verblieben Suchalgorithmen bei Sagem; staatliche Daten und Nutzungsrechte getrennt; Beginn der Rechteinhaberschaft offen"| N_ORG_CO_RNEC
    N_ORG_CO_IDEMIA_900060799["IDEMIA Identity & Security Sucursal Colombia"]
    N_ORG_CO_IDEMIA_900060799 -->|"Verwaltungsakt 2020 und SECOP-Vorstudie 2023 begründen Direktvergaben mit exklusiven IP-Rechten; keine unabhängige Feststellung der Alternativlosigkeit"| N_ORG_CO_RNEC
    N_ORG_CO_FUNDACION_KARISMA["Fundación Karisma"]
    N_ORG_CO_FUNDACION_KARISMA -->|"Auskunftsersuchen RNEC-E-2024-203754; Bericht über nur teilweise Antwort und Einwand nationaler Sicherheit"| N_ORG_CO_RNEC
    N_ORG_CO_IDEMIA_900060799 -->|"Karisma zitiert Behördenantwort vom 08.01.2025: vertraglicher Serverzugang mit Vertraulichkeitsvereinbarung; RNEC bestreitet Weitergabe von Bürgerdaten"| N_ORG_CO_RNEC
    N_ORG_CO_SIC["Superintendencia de Industria y Comercio (SIC)"]
    N_ORG_CO_SIC -->|"SIC eröffnet Verfahren gegen neun RNEC-Mitarbeiter wegen mutmaßlicher Nichtbefolgung von Auskunftsanforderungen; keine Schuld festgestellt"| N_ORG_CO_RNEC
    N_ORG_CO_PGN["Procuraduría General de la Nación (Kolumbien)"]
    N_ORG_CO_PGN -->|"Fallo 006-26 vom 16.03.2026: erstinstanzliche Disziplinarsanktionen gegen SIC-Mitarbeiter und Auftragnehmer wegen Kompetenzüberschreitungen; kein materieller Kartellentscheid, Rechtsmittelstatus offen."| N_ORG_CO_SIC
    N_ORG_CO_CORTE_CONSTITUCIONAL["Corte Constitucional de Colombia"]
    N_ORG_CO_CORTE_CONSTITUCIONAL -->|"C-293/26 begrenzt Wettbewerbsaufsicht gegenüber autonomen Verfassungsorganen und ordnet Beendigung/Weiterleitung betroffener Verfahren an"| N_ORG_CO_SIC
    N_ORG_CO_SIC -->|"Blu Radio berichtet am 17.09.2026 Einstellung des Verfahrens gegen neun RNEC-Mitarbeiter wegen fehlender Zuständigkeit; Originalbescheid offen"| N_ORG_CO_RNEC
    N_ORG_US_ADVENT_INTERNATIONAL["Advent International"]
    N_ORG_FR_SAFRAN_IDSEC_2017["Safran Identity & Security (veräußertes Geschäft, 2017)"]
    N_ORG_US_ADVENT_INTERNATIONAL -->|"Safran bestätigt abgeschlossenen Verkauf seines Identity-&-Security-Geschäfts an Advent für 2,4 Mrd. EUR"| N_ORG_FR_SAFRAN_IDSEC_2017
    N_ORG_FR_IN_GROUPE["IN Groupe"]
    N_ORG_FR_IDEMIA_SMART_IDENTITY["IDEMIA Smart Identity"]
    N_ORG_FR_IN_GROUPE -->|"Französische Regierung bestätigt Erwerb Smart Identity durch staatseigene IN Groupe; keine Aussage zu Public Security"| N_ORG_FR_IDEMIA_SMART_IDENTITY
    N_ORG_ES_AMADEUS["Amadeus IT Group"]
    N_ORG_FR_IDEMIA_PUBLIC_SECURITY["IDEMIA Public Security"]
    N_ORG_ES_AMADEUS -->|"Kaufvertrag 1,2 Mrd. EUR plus mögliche Zusatzleistung; regulatorisch bedingter Vollzug offen"| N_ORG_FR_IDEMIA_PUBLIC_SECURITY
    N_ORG_DE_LKA_NRW["Landeskriminalamt Nordrhein-Westfalen"]
    N_PER_DE_VP01_AMRI["VP01 (LKA NRW, Amri-Komplex)"]
    N_ORG_DE_LKA_NRW -->|"führte VP01 im Abu-Walaa-Ermittlungskomplex"| N_PER_DE_VP01_AMRI
    N_PER_DE_VP01_AMRI -->|"lieferte Hinweise zu Amri; Meldungsinhalt nicht automatisch bestätigt"| N_ORG_DE_LKA_NRW
    N_ORG_DE_LKA_NRW -->|"übermittelte Erkenntnisse zu Amri und legte strafrechtlichen Prüfbedarf vor"| N_ORG_DE_GBA
    N_ORG_DE_LFV_NRW["Verfassungsschutz Nordrhein-Westfalen"]
    N_ORG_DE_LKA_NRW -->|"vereinbarte Weiterleitung an das BfV über den LfV NRW zum Schutz von VP01"| N_ORG_DE_LFV_NRW
    N_ORG_DE_BFV -->|"Behördenzeugnis vom 26.01.2016 wurde Grundlage eines GBA-Prüfvorgangs"| N_ORG_DE_GBA
    N_ORG_DE_BKA -->|"übermittelte Gefährdungsbewertungen; anfängliche Zweifel an VP01 später zurückgenommen"| N_ORG_DE_GBA
    N_ORG_MA_DGST["Direction générale de la surveillance du territoire (DGST)"]
    N_ORG_MA_DGST -->|"übermittelte vier Hinweise zu Amri laut BKA-Verbindungsbeamtem"| N_ORG_DE_BKA
    N_ORG_MA_DGST -->|"übermittelte Hinweise parallel laut BKA-Verbindungsbeamtem"| N_ORG_DE_BND
    N_ORG_DE_LFV_MV["Verfassungsschutz Mecklenburg-Vorpommern"]
    N_ORG_DE_LFV_MV -->|"übermittelte nach dem Anschlag nur Teile der Quellenmeldung; Kommissionsbefund"| N_ORG_DE_BFV
    N_ORG_DE_LFV_BERLIN["Verfassungsschutz Berlin"]
    N_ORG_DE_LFV_MV -->|"übermittelte nach dem Anschlag nur Teile der Quellenmeldung; Kommissionsbefund"| N_ORG_DE_LFV_BERLIN
    N_ORG_DE_GENSTA_BERLIN["Generalstaatsanwaltschaft Berlin"]
    N_ORG_DE_LKA_BERLIN["Landeskriminalamt Berlin"]
    N_ORG_DE_GENSTA_BERLIN -->|"beauftragte Zusammenstellung und Weitergabe der Erkenntnisse zum Drogenhandel"| N_ORG_DE_LKA_BERLIN
    N_ORG_DE_STA_BERLIN -->|"beauftragte Ermittlungen gegen LKA-Beamten; später Verfahren gegen zwei Beamte eingestellt"| N_ORG_DE_LKA_BERLIN
    N_PER_TN_ANIS_AMRI["Anis Amri"]
    N_ORG_DE_GENSTA_BERLIN -->|"leitete Ermittlungsverfahren wegen Verdachts des Versuchs der Beteiligung an einem Tötungsdelikt ein; keine Verurteilung"| N_PER_TN_ANIS_AMRI
    N_ORG_DE_LFV_NRW -->|"als Vermittler zum BfV im vereinbarten Quellenschutz-Informationsweg vorgesehen"| N_ORG_DE_BFV
    N_ORG_DE_BFV -->|"erstellte Behördenzeugnis für Berliner Polizei ohne Nennung von VP01"| N_ORG_DE_LKA_BERLIN
    N_ORG_DE_BFV -->|"führte seit Januar 2016 eine Personenakte; keine Anwerbung als Quelle belegt"| N_PER_TN_ANIS_AMRI
    N_ORG_DE_FUSSILET_MOSCHEE["Fussilet 33 e.V. (Berliner Fussilet-Moschee)"]
    N_ORG_DE_BFV -->|"setzte dort eine V-Person zu einem anderen Sachverhalt ein; persönlicher Kontakt zu Amri nicht belegt"| N_ORG_DE_FUSSILET_MOSCHEE
    N_ORG_DE_BKA -->|"unterrichtete den BND erstmals über Amri"| N_ORG_DE_BND
    N_ORG_DE_BKA -->|"übermittelte ausgelesene Mobiltelefondaten zur Auswertung"| N_ORG_DE_BFV
    N_ORG_DE_BMI_AMRI_2017["Bundesministerium des Innern (BMI)"]
    N_ORG_DE_BMJV_AMRI_2017["Bundesministerium der Justiz und für Verbraucherschutz (2017)"]
    N_ORG_DE_BMI_AMRI_2017 -->|"vereinbarte nach Anschlag Vorrang ausländerrechtlicher Maßnahmen, wenn tragfähige Strafhaft nicht erreichbar war"| N_ORG_DE_BMJV_AMRI_2017
    N_ORG_DE_BMVG_1966["Bundesministerium der Verteidigung (1966)"]
    N_ORG_DE_PARNASS_FILM_MUENCHEN["Parnass-Film GmbH (München)"]
    N_ORG_DE_BMVG_1966 -->|"Laut BND-Edition stellte BMVg Unterstützung unter Bedingung von Drehbuchmitsprache und vorheriger Sichtung; keine endgültige Sachhilfezusage (Dok. 6)"| N_ORG_DE_PARNASS_FILM_MUENCHEN
    N_ORG_DE_PARNASS_FILM_MUENCHEN -->|"Werner bestätigte für Parnass die zivile Darstellung des BND und Bereitschaft zur vorherigen Sichtung (Edition S. 14, Dok. 14)"| N_ORG_DE_BMVG_1966
    N_ORG_DE_BMVG_1966 -->|"BMVg bat um BND-Votum, von dem es weitere Unterstützung abhängig machte (Edition Dok. 15)"| N_ORG_DE_BND
    N_ORG_DE_BUNDESPRESSEAMT_1966["Presse- und Informationsamt der Bundesregierung (1966)"]
    N_ORG_DE_PARNASS_FILM_MUENCHEN -->|"Parnass bat um diplomatische Unterstützung für Filmproduktion in Spanien; PA AA B 95, 365, 14668 laut Edition"| N_ORG_DE_BUNDESPRESSEAMT_1966
    N_ORG_DE_AUSWAERTIGES_AMT_1966["Auswärtiges Amt (1966)"]
    N_ORG_DE_BUNDESPRESSEAMT_1966 -->|"Presseamt leitete Film-Anfrage an AA weiter; PA AA B 95, 365, 14668 laut Edition"| N_ORG_DE_AUSWAERTIGES_AMT_1966
    N_ORG_DE_AUSWAERTIGES_AMT_1966 -->|"AA-Filmreferent besprach das Filmvorhaben mit BND (Edition Dok. 10)"| N_ORG_DE_BND
    N_PER_DE_THEO_MARIA_WERNER["Theo Maria Werner"]
    N_PER_DE_THEO_MARIA_WERNER -->|"Laut Edition übergab Werner ein Drehbuch; Originaldrehbuch nicht auffindbar"| N_ORG_DE_BND
    N_PER_DE_REINHARD_GEHLEN -->|"Gehlen gestattete grundsätzlich Außenaufnahmen, untersagte Aufnahmen im Inneren der Zentrale; tatsächliche Nutzung nicht belegt (Edition Dok. 13)"| N_ORG_DE_PARNASS_FILM_MUENCHEN
    N_PER_DE_KURT_WEISS_BND["Kurt Weiß (Winterstein)"]
    N_PER_DE_KURT_WEISS_BND -->|"BND-Vermerk vom 28.11.1966 berichtet über Treffen am 23.11.; Werner bestätigte Rangänderungen und erklärte weitere Änderungsbereitschaft"| N_PER_DE_THEO_MARIA_WERNER
    N_PER_DE_KURT_WEISS_BND -->|"Weiß berichtete Gehlen über Produktionsgespräch und Unterstützungswünsche (Edition Dok. 17)"| N_PER_DE_REINHARD_GEHLEN
    N_PER_DE_KURT_WEISS_BND -->|"Weiß informierte CIA-Verbindungsstab über Filmprojekt (Edition S. 18, Dok. 18)"| N_ORG_US_CIA
    N_ORG_US_CIA -->|"US-Dienst bestritt vorherige Kenntnis und berichtete fehlende Unterstützungszusage amerikanischer Stellen; keine nachgewiesene US-Filmhilfe (Edition Dok. 18)"| N_ORG_DE_BND
    N_PER_DE_THEO_MARIA_WERNER -->|"Filmportal und BND-Edition nennen Werner als Produzenten der Münchner Parnass-Produktion"| N_ORG_DE_PARNASS_FILM_MUENCHEN
    N_PER_DE_KURT_WEISS_BND -->|"Politische/strategische Aufklärung und Pressekontakte laut BND-Edition und editorischer Anm. 10 des Stasi-Unterlagen-Archivs; genaue Funktionsdaten abweichend"| N_ORG_DE_BND
    N_PER_DE_KURT_WEISS_BND -->|"Eintritt 1952 laut BND-Edition S. 15 Fn. 41; historische Funktion vor BND-Gründung"| N_ORG_DE_ORGANISATION_GEHLEN
    N_ORG_DE_BND -->|"BND-Edition S. 18 Fn. 54 berichtet genehmigte Aufnahmen für WDR-Dokumentation 1964; zeitgenössische Originalberichte noch zu prüfen"| N_ORG_DE_WDR
    N_ORG_DE_LFV_SH["Landesamt für Verfassungsschutz Schleswig-Holstein"]
    N_ORG_DE_BFV -->|"Schriftlicher Hinweis vom 29.03.1993 über Zeugenaussage zu einem behaupteten Treffen (BT 12/5557, Frage 18)"| N_ORG_DE_LFV_SH
    N_ORG_DE_SH_INNENMINISTERIUM_1993["Innenministerium Schleswig-Holstein (1993)"]
    N_ORG_DE_SH_INNENMINISTERIUM_1993 -->|"Übersandte BfV-Hinweis an Bundesanwaltschaft; Eingang 08.04.1993 (Regierungsantwort)"| N_ORG_DE_GBA
    N_ORG_DE_BMJ_1993["Bundesministerium der Justiz (1993)"]
    N_ORG_DE_GBA -->|"Übermittelte vollständiges Vernehmungsprotokoll am 13.07.1993 (Regierungsantwort)"| N_ORG_DE_BMJ_1993
    N_ORG_DE_SH_LT_UA_1993["1. Untersuchungsausschuss des SH-Landtags (13. Wahlperiode)"]
    N_ORG_DE_BMJ_1993 -->|"Übersandte Protokollblätter 1–3 mit SH-Bezug am 20.07.1993 (Regierungsantwort)"| N_ORG_DE_SH_LT_UA_1993
    N_ORG_INT_UNBENANNTER_DIENST_BARSCHEL_1990["Unbenannter ausländischer Nachrichtendienst (BfV-Akten 1990)"]
    N_ORG_DE_BFV -->|"Gab 1990 MfS-Dokumente an im veröffentlichten Beschluss nicht identifizierten Dienst ab (Rn. 48); keine Tatverbindung"| N_ORG_INT_UNBENANNTER_DIENST_BARSCHEL_1990
    N_ORG_DE_BVERWG -->|"Beanstandete Sperrerklärung für BfV-Archivgut teilweise als rechtswidrig (20 F 5.21); keine Aussage über spätere Herausgabe"| N_ORG_DE_BFV
    N_PER_DE_UWE_BARSCHEL["Uwe Barschel"]
    N_ORG_DE_BFV -->|"Archivierte Akten zu Barschel als Gegenstand des Rechtsstreits; keine Aussage über Agententätigkeit"| N_PER_DE_UWE_BARSCHEL
    N_ORG_DE_BVERWG -->|"Wies Klage auf Nutzung von BND-Archivgut zu Barschel ab (6 A 5.13)"| N_ORG_DE_BND
    N_ORG_DE_STA_MUENCHEN_I["Staatsanwaltschaft München I"]
    N_ORG_DE_STA_LUEBECK["Staatsanwaltschaft Lübeck"]
    N_ORG_DE_STA_MUENCHEN_I -->|"Übersandte Anzeigenvorgang vom 15.04.2024 zur Übernahmeprüfung mit Verfügung vom 02.05.2024; Übernahme abgelehnt"| N_ORG_DE_STA_LUEBECK
    N_ORG_DE_BAY_STAATSKANZLEI["Bayerische Staatskanzlei"]
    N_ORG_DE_BAY_JUSTIZMINISTERIUM["Bayerisches Staatsministerium der Justiz"]
    N_ORG_DE_BAY_STAATSKANZLEI -->|"Leitete Eingabe vom 23.10.2023 zuständigkeitshalber weiter; genaues Weiterleitungsdatum nicht genannt"| N_ORG_DE_BAY_JUSTIZMINISTERIUM
    N_ORG_DE_BAY_JUSTIZMINISTERIUM -->|"Weiterleitung derselben Eingabe an Staatsanwaltschaft; genaues Datum nicht genannt"| N_ORG_DE_STA_MUENCHEN_I
    N_ORG_LI_REGIERUNG_1944_1948["Liechtensteinische Regierung (1944–1948)"]
    N_PER_DE_RUDOLF_RUSCHEWEYH["Rudolf Ruscheweyh"]
    N_ORG_LI_REGIERUNG_1944_1948 -->|"Regierung befürwortete 1944 Einbürgerung unter Verweis auf wirtschaftliche Interessen"| N_PER_DE_RUDOLF_RUSCHEWEYH
    N_ORG_CH_FREMDENPOLIZEI_1945["Eidgenössische Fremdenpolizei (1945–1948)"]
    N_ORG_CH_FREMDENPOLIZEI_1945 -->|"Weitere Aufenthaltsbewilligung von Sicherstellung 10.558.270,11 CHF abhängig gemacht"| N_PER_DE_RUDOLF_RUSCHEWEYH
    N_ORG_CH_OERLIKON_BUEHRLE_1945["Werkzeugmaschinenfabrik Oerlikon Bührle & Co. (1940er)"]
    N_PER_DE_RUDOLF_RUSCHEWEYH -->|"Vertretung in Deutschland und Vermittlung von Rüstungsaufträgen 1940–1944 laut Archivbiografie und Ausschussbericht"| N_ORG_CH_OERLIKON_BUEHRLE_1945
    N_ORG_LI_PRESTA_1945["Press- und Stanzwerk AG (Presta, 1945)"]
    N_ORG_LI_PRESTA_1945 -->|"Presta verwies gegenüber Regierung auf Ruscheweyhs Beitrag zur wirtschaftlichen Grundlage der Firma; keine direkten Geschäftsbeziehungen behauptet"| N_ORG_LI_REGIERUNG_1944_1948
    N_ORG_CH_VERRECHNUNGSSTELLE_1945["Schweizerische Verrechnungsstelle (1945)"]
    N_ORG_CH_VERRECHNUNGSSTELLE_1945 -->|"Laut editorischer Anmerkung Verfügung zur Abführung von 12 Mio. CHF ins Clearing; tatsächlicher Zahlungsausgang nicht belegt"| N_ORG_CH_OERLIKON_BUEHRLE_1945
    N_ORG_LI_REGIERUNG_1944_1948 -->|"Protest gegen Schweizer Vorgehen wegen Clearing und Aufenthaltsstatus"| N_PER_DE_RUDOLF_RUSCHEWEYH
    N_ORG_GB_REGIERUNG_1946["Britische Regierung (1946)"]
    N_ORG_GB_REGIERUNG_1946 -->|"Britisches Rückführungs- und Guthabensperrverlangen laut schweizerischer Note"| N_PER_DE_RUDOLF_RUSCHEWEYH
    N_ORG_CH_EPD_1946["Eidgenössisches Politisches Departement (1946)"]
    N_ORG_CH_EPD_1946 -->|"Übermittelte britische Forderung über liechtensteinische Gesandtschaft"| N_ORG_LI_REGIERUNG_1944_1948
    N_ORG_LI_REGIERUNG_1944_1948 -->|"Lehnte Wegweisung ohne zusätzliche Belege ab"| N_PER_DE_RUDOLF_RUSCHEWEYH
    N_ORG_CH_FREMDENPOLIZEI_1945 -->|"Empfahl 1948 keine Verhinderung der Einbürgerung, aber auch keine ausdrückliche Zustimmung"| N_PER_DE_RUDOLF_RUSCHEWEYH
    N_ORG_LI_OCTOGON_TRUST["Octogon Trust reg. (Schaan, 1952)"]
    N_PER_DE_RUDOLF_RUSCHEWEYH -->|"Octogon-Gründung durch Seeger in Ruscheweyhs Auftrag laut Zeugenaussage (S. 23)"| N_ORG_LI_OCTOGON_TRUST
    N_ORG_CH_HISPANO_SUIZA_1950S["Hispano-Suiza (Genf, 1950er)"]
    N_PER_DE_RUDOLF_RUSCHEWEYH -->|"Geschäftskontakte nach Konflikt mit Bührle laut Ausschuss (S. 23, 115)"| N_ORG_CH_HISPANO_SUIZA_1950S
    N_PER_CH_KRAEMER_HISPANO_SUIZA["Kraemer (Hispano-Suiza, Genf; Vorname ungeklärt)"]
    N_PER_DE_RUDOLF_RUSCHEWEYH -->|"Bekanntschaft über Oberst a. D. Geist; finanzielle Beziehungen nicht geklärt (S. 23–24)"| N_PER_CH_KRAEMER_HISPANO_SUIZA
    N_PER_CH_KRAEMER_HISPANO_SUIZA -->|"Generalbevollmächtigter und Verhandlungspartner der Bundesregierung (S. 24–25)"| N_ORG_CH_HISPANO_SUIZA_1950S
    N_PER_DE_FRIEDRICH_HOLZAPFEL["Friedrich Holzapfel"]
    N_ORG_DE_AA_1953_1954["Auswärtiges Amt (1953–1954)"]
    N_PER_DE_FRIEDRICH_HOLZAPFEL -->|"Meldete Vorgänge im Umfeld von Ruscheweyh, Octogon und Hispano-Suiza (S. 23–25, 115)"| N_ORG_DE_AA_1953_1954
    N_ORG_DE_AA_1953_1954 -->|"Untersagung der Octogon-Befassung laut Ausschussmehrheit (S. 115); Minderheit bestreitet sie (S. 117–119)"| N_PER_DE_FRIEDRICH_HOLZAPFEL
    N_ORG_DE_AMT_BLANK["Dienststelle Blank (bis 1955)"]
    N_ORG_DE_AA_1953_1954 -->|"Leitete Berichte Holzapfels am 18.03.1954 an Dienststelle Blank weiter (S. 25)"| N_ORG_DE_AMT_BLANK
    N_ORG_DE_BMVTDG_HS30_1956_1964["Bundesministerium für Verteidigung (HS-30, 1956–1964)"]
    N_ORG_DE_BMVTDG_HS30_1956_1964 -->|"HS-30-Auswahl und Verhandlungen 1956; Ausschussbericht"| N_ORG_CH_HISPANO_SUIZA_1950S
    N_ORG_GB_BRITISH_MARC_1957["British MARC (1957–1958)"]
    N_ORG_DE_BMVTDG_HS30_1956_1964 -->|"Serienverträge 1957; rund 193 Mio. DM Vorauszahlungen 1957/58 sowie 47 Mio. DM Akkreditive, keine belegten Schmiergelder"| N_ORG_GB_BRITISH_MARC_1957
    N_PER_CH_EMIL_BUEHRLE["Emil Georg Bührle"]
    N_PER_DE_WERNER_PLAPPERT["Werner Plappert"]
    N_PER_CH_EMIL_BUEHRLE -->|"10.000 CHF für Tätigkeit gegen Hispano-Suiza/Ruscheweyh-Gruppe laut im Minderheitsvotum wiedergegebener Erklärung (S. 116–117)"| N_PER_DE_WERNER_PLAPPERT
    N_ORG_DE_LENZ_SCHNEIDER_ARETZ["Sozietät Lenz/Schneider/Aretz (1950er)"]
    N_ORG_DE_LENZ_SCHNEIDER_ARETZ -->|"Kanzlei vertrat Hispano-Suiza nach Gründung der Bonner GmbH; genauer Mandatsbeginn ungeklärt (S. 110–111, 113); keine bestätigte Schmiergeldzahlung"| N_ORG_CH_HISPANO_SUIZA_1950S
    N_PER_DE_OTTO_LENZ -->|"Namenspartner der Sozietät, die Hispano-Suiza vertrat (S. 110 ff.)"| N_ORG_DE_LENZ_SCHNEIDER_ARETZ
    N_ORG_DE_BMI -->|"BMI war direkter Vertragspartner beim früheren BGS-Geschäft (BT V/4527, S. 24; Minderheitsvotum S. 115; DDS Bd. 19 Nr. 89); nicht HS-30-Vertrag"| N_ORG_CH_HISPANO_SUIZA_1950S
    N_PER_DE_RUDOLF_RUSCHEWEYH -->|"Dienstliche Erklärung Osters vom 03.09.1953 bezeichnet Ruscheweyh als Vermittler; finanzielle Beteiligung bestritten (S. 24)"| N_ORG_DE_BMI
    N_ORG_DE_BRH_1959_1966["Bundesrechnungshof (HS-30-Prüfung)"]
    N_ORG_DE_BRH_1959_1966 -->|"Rechnungshof verlangte Akten der Becker-Kommission im Juli 1959, wiederholte Bitte 25.06.1962 (S. 93 ff.)"| N_ORG_DE_BMVTDG_HS30_1956_1964
    N_ORG_DE_BMVTDG_HS30_1956_1964 -->|"Aktenfreigabe 24.02.1964; über vorherige Behinderung stritten Mehrheit und Minderheit (S. 93 ff.)"| N_ORG_DE_BRH_1959_1966
    N_ORG_US_EMBASSY_BERN_1955["US-Botschaft in der Schweiz (1955)"]
    N_PER_US_WIGHT_OCTOGON["Wight (US-Staatsangehöriger, Octogon-Ermittlungen)"]
    N_ORG_US_EMBASSY_BERN_1955 -->|"Zwei bereits erfolgte US-Demarchen zugunsten Wights in Aufenthaltsfragen laut Petitpierre (29.10.1955); keine bestätigte Geheimdienstrolle"| N_PER_US_WIGHT_OCTOGON
    N_ORG_CH_EPD_1954_1955["Eidgenössisches Politisches Departement (1954–1955)"]
    N_ORG_CH_BUNDESRAT_1953_1955["Schweizerischer Bundesrat (1953–1955)"]
    N_ORG_CH_EPD_1954_1955 -->|"Empfahl, beim liechtensteinischen Staat Auflösung des Octogon Trusts zu verlangen; kein Beschluss zu diesem Mitbericht dokumentiert"| N_ORG_CH_BUNDESRAT_1953_1955
    N_ORG_CH_BUNDESRAT_1953_1955 -->|"Exportgesuch am 18.09.1953 wegen Octogon-Berichten vorerst zurückgestellt (EPD-Antrag 06.03.1954)"| N_ORG_CH_HISPANO_SUIZA_1950S
    N_PER_DE_FRIEDRICH_HOLZAPFEL -->|"Intervention zur Wiedererwägung des BGS-Exportgesuchs laut EPD-Antrag 06.03.1954; nicht identisch mit HS-30-Vergabe"| N_ORG_CH_EPD_1954_1955
    N_ORG_CH_EPD_1954_1955 -->|"Empfahl Genehmigung des BGS-Geschäfts über rund 2,9 Mio. CHF nach deutschen Garantien; Octogon-Ermittlungen noch laufend"| N_ORG_CH_BUNDESRAT_1953_1955
    N_ORG_CH_EJPD_1955["Eidgenössisches Justiz- und Polizeidepartement (1955)"]
    N_ORG_CH_EJPD_1955 -->|"Antrag vom 18.10.1955 zu Octogon und fremdenpolizeilichen Maßnahmen, im Mitbericht vom 29.10.1955 referiert; Hauptakte selbst nicht eingesehen"| N_ORG_CH_BUNDESRAT_1953_1955
    N_ORG_DE_WIG_MANNHEIM_1953["Westdeutsche Industriegesellschaft (WIG, Mannheim, 1953)"]
    N_ORG_US_CIA -->|"CIA-Memo vom 02.11.1965 enthält ältere ZIPPER-Studie, Anlage III Nr. 82 zur WIG; Berichterstattung laut Textindex; Bild- und Originalabgleich offen, kein Beweis von CIA-Kontrolle"| N_ORG_DE_WIG_MANNHEIM_1953
    N_ORG_CH_HISPANO_SUIZA_1950S -->|"Gründung der WIG Mannheim im April 1953 durch Hispano-Suiza laut CIA-Studie Nr. 78; Registerbeleg ausstehend"| N_ORG_DE_WIG_MANNHEIM_1953
    N_ORG_LI_OCTOGON_TRUST -->|"CIA-Studie Nr. 78 und 82 bezeichnet WIG als wirtschaftliche Nachfolgerin Octogons; Rechtsnachfolge und Vermögensübertragung nicht belegt"| N_ORG_DE_WIG_MANNHEIM_1953
    N_PER_NL_ALBERT_WINSEMIUS["Albert Winsemius (1910–1996)"]
    N_ORG_NL_ECONOMIC_AFFAIRS_1950S["Niederländisches Wirtschaftsministerium (frühe 1950er)"]
    N_PER_NL_ALBERT_WINSEMIUS -->|"Generaldirektor für Industrialisierung vor Wechsel in die Rüstungsindustrie 1953, laut biografischer Forschung"| N_ORG_NL_ECONOMIC_AFFAIRS_1950S
    N_PER_NL_ALBERT_WINSEMIUS -->|"Wechsel zu Hispano-Suiza in Genf 1953 laut biografischer Forschung; 1958 Firmenvertreter in Bonn im Ausschussbericht"| N_ORG_CH_HISPANO_SUIZA_1950S
    N_PER_NL_ALBERT_WINSEMIUS -->|"Interimistischer Hispano-Vertreter in Bonn; Schreiben vom 29.07.1958 zu vertraglichen Tauglichkeitskriterien (V/4527 S. 65)"| N_ORG_DE_BMVTDG_HS30_1956_1964
    N_ORG_UN_EPTA_1960["UN Expanded Programme of Technical Assistance (1960)"]
    N_ORG_UN_EPTA_1960 -->|"UN-Technikhilfe vermittelte Winsemius 1960 nach Singapur, laut Außenministerium 2018"| N_PER_NL_ALBERT_WINSEMIUS
    N_ORG_SG_GOVERNMENT_1960_1984["Regierung Singapurs (1960–1984)"]
    N_PER_NL_ALBERT_WINSEMIUS -->|"Wirtschaftspolitische Beratung 1960 bis 1984; berichtete politische Empfehlungen gesondert bewerten"| N_ORG_SG_GOVERNMENT_1960_1984
    N_PER_NL_JD_VAN_OENEN["J. D. van Oenen (Bank of America, 1960er)"]
    N_PER_NL_ALBERT_WINSEMIUS -->|"Kontakt und Zusammenarbeit bei Konzept des asiatischen Offshore-Dollarmarkts 1968; offizieller Rückblick 2021 und finanzhistorische Forschung"| N_PER_NL_JD_VAN_OENEN
    N_ORG_US_BOFA_SINGAPORE_1960S["Bank of America (Singapur, 1960er)"]
    N_PER_NL_JD_VAN_OENEN -->|"Führende Tätigkeit bei Bank of America in den 1960er Jahren; genauer Beschäftigungsbeginn nicht belegt"| N_ORG_US_BOFA_SINGAPORE_1960S
    N_PER_SG_GOH_KENG_SWEE["Goh Keng Swee"]
    N_PER_NL_JD_VAN_OENEN -->|"Vorschlag für asiatischen Dollarmarkt 1968 laut Rede Lee Kuan Yews vom 14.12.1977, S. 3"| N_PER_SG_GOH_KENG_SWEE
    N_ORG_US_BOFA_SINGAPORE_1960S -->|"Laut Schenk 2020 und Interview Greene 1994 Sterling-Überziehungsgeschäft 1967 zugunsten Bank und Regierung; Betrag und Originalbelege offen"| N_ORG_SG_GOVERNMENT_1960_1984
    N_ORG_SG_MAS_1971["Monetary Authority of Singapore (ab 1971)"]
    N_ORG_SG_MAS_1971 -->|"Zusammenarbeit mit Finanzministerium zur Förderung von ACUs nach Gründung der MAS; ermäßigter Offshore-Steuersatz laut Rückblick 2021"| N_ORG_SG_GOVERNMENT_1960_1984
    N_ORG_DE_DRESDNER_BANK_BERLIN_1982["Dresdner Bank Berlin AG (ab 1982; bis 1989 Bank für Handel und Industrie AG)"]
    N_ORG_DE_SCHEURMANN_BANK_KG["Otto Scheurmann Bank-KG (West-Berlin)"]
    N_ORG_DE_DRESDNER_BANK_BERLIN_1982 -->|"Laut KoKo-Ergänzungsbericht seit 1982 vollständige Tochter; keine Kenntnis der Mutter von Einzelgeschäften daraus"| N_ORG_DE_SCHEURMANN_BANK_KG
    N_PER_CH_MAX_MOSER_BANKIER["Max Moser (Bankier, KoKo-Komplex)"]
    N_ORG_LI_MONDESSA_1980["Anstalt Mondessa (Liechtenstein, 1980–1991)"]
    N_PER_CH_MAX_MOSER_BANKIER -->|"Empfahl die Gründung der Anstalt; Gründung am 14.04.1980, genaues Empfehlungsdatum offen (Ausschussbericht S. 27); keine Eigentümerstellung daraus"| N_ORG_LI_MONDESSA_1980
    N_ORG_LI_MONDESSA_1980 -->|"Kontenverbindung seit 1980 durch Ausschussbericht und Vollmachtsbestätigungen dokumentiert; Kontoinhaber Mondessa"| N_ORG_DE_SCHEURMANN_BANK_KG
    N_ORG_CH_BHE_ZUERICH["Bank für Handel und Effekten (BHE, Zürich)"]
    N_ORG_LI_MONDESSA_1980 -->|"Ausschuss referiert Eröffnung eines Züricher Kontos am 18.01.1985; kein individueller Zahlungsnachweis"| N_ORG_CH_BHE_ZUERICH
    N_ORG_BS_BHE_OVERSEAS_1987["BHE (Overseas) Limited (Nassau, 1987)"]
    N_ORG_LI_MONDESSA_1980 -->|"Konteneröffnung in Nassau am 03.12.1987 laut Dokument 36 im Ausschussbericht"| N_ORG_BS_BHE_OVERSEAS_1987
    N_ORG_BS_BHE_OVERSEAS_1987 -->|"Treuhandvertrag 03.12.1987: Auftrag zur Anlage für Mondessas Rechnung; keine Aussage über konkrete Anlageausführung"| N_ORG_LI_MONDESSA_1980
    N_ORG_DE_SCHEURMANN_BANK_KG -->|"Korrespondenzbankbeziehung zur Abwicklung von KoKo-Transaktionen über Mondessa (S. 27)"| N_ORG_CH_BHE_ZUERICH
    N_PER_DE_SCHALCK_GOLODKOWSKI["Alexander Schalck-Golodkowski"]
    N_PER_DE_SCHALCK_GOLODKOWSKI -->|"Kontovollmachten laut Ausschuss und referenzierten Bankunterlagen; keine wirtschaftliche Eigentümerstellung daraus"| N_ORG_LI_MONDESSA_1980
    N_PER_CH_MAX_MOSER_BANKIER -->|"Verwaltete laut Ausschussbericht die Mondessa-Konten (S. 27)"| N_ORG_LI_MONDESSA_1980
    N_ORG_DDR_KOKO["Bereich Kommerzielle Koordinierung (KoKo, DDR)"]
    N_ORG_DE_SCHEURMANN_BANK_KG -->|"Staatsanwaltschaft: ca. 85 Mio. DM über Mondessa 1982–1989 abgehoben und an KoKo-Kuriere übergeben; endgültige Verwendung ungeklärt (S. 32)"| N_ORG_DDR_KOKO
    N_PER_DE_HANS_JUERGEN_LABORN["Hans-Jürgen Laborn (Bankier, KoKo-Komplex)"]
    N_PER_DE_HANS_JUERGEN_LABORN -->|"Leiter der Bank und persönlich haftender Gesellschafter; Kontoverwaltung ab Ende 1982 laut Ausschussbericht"| N_ORG_DE_SCHEURMANN_BANK_KG
    N_ORG_DE_LG_BERLIN_1998["Landgericht Berlin (Wirtschaftsstrafkammer, 1998)"]
    N_ORG_DE_LG_BERLIN_1998 -->|"Rechtskräftige Geldstrafe vom 03.03.1998 wegen Verstoßes gegen Verordnung Nr. 500 laut BT 13/10900"| N_PER_CH_MAX_MOSER_BANKIER
    N_ORG_DE_LG_BERLIN_1998 -->|"Rechtskräftige Geldstrafe vom 03.03.1998 wegen Verstoßes gegen Verordnung Nr. 500; kein Untreueschuldspruch aus diesem Befund"| N_PER_DE_HANS_JUERGEN_LABORN
    N_ORG_DE_LFV_BERLIN_1988["Landesamt für Verfassungsschutz Berlin (1988)"]
    N_ORG_DE_BND -->|"BND-Selbstbericht: 1988 Amtshilfe mit Erkenntnissen zu Schalck; kein Tatbezug zu Barschel"| N_ORG_DE_LFV_BERLIN_1988
    N_ORG_DE_BUNDESKANZLERAMT -->|"BND-Selbstbericht: Freigabe quellenbereinigter Aktenübergabe an Berliner Generalstaatsanwalt 15.12.1989"| N_ORG_DE_BND
    N_ORG_DE_BND -->|"BND-Selbstbericht: quellenbereinigte Unterlagen am 15.12.1989 übergeben"| N_ORG_DE_GENSTA_BERLIN
    N_PER_DE_LUTZ_STAVENHAGEN["Lutz Stavenhagen (Staatsminister beim Bundeskanzler, 1990)"]
    N_PER_DE_LUTZ_STAVENHAGEN -->|"BND-Selbstbericht: autorisierte Befragung Schalcks im Januar 1990; keine Straffreiheitszusage daraus"| N_ORG_DE_BND
    N_ORG_DE_BND -->|"BND-Selbstbericht: Befragungen ab 22.01.1990; schrittweise Kontaktbegrenzung ab Oktober 1990, letzter persönlicher Kontakt 20.02.1991"| N_PER_DE_SCHALCK_GOLODKOWSKI
    N_PER_DE_KARL_OTTO_POEHL["Karl Otto Pöhl (Bundesbankpräsident, 1990)"]
    N_ORG_DE_BND -->|"BND-Selbstbericht nennt Schreiben 30/31C-0120/90 zur DDR-Verschuldung vom 09.03.1990"| N_PER_DE_KARL_OTTO_POEHL
    N_PER_DE_WOLFGANG_SCHAEUBLE_1990["Wolfgang Schäuble (Bundesinnenminister, 1990)"]
    N_PER_DE_SCHALCK_GOLODKOWSKI -->|"BND-Selbstbericht nennt direkten Bericht über KoKo-Finanzsituation vom 15.06.1990"| N_PER_DE_WOLFGANG_SCHAEUBLE_1990
    N_ORG_DE_TREUHANDANSTALT_1990["Treuhandanstalt (1990)"]
    N_ORG_DE_BND -->|"BND-Selbstbericht nennt Informationsgespräche mit Treuhandvertretern; genaue Termine und Inhalte nicht angegeben"| N_ORG_DE_TREUHANDANSTALT_1990
    N_ORG_DE_BND -->|"BND-Selbstbericht nennt Informationsgespräche mit BKA; keine vollständige Weitergabe aller Erkenntnisse daraus"| N_ORG_DE_BKA
    N_PER_DE_SCHALCK_GOLODKOWSKI -->|"BND-Bericht und KoKo-Ausschuss bezeichnen ihn als Leiter des Bereichs; keine wirtschaftliche Eigentümerstellung daraus"| N_ORG_DDR_KOKO
    N_ORG_DE_DEUTSCHE_BANK_1989["Deutsche Bank (1987–1989)"]
    N_PER_DE_ALFRED_HERRHAUSEN -->|"Vorstandssprecher seit 1985, alleiniger Sprecher seit Mai 1988 bis November 1989."| N_ORG_DE_DEUTSCHE_BANK_1989
    N_ORG_INT_WELTBANK_1989["Weltbank (Schuldenpolitik 1989)"]
    N_PER_DE_ALFRED_HERRHAUSEN -->|"Weltbank-Memo 21.09.1989 dokumentiert Herrhausens schriftliche Bitte um Gespräch über koordinierte Entschuldung; tatsächliches Treffen daraus nicht nachgewiesen."| N_ORG_INT_WELTBANK_1989
    N_PER_DE_WALTER_SEIPP["Walter Seipp"]
    N_ORG_DE_COMMERZBANK_1989["Commerzbank (1989)"]
    N_PER_DE_WALTER_SEIPP -->|"Zeitgenössische taz/ap bezeichnet Seipp als Commerzbank-Chef."| N_ORG_DE_COMMERZBANK_1989
    N_PER_DE_WALTER_SEIPP -->|"taz/ap berichtet öffentliche Ablehnung des Herrhausen- und Brady-Plans durch Seipp am 26.09.1989; wirtschaftspolitischer Konflikt."| N_PER_DE_ALFRED_HERRHAUSEN
    N_ORG_DE_AUSWAERTIGES_AMT_1989["Auswärtiges Amt (1989)"]
    N_ORG_DE_AUSWAERTIGES_AMT_1989 -->|"AAPD Dok. 353 Fn. 11: Legationsrat Grüber fragte am 02.10.1989 nach polnischem KfW-Konzept; Archivsignatur Referat 214 Bd. 139874."| N_PER_DE_ALFRED_HERRHAUSEN
    N_PER_PL_KRZYSZTOF_SKUBISZEWSKI["Krzysztof Skubiszewski"]
    N_PER_DE_HANS_DIETRICH_GENSCHER["Hans-Dietrich Genscher"]
    N_PER_PL_KRZYSZTOF_SKUBISZEWSKI -->|"AAPD Dok. 353: polnischer Außenminister bat Genscher am 09.11.1989 um weitere Befassung mit Herrhausens Entschuldungsvorschlag."| N_PER_DE_HANS_DIETRICH_GENSCHER
    N_ORG_DE_BUNDESREGIERUNG_1992["Bundesregierung (deutsch-polnische Umschuldung 1992)"]
    N_ORG_PL_REGIERUNG_1992["Polnische Regierung (Umschuldung 1992)"]
    N_ORG_DE_BUNDESREGIERUNG_1992 -->|"BT-Drs. 12/8472: bilaterales Abkommen 1992 zur Umsetzung Pariser Club; 9,1 Mrd. DM Forderungen, 4,55 Mrd. DM Erlass; bereits erfolgte Entschädigung der bundesverbürgten Forderungen amtlich berichtet."| N_ORG_PL_REGIERUNG_1992
    N_ORG_INT_EBRD["Europäische Bank für Wiederaufbau und Entwicklung (EBRD)"]
    N_ORG_PL_WBK_1991["Wielkopolski Bank Kredytowy (1991)"]
    N_ORG_INT_EBRD -->|"EBRD berichtet erste Kreditlinie an WBK im Mai 1991 für lokale kleinere Unternehmen; erstes genehmigtes Projekt 50 Mio. USD."| N_ORG_PL_WBK_1991
    N_PER_DE_HILMAR_KOPPER["Hilmar Kopper"]
    N_PER_DE_HILMAR_KOPPER -->|"Kopper unterstützte Morgan-Grenfell-Übernahme 1989 und wurde nach Herrhausens Tod zum Vorstandssprecher gewählt."| N_ORG_DE_DEUTSCHE_BANK_1989
    N_ORG_DE_AUSWAERTIGES_AMT_1986["Auswärtiges Amt (Schuldenpolitik 1986)"]
    N_ORG_DE_AUSWAERTIGES_AMT_1986 -->|"AAPD Dok. 367: Staatssekretär Ruhfus erläuterte am 28.02.1986 die ablehnende Regierungsposition zum Zinsausgleichsfonds; AA kritisierte Verlagerung des Zinsausfallrisikos."| N_PER_DE_ALFRED_HERRHAUSEN
    N_ORG_INT_IBRD_1994["Weltbank / IBRD (Polen 1994)"]
    N_ORG_PL_REGIERUNG_1994["Polnische Regierung (Londoner Club 1994)"]
    N_ORG_INT_IBRD_1994 -->|"ICR 15671: 170 Mio. USD neuer Kredit und 230 Mio. USD freigegebene Kreditmittel; insgesamt bis 02.12.1994 ausgezahlt."| N_ORG_PL_REGIERUNG_1994
    N_ORG_INT_IMF_1994["Internationaler Währungsfonds (Polen 1994)"]
    N_ORG_INT_IMF_1994 -->|"IWF-Beschluss 26.10.1994: 148,3 Mio. SZR Aufstockung und 135 Mio. SZR Freigabe; Weltbank-Abschlussbericht bestätigt Kofinanzierung in gleicher Höhe wie IBRD."| N_ORG_PL_REGIERUNG_1994
    N_ORG_PL_NBP_1994["Narodowy Bank Polski (1994)"]
    N_ORG_PL_NBP_1994 -->|"ICR Abs. 47: polnische Zentralbank stellte Zwischenfinanzierung bereit, bis Weltbankmittel ausgezahlt werden konnten."| N_ORG_PL_REGIERUNG_1994
    N_ORG_PL_LONDON_CLUB_1994["Londoner Club: private Gläubiger Polens (1994)"]
    N_ORG_PL_REGIERUNG_1994 -->|"DDSR-Abkommen 1994, ca. 14,43 Mrd. USD Forderungen; Rückkäufe und Anleiheumtausch, teilweise US-Treasury-Besicherung; individuelle Gläubigerbeträge offen."| N_ORG_PL_LONDON_CLUB_1994
    N_ORG_INT_IBRD_1994 -->|"ICR Abs. 21: genehmigte Obergrenze der Ausnahme von Negativverpfändungsklauseln am 16.12.1994 auf 623,8 Mio. USD erhöht; endgültige Sicherheiten 623,4 Mio. USD; kein zusätzlicher Kredit."| N_ORG_PL_REGIERUNG_1994
    N_ORG_GB_BARCLAYS_1993["Barclays Bank (Polen-Verhandlungen 1993)"]
    N_ORG_GB_BARCLAYS_1993 -->|"Quaisser S. 20: Barclays leitete den Lenkungsausschuss bis zur Übernahme durch Dresdner 1993; exakter Monat zwischen Sekundärquellen abweichend."| N_ORG_PL_LONDON_CLUB_1994
    N_ORG_DE_DRESDNER_BANK_1993["Dresdner Bank (Polen-Verhandlungen 1993–1994)"]
    N_ORG_DE_DRESDNER_BANK_1993 -->|"Zeitgenössisches Gutachten und UPI belegen Leitung der Polen-Verhandlungen durch Dresdner nach Übernahme 1993; im September 1994 gemeinsame Leitung mit Lloyds berichtet."| N_ORG_PL_LONDON_CLUB_1994
    N_ORG_GB_LLOYDS_BANK_1994["Lloyds Bank (Polen-Verhandlungen 1994)"]
    N_ORG_GB_LLOYDS_BANK_1994 -->|"Los Angeles Times 15.09.1994 berichtet gemeinsamen Vorsitz mit Dresdner Bank."| N_ORG_PL_LONDON_CLUB_1994
    N_PER_DE_ERNST_MORITZ_LIPP["Ernst-Moritz Lipp"]
    N_PER_DE_ERNST_MORITZ_LIPP -->|"UPI 11.03.1994 bezeichnet Lipp als Sonderbeauftragten der Dresdner Bank für Polen."| N_ORG_DE_DRESDNER_BANK_1993
    N_PER_DE_ERNST_MORITZ_LIPP -->|"UPI 11.03.1994 nennt Lipp als Vorsitzenden der Polen-Arbeitsgruppe; LA Times 15.09.1994 als Verhandlungsführer."| N_ORG_PL_LONDON_CLUB_1994
    N_ORG_US_GOVERNMENT_1989["US-Regierung (SEED Act 1989)"]
    N_ORG_PL_REGIERUNG_1989["Polnische Regierung (Entschuldungsinitiative 1989)"]
    N_ORG_US_GOVERNMENT_1989 -->|"SEED Act 28.11.1989 §101(b)(2): konditionaler Auftrag zur Unterstützung öffentlicher Umschuldung und beschleunigter Verhandlungen mit privaten Gläubigern nach der Schuldenpolitik vom 10.03.1989; kein Auszahlungsbeleg."| N_ORG_PL_REGIERUNG_1989
    N_ORG_PL_MINFIN_1989["Polnisches Finanzministerium (FOZZ-Aufsicht)"]
    N_ORG_PL_FOZZ_SUPERVISORY_BOARD["FOZZ-Aufsichtsrat (1989–1990)"]
    N_ORG_PL_MINFIN_1989 -->|"Art. 7 Abs. 1: Finanzminister ernennt und entlässt Vorsitz und Mitglieder des Aufsichtsrats."| N_ORG_PL_FOZZ_SUPERVISORY_BOARD
    N_ORG_PL_FOZZ_1989["Fundusz Obsługi Zadłużenia Zagranicznego (FOZZ)"]
    N_ORG_PL_MINFIN_1989 -->|"Art. 7 Abs. 2: Finanzminister ernennt und entlässt den Generaldirektor nach Stellungnahme des Aufsichtsrats."| N_ORG_PL_FOZZ_1989
    N_ORG_PL_FOZZ_SUPERVISORY_BOARD -->|"Art. 8: gesetzliche Genehmigungs- und Kontrollbefugnisse; NIK-Rückschau berichtet verweigerte Bilanzgenehmigung im Juli 1990."| N_ORG_PL_FOZZ_1989
    N_ORG_PL_BANK_HANDLOWY_1989["Bank Handlowy w Warszawie (Kredit 1975; FOZZ 1989–1991)"]
    N_ORG_PL_NBP_1989["Narodowy Bank Polski (FOZZ, 1989)"]
    N_ORG_PL_BANK_HANDLOWY_1989 -->|"Art. 3 Nr. 3 nennt Zloty-Einlagen des Bank Handlowy bei NBP als Grundlage der Fondseinnahmen; keine einzelne Einzahlung nachgewiesen."| N_ORG_PL_NBP_1989
    N_ORG_PL_BANK_HANDLOWY_1989 -->|"Art. 3 Nr. 3 und Art. 14 Abs. 3: gesetzliche Einnahme- und Abrechnungsbeziehung; AAN-Akte 1455 verzeichnet Schuldendienstübernahme und Sitzung 06.11.1990."| N_ORG_PL_FOZZ_1989
    N_ORG_PL_NIK_1991["Najwyższa Izba Kontroli (NIK, FOZZ-Kontrolle 1991)"]
    N_ORG_PL_NIK_1991 -->|"NIK-Rückschau dokumentiert Prüfung 28.01.–25.06.1991 mit Steuerkontrolle, erhebliche Buchführungs- und Aufsichtsmängel; Originalbericht offen."| N_ORG_PL_FOZZ_1989
    N_ORG_PL_WARSAW_PROSECUTOR_1991["Warschauer Staatsanwaltschaft (1991)"]
    N_ORG_PL_NIK_1991 -->|"NIK-Rückschau S.133: Anatol Lawina meldete am 08.07.1991 festgestellte Unregelmäßigkeiten."| N_ORG_PL_WARSAW_PROSECUTOR_1991
    N_PER_PL_MICHAL_FALZMANN["Michał Falzmann"]
    N_PER_PL_MICHAL_FALZMANN -->|"NIK-Rückschau: Prüfer im FOZZ-Komplex seit März 1991, zeitweiliger Abzug am 15.07.1991."| N_ORG_PL_NIK_1991
    N_PER_PL_WALERIAN_PANKO["Walerian Pańko"]
    N_PER_PL_WALERIAN_PANKO -->|"NIK-Präsident 1991 laut institutioneller Rückschau, gestorben 07.10.1991."| N_ORG_PL_NIK_1991
    N_ORG_PL_BANK_HANDLOWY_1989 -->|"NIK-Rückschau S.133: Beschwerden aus Bankmanagement führten zu vorübergehendem Abzug Falzmanns; kein Beleg eines Gewaltauftrags."| N_ORG_PL_NIK_1991
    N_PER_PL_GRZEGORZ_ZEMEK["Grzegorz Żemek"]
    N_PER_PL_GRZEGORZ_ZEMEK -->|"WSI-Bericht 2007, S.192, bezeichnet Żemek als Generaldirektor des Fonds; Bezug auf historische Tätigkeit."| N_ORG_PL_FOZZ_1989
    N_ORG_PL_WSI_VERIFICATION_COMMISSION_2007["WSI-Überprüfungskommission (Bericht 2007)"]
    N_ORG_PL_WSI_VERIFICATION_COMMISSION_2007 -->|"WSI-Kommission publizierte 2007 Zuschreibung einer Mitarbeit DIK und nennt IPN-Akten; Originale nicht geprüft, K 51/07 beanstandet Publikationsverfahrensgarantien. Kante bezeichnet Berichtsaussage, keine unabhängig bewiesene Steuerung."| N_PER_PL_GRZEGORZ_ZEMEK
    N_ORG_PL_DE_COOPERATION_FOUNDATION_1990["Stiftung für deutsch-polnische Zusammenarbeit (Kreditkontext 1990)"]
    N_ORG_PL_FOZZ_1989 -->|"AAN-Findbuch 1543 verzeichnet FOZZ-Beteiligung an Stiftungstätigkeit und Korrespondenz zu Jumbo-Krediten 1990; keine Akteneinsicht, kein konkreter Geldfluss behauptet."| N_ORG_PL_DE_COOPERATION_FOUNDATION_1990
    N_ORG_PL_MINFIN_2015["Polnisches Finanzministerium (FOZZ-Liquidation 2015)"]
    N_ORG_PL_FOZZ_LIQUIDATION_2014["FOZZ in Liquidation (Abschluss 2014)"]
    N_ORG_PL_MINFIN_2015 -->|"Finanzministerium meldet Genehmigung der Abschlussbilanz am 05.01.2015 nach Liquidationsende 31.12.2014; 32.746.905,95 PLN an Staatshaushalt überwiesen, Restforderungen offen."| N_ORG_PL_FOZZ_LIQUIDATION_2014
    N_ORG_DE_KFW_1975_1991["Kreditanstalt für Wiederaufbau (historisch)"]
    N_ORG_DE_KFW_1975_1991 -->|"Finanzkreditabkommen 09.10.1975 Art. 1–3 ermöglicht Bank Handlowy KfW-Kredit von 1 Mrd. DM, drei geplante Tranchen, 2,5 % Zins; keine einzelnen Auszahlungsbelege."| N_ORG_PL_BANK_HANDLOWY_1989
    N_ORG_PL_REGIERUNG_1975["Regierung der Volksrepublik Polen (Finanzkredit 1975)"]
    N_ORG_PL_REGIERUNG_1975 -->|"Art. 4 des Kreditabkommens: polnische Regierung garantiert Zahlung und Transfer der Bank-Handlowy-Verbindlichkeiten."| N_ORG_DE_KFW_1975_1991
    N_ORG_PL_REGIERUNG_1989 -->|"Regierungsabkommen 07.11.1990 und BT-Drs. 12/1514: rund 569 Mio. DM künftiger Zahlungsverpflichtungen in Zloty-Verpflichtungen zugunsten der Stiftung umgewandelt; keine konkrete Auszahlung nachgewiesen."| N_ORG_PL_DE_COOPERATION_FOUNDATION_1990
    N_ORG_PL_WARSAW_REGIONAL_COURT_FOZZ["Warschauer Bezirksgericht (FOZZ, VIII K 37/98)"]
    N_ORG_PL_WARSAW_REGIONAL_COURT_FOZZ -->|"EGMR Rn. 23–30 referiert erstinstanzliche Verurteilungen wegen Veruntreuung, Diebstahls und Pflichtverletzungen zulasten FOZZ am 29.03.2005; spätere Entscheidungen gesondert."| N_ORG_PL_FOZZ_1989
    N_ORG_INT_ECHR_FOZZ["Europäischer Gerichtshof für Menschenrechte (FOZZ 2018–2021)"]
    N_ORG_INT_ECHR_FOZZ -->|"EGMR 12.04.2018: Verletzung Art. 6 Abs. 1 wegen rechtswidriger Richterzuweisung, keine Verletzung bezüglich Unparteilichkeit und gesetzgeberischer Verjährungsverlängerung; kein Freispruch."| N_ORG_PL_WARSAW_REGIONAL_COURT_FOZZ
    N_ORG_PL_SUPREME_COURT_FOZZ["Oberstes Gericht Polens (FOZZ, II KO 47/18)"]
    N_DOC_INT_ECHR_FOZZ_2018["EGMR-Urteil Chim und Przywieczerski 2018"]
    N_ORG_PL_SUPREME_COURT_FOZZ -->|"II KO 47/18 vom 26.02.2019: Wiederaufnahmebegehren Przywieczerskis abgelehnt; Gericht sah keinen Einfluss des Besetzungsfehlers auf das materielle Ergebnis."| N_DOC_INT_ECHR_FOZZ_2018
    N_ORG_INT_COE_CM_FOZZ_2019["Ministerkomitee des Europarats (FOZZ 2019)"]
    N_ORG_INT_COE_CM_FOZZ_2019 -->|"CM/ResDH(2019)160 beendet am 10.07.2019 die Vollstreckungsüberwachung nach Art. 46 EMRK; keine erneute Prüfung aller FOZZ-Finanzgeschäfte."| N_DOC_INT_ECHR_FOZZ_2018
    N_ORG_INT_ECHR_FOZZ -->|"EGMR 45153/19, 31.08.2021: weitere Beschwerde zur verweigerten Wiederaufnahme unzulässig; keine erneute materielle Schuldprüfung."| N_ORG_PL_SUPREME_COURT_FOZZ
    N_ORG_US_FRBNY_1994["Federal Reserve Bank of New York (Polen-DDSR 1994/95)"]
    N_ORG_PL_REGIERUNG_1994 -->|"Weltbank ICR 15671 Abs. 21: US-Treasury-Anleihen als Sicherheiten bei der Federal Reserve Bank of New York hinterlegt; keine eigene Kreditgewährung der FRBNY daraus."| N_ORG_US_FRBNY_1994
    N_ORG_GB_BOE_1994["Bank of England (Polen-DDSR 1994/95)"]
    N_ORG_PL_REGIERUNG_1994 -->|"Weltbank ICR 15671 Abs. 21: Rückkauf-/Zinsmittel und neu ausgegebene Anleihen bei Bank of England im Escrow hinterlegt; vorgesehener Freigabetag 24.02.1995; keine Eigenfinanzierung oder Einflussnahme über diese Abwicklungsrolle hinaus belegt."| N_ORG_GB_BOE_1994
    N_ORG_US_USAID["United States Agency for International Development (USAID)"]
    N_ORG_UK_GDI["Global Disinformation Index (GDI)"]
    N_ORG_US_USAID -->|"USAID bat nach Treffen um ein Konzept für zehn priorisierte Länder; kein Auftrag nachgewiesen"| N_ORG_UK_GDI
    N_ORG_UK_GDI -->|"GDI schlug Medienrisikobewertungen und wirtschaftliche bzw. algorithmische Interventionen vor; Umsetzung offen"| N_ORG_US_USAID
    N_ORG_US_GEC["Global Engagement Center (GEC)"]
    N_ORG_INT_GDI_NETWORK["Global Disinformation Index (GDI – organisationsübergreifende Marke)"]
    N_ORG_US_GEC -->|"US-Außenministerium bestätigte 100.000 USD Unterzuwendung 2021 über einen Mittler; derselbe Award wie REL-US-GDI-FUND-013, juristischer Empfänger offen."| N_ORG_INT_GDI_NETWORK
    N_ORG_US_NED["National Endowment for Democracy (NED)"]
    N_ORG_US_NED -->|"NED bestätigt Förderung und Beendigung Anfang 2023; zusammenfassende Aussage, keine weitere Zahlung neben REL-US-GDI-FUND-018/019 an US-Rechtsträger."| N_ORG_INT_GDI_NETWORK
    N_ORG_UK_FCDO["Foreign, Commonwealth & Development Office (FCDO)"]
    N_ORG_UK_FCDO -->|"FCDO nannte 1.999.026 GBP 2019–2022 sowie weitere 600.797 GBP im damaligen Haushaltsjahr; genauer juristischer Empfänger in Antwort nicht benannt."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_GDI_NETWORK -->|"Ministerium bestätigte Berichte und informelle Kontakte; genauer Vertragspartner in Antwort nicht benannt."| N_ORG_UK_FCDO
    N_ORG_US_INTERNEWS["Internews Network"]
    N_ORG_US_USAID -->|"Ukraine Media Program: 75 Mio. USD Gesamtfördervolumen laut Audit, Award 72012118CA00001"| N_ORG_US_INTERNEWS
    N_ORG_US_USAID_OIG["USAID Office of Inspector General"]
    N_ORG_US_USAID_OIG -->|"Finanzprüfung 2018–2022: keine beanstandeten Kosten; erheblicher Kontrollmangel hinsichtlich potenziellen Interessenkonflikts"| N_ORG_US_INTERNEWS
    N_ORG_US_USAID -->|"E-Mail-Austausch über YouTube Trusted Flagger; Internews äußerte Vorbehalte; keine Annahme aller Vorschläge nachgewiesen"| N_ORG_US_INTERNEWS
    N_ORG_US_META["Meta Platforms"]
    N_ORG_US_USAID -->|"Interne Unterlagen diskutieren Eskalations- und Kooperationskanäle sowie rechtliche Abgrenzung; Wirkung offen"| N_ORG_US_META
    N_ORG_US_ODNI["Office of the Director of National Intelligence (ODNI)"]
    N_ORG_US_ODNI -->|"Person mit ODNI-Signatur vermittelt USAID-Kontakt zu GDI; Mandat und Finanzierung offen"| N_ORG_US_USAID
    N_ORG_US_ODNI -->|"Person mit ODNI-Signatur empfiehlt GDI gegenüber USAID und vermittelt Gespräch; kein nachgewiesener Nachrichtendienstauftrag"| N_ORG_UK_GDI
    N_ORG_US_USAID -->|"USAID verschiebt weitere Befassung mit GDI-Konzept auf Zeit nach Summit for Democracy; GDI stimmt am 18.02. zu"| N_ORG_UK_GDI
    N_ORG_US_ED_TEXAS["U.S. District Court for the Eastern District of Texas"]
    N_ORG_US_ED_TEXAS -->|"Gericht bestätigte am 08.04.2026 Vergleich mit Verpflichtungen zum Schutz verfassungsrechtlich geschützter Äußerungen; Geltung bis 31.01.2036"| N_ORG_US_STATE_DEPARTMENT
    N_ORG_US_DAILY_WIRE["The Daily Wire, LLC"]
    N_ORG_US_DAILY_WIRE -->|"Medienkläger im Verfahren 6:23-cv-00609-JDK; gerichtlich bestätigter Vergleich statt abschließendem Sachurteil"| N_ORG_US_STATE_DEPARTMENT
    N_ORG_US_FDRLST_MEDIA["FDRLST Media, LLC (The Federalist)"]
    N_ORG_US_FDRLST_MEDIA -->|"Medienkläger im Verfahren 6:23-cv-00609-JDK; gerichtlich bestätigter Vergleich statt abschließendem Sachurteil"| N_ORG_US_STATE_DEPARTMENT
    N_ORG_US_MEDIA_LITERACY_NOW["Media Literacy Now"]
    N_ORG_US_STATE_DEPARTMENT -->|"Vergleich §12(e) bezeichnet bestimmte Schulungsmaterialien als vom State Department finanziert und von Media Literacy Now durchgeführt; Betrag und Fördervertrag offen"| N_ORG_US_MEDIA_LITERACY_NOW
    N_ORG_US_EMBASSY_BERLIN_PAS["US-Botschaft Berlin, Public Affairs Section"]
    N_PRG_DE_US_MEDIALOGUES["Medialogues (2021/22)"]
    N_ORG_US_EMBASSY_BERLIN_PAS -->|"Laut Projektseite unterstützt Public Affairs Section der US-Botschaft Berlin das Medienbildungsprojekt 2021/22"| N_PRG_DE_US_MEDIALOGUES
    N_ORG_US_MEDIA_LITERACY_NOW -->|"Laut Projektseite Finanzadministration (fiscal agent); konkrete Auszahlungen offen"| N_PRG_DE_US_MEDIALOGUES
    N_ORG_US_MEDIA_EDUCATION_LAB["Media Education Lab (USA)"]
    N_ORG_US_MEDIA_EDUCATION_LAB -->|"Laut Projektseite US-Kooperationspartner des Medienbildungsprojekts"| N_PRG_DE_US_MEDIALOGUES
    N_ORG_DE_JMU_MEET["Universität Würzburg – Media Education & Educational Technology Lab (MEET)"]
    N_ORG_DE_JMU_MEET -->|"Laut Projektseite deutscher Kooperationspartner des Medienbildungsprojekts 2021/22; keine Feststellung eines Rechtsverstoßes"| N_PRG_DE_US_MEDIALOGUES
    N_ORG_US_ATLANTIC_COUNCIL_DFRLAB["Atlantic Council – Digital Forensic Research Lab (DFRLab)"]
    N_ORG_US_GEC -->|"Gemeinsame Veranstaltung U.S.-Paris Tech Challenge am 30.09.2021"| N_ORG_US_ATLANTIC_COUNCIL_DFRLAB
    N_ORG_US_ATLANTIC_COUNCIL_DFRLAB -->|"GDI als Finalist des gemeinsam mit GEC veranstalteten Tech Challenge; Förderentscheidung separat belegt"| N_ORG_UK_GDI
    N_ORG_US_FORD_FOUNDATION["Ford Foundation (aktuelle Förderakten)"]
    N_ORG_US_DISINFORMATION_INDEX_INC["Disinformation Index Inc."]
    N_ORG_US_FORD_FOUNDATION -->|"Form 990-PF 2024 nennt 400.000 USD ausgezahlte Zuwendung für US-Arbeit zu KI-Informationsintegrität und Werbemarkttransparenz"| N_ORG_US_DISINFORMATION_INDEX_INC
    N_ORG_US_UT_AUSTIN_GDIL["Global Disinformation Lab (University of Texas at Austin)"]
    N_ORG_UK_GDI -->|"GDI-US-Medienmarktstudie Dezember 2022 nennt Durchführung durch GDIL-Forschungsteam und GDI-Training; Finanzierung offen"| N_ORG_US_UT_AUSTIN_GDIL
    N_ORG_US_DDC_2026["U.S. District Court for the District of Columbia (2026)"]
    N_ORG_US_DDC_2026 -->|"Memorandum Opinion 14.07.2026: wahrscheinlich verfassungswidrige meinungsbezogene Visa-/Aufenthaltspolitik; vorläufiger Rechtsschutz, keine endgültige Sachentscheidung"| N_ORG_US_STATE_DEPARTMENT
    N_ORG_US_CITR["Coalition for Independent Technology Research (CITR)"]
    N_ORG_US_CITR -->|"Gerichtsverfahren 1:26-cv-00815-JEB gegen Visa-/Aufenthaltspolitik; vorläufige Aussetzung laut ECF 53/54"| N_ORG_US_STATE_DEPARTMENT
    N_ORG_US_PARK_ADVISORS["Park Capital Investment Group LLC (Park Advisors)"]
    N_ORG_US_GEC -->|"Award SGECPD18CA0024: 2.997.345 USD im OIG-Bericht 2020; später 6.338.345 USD laut Q4/2021-Bericht im Ausschussbericht. Derselbe Award, keine Addition."| N_ORG_US_PARK_ADVISORS
    N_ORG_US_ATLANTIC_COUNCIL["Atlantic Council"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 150.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_US_ATLANTIC_COUNCIL
    N_ORG_INT_BABEL_STREET["Babel Street"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 250.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_INT_BABEL_STREET
    N_ORG_INT_DROG_ADTAC["DROG ADTAC"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 250.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_INT_DROG_ADTAC
    N_ORG_US_NEWSGUARD["NewsGuard"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 50.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_US_NEWSGUARD
    N_PRG_INT_TREND_MICRO_CHECK["Trend Micro Check"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 175.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_PRG_INT_TREND_MICRO_CHECK
    N_ORG_INT_CYABRA["Cyabra"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 75.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_INT_CYABRA
    N_ORG_INT_AIFLUENCE["AIfluence"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 83.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_INT_AIFLUENCE
    N_ORG_INT_SEA_MONSTER["Sea Monster"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 80.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_INT_SEA_MONSTER
    N_ORG_INT_CONGO_CHECK["Congo Check"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 83.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_INT_CONGO_CHECK
    N_PRG_INT_INVID_WEVERIFY["InVid/WeVerify"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 100.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_PRG_INT_INVID_WEVERIFY
    N_ORG_INT_INSTITUTE_STRATEGIC_DIALOGUE["Institute for Strategic Dialogue (ISD)"]
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 50.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung."| N_ORG_INT_INSTITUTE_STRATEGIC_DIALOGUE
    N_ORG_US_PARK_ADVISORS -->|"Unterzuwendung 100.000 USD laut Ausschussbericht S. 15; Empfängerbezeichnung und Betrag, nicht eigenständig verifizierte Auszahlung oder Wirkung; derselbe Paris-Award wie REL-US-USAID-FILES-003."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_GDI_NETWORK -->|"Ausschussbericht S. 24 führt britische GDI-Rechtsträger auf; keine Eigentums- oder Weisungsbeziehung daraus."| N_ORG_UK_GDI
    N_ORG_INT_GDI_NETWORK -->|"Ausschussbericht S. 24 führt US-amerikanische GDI-Rechtsträger auf; keine Eigentums- oder Weisungsbeziehung daraus."| N_ORG_US_DISINFORMATION_INDEX_INC
    N_ORG_DE_GDI_GUG["GDI Global Disinformation Index gUG (haftungsbeschränkt)"]
    N_ORG_INT_GDI_NETWORK -->|"Ausschussbericht S. 24 führt deutsche GDI-Rechtsträger auf; keine Eigentums- oder Weisungsbeziehung daraus."| N_ORG_DE_GDI_GUG
    N_ORG_US_AN_FOUNDATION["AN Foundation (historischer US-GDI-Rechtsträger)"]
    N_ORG_INT_GDI_NETWORK -->|"Ausschussbericht S. 24 nennt AN Foundation als früheren US-GDI-Rechtsträger."| N_ORG_US_AN_FOUNDATION
    N_ORG_US_NED -->|"NED-Tabelle: 230.000 USD plus 315.750 USD Cost Extension, Grant 2020-10474; beendet 17.02.2023."| N_ORG_US_AN_FOUNDATION
    N_ORG_US_NED -->|"NED-Tabelle: 211.173 USD ausgezahlt, Grant 2022-1181; vorgesehen 1.022.931 USD; beendet 17.02.2023."| N_ORG_US_DISINFORMATION_INDEX_INC
    N_ORG_US_LUMINATE_FOUNDATION["Luminate Foundation, Inc."]
    N_ORG_US_LUMINATE_FOUNDATION -->|"Form 990-PF 2021 nennt zwei Auszahlungen von 10.000 und 200.000 USD für Kernwachstum."| N_ORG_UK_GDI
    N_ORG_US_LUMINATE_FOUNDATION -->|"Form 990-PF 2022 nennt 200.000 USD für Arbeit gegen Finanzierung und Reichweite von Desinformationssites."| N_ORG_UK_GDI
    N_ORG_INT_RESET_TECH["Reset.tech"]
    N_ORG_INT_RESET_TECH -->|"GDI-Antrag 2022 nennt 75.000 USD für deutsche Wahlaktivitäten; keine eigenständigen Zahlungsbelege oder genaue Empfängeridentität."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_CRAIG_NEWMARK_PHILANTHROPIES["Craig Newmark Philanthropies"]
    N_ORG_INT_CRAIG_NEWMARK_PHILANTHROPIES -->|"GDI-Antrag 2022 nennt 250.000 USD für US-bezogene Arbeit; keine eigenständigen Zahlungsbelege oder genaue Empfängeridentität."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_BECKER_CHARITABLE_TRUST["Becker Charitable Trust"]
    N_ORG_INT_BECKER_CHARITABLE_TRUST -->|"GDI-Antrag 2022 nennt 175.000 USD für Bankrolling Bigotry; keine eigenständigen Zahlungsbelege oder genaue Empfängeridentität."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_OPEN_SOCIETY_FOUNDATIONS["Open Society Foundations"]
    N_ORG_INT_OPEN_SOCIETY_FOUNDATIONS -->|"GDI-Antrag 2022 nennt 150.000 USD für allgemeine Förderung; keine eigenständigen Zahlungsbelege oder genaue Empfängeridentität."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_BOHEMIAN_FOUNDATION["Bohemian Foundation"]
    N_ORG_INT_BOHEMIAN_FOUNDATION -->|"GDI-Antrag 2022 nennt 150.000 USD für US-Wahlaktivitäten; keine eigenständigen Zahlungsbelege oder genaue Empfängeridentität."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_FOUNDATION_FOR_FREEDOM["Foundation for Freedom (Bezeichnung im GDI-Antrag)"]
    N_ORG_INT_FOUNDATION_FOR_FREEDOM -->|"GDI-Antrag 2022 nennt 20.000 USD für politische Beteiligung junger Menschen; keine eigenständigen Zahlungsbelege oder genaue Empfängeridentität."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_ARGOSY_FOUNDATION["Argosy Foundation"]
    N_ORG_INT_ARGOSY_FOUNDATION -->|"GDI-Antrag 2022 nennt 75.000 USD für Policy-Arbeit; keine eigenständigen Zahlungsbelege oder genaue Empfängeridentität."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_RESET_TECH -->|"Reset-Policybook berichtet gemeinsame Werberecherche anlässlich der Bundestagswahl 2021."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_SUMOFUS["SumOfUs (2021)"]
    N_ORG_INT_SUMOFUS -->|"SumOfUs-Mitarbeiter berichtet gemeinsame Recherche zu Werbeschaltungen und Aufforderungen zum Werbeentzug; keine konkrete Werbesperre verifiziert."| N_ORG_INT_GDI_NETWORK
    N_ORG_INT_SUMOFUS -->|"SumOfUs-Mitarbeiter berichtet gemeinsame Werberecherche 2021 und Ansprache von Unternehmen."| N_ORG_INT_RESET_TECH
    N_ORG_EU_EUROPEAN_COMMISSION["Europäische Kommission"]
    N_ORG_EU_EUROPEAN_COMMISSION -->|"CORDIS: Grant 101070190, 385.275 EUR Netto-EU-Beitrag für GDI gUG; keine unabhängig verifizierte Gesamtauszahlung."| N_ORG_DE_GDI_GUG
    N_PRG_EU_AI4TRUST["AI4TRUST (Horizon Europe, Grant 101070190)"]
    N_ORG_DE_GDI_GUG -->|"Teilnahme am EU-Forschungsprojekt; D2.1 dokumentiert GDI-Deutschland-Ansatz zur Markierung für manuelle Prüfung."| N_PRG_EU_AI4TRUST
    N_ORG_US_AD_FONTES_MEDIA["Ad Fontes Media"]
    N_ORG_US_AD_FONTES_MEDIA -->|"Medialogues-Abschlussbericht: Vorstellung des Media Bias Chart am 19.10.2021; keine Gleichsetzung mit GDI."| N_PRG_DE_US_MEDIALOGUES
    N_ORG_US_USAID -->|"Interne E-Mail vom 26.09.2022 kritisiert Konzept als unklar und aktuell nicht bedarfsgerecht; alternative Fähigkeit nicht identifiziert, endgültige Ablehnung nicht belegt."| N_ORG_INT_GDI_NETWORK
    N_ORG_US_USAID_IRC["USAID Information Resilience Council"]
    N_ORG_US_USAID -->|"Interne Koordinationsstruktur ab September 2022, vier Arbeitsgruppen laut Memo; darunter Außenkontakte zu Technikunternehmen und Projektpartnern."| N_ORG_US_USAID_IRC
    N_ORG_US_DEXIS["Dexis (Implementierungspartner EXPLORE Europe)"]
    N_ORG_US_USAID -->|"Datenblatt nennt Dexis als Implementierer der MRI im Rahmen von EXPLORE Europe, Award 7200AA22F00003, 2,6 Mio. USD Aktivitätsbetrag; nicht vollständige Auszahlung."| N_ORG_US_DEXIS
    N_PRG_MD_USAID_MRI["Moldova Resilience Initiative (MRI)"]
    N_ORG_US_DEXIS -->|"Implementierungspartner laut Datenblatt April 2022–Mai 2023; keine GDI-Beteiligung daraus."| N_PRG_MD_USAID_MRI
    N_ORG_US_USAID -->|"IG-Bericht Q4/2023: 11 Mio. USD Finanzierung FY2023, 15,9 Mio. USD Gesamtbudget zum Quartalsende; keine zusätzliche Addition des früheren Aktivitätsbetrags."| N_PRG_MD_USAID_MRI
    N_ORG_US_MSI["Management Systems International (MSI)"]
    N_ORG_US_MSI -->|"MSI bezeichnet sich als Implementierungspartner in Ausschreibung für Social-Media-Videos; konkrete Auftragsvergabe und Wirkung offen."| N_PRG_MD_USAID_MRI
    N_PER_HIST_JOSEF_GOLDENBERG["Josef Goldenberg (historischer Fleischgroßhandel)"]
    N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN["Gemeinschaftskonten Goldenberg bei Scheurmann (1968–1975)"]
    N_PER_HIST_JOSEF_GOLDENBERG -->|"Gemeinsame historische Kontoinhaberschaft laut Bankauskunft 04.10.1994 (S.23); unterschiedliche Verfügungsregeln"| N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN
    N_PER_HIST_SIMON_GOLDENBERG["Simon Goldenberg (historische Industrievertretungen)"]
    N_PER_HIST_SIMON_GOLDENBERG -->|"Gemeinsame historische Kontoinhaberschaft laut Bankauskunft 04.10.1994 (S.23)"| N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN
    N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN -->|"Gemeinschaftskonten und Depot laut Bankauskunft vom 04.10.1994 (S.23)"| N_ORG_DE_SCHEURMANN_BANK_KG
    N_PER_DE_SCHALCK_GOLODKOWSKI -->|"Vollmacht über zwei Gemeinschaftskonten laut Bankauskunft 1994; Widerspruch zu Aussage 03.12.1993; genaue Vollmachtsdauer nicht nachgewiesen"| N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN
    N_ORG_DE_MOKSEL_AG_HISTORIC["A. Moksel AG (historischer Agrarhandel)"]
    N_ORG_DE_MOKSEL_AG_HISTORIC -->|"Gutschrift 200.000 DM (S.24, Dok.31); Grundgeschäft und genaues Datum ungeklärt"| N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN
    N_ORG_DE_MAERZ_GRUPPE_HISTORIC["März-Gruppe (historischer Agrarhandel)"]
    N_ORG_DE_MAERZ_GRUPPE_HISTORIC -->|"Gutgeschriebene Schecks des Fleischunternehmens März (S.24); Einzelbeträge und Zweck nicht aus diesem Befund ableitbar"| N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN
    N_ORG_DDR_TRANSINTER["Transinter GmbH (DDR)"]
    N_ORG_DDR_SIMON_INDUSTRIEVERTRETUNGEN_1976["Simon Industrievertretungen GmbH (1976)"]
    N_ORG_DDR_TRANSINTER -->|"Beteiligung 66,67 % bei Geschäftsübernahme 1976 (S.23)"| N_ORG_DDR_SIMON_INDUSTRIEVERTRETUNGEN_1976
    N_ORG_DDR_TEXTILVERTRETUNGEN["Textilvertretungen GmbH (DDR)"]
    N_ORG_DDR_TEXTILVERTRETUNGEN -->|"Beteiligung 33,3 % bei Geschäftsübernahme 1976 (S.23)"| N_ORG_DDR_SIMON_INDUSTRIEVERTRETUNGEN_1976
    N_ORG_CH_INTRAC_LUGANO["Intrac S.A. (Lugano, historisch)"]
    N_ORG_CH_INTRAC_LUGANO -->|"Historische Kontenverbindung eröffnet 11.12.1975, aufgelöst April 1979 (S.26); strittige Betragsangabe weggelassen"| N_ORG_DE_SCHEURMANN_BANK_KG
    N_PER_DE_JOSEF_MAERZ_HISTORIC["Josef März (Rosenheimer Fleischwarenhandel)"]
    N_PER_DE_FRANZ_JOSEF_STRAUSS_1983["Franz Josef Strauß (bayerischer Ministerpräsident, 1983)"]
    N_PER_DE_JOSEF_MAERZ_HISTORIC -->|"Vermittelte Kreditkontakt zu Schalck nach Regierungswechsel Herbst 1982; Initiative ungeklärt (S.35)"| N_PER_DE_FRANZ_JOSEF_STRAUSS_1983
    N_PER_DE_JOSEF_MAERZ_HISTORIC -->|"Vermittelte Kontakt zu Strauß; direkter Kontakt der beiden im Frühjahr 1983 (S.35)"| N_PER_DE_SCHALCK_GOLODKOWSKI
    N_ORG_HIST_BAYERISCHE_LANDESBANK_INTERNATIONAL["Bayerische Landesbank International S.A. (1983)"]
    N_PRG_DE_DDR_KREDITKONSORTIUM_1983["Bankenkonsortium DDR-Milliardenkredit 1983"]
    N_ORG_HIST_BAYERISCHE_LANDESBANK_INTERNATIONAL -->|"Konsortialführer beider Kreditverträge von je 500 Mio. DM (S.34)"| N_PRG_DE_DDR_KREDITKONSORTIUM_1983
    N_ORG_DDR_DEUTSCHE_AUSSENHANDELSBANK_1983["Deutsche Außenhandelsbank der DDR (1983)"]
    N_PRG_DE_DDR_KREDITKONSORTIUM_1983 -->|"Zwei Verträge je 500 Mio. DM vom 30.06. und 07.07.1983, Laufzeit fünf Jahre; keine private Provision festgestellt (S.34–35)"| N_ORG_DDR_DEUTSCHE_AUSSENHANDELSBANK_1983
    N_ORG_DE_BUNDESREGIERUNG_1983["Bundesregierung (1983)"]
    N_ORG_DE_BUNDESREGIERUNG_1983 -->|"Bundesgarantie für beteiligte Banken; DDR-Anspruch auf Transitpauschale als Sicherheit bei Nichtrückzahlung (S.35)"| N_PRG_DE_DDR_KREDITKONSORTIUM_1983
    N_ORG_DE_MOKSEL_AG_HISTORIC -->|"Agrarhandelsprovisionen kamen Transinter zugute, laut referiertem bayerischen Ausschuss (S.36); kein Einzelbetrag"| N_ORG_DDR_TRANSINTER
    N_ORG_CH_ALLMEAT_AG_HISTORIC["Allmeat AG (Speicher, 1988)"]
    N_ORG_DE_MOKSEL_AG_HISTORIC -->|"100 % Gesellschafterin laut historischem Ausschussbefund S.29; genaues Datum nicht gesondert angegeben"| N_ORG_CH_ALLMEAT_AG_HISTORIC
    N_ORG_NL_IMOG_BEHEER_HISTORIC["Imog Beheer B.V. (Rotterdam, historisch)"]
    N_ORG_CH_ALLMEAT_AG_HISTORIC -->|"16,5 % Beteiligung am 10.06.1988 (S.29,36)"| N_ORG_NL_IMOG_BEHEER_HISTORIC
    N_ORG_DDR_DEUTSCHE_HANDELSBANK_HISTORIC["Deutsche Handelsbank AG (DDR, historisch)"]
    N_ORG_DE_MOKSEL_AG_HISTORIC -->|"Rücküberweisung Februar 1990: 5 Mio. DM und 512.000 DM Zinsen laut AG Regierungskriminalität (S.426–427)"| N_ORG_DDR_DEUTSCHE_HANDELSBANK_HISTORIC
    N_ORG_DE_BAY_LANDTAG["Bayerischer Landtag"]
    N_ORG_DE_BAY_FINANZMINISTERIUM_1994["Bayerisches Staatsministerium der Finanzen (1994)"]
    N_ORG_DE_BAY_LANDTAG -->|"Einstimmiger Beschluss 12/16712: Bericht nach Abschluss der Steuersache Moksel/Sylvia; Durchführung offen (PlPr S.8970,8983)"| N_ORG_DE_BAY_FINANZMINISTERIUM_1994
    N_ORG_DE_AKE_1998["AKE (behördenübergreifende Vermögensermittlungen, 1998)"]
    N_ORG_DE_AKE_1998 -->|"Laut BvS-Bericht zunächst kein weiterer Bedarf der gemeinsamen Vermögensermittlungen; keine staatsanwaltliche Einstellung daraus (S.140)"| N_ORG_DE_MOKSEL_AG_HISTORIC
    N_PER_DE_GUENTER_MITTAG_HISTORIC["Günter Mittag (ZK-Sekretär für Wirtschaft)"]
    N_PER_DE_GUENTER_MITTAG_HISTORIC -->|"Schecknachweisbuch: Sonderentscheidung des ZK-Wirtschaftssekretärs zur Verwendung von Mitteln eines Goldenberg-Kontos für Vergoldungsanlage (S.24); kein genaues Datum"| N_PRG_DE_GOLDENBERG_SCHEURMANN_KONTEN
    N_ORG_DE_BUNDESREGIERUNG_2003["Bundesregierung (2003)"]
    N_ORG_DE_HU_PMO_KOMMISSION_2004["Gemeinsame deutsch-ungarische Vermögenskommission (2004–2006)"]
    N_ORG_DE_BUNDESREGIERUNG_2003 -->|"Gemeinsame Kommission auf Regierungsvereinbarung vom 19.11.2003; Arbeit 24.02.2004–28.02.2006 (S.29–31)"| N_ORG_DE_HU_PMO_KOMMISSION_2004
    N_ORG_HU_REGIERUNG_2003["Ungarische Regierung (2003–2006)"]
    N_ORG_HU_REGIERUNG_2003 -->|"Ungarische Regierungsseite an bilateraler Vereinbarung vom 19.11.2003 beteiligt (S.29–31)"| N_ORG_DE_HU_PMO_KOMMISSION_2004
    N_ORG_DE_UKPV["Unabhängige Kommission zur Überprüfung des Vermögens der Parteien und Massenorganisationen der DDR (UKPV)"]
    N_ORG_DE_UKPV -->|"UKPV wirkte auf deutscher Seite an Kommission mit (S.29–31)"| N_ORG_DE_HU_PMO_KOMMISSION_2004
    N_ORG_HU_MNB_HISTORIC["Ungarische Nationalbank (MNB, historisch)"]
    N_ORG_HU_MNB_GRUPPE19["Gruppe 19 der Ungarischen Nationalbank"]
    N_ORG_HU_MNB_HISTORIC -->|"Organisatorisch in der MNB angesiedelte Einheit bis Ende der 1980er laut deutschen Ermittlungsbefunden 2005 (S.30)"| N_ORG_HU_MNB_GRUPPE19
    N_ORG_HU_FINANZMINISTERIUM_HISTORIC["Ungarisches Finanzministerium (historisch)"]
    N_ORG_HU_FINANZMINISTERIUM_HISTORIC -->|"Laut UKPV: Weisungen bestimmter Personen des Finanzministeriums; nicht unabhängig durch ungarische Originalakten bestätigt (S.30)"| N_ORG_HU_MNB_GRUPPE19
    N_ORG_HU_ZK_STAATSPARTEI_HISTORIC["ZK der ungarischen kommunistischen Staatspartei (historisch)"]
    N_ORG_HU_ZK_STAATSPARTEI_HISTORIC -->|"Laut UKPV: Weisungen bestimmter Personen aus dem ZK; keine Einzeltransaktion daraus (S.30)"| N_ORG_HU_MNB_GRUPPE19
    N_ORG_HU_REGIERUNG_2003 -->|"Deutscher UKPV-Bericht: ungarische politische Entscheidung Ende 2005, Gruppe 19 und Embargogeschäfte aus Mandat auszunehmen; deutscher Widerspruch (S.30–31)"| N_ORG_DE_HU_PMO_KOMMISSION_2004
    N_ORG_HU_EY_BUDAPEST_1999["Ernst & Young Budapest (1999–2000)"]
    N_ORG_HU_FINANZMINISTERIUM_HISTORIC -->|"Prüfvertrag über PK-Unterlagen am 14.10.1999 (S.28)"| N_ORG_HU_EY_BUDAPEST_1999
    N_ORG_HU_MNB_HISTORIC -->|"Prüfvertrag über PK-Unterlagen und Auskunft am 06.04.2000 (S.28)"| N_ORG_HU_EY_BUDAPEST_1999
    N_ORG_HU_MKB_2000["Ungarische Außenhandelsbank MKB (2000)"]
    N_ORG_HU_MKB_2000 -->|"Prüfvertrag am 04.07.2000 nach Intervention bayerischer Finanzminister (S.28)"| N_ORG_HU_EY_BUDAPEST_1999
    N_ORG_DE_BAYERISCHE_LANDESBANK_HISTORIC["Bayerische Landesbank (Mitte der 1990er/2000)"]
    N_ORG_DE_BAYERISCHE_LANDESBANK_HISTORIC -->|"MKB laut UKPV seit Mitte der 1990er Tochter der Bayerischen Landesbank; Stand des Prüfvertrags 2000, keine heutige Eigentumsbehauptung (S.28)"| N_ORG_HU_MKB_2000
    N_ORG_LI_REGIERUNG_2003["Regierung Liechtensteins (2003)"]
    N_ORG_LI_FIU_2003["Financial Intelligence Unit Liechtenstein (2003)"]
    N_ORG_LI_REGIERUNG_2003 -->|"Förmlicher Beschluss 09.09.2003, FIU mit detaillierter Bankenprüfung und Rückführungsrecherche beauftragt (S.31)"| N_ORG_LI_FIU_2003
    N_ORG_LU_CSSF_2002["Commission de Surveillance du Secteur Financier (CSSF, 2002)"]
    N_ORG_LU_CSSF_2002 -->|"Unterstützte Vermögensrecherche durch Bankenabfrage ab 2002 (S.32); historische Einzahlungen keine Rückführung"| N_ORG_DE_UKPV
    N_ORG_DE_BVS["Bundesanstalt für vereinigungsbedingte Sonderaufgaben (BvS)"]
    N_ORG_CH_JULIUS_BAER["Bank Julius Bär & Co. AG"]
    N_ORG_DE_BVS -->|"Klage 2014 wegen vertraglichem Erfüllungsanspruch; Bankidentität unabhängig durch amtlichen Bericht bestätigt"| N_ORG_CH_JULIUS_BAER
    N_ORG_CH_BGER["Schweizerisches Bundesgericht"]
    N_ORG_CH_BGER -->|"BGer 27.08.2020 bestätigte im Ergebnis das Zürcher Urteil durch Abweisung beider Beschwerden, soweit zulässig; keine strafrechtliche Verurteilung"| N_ORG_CH_JULIUS_BAER
    N_ORG_CH_CANTRADE_HISTORIC["Bank Cantrade AG (historisch)"]
    N_ORG_CH_JULIUS_BAER -->|"Bankmitteilung: Erwerb Cantrade 2005 über Ehinger & Armand von Ernst von UBS; historische Rechtsnachfolge im Verfahren"| N_ORG_CH_CANTRADE_HISTORIC
    N_ORG_CH_JULIUS_BAER -->|"Amtlich bestätigte Zahlung 2020: 137.008.000 EUR Hauptforderung/Zinsen plus 78.000 EUR Prozessentschädigung; 30.09.2020 Abrechnungsstichtag, genauer Zahlungstag offen; nicht zur CHF-Schätzung addieren"| N_ORG_DE_BVS
    N_ORG_DE_LAND_BERLIN["Land Berlin"]
    N_ORG_DE_BVS -->|"PMO-Auskehr 2021: 12.165.921,25 EUR laut Berliner Bericht; Herkunft nicht ausschließlich Julius Bär nachgewiesen"| N_ORG_DE_LAND_BERLIN
    N_ORG_DE_BVS -->|"Auskehr aus Abrechnung 2023: 555.736,09 EUR tatsächlich Berlin zugeflossen, laut Vorlage 2025; genauer Zahlungstag offen"| N_ORG_DE_LAND_BERLIN
    N_ORG_DE_BVS -->|"Auskehr aus Abrechnung 2024: 457.445,54 EUR laut Vorlage 08.01.2026 bereits eingegangen; genauer Zahlungstag offen"| N_ORG_DE_LAND_BERLIN
    N_ORG_DE_BMF["Bundesministerium der Finanzen"]
    N_ORG_DE_BMF -->|"Rechts- und Fachaufsicht über PMO-Treuhandverwaltung (Stand der Regierungsantwort vom 22.10.2025; Beginn hier nicht belegt)"| N_ORG_DE_BVS
    N_ORG_DE_FREISTAAT_SACHSEN["Freistaat Sachsen"]
    N_ORG_DE_FREISTAAT_SACHSEN -->|"Nach BvS-Klage Mai 2015 Rückzahlung 1,3 Mio. EUR plus ca. 516.500 EUR Verzugszinsen wegen nicht zweckentsprechender Mittelverwendung (Antwort 9)"| N_ORG_DE_BVS
    N_ORG_DDR_NOVUM_GMBH["Novum GmbH (DDR-Außenhandelsgesellschaft)"]
    N_ORG_DE_BVS -->|"Treuhandverwaltung des Vermögens und der Geschäftsanteile rechtskräftig nach BVerwG-Beschluss 14.10.2004"| N_ORG_DDR_NOVUM_GMBH
    N_ORG_DDR_NOVUM_GMBH -->|"Historische Kontenverbindung im Cantrade-Verfahren; Bankzuordnung durch institutionelle Quellen, keine privaten Identitäten"| N_ORG_CH_CANTRADE_HISTORIC
    N_ORG_AT_BANK_AUSTRIA["UniCredit Bank Austria AG"]
    N_ORG_CH_AKB_PRIVATBANK_ZUERICH["AKB Privatbank Zürich AG (vormals Bank Austria Schweiz)"]
    N_ORG_AT_BANK_AUSTRIA -->|"Öffentliche Emittentenoffenlegung 2012: Schadloshaltung für ehemalige Schweizer Tochter im BvS-Verfahren"| N_ORG_CH_AKB_PRIVATBANK_ZUERICH
    N_ORG_CH_BGER -->|"BGer 4A_258/2012 vom 08.04.2013: gesondertes Novum/Transcarbon-Verfahren; keine befreiende Erfüllung bei Missachtung Verfügungsbeschränkung; Bankidentität aus Offenlegung"| N_ORG_CH_AKB_PRIVATBANK_ZUERICH
    N_ORG_DE_BVS -->|"Klage im gesonderten Bank-Austria/AKB-Komplex; OGer-Urteil 20.03.2012, BGer 2013; Zahlungseingang nicht primäramtlich bestätigt"| N_ORG_CH_AKB_PRIVATBANK_ZUERICH
    N_ORG_DE_FREISTAAT_THUERINGEN["Freistaat Thüringen"]
    N_ORG_DE_BVS -->|"PMO-Auskehr 2021 nach Abrechnung zum 30.09.2020: 24.451.851,60 EUR, amtlich berichteter Mittelzufluss; keine Aussage über Einzelprojekterfolg"| N_ORG_DE_FREISTAAT_THUERINGEN
    N_ORG_DE_FLICK_1975["Flick-Konzern (1970er/1980er Jahre)"]
    N_ORG_DE_DEUTSCHE_BANK_1975["Deutsche Bank (Daimler-Benz-Aktiengeschäft 1975)"]
    N_ORG_DE_FLICK_1975 -->|"Verkauf der Daimler-Benz-Beteiligung 1975; Veräußerungsgewinn 1,935 Mrd. DM ist kein Steuerschaden (BVerfGE 67, 100, Sachverhalt A I 1)."| N_ORG_DE_DEUTSCHE_BANK_1975
    N_ORG_US_GRACE_1976["W. R. Grace (1976–1983)"]
    N_ORG_DE_FLICK_1975 -->|"Bescheinigtes Reinvestitionsvorhaben Grace ca. 780 Mio. DM; kein Nachweis einer US-Regierungsintervention."| N_ORG_US_GRACE_1976
    N_ORG_DE_GERLING_1981["Gerling-Konzern-Versicherungsbeteiligungs AG (1981)"]
    N_ORG_DE_FLICK_1975 -->|"Bescheinigtes Reinvestitionsvorhaben: 209 Mio. DM für mittelbare Mehrheitsbeteiligung Gerling (BVerfGE 67, 100)."| N_ORG_DE_GERLING_1981
    N_ORG_DE_BMWI_FLICK_1976["Bundeswirtschaftsministerium (Flick-Bescheinigungsverfahren)"]
    N_ORG_DE_BMWI_FLICK_1976 -->|"Bescheinigungen für Reinvestitionen insgesamt 1,449 Mrd. DM; Volumen ist nicht gleich tatsächlicher Steuervergünstigung; Grace-Bescheinigungen 1983 zurückgenommen."| N_ORG_DE_FLICK_1975
    N_ORG_DE_BVERFG -->|"Urteil 17.07.1984: unvollständige Aktenvorlage verletzte Rechte des Flick-Untersuchungsausschusses; keine strafrechtliche Bestechungsfeststellung."| N_ORG_DE_BMWI_FLICK_1976
    N_ORG_DE_SOVERDIA_HISTORIC["Soverdia (Steyler Mission, historisch)"]
    N_ORG_DE_FLICK_1975 -->|"BT-Drs. 14/9300 S.118: rund 10 Mio. DM an Mission; Rückflüsse speisten schwarze Flick-Kasse; keine vollständige Einzeltransaktionsrechnung."| N_ORG_DE_SOVERDIA_HISTORIC
    N_ORG_DE_SOVERDIA_HISTORIC -->|"Bericht S.118: Rückflüsse an Flick; allgemeines Modell 80 Prozent Rückzahlung, nicht als exakte Flick-Gesamtrechnung behandelt."| N_ORG_DE_FLICK_1975
    N_ORG_DE_STAATSBUERGERLICHE_VEREINIGUNG_1954["Staatsbürgerliche Vereinigung 1954 e. V."]
    N_ORG_DE_CDU_BUND_1972["CDU-Bundespartei (historisch)"]
    N_ORG_DE_STAATSBUERGERLICHE_VEREINIGUNG_1954 -->|"Ausschuss rekonstruiert SV-Weiterleitungen über ausländische Konten; nicht jeder Betrag nachgewiesen (S.115–118)."| N_ORG_DE_CDU_BUND_1972
    N_ORG_CH_SBG_ZUERICH_HISTORIC["Schweizerische Bankgesellschaft (historisch)"]
    N_ORG_DE_STAATSBUERGERLICHE_VEREINIGUNG_1954 -->|"SV-Gelder bei SBG laut Lüthje und Weyrauch; Wirtschaftsprüferin berichtet Parallelkonto (S.116,144). Einrichtung 1972 bzw. 1974 nicht ohne Kontoakten gleichsetzen; keine Flick-Einzelzahlung."| N_ORG_CH_SBG_ZUERICH_HISTORIC
    N_ORG_CH_SARASIN_1972["Bankhaus Sarasin (Basel, historisch)"]
    N_ORG_CH_SBG_ZUERICH_HISTORIC -->|"Lüthje und Weyrauch berichten Zwischenkonto Sarasin (S.116,144); Bank bestreitet 24.10.2001 entsprechende CDU- und Privatkonten bzw. wirtschaftliche Berechtigung (S.136). Drittmodell nicht belegt."| N_ORG_CH_SARASIN_1972
    N_ORG_LU_HAUCK_1972["Luxemburger Tochter des Bankhauses Hauck (historisch)"]
    N_ORG_CH_SARASIN_1972 -->|"Lüthje und Weyrauch berichten Sarasin-Hauck-Luxemburg-Transfer (S.116,144); Sarasin bestreitet einschlägige Kontobeziehungen (S.136, 24.10.2001). Keine Einzelbuchungen; Transfer bleibt plausibel."| N_ORG_LU_HAUCK_1972
    N_ORG_DE_HAUCK_1972["Bankhaus Georg Hauck & Sohn (Frankfurt, historisch)"]
    N_ORG_LU_HAUCK_1972 -->|"Berichtete Abhebung in Frankfurt (S.116,144); Sarasin-Gegenbeleg und nicht erhaltene Hauck-Kontounterlagen (S.136) begrenzen Nachweis der Zahlungskette; keine Bankstrafbarkeit behauptet."| N_ORG_DE_HAUCK_1972
    N_ORG_DE_SAL_OPPENHEIM_1972["Bankhaus Salomon Oppenheim & Cie. (Köln, historisch)"]
    N_ORG_DE_HAUCK_1972 -->|"Lüthje berichtet persönliche Bargeldübergabe und Einzahlung bei Salomon Oppenheim (S.116); keine Originalbuchungen, Vorstufen bestritten bzw. nicht belegt (S.136); kein Bank-zu-Bank-Transfer."| N_ORG_DE_SAL_OPPENHEIM_1972
    N_ORG_DE_SAL_OPPENHEIM_1972 -->|"Lüthje berichtet Einzahlung auf CDU-Konto bei Salomon Oppenheim (S.116); nicht durch Einzelbuchung belegt; behaupteter Gesamtweg durch Sarasin-Auskunft (S.136) eingeschränkt."| N_ORG_DE_CDU_BUND_1972
    N_PER_DE_UWE_LUETHJE["Uwe Lüthje"]
    N_ORG_LI_NORFOLK_1981["Norfolk-Stiftung (1981–1992)"]
    N_PER_DE_UWE_LUETHJE -->|"Laut übereinstimmenden Aussagen und Wirtschaftsprüferfeststellungen mit Weyrauch gegründet; Statut 15.12.1981 (S.146)."| N_ORG_LI_NORFOLK_1981
    N_PER_DE_HORST_WEYRAUCH["Horst Weyrauch"]
    N_PER_DE_HORST_WEYRAUCH -->|"Mit Lüthje gegründet laut Ausschuss und Wirtschaftsprüferfeststellungen (S.146)."| N_ORG_LI_NORFOLK_1981
    N_ORG_LI_NORFOLK_1981 -->|"Zwei Konten und Depot, DM-Konto 14.12.1981 eröffnet, 24.04.1992 geschlossen; Herkunft nicht aller Einzahlungen geklärt (S.146)."| N_ORG_CH_SBG_ZUERICH_HISTORIC
    N_ORG_LI_NORFOLK_1981 -->|"Laut übereinstimmenden Aussagen für CDU gegründet; bestrittene Siemens-Zuschreibungen und Kenntnisfragen separat (S.146–147)."| N_ORG_DE_CDU_BUND_1972
    N_ORG_DE_CDU_HESSEN_1983["CDU-Landesverband Hessen (historisches Sondervermögen)"]
    N_ORG_DE_CDU_HESSEN_1983 -->|"Gericht dokumentiert verdeckten Transfer von 20,8 Mio. DM in die Schweiz nach 1983er Beschluss; Herkunft nicht vollständig aufgeklärt, kein Flick-Zahlungsnachweis."| N_ORG_CH_SBG_ZUERICH_HISTORIC
    N_ORG_LI_ZAUNKOENIG_1993["Stiftung Zaunkönig (1993–2000)"]
    N_ORG_DE_CDU_HESSEN_1983 -->|"Gerichtlich dokumentierte Einbringung des Treuhandvermögens 1993 in Zaunkönig, Landesverband einziger Begünstigter; nicht Norfolk."| N_ORG_LI_ZAUNKOENIG_1993
    N_ORG_LI_ZAUNKOENIG_1993 -->|"BGH Rn.18: Stiftungsvermögen 1993 auf Konten derselben Schweizer Bank (im Urteil U.-Bank); historische SBG/UBS-Nachfolge, keine heutige Strafbarkeitsaussage."| N_ORG_CH_SBG_ZUERICH_HISTORIC
    N_PER_DE_ADOLF_KANTER["Adolf Kanter (IM Fichtel)"]
    N_PER_DE_ADOLF_KANTER -->|"Stellvertretender Leiter des Bonner Büros 1973/74–1981 laut BStU-Gutachten S.70."| N_ORG_DE_FLICK_1975
    N_ORG_DE_DDR_HVA["Hauptverwaltung Aufklärung des MfS (DDR)"]
    N_PER_DE_ADOLF_KANTER -->|"SIRA-TDB12 dokumentiert politische Flick-Berichte 1974–1977 (u.a. SE7705110); Texte fehlen; kein Nachweis der operativen Steuerung der Affäre."| N_ORG_DE_DDR_HVA
    N_ORG_DE_MFS["Ministerium für Staatssicherheit (MfS)"]
    N_ORG_DE_DDR_HVA -->|"Historische Auslandsspionageabteilung des MfS laut BStU-Gutachten; kein zusätzlicher unabhängiger Informationszufluss."| N_ORG_DE_MFS
    N_PER_DE_HORST_WEYRAUCH -->|"Treuhandvertrag 22.12.1983 und verdeckte Verwaltung des hessischen Parteivermögens; BGH Rn. 7–19, Namenszuordnung über Pressemitteilung; keine persönliche Bereicherung festgestellt."| N_ORG_DE_CDU_HESSEN_1983
    N_ORG_DE_PARTEIENFINANZIERUNG_KOMMISSION_1983["Kommission zur Neuordnung der Parteienfinanzierung (1982/83)"]
    N_PER_DE_HORST_WEYRAUCH -->|"BGH Rn. 9 nennt den Wirtschaftsprüfer W. als Mitglied der Kommission zur Vorbereitung der Reform 1983; Namenszuordnung über Pressemitteilung. Kenntnis hessischer Vorkonten laut Rn. 10 erst Dezember 1983; kein Nachweis gezielter Gesetzesmanipulation."| N_ORG_DE_PARTEIENFINANZIERUNG_KOMMISSION_1983
    N_ORG_DE_BVERFG -->|"BVerfGE 8, 51, 24.06.1958: Anerkennung der SV für allgemeine staatspolitische Zwecke gültig; steuerbegünstigte Parteispenden rückwirkend nichtig. Keine strafgerichtliche Feststellung gegen die SV."| N_ORG_DE_STAATSBUERGERLICHE_VEREINIGUNG_1954
    N_ORG_DE_FES_HISTORIC["Friedrich-Ebert-Stiftung (historisch)"]
    N_ORG_DE_FLICK_1975 -->|"BT-Drs.10/5079 Tz.75: 18.05.1976 1 Mio. DM; 1975–80 insgesamt 2,76 Mio. DM. Endverwendung nicht festgestellt; spanische Sondervoten und FES-Gegenaussage getrennt."| N_ORG_DE_FES_HISTORIC
    N_PER_DE_ALFRED_NAU["Alfred Nau"]
    N_PER_DE_ALFRED_NAU -->|"FES-Vorsitzender laut Tz.74–75 und 152; 1975–1978 dokumentierter Beobachtungszeitraum, keine vollständige Amtszeit."| N_ORG_DE_FES_HISTORIC
    N_PER_DE_ALFRED_NAU -->|"Bis Ende 1975 SPD-Schatzmeister; gleichzeitige FES-Rolle dokumentiert. Beginn der Amtszeit aus Fundstelle nicht bestimmbar, daher kein strukturiertes Intervall."| N_ORG_DE_SPD
    N_PER_DE_GUENTER_MAX_PAEFGEN["Günter Max Paefgen"]
    N_PER_DE_GUENTER_MAX_PAEFGEN -->|"Flick-Manager und Teilnehmer der Gespräche 1976/78 laut Ausschuss."| N_ORG_DE_FLICK_1975
    N_PER_DE_ERNST_WOLF_MOMMSEN["Ernst Wolf Mommsen"]
    N_PER_DE_ERNST_WOLF_MOMMSEN -->|"Vorsitz Gesprächskreis Wirtschaft und Politik; Schreiben an Nau 24.10.1975 zur Gesprächsvermittlung (Tz.74)."| N_ORG_DE_FES_HISTORIC
    N_PER_DE_GUENTER_GRUNWALD["Günter Grunwald"]
    N_PER_DE_GUENTER_GRUNWALD -->|"FES-Geschäftsführer; Vermittlung des Treffens am 28.06.1978 (Tz.152)."| N_ORG_DE_FES_HISTORIC
    N_PER_DE_HELMUT_SCHMIDT["Helmut Schmidt"]
    N_ORG_DE_FLICK_1975 -->|"Kanzlergespräch 13.04.1976, vermittelt über FES-Umfeld; Teilnehmer Flick/Paefgen, Naus Anwesenheit strittig, Gesprächsvermerke fehlen (Tz.74)."| N_PER_DE_HELMUT_SCHMIDT
    N_PER_DE_HANS_APEL["Hans Apel"]
    N_ORG_DE_FLICK_1975 -->|"Gespräch 17.06.1976 über FES-Repräsentanten vermittelt; Ausschuss erkennt Zusammenhang mit Spende aus Konzernsicht, keine nachgewiesene Entscheidungsbeeinflussung (Tz.78–80)."| N_PER_DE_HANS_APEL
    N_PER_DE_HANS_MATTHOEFER["Hans Matthöfer"]
    N_ORG_DE_FLICK_1975 -->|"Gespräch 28.06.1978 im Politischen Club der FES, vermittelt durch Nau/Grunwald; Grace und USF erörtert, positive Signale strittig (Tz.152)."| N_PER_DE_HANS_MATTHOEFER
    N_ORG_DE_FES_HISTORIC -->|"FES-Repräsentanten vermittelten Kanzler- und Finanzministerkontakte 1975–78; dokumentierter Zugang, nicht Nachweis käuflicher Entscheidung."| N_ORG_DE_FLICK_1975
    N_ORG_ES_FUNDACION_PABLO_IGLESIAS["Fundación Pablo Iglesias (historisch)"]
    N_ORG_DE_FES_HISTORIC -->|"Abgelehnte spanische Sondervoten S.1002–1006 berichten Kooperation und Förderung; keine sichere Herkunft aus Flick-Spende, kein nachgewiesener PSOE-Transfer."| N_ORG_ES_FUNDACION_PABLO_IGLESIAS
    N_ORG_ES_FUNDACION_LARGO_CABALLERO["Fundación Largo Caballero (historisch)"]
    N_ORG_DE_FES_HISTORIC -->|"Abgelehnte spanische Sondervoten S.1002–1006 berichten Kooperation und Förderung; keine sichere Herkunft aus Flick-Spende, kein nachgewiesener PSOE-Transfer."| N_ORG_ES_FUNDACION_LARGO_CABALLERO
    N_ORG_DE_BMZ -->|"Spanische Sondervoten S.1002–1006 nennen BMZ-finanzierte Auslandsarbeit politischer Stiftungen. Von Flick- und BND-Geldern getrennt; Einzelbescheide fehlen."| N_ORG_DE_FES_HISTORIC
    N_ORG_PT_PS["Partido Socialista (Portugal)"]
    N_ORG_DE_FES_HISTORIC -->|"FES bestätigt PS-Gründung 1973 in ihrer Akademie Bad Münstereifel. Keine Herkunftszuschreibung an BND oder Flick."| N_ORG_PT_PS
    N_ORG_DE_BND -->|"Hanning 27.02.2000: insgesamt ca.50 Mio. DM aus BND-Haushalt an Kanzleramt für damalige Auslandsparteienförderung; kein Beleg vollständiger Endverwendung. Zeitraum 1974–1982 laut einleitender Wiedergabe von Presseberichten in BT 14/9300 S.145, nicht durch Buchungen bestätigt."| N_ORG_DE_BUNDESKANZLERAMT
    N_ORG_DE_BUNDESKANZLERAMT -->|"Hanning nennt Übergabe an Parteienvertreter; Kohl/Lüthje bestätigen CDU-bezogene Aktion (BT 14/9300 S.145). Keine bestätigte Einzelhöhe oder Rückfluss in CDU-Parteivermögen. Zeitraum 1974–1982 laut Presseberichten in BT 14/9300 S.145; genaue Anfangsdatierung offen."| N_ORG_DE_CDU_BUND_1972
    N_ORG_DE_CDU_BUND_1972 -->|"Lüthje nennt Hauck-Luxemburg-Konto für CDU-Anteil der BND-Auslandsförderung; Kohl erinnert Luxemburger Konto, kennt Details nicht. Keine Originalbuchungen, keine Gleichsetzung mit SV/Norfolk."| N_ORG_LU_HAUCK_1972
    N_ORG_ES_CONGRESO_DIPUTADOS["Congreso de los Diputados (Spanien)"]
    N_ORG_ES_PSOE["Partido Socialista Obrero Español (PSOE)"]
    N_ORG_ES_CONGRESO_DIPUTADOS -->|"Plenarbeschluss 28.02.1985: keine Beweise für Flick-Geld an PSOE/González; Koffervorwurf verworfen; abgelehnte Sondervoten schildern Stiftungsförderung. Kein strafgerichtliches Urteil."| N_ORG_ES_PSOE
    N_ORG_DE_FLICK_1975 -->|"BT-Drs.10/5079 Tz.258–260: Brauchitsch berichtet wiederholte Bargeldübergaben 1979/80, darunter behauptete 130.000 DM 1979; Ausschuss sieht Einflussabsicht zugunsten SPD, Nau bestreitet/erinnert sich nicht. Endverwendung und Einzelbeträge ungeklärt; keine persönliche Bereicherung behauptet."| N_PER_DE_ALFRED_NAU
    N_PER_DE_FRIEDRICH_HALSTENBERG["Friedrich Halstenberg"]
    N_PER_DE_ALFRED_NAU -->|"Halstenberg erklärte 1984, Nau habe gesammelte Spenden ohne Spendernamen übergeben; 1980/81 laut im CDU/CSU-Sondervotum S.471–472 referierten Vermerken 6.274.550 bzw. 1.347.129,59 DM. Keine Buchungsbrücke zu Flick/BND; Einzelbeträge und Abrechnung offen."| N_PER_DE_FRIEDRICH_HALSTENBERG
    N_PER_DE_ALFRED_NAU -->|"SPD-Rechenschaft für das Rechnungsjahr 1982 (kein Zahlungsdatum) nennt abgeschlossene Nau-Sammelaktion rund 7,65 Mio. DM; bestätigt durch Bundestagspräsident 2000. Nicht zu Teilbeträgen addieren; Differenz 25.870,41 DM laut Vergleich mit referierter Summe ungeklärt; unbekannte ursprüngliche Spender. Fundstellenverzeichnis nur bibliografischer Verweis auf die nicht eingesehene Originalausgabe, kein Beleg für den Betrag."| N_ORG_DE_SPD
    N_PER_DE_FRIEDRICH_HALSTENBERG -->|"SPD-Schatzmeister 1978–1984 laut BT 14/9300 S.471; Vermerke zur Sammlung und Rechenschaft."| N_ORG_DE_SPD
    N_ORG_DE_COMMERZBANK_1976["Commerzbank AG (1976)"]
    N_ORG_DE_COMMERZBANK_1976 -->|"Sondervotum S.473 zitiert StA-Vermerk 16.05.1990: 1976 je 250.000 DM für FDP/SPD; FES-Zahlung enthalte SPD-Anteil. Unternehmensvermerk, keine selbst geprüfte Einzelbuchung oder Rückleitung."| N_ORG_DE_FES_HISTORIC
    N_ORG_DE_VOLKSWAGEN_1970ER["Volkswagen AG (1970er Jahre)"]
    N_ORG_DE_VOLKSWAGEN_1970ER -->|"Sondervotum S.473 referiert angekündigte Wahlspende 50.000 DM; Nau habe FES-Konto bei Bank für Gemeinwirtschaft benannt. Ankündigung und Verweis, kein verifizierter Zahlungsvollzug."| N_ORG_DE_FES_HISTORIC
    N_ORG_DE_EDEKA_ZENTRALE_1973["Edeka Zentrale AG (Hamburg, 1973)"]
    N_ORG_DE_EDEKA_ZENTRALE_1973 -->|"Sondervotum S.473 referiert Vermerk 05.01.1973 zur Weiterleitung einer 30.000-DM-Wahlspende über FES. Datum des Vermerks, Zeitpunkt der Zahlung nicht belegt; keine Originalbuchung."| N_ORG_DE_FES_HISTORIC
    N_ORG_IL_FRITZ_NAPHTALI_STIFTUNG["Fritz-Naphtali-Stiftung (historisch)"]
    N_ORG_DE_FES_HISTORIC -->|"BGE 115 Ib 68 E.3b, S.78–81: laut Ersuchen etwa 22 Mio. DM mutmaßlicher Transfers 1974–80 und fehlende Verwendungsnachweise; fast 24 Mio. DM behaupteter Parteispenden sind ein anderer Ermittlungsbetrag. Rechtshilfeverdacht, kein Tatbeweis. Sondervotum S.473–474 referiert Ermittlungsindizien. Keine bestätigte Rückleitung an SPD."| N_ORG_IL_FRITZ_NAPHTALI_STIFTUNG
    N_ORG_CH_INGEBA_BASEL["Internationale Genossenschaftsbank AG Basel (Ingeba)"]
    N_ORG_IL_FRITZ_NAPHTALI_STIFTUNG -->|"Zwei Konten der FNS bei Ingeba laut BGE 115 Ib 68 S.69–71; 1986 dokumentiert durch Rechtshilfeersuchen und Beschlagnahme; Kontoeröffnung nicht datiert. Keine strafgerichtliche Feststellung einer illegalen Endverwendung."| N_ORG_CH_INGEBA_BASEL
    N_ORG_DE_STAATSANWALTSCHAFT_BONN["Staatsanwaltschaft Bonn"]
    N_ORG_DE_STAATSANWALTSCHAFT_BONN -->|"Ermittlungsverfahren gegen zwei anonymisierte FES-Verantwortliche, nicht gegen die FES als Institution; spätestens 1986 dokumentiert in BGE 115 Ib 68 S.69–70; Sondervotum berichtet Einstellung, keine Verurteilung."| N_ORG_DE_FES_HISTORIC
    N_ORG_CH_BUNDESAMT_POLIZEIWESEN_1986["Bundesamt für Polizeiwesen (Schweiz, historisch)"]
    N_ORG_DE_STAATSANWALTSCHAFT_BONN -->|"Rechtshilfeersuchen vom 13.03.1986 über NRW-Justizminister zur Beschlagnahme von Unterlagen zweier FNS-Konten, Ergänzung am 13.08.1986, BGE 115 Ib 68 S.70."| N_ORG_CH_BUNDESAMT_POLIZEIWESEN_1986
    N_ORG_CH_STAATSANWALTSCHAFT_BASEL_STADT["Staatsanwaltschaft Basel-Stadt"]
    N_ORG_CH_STAATSANWALTSCHAFT_BASEL_STADT -->|"Beschlagnahme von Unterlagen zweier FNS-Konten am 13.08.1986, BGE 115 Ib 68 S.70–71; keine Verurteilung der Bank."| N_ORG_CH_INGEBA_BASEL
    N_ORG_CH_UEBERWEISUNGSBEHOERDE_BASEL_STADT["Überweisungsbehörde des Kantons Basel-Stadt (historisch)"]
    N_ORG_CH_UEBERWEISUNGSBEHOERDE_BASEL_STADT -->|"Entscheidung 27.10.1987 hebt Beschlagnahmeverfügung auf und lehnt Rechtshilfe ab; später aufgehoben, BGE 115 Ib 68 S.71."| N_ORG_CH_STAATSANWALTSCHAFT_BASEL_STADT
    N_ORG_CH_BUNDESAMT_POLIZEIWESEN_1986 -->|"Verwaltungsgerichtsbeschwerde gegen kantonale Ablehnung; Bundesgericht entschied 04.04.1989, BGE 115 Ib 68 S.71."| N_ORG_CH_BGER
    N_ORG_CH_BGER -->|"BGE 115 Ib 68 vom 04.04.1989: Beschwerde im Sinne der Erwägungen gutgeheißen und kantonalen Entscheid aufgehoben. E.3–6: Rechtshilfe mit Spezialitätsvorbehalt für qualifizierten Abgabebetrug; Einwände zum Bankgeheimnis und politischen Delikt verworfen. Keine strafrechtliche Schuldentscheidung."| N_ORG_CH_UEBERWEISUNGSBEHOERDE_BASEL_STADT
    N_ORG_DE_CDU_CSU_BUNDESTAGSFRAKTION_1982["CDU/CSU-Bundestagsfraktion (1982)"]
    N_ORG_DE_CDU_CSU_BUNDESTAGSFRAKTION_1982 -->|"BT 14/4747 S.26: 6 Mio. DM 1982 laut unbestrittenen Medienberichten, nicht im Rechenschaftsbericht veröffentlicht; Amtsbericht wertet als damaligen unsanktionierten Gesetzesverstoß; keine Verbindung dieses Geldes zu SV oder Norfolk belegt."| N_ORG_DE_CDU_BUND_1972
    N_ORG_DE_BFG_HISTORIC["Bank für Gemeinwirtschaft (historisch)"]
    N_PER_DE_ALFRED_NAU -->|"APuZ 19.02.1977, Abschnitt II: früherer BfG-Aufsichtsratsvorsitz; keine genaue Amtszeit angegeben."| N_ORG_DE_BFG_HISTORIC
    N_PER_DE_WALTER_HESSELBACH["Walter Hesselbach"]
    N_PER_DE_WALTER_HESSELBACH -->|"APuZ 1977 nennt Hesselbach als BfG-Vorstandsvorsitzenden; beobachtete Funktion, kein daraus abgeleiteter Amtsbeginn."| N_ORG_DE_BFG_HISTORIC
    N_PER_DE_WALTER_HESSELBACH -->|"APuZ 1977 nennt Hesselbach zugleich FES-Kuratoriumsvorsitzenden; kein Nachweis einer Einzelweisung an die Bank."| N_ORG_DE_FES_HISTORIC
    N_ORG_DE_VGG_HISTORIC["Verband der Gemeinwirtschaftlichen Geschäftsbanken (VGG)"]
    N_PER_DE_GUENTER_GRUNWALD -->|"APuZ 1977: FES-Geschäftsführer zugleich Geschäftsführer des VGG; genauer Amtsbeginn offen."| N_ORG_DE_VGG_HISTORIC
    N_ORG_DE_BFG_HISTORIC -->|"BfG gehört laut zeitgenössischer APuZ-Darstellung 1977 zum Verband; keine vollständige Mitgliedschaftszeit bestimmt."| N_ORG_DE_VGG_HISTORIC
    N_PER_DE_HEINZ_OSKAR_VETTER["Heinz Oskar Vetter"]
    N_ORG_DE_DGB_HISTORIC["Deutscher Gewerkschaftsbund (historisch)"]
    N_PER_DE_HEINZ_OSKAR_VETTER -->|"APuZ 1977 nennt Vetter als DGB-Vorsitzenden; Beobachtungszeitpunkt, keine Amtszeit abgeleitet."| N_ORG_DE_DGB_HISTORIC
    N_PER_DE_HEINZ_OSKAR_VETTER -->|"APuZ 1977 nennt Vetter als BfG-Aufsichtsratsvorsitzenden; keine einzelne Kreditentscheidung aus Funktion ableiten."| N_ORG_DE_BFG_HISTORIC
    N_PER_DE_HEINZ_OSKAR_VETTER -->|"APuZ 1977 nennt Vetters Berufung in den FES-Vorstand als personelle Verbindung zum DGB."| N_ORG_DE_FES_HISTORIC
    N_PER_DE_ELKE_ESTERS["Elke Esters"]
    N_PER_DE_ELKE_ESTERS -->|"Casa-Comum-Katalog nennt Esters bei ausgehenden FES-Briefen; Originalscans und genaue Funktion nicht eingesehen."| N_ORG_DE_FES_HISTORIC
    N_PER_PT_MARIO_SOARES["Mário Soares"]
    N_PER_PT_MARIO_SOARES -->|"Katalogisierte Briefe 1970–72 zu República-Förderung und weiteren Anliegen; Signaturen 00665.001.025/026/028/029/036/039/048, Originalscans nicht eingesehen. Zeitspanne bezeichnet nur die gelesenen Katalogeinträge."| N_PER_DE_ELKE_ESTERS
    N_ORG_DE_FES_HISTORIC -->|"Muñoz Sánchez 2017 S.253–254 Fn.47 berichtet Vermittlung eines 150.000-DM-Kredits für República; Grunwald-Brief 02.10.1972 als Fundstelle, kein sicherer Vertrags- oder Auszahlungstermin."| N_ORG_DE_BFG_HISTORIC
    N_ORG_PT_REPUBLICA_HISTORIC["República (Portugal, historisch)"]
    N_ORG_DE_BFG_HISTORIC -->|"Muñoz Sánchez berichtet nicht rückzahlbaren Kredit 150.000 DM; bis April 1972 offene Förderanfragen laut portugiesischem Katalog. Originalvertrag und Auszahlung fehlen; keine Flick/BND/FNS-Herkunft belegt."| N_ORG_PT_REPUBLICA_HISTORIC
    N_ORG_DE_FES_HISTORIC -->|"FES-Selbstdarstellung nennt Unterstützung; Muñoz Sánchez und Katalog beschreiben Förderbemühungen, aber keine gesicherte einzelne Zahlung oder redaktionelle Weisung."| N_ORG_PT_REPUBLICA_HISTORIC
    N_ORG_PT_REGIERUNG_1975_1977["Portugiesische Republik (historischer staatlicher Akteur)"]
    N_ORG_DE_BUNDESREGIERUNG_1975 -->|"Abkommen 05.12.1975 Art.1: bis 70 Mio. DM KfW-Darlehen für Rio Mondego und ggf. weitere Projekte; politische Zielsetzung in BT-Antwort 10.09.1975, keine ausdrückliche Regierungsformklausel im Abkommen. Keine Parteispende oder Ist-Auszahlung."| N_ORG_PT_REGIERUNG_1975_1977
    N_ORG_DE_KFW_1975_1991 -->|"Darlehensvertrag 31.03.1977 bis 70 Mio. DM, 2% Jahreszins, ausschließlich Hochwasserschutz/Bewässerung Baixo Mondego; projektbezogene Auszahlung; Lei 12/77 ermächtigte zur Aufnahme, Weltbank-Bericht 1984 bestätigt landwirtschaftliche Projektzuordnung. Keine vollständige Auszahlungsrechnung des Darlehens. Derselbe Kreditrahmen wie Abkommen 1975, Beträge nicht addieren."| N_ORG_PT_REGIERUNG_1975_1977
    N_ORG_DE_KFW_1975_1991 -->|"DR II Nr.134 vom 14.06.1989 S.5814-(58) nennt ausdrücklich KfW als Kreditgeberin des separaten Kreditprodukts Mondego III (40 Mio. DM, 4,5%, Bezeichnung 1983) mit Eingang 469.000.666 Escudos. Kein exaktes Vertragsdatum oder vollständiger Auszahlungsvollzug aus dieser Buchung; nicht der Kredit von 1977."| N_ORG_PT_REGIERUNG_1975_1977
    N_ORG_DE_KFW_1975_1991 -->|"Rechnungshofprüfung Haushalt 1988, DR II Nr.209/1991 S.9142-(55): separater 10-Mio.-DM-Kredit Mondego, Inanspruchnahme 1988 137.367.000 Escudos. DR II Nr.287/1990 nennt Mondego IV vom 11.04.1988 und eine weitere Haushaltsbuchung; nicht ohne Periodenabgleich addieren. Kein Nachweis der Auszahlung des 1977er Kredits."| N_ORG_PT_REGIERUNG_1975_1977
    N_PER_DE_WALTER_HESSELBACH -->|"Veit 2018 nennt Hesselbach als Vorstandsvorsitzenden der neu gegründeten FNS; genaue Amtszeit und einzelne Kontoverfügungen nicht aus dieser Rollenangabe ableitbar."| N_ORG_IL_FRITZ_NAPHTALI_STIFTUNG
    N_PER_IL_AKIVA_LEWINSKY["Akiva Lewinsky"]
    N_PER_IL_AKIVA_LEWINSKY -->|"Veit 2018 nennt Lewinsky als Kuratoriumsvorsitzenden der neu gegründeten FNS; abweichende Funktionsbezeichnung in Abelmann Fn.28, Originalbrief und Amtszeit offen."| N_ORG_IL_FRITZ_NAPHTALI_STIFTUNG
    N_ORG_DE_FES_HISTORIC -->|"Veit 2018 berichtet frühe FNS-Kooperation, ab 1969 gemeinsames Weiterbildungsprogramm mit VW-Stiftung-Förderung und einvernehmliches Kooperationsende 1991; Gründung 1967 bzw. rechtlicher Gründungstag laut FNS 1968. Kein Nachweis der Rückleitung einzelner Überweisungen."| N_ORG_IL_FRITZ_NAPHTALI_STIFTUNG
    N_ORG_DE_VOLKSWAGENSTIFTUNG_HISTORIC["Stiftung Volkswagenwerk (VolkswagenStiftung)"]
    N_PER_DE_GUENTER_GRUNWALD -->|"Heidermanns Erinnerungen S.19–20 nennen Grunwald als Vertreter Niedersachsens im Kuratorium; Berufungsdatum, genaue Amtszeit und Abstimmungsverhalten nicht verifiziert."| N_ORG_DE_VOLKSWAGENSTIFTUNG_HISTORIC
    N_ORG_DE_VOLKSWAGENSTIFTUNG_HISTORIC -->|"Heidermann S.19–20: 1966 Bewilligung von 1,5 Mio. DM für FES-Neubau (Archiv/Bibliothek/Verwaltung); kein Zahlungsbeleg, keine Verbindung zum FNS-Programm oder zu Schweizer Konten."| N_ORG_DE_FES_HISTORIC
    N_ORG_DE_VOLKSWAGENSTIFTUNG_HISTORIC -->|"Heidermann S.19–20 berichtet Schenkung des Grundstücks Kölner Straße 147/149 im Jahr 1967; weitere FES-Bibliotheksdarstellung referenziert Heidermann. Kein Geldtransfer; Grundbuchoriginal offen."| N_ORG_DE_FES_HISTORIC
    N_PRG_DE_HH_NSU_FORSCHUNG["Hamburger Forschungsprojekt zur Aufarbeitung des NSU-Komplexes"]
    N_ORG_DE_GBA -->|"Beantragte Akteneinsicht bis März 2026 nicht bewilligt; am 23.11.2026 laut Veit Vergleichsverhandlungen; Beginn der Ablehnung und Ende des Konflikts nicht belegt"| N_PRG_DE_HH_NSU_FORSCHUNG
    N_ORG_DE_STA_KOELN["Staatsanwaltschaft Köln"]
    N_PER_DE_LOTHAR_LINGEN["Lothar Lingen (dienstlicher Deckname)"]
    N_ORG_DE_STA_KOELN -->|"Stellte Verfahren wegen hinreichenden Verdachts des Verwahrungsbruchs am 16.03.2018 vorläufig gegen 3.000 Euro ein"| N_PER_DE_LOTHAR_LINGEN
    N_ORG_DE_BFV -->|"Führte Disziplinarverfahren mit 28 Befragten und 1.696 Seiten Aktenumfang"| N_PER_DE_LOTHAR_LINGEN
    N_ORG_DE_BVERWG -->|"Bestätigte 2020 teilweise Presseauskunftsanspruch zum Disziplinarverfahren Lingen"| N_ORG_DE_BFV
    N_PER_DE_LOTHAR_LINGEN -->|"Unterzeichnete BfV-Meldung an TLfV mit Bezug auf die drei Untergetauchten (07.01.2002)"| N_ORG_DE_TLFV
    N_ORG_DE_BFV -->|"Laut Ausschussbericht zunächst falscher Vernichtungszeitpunkt berichtet; Korrektur am 27.06.2012"| N_CASE_DE_NSU_AKTEN_2011
    N_ORG_DE_MAD["Militärischer Abschirmdienst"]
    N_ORG_DE_MAD -->|"Übermittelte am 06.12.1999 Meldung mit Einschätzung einer Kontaktperson zum rechtsterroristischen Gefahrenpotenzial"| N_ORG_DE_BFV
    N_ORG_DE_MAD -->|"Übermittelte am 06.12.1999 Meldung zum Gefahrenpotenzial; Zuordnung zur einschlägigen Akte nicht belegt"| N_ORG_DE_TLFV
    N_ORG_DE_NSU["Nationalsozialistischer Untergrund (NSU)"]
    N_ORG_DE_GBA -->|"Legte 1999 frühen Prüfvorgang zu den später als NSU bekannten Untergetauchten bis 2011 weg"| N_ORG_DE_NSU
    N_PER_DE_KLAUS_DIETER_FRITSCHE["Klaus-Dieter Fritsche"]
    N_PER_DE_KLAUS_DIETER_FRITSCHE -->|"Übermittelte im September 2003 BfV-Analyse ohne Einstufung der Untergetauchten als Rechtsterroristen; Ausschuss kritisierte sie"| N_ORG_DE_BMI_AMRI_2017
    N_PER_DE_THOMAS_STARKE["Thomas Starke (VP 562)"]
    N_ORG_DE_LKA_BERLIN -->|"Führte VP 562 2000–2009; Weitergabe des NSU-bezogenen Hinweises vom Februar 2002 nicht aktenkundig"| N_PER_DE_THOMAS_STARKE
    N_ORG_DE_GBA -->|"Beriet am 20.03.2012 mit Berliner Polizei zur Geheimhaltung von VP 562; Reichweite der Absprachen strittig"| N_ORG_DE_LKA_BERLIN
    N_DOC_DE_NSU_WERNER_ASSERVATE_2014["Jan Werner betreffende Asservate aus dem Landser-Verfahren (2014)"]
    N_ORG_DE_GBA -->|"Ordnete laut Sondervotum und berichtetem GBA-Vermerk am 03.11.2014 die Vernichtung verbliebener Asservate an"| N_DOC_DE_NSU_WERNER_ASSERVATE_2014
    N_ORG_DE_STA_KARLSRUHE["Staatsanwaltschaft Karlsruhe"]
    N_ORG_DE_STA_KARLSRUHE -->|"Sprecher teilte am 06.10.2016 Absehen von Ermittlungen zur Asservatenvernichtung mangels Anfangsverdachts mit"| N_ORG_DE_GBA
    N_ORG_DE_ST_LKA["Landeskriminalamt Sachsen-Anhalt"]
    N_DOC_DE_NSU_ST_DATENTRAEGER_2014["In Sachsen-Anhalt für den NSU-Untersuchungsausschuss aufbewahrte Datenträger"]
    N_ORG_DE_ST_LKA -->|"Vernichtete 2014 zuvor für den Bundestagsausschuss aufbewahrte Datenträger laut Datenschutzbericht"| N_DOC_DE_NSU_ST_DATENTRAEGER_2014
    N_ORG_DE_ST_LFV["Verfassungsschutzbehörde Sachsen-Anhalt"]
    N_ORG_DE_ST_LFV -->|"Vernichtete 2014 zuvor für den Bundestagsausschuss aufbewahrte Datenträger laut Datenschutzbericht"| N_DOC_DE_NSU_ST_DATENTRAEGER_2014
    N_ORG_DE_GBA -->|"Erteilte laut Feuerberg eine Vertraulichkeitszusage trotz bekannter materieller Tatbeteiligung im Landser-Komplex"| N_PER_DE_THOMAS_STARKE
    N_DOC_DE_NSU_BERLIN_AKTEN_2012["57 vernichtete Aktenbände des Berliner Verfassungsschutzes (2012)"]
    N_ORG_DE_LFV_BERLIN -->|"Vernichtete im Juni 2012 auch archivwürdige Akten; 57 Bände des Gesamtvorgangs laut Feuerberg"| N_DOC_DE_NSU_BERLIN_AKTEN_2012
    N_ORG_DE_STA_GERA["Staatsanwaltschaft Gera"]
    N_ORG_DE_STA_GERA -->|"Richtete laut Aussage Schultz einen 22-Fragen-Katalog zu den Gesuchten an den Verfassungsschutz; sämtliche Fragen seien verneint worden"| N_ORG_DE_TLFV
    N_ORG_DE_TLFV -->|"Nahm laut Aussage Schultz Einsicht in Ermittlungsakten zu Rechtsextremisten; umgekehrter Informationsfluss sei unzureichend gewesen"| N_ORG_DE_STA_GERA
    N_DOC_DE_NSU_G10_ANLAGENORDNER_2012["Vernichtete Anlagenordner zu 26 G10-Maßnahmen (BfV, 2011–2012)"]
    N_ORG_DE_BFV -->|"Vernichtete Anlagenordner zu 26 G10-Maßnahmen; laut Ausschuss mehrere mit personellen NSU-Umfeldbezügen"| N_DOC_DE_NSU_G10_ANLAGENORDNER_2012
    N_ORG_DE_BMI_AMRI_2017 -->|"Erließ am 14.11.2011 eine Vernichtungsanordnung zu G10-Material laut Ausschuss; genaue Reichweite offen"| N_ORG_DE_BFV
    N_ORG_DE_BMI_AMRI_2017 -->|"Ordnete am 18.07.2012 allgemeines Vernichtungsmoratorium zum Rechtsextremismus an; BfV bereits am 04.07."| N_ORG_DE_BFV
    N_DOC_DE_NSU_MAD_AKTEN_2012["17 vom MAD eingeräumte Aktenvernichtungsfälle (Rechtsextremismus, 2012)"]
    N_ORG_DE_MAD -->|"Räumte 17 Vernichtungsfälle ein; NSU-Bezug laut Ausschuss überwiegend unwahrscheinlich, nicht überall ausschließbar"| N_DOC_DE_NSU_MAD_AKTEN_2012
    N_ORG_DE_BMVG_2012["Bundesministerium der Verteidigung (NSU, 2012)"]
    N_ORG_DE_BMVG_2012 -->|"Beide Leitungsebenen wussten laut Ausschuss seit März 2012 von früherem MAD-Kontakt zu Mundlos; Ausschuss nicht unterrichtet"| N_ORG_DE_MAD
    N_ORG_DE_TLKA["Thüringer Landeskriminalamt"]
    N_ORG_DE_TLFV -->|"Hielt laut Schäfer-Kommission wahrscheinlich wesentliche Erkenntnisse zur NSU-Fahndung wegen übergewichteten Quellenschutzes zurück"| N_ORG_DE_TLKA
    N_ORG_DE_TLFV -->|"Gesetz vom 30.07.2012 begründete ausdrückliche Pflichtübermittlung an Polizei und Staatsanwaltschaft unter Voraussetzungen des § 14 Abs. 2; in Kraft 18.08.2012 bis 31.12.2014 (§ 33; Art. 11 des Änderungsgesetzes 2014)"| N_ORG_DE_TLKA
    N_ORG_DE_TH_AFV_2015["Thüringer Amt für Verfassungsschutz (ab 2015)"]
    N_ORG_DE_TH_AFV_2015 -->|"Gesetz 2014 schreibt ab 01.01.2015 Pflichtübermittlung (§ 21 Abs. 2), gemeinsames Lagebild und Dokumentation (§ 4 Abs. 4–5) vor"| N_ORG_DE_TLKA
    N_ORG_DE_TH_AFV_2015 -->|"Zum 01.01.2015 beim zuständigen Ministerium errichtet; vorheriges Landesamt nach § 39 zum 31.12.2014 aufgelöst"| N_ORG_DE_TLFV
    N_ORG_DE_OVG_NRW["Oberverwaltungsgericht Nordrhein-Westfalen"]
    N_ORG_DE_OVG_NRW -->|"Verpflichtete am 28.06.2013 in zwei Eilverfahren zur vorläufigen Rückumsetzung der beiden Vorgesetzten Lingens; keine strafrechtliche Klärung"| N_ORG_DE_BFV
    N_ORG_DE_VG_DUESSELDORF["Verwaltungsgericht Düsseldorf"]
    N_ORG_DE_VG_DUESSELDORF -->|"Hob am 01.07.2015 die Geldbuße gegen früheren Abteilungsleiter wegen inzwischen eingetretenen Ruhestands auf; keine Entscheidung zur materiellen Berechtigung des Vorwurfs"| N_ORG_DE_BFV
    N_ORG_DE_BT_NSU_UA2_2015_2017["Zweiter NSU-Untersuchungsausschuss des Bundestages (18. Wahlperiode)"]
    N_ORG_DE_NRW_JUSTIZMINISTERIUM["Ministerium der Justiz Nordrhein-Westfalen"]
    N_ORG_DE_BT_NSU_UA2_2015_2017 -->|"Forderte mit Beweisbeschluss NW-35 vom 20.10.2016 vier vollständige Gerichtsakten im Amtshilfeweg an; tatsächliche Vorlage offen"| N_ORG_DE_NRW_JUSTIZMINISTERIUM
    N_ORG_DE_BUND_1973["Bundesrepublik Deutschland (Bundeshaushalt 1973)"]
    N_ORG_DE_BUND_1973 -->|"BT 7/2113 vom 16.05.1974, PDF-S.63: im Bericht über das vierte Quartal 1973 außerplanmäßig zugewiesene 5 Mio. DM, Kap.60 04 Tit.686 03, einmaliger FNS-Zuschuss politisch begründet im Zusammenhang mit Kanzlerbesuch; Deckung Tit.642 31. Kein genauer Zahlungs-/Wertstellungstag, keine Empfängerquittung oder Endverwendungsrechnung; getrennt von mutmaßlichen FES-Transfers 1974–80. BT 7/2709 S.13 Nr.23c identifiziert Deckungstitel als Erstattungen an Länder nach §172 BEG. Keine Kürzung individueller Ansprüche oder Identität mit Periodenbuchungen belegt."| N_ORG_IL_FRITZ_NAPHTALI_STIFTUNG
    N_PER_DE_WINFRIED_BOELL["Winfried Böll"]
    N_ORG_DE_IIB_BONN_HISTORIC["Institut für Internationale Begegnungen e.V. (Bonn, historisch)"]
    N_PER_DE_WINFRIED_BOELL -->|"AdsD-Nachlassbeschreibung nennt IIB-Vorsitz ab 1979; zeitgenössischer Konferenzbericht Mai 1988 bestätigt Vorsitz. Keine individuelle Finanzverfügung belegt."| N_ORG_DE_IIB_BONN_HISTORIC
    N_PER_DE_WINFRIED_BOELL -->|"AdsD 1/WBAB: 1962 BMZ-Mitarbeiter, 1972 Abteilungsleiter, Aufbau gesellschaftspolitischer Bildungsprogramme unter Einschaltung politischer Stiftungen; 1979 einstweiliger Ruhestand. Keine spezifische IIB-Förderung nachgewiesen."| N_ORG_DE_BMZ
    N_PER_DE_DIETER_BIELENSTEIN["Dieter Bielenstein"]
    N_PER_DE_DIETER_BIELENSTEIN -->|"Geschäftsführer im zeitgenössischen IIB-Impressum Mai 1988. Keine genaue Amtszeit oder Kontoverfügung belegt."| N_ORG_DE_IIB_BONN_HISTORIC
    N_PER_DE_DIETER_BIELENSTEIN -->|"FES-Rückschau 2017 (Hielscher) beschreibt Entsendung als Direktor des Büros Tokio zur Jahreswende 1968/69. Keine gleichzeitige Tätigkeit beim IIB daraus ableitbar."| N_ORG_DE_FES_HISTORIC
    N_ORG_DE_IIB_BONN_HISTORIC -->|"IIB-Impressum Mai 1988 nennt BfG Bonn als Bankverbindung. Keine Identität mit dem in der Presse behaupteten Frankfurter Verrechnungskonto, keine bestimmte Zahlung."| N_ORG_DE_BFG_HISTORIC
    N_ORG_IT_JHU_BOLOGNA_CENTER_HISTORIC["Johns Hopkins University Bologna Center (historisch)"]
    N_ORG_DE_IIB_BONN_HISTORIC -->|"Gemeinsam veranstaltetes Symposium Europe, the Middle East and the Superpowers in Bonn 16.–20.03.1988. Keine operative Beteiligung an mutmaßlichen Schweizer Geldtransfers."| N_ORG_IT_JHU_BOLOGNA_CENTER_HISTORIC
    N_ORG_DE_FES_HISTORIC -->|"AfricaBib-Abstract zur 1976 publizierten Nyerere-Rede nennt gemeinsame Einladung durch FES und IIB am 04.05.1976 in Bonn. Kein Förderbetrag oder Zahlungsbeleg."| N_ORG_DE_IIB_BONN_HISTORIC
    N_ORG_DE_BPB_HISTORIC["Bundeszentrale für politische Bildung (historisch)"]
    N_ORG_DE_BPB_HISTORIC -->|"Spengler ZEP 4/1982 S.41 nennt bpb als Fördergeber und IIB als Träger des entwicklungspolitischen Erwachsenen-/Jugendbildungsprojekts. Kein Förderbetrag oder Zahlungsbeleg; Heftimpressum März 1983."| N_ORG_DE_IIB_BONN_HISTORIC
    N_ORG_FR_DEP_OCCUPATION_1949["Direction de l’Éducation publique (französische Besatzungsverwaltung, 1949)"]
    N_ORG_DE_IIB_FREIBURG_1948["Institut für Internationale Begegnungen (Freiburg, 1948/49)"]
    N_ORG_FR_DEP_OCCUPATION_1949 -->|"Zauner S.196 Fn.228 berichtet 60.000 DM Subvention für badische Treffen 1949 aus französischen DEP-Mitteln; zugrunde liegende Moreau-Aufzeichnung 28.06.1949. Kein selbst geprüfter Zahlungsbeleg; keine Gleichsetzung mit Bonner IIB."| N_ORG_DE_IIB_FREIBURG_1948
    N_ORG_IDNET_TGS["Thomas Greg & Sons de Colombia S.A."]
    N_ORG_CO_IDEMIA_900060799 -->|"RUP-Eintrag 49 (07.01.2021): Morpho Sucursal, registrierter ausgeführter Vertragswert 2.557,00 SMMLV; Datum und konkrete Leistung offen."| N_ORG_IDNET_TGS
    N_ORG_CO_IDEMIA_900060799 -->|"RUP-Eintrag 178 (07.01.2021): IDEMIA Identity & Security Sucursal, 1.653,78 SMMLV; Datum und konkrete Leistung offen."| N_ORG_IDNET_TGS
    N_ORG_IDNET_SIL["UT Soluciones Integrales de Licencias (2009)"]
    N_ORG_IDNET_TGS -->|"TGS-Finanzunterlagen 2019/2018: 50% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_SIL
    N_ORG_IDNET_SAS["IDEMIA Colombia S.A.S. (Morpho Cards / Valores Plasticar)"]
    N_ORG_IDNET_SAS -->|"TGS-Finanzunterlagen 2019/2018: 50% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_SIL
    N_ORG_IDNET_ASSENDA["Carvajal Tecnología y Servicios S.A.S. (früher Assenda)"]
    N_ORG_IDNET_ASSENDA -->|"Registereintrag 27.04.2011: partielle Ausgliederung zugunsten Valores Plasticar; NIT-Kontinuität zur späteren SAS durch historische Zolldaten gestützt."| N_ORG_IDNET_SAS
    N_ORG_IDNET_CARVAJAL["Carvajal S.A. (Geschäftsbericht 2011)"]
    N_ORG_IDNET_MORPHO_BR["Morpho Cards do Brasil S.A."]
    N_ORG_IDNET_CARVAJAL -->|"Carvajal berichtet Verkauf von Beteiligungen der drei Tochtergesellschaften in Kolumbien und Peru, zusammen 62.801.842 Tausend COP; Einigung August, Vollzug September 2011 laut Safran."| N_ORG_IDNET_MORPHO_BR
    N_ORG_IDNET_MORPHO_BR -->|"Erwerb kolumbianischer Kartenproduktion (Valores Plasticar), September 2011; historische NIT-Kontinuität zur späteren SAS gestützt, exakte Namensurkunden offen."| N_ORG_IDNET_SAS
    N_ORG_IDNET_PLASTICAR_PE["Valores Plasticar S.A.C. (Peru)"]
    N_ORG_IDNET_MORPHO_BR -->|"Erwerb des peruanischen Kartenproduktionsgeschäfts im selben Verkauf 2011, keine separate Preiszuordnung."| N_ORG_IDNET_PLASTICAR_PE
    N_ORG_IDNET_PASS2014["UT Pasaportes Electrónicos 2014"]
    N_ORG_IDNET_TGS -->|"TGS-Finanzunterlagen 2019/2018: 50% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_PASS2014
    N_ORG_IDNET_GEMALTO["Gemalto Colombia S.A."]
    N_ORG_IDNET_GEMALTO -->|"TGS-Finanzunterlagen 2019/2018: 50% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_PASS2014
    N_ORG_IDNET_PERSON2015["UT Personalización y Logística 2015"]
    N_ORG_IDNET_TGS -->|"TGS-Finanzunterlagen 2019/2018: 45% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_PERSON2015
    N_ORG_IDNET_TGS_EXPRESS["Thomas Greg Express S.A."]
    N_ORG_IDNET_TGS_EXPRESS -->|"TGS-Finanzunterlagen 2019/2018: 4% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_PERSON2015
    N_ORG_IDNET_SEG_MOVIL["Seguridad Móvil de Colombia S.A."]
    N_ORG_IDNET_SEG_MOVIL -->|"TGS-Finanzunterlagen 2019/2018: 1% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_PERSON2015
    N_ORG_IDNET_3M["3M Colombia S.A."]
    N_ORG_IDNET_3M -->|"TGS-Finanzunterlagen 2019/2018: 50% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_PERSON2015
    N_ORG_IDNET_DISPROEL18["UT DISPROEL 2018"]
    N_ORG_IDNET_ASSENDA -->|"TGS-Finanzunterlagen 2019/2018: 36% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_DISPROEL18
    N_ORG_IDNET_TGS_GUERNSEY["Thomas Greg & Sons Limited (Guernsey) S.A."]
    N_ORG_IDNET_TGS_GUERNSEY -->|"TGS-Finanzunterlagen 2019/2018: 18% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_DISPROEL18
    N_ORG_IDNET_TGS -->|"TGS-Finanzunterlagen 2019/2018: 2% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_DISPROEL18
    N_ORG_IDNET_DISPROEL19["UT DISPROEL 2019"]
    N_ORG_IDNET_ASSENDA -->|"TGS-Finanzunterlagen 2019/2018: 42,4% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_DISPROEL19
    N_ORG_IDNET_CARVAJAL_SOL["Carvajal Soluciones en Tecnología S.A.S."]
    N_ORG_IDNET_CARVAJAL_SOL -->|"TGS-Finanzunterlagen 2019/2018: 2,6% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_DISPROEL19
    N_ORG_IDNET_TGS_GUERNSEY -->|"TGS-Finanzunterlagen 2019/2018: 32% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_DISPROEL19
    N_ORG_IDNET_TGS -->|"TGS-Finanzunterlagen 2019/2018: 5% laut Berichtsstand; Eintrittsdatum offen."| N_ORG_IDNET_DISPROEL19
    N_ORG_IDNET_TRANSPORTE["Ministerio de Transporte (Kolumbien)"]
    N_ORG_IDNET_TRANSPORTE -->|"Undatierte amtliche Liste zugelassener Anbieter vorbedruckter Karten; keine Exklusivität."| N_ORG_IDNET_TGS
    N_ORG_IDNET_TRANSPORTE -->|"Amtliche Liste nennt Morpho Cards de Colombia als einen von vier zugelassenen Anbietern vorbedruckter Karten."| N_ORG_IDNET_SAS
    N_ORG_CO_SIC -->|"Fallo 006-26 S.61–63, 81–83: SIC prüfte mögliche Bevorzugung von TGS bei öffentlichen Vergaben; Registerauskunft über TGS am 03.03.2023 angefordert. Kein förmliches Verfahren gegen TGS oder Schuldnachweis festgestellt; Beginn offen."| N_ORG_IDNET_TGS
    N_ORG_CO_SIC -->|"SIC verteidigt am 18.03.2026 ihre Inspektionsverfahren nach erstinstanzlichem Disziplinarentscheid."| N_ORG_CO_PGN
    N_ORG_CO_RNEC -->|"RNEC-Sektorstudie 2026 nennt Vertrag 052/2017 zur Organisation der Kongress- und Präsidentschaftswahlen 2018; amtliche Retrospektive, kein Nachweis konkreter Auszahlungen."| N_ORG_IDNET_DISPROEL18
    N_ORG_CO_RNEC -->|"RNEC-Sektorstudie 2026 nennt Vertrag 038/2019 zur Organisation der Regionalwahlen 2019; amtliche Retrospektive, kein Nachweis konkreter Auszahlungen."| N_ORG_IDNET_DISPROEL19
    N_ORG_DE_MFS -->|"MfS-Abteilung Agitation berichtet gezielte Materialsendungen an die Redaktion nach der ersten Folge; beabsichtigte Beeinflussung, keine unabhängige Empfangs- oder Wirkungsbestätigung (K 1/21, 4.1)"| N_ORG_DE_DER_SPIEGEL
    N_ORG_DE_BUNDESTAGSABGEORDNETE_PULLACH_1971["Acht Bundestagsabgeordnete (MfS-Versandliste, 1971)"]
    N_ORG_DE_MFS -->|"MfS berichtet Versand publizistischer Extradrucke an acht namentlich genannte Abgeordnete verschiedener Parteien; keine daraus ableitbare Kooperation (K 1/21, 4.2)"| N_ORG_DE_BUNDESTAGSABGEORDNETE_PULLACH_1971
    N_PER_DE_JULIUS_MADER["Julius Mader"]
    N_ORG_DE_MFS -->|"MfS berichtet Durchführung operativ-publizistischer Maßnahmen in Absprache mit Mader (K 1/21, 4)"| N_PER_DE_JULIUS_MADER
    N_PER_DE_FRITZ_BAIER["Fritz Baier"]
    N_PER_DE_JULIUS_MADER -->|"MfS führt einen polemischen Brief Maders an den CDU-Abgeordneten Baier mit belastendem Material auf; Empfängerreaktion nicht belegt (K 1/21, 4.3)"| N_PER_DE_FRITZ_BAIER
    N_ORG_DE_DDR_PANORAMA_AUSLANDSPRESSEDIENST["Panorama (DDR-Auslandspressedienst, 1971)"]
    N_ORG_DE_MFS -->|"MfS berichtet Verbreitung eines BND-kritischen Artikels über den DDR-Auslandspressedienst in 22 lateinamerikanischen Staaten; Reichweite und tatsächliche Rezeption ungeprüft (K 1/21, 4.4)"| N_ORG_DE_DDR_PANORAMA_AUSLANDSPRESSEDIENST
    N_PER_DE_HERMANN_ZOLLING["Hermann Zolling"]
    N_ORG_DE_BND -->|"Laut archivgestützter Darstellung Dülffers kooperierten BND und SPIEGEL-Journalist Zolling im Vorfeld der 1971 erschienenen Serie; genauer Beginn hier nicht belegt; keine Agenten- oder Zahlungsbeziehung belegt"| N_PER_DE_HERMANN_ZOLLING
    N_ORG_DE_DER_SPIEGEL -->|"Laut Dülffer erhielt der BND vorab Artikelentwürfe zur Durchsicht; erste veröffentlichte Fassung nicht mehr gegengelesen"| N_ORG_DE_BND
    N_ORG_DE_BND -->|"Laut Dülffer versuchte BND bestimmte aus seiner Sicht fehlerhafte oder geheimhaltungsbedürftige Veröffentlichungen zu verhindern; keine generelle redaktionelle Verfügungsmacht"| N_ORG_DE_DER_SPIEGEL
    N_ORG_DE_BUNDESKANZLERAMT -->|"Laut Dülffer versuchte auch das Kanzleramt bestimmte Veröffentlichungen zu verhindern; erste veröffentlichte Fassung war laut Dülffer nicht mehr vom BND gegengelesen"| N_ORG_DE_DER_SPIEGEL
    N_ORG_DE_BAYLT_UA_LANGEMANN_II_1983_1985["Bayerischer Landtag – Untersuchungsausschuss Langemann II (1983–1985)"]
    N_ORG_DE_BAYLT_UA_LANGEMANN_II_1983_1985 -->|"Ausschuss ersuchte laut Schlussbericht um Einsicht in Langemanns beim GBA befindliche Ring- und Tagebücher (S. 5, Abschn. 3)"| N_ORG_DE_GBA
    N_ORG_DE_BND -->|"GBA-Ablehnung vom 28.04.1983 verwies auf den gegen die Einsicht erhobenen Einwand des BND; Einwand spätestens 28.04.1983, genaues Datum unbekannt; Originalschreiben nicht separat geprüft (S. 5, 3 k)"| N_ORG_DE_GBA
    N_ORG_DE_GBA -->|"GBA lehnte laut Schlussbericht Akteneinsicht unter Verweis auf BND-Interessen ab (S. 5, 3 k)"| N_ORG_DE_BAYLT_UA_LANGEMANN_II_1983_1985
    N_ORG_DE_VG_MUENCHEN_1983["Verwaltungsgericht München (1983)"]
    N_PER_DE_HANS_LANGEMANN -->|"Langemann klagte gegen das Einsichtsbegehren unter Berufung auf Privatsphäre; Ausschuss setzte Vollzug mehrheitlich aus, Ergebnis des Verfahrens offen (S. 5, Abschn. 3)"| N_ORG_DE_VG_MUENCHEN_1983
    N_ORG_DE_BAYOBLG_1983["Bayerisches Oberstes Landesgericht (1983)"]
    N_ORG_DE_BAYLT_UA_LANGEMANN_II_1983_1985 -->|"Ausschuss richtete das Einsichtsbegehren nach Übergang der strafgerichtlichen Zuständigkeit an das BayObLG (S. 5, 3 l)"| N_ORG_DE_BAYOBLG_1983
    N_ORG_DE_BAYOBLG_1983 -->|"Vorsitzender des 3. Strafsenats lehnte Einsicht aus Gründen des BND-Geheimschutzes ab; keine gerichtliche Rechtswidrigkeitsfeststellung behauptet (S. 5, 3 l)"| N_ORG_DE_BAYLT_UA_LANGEMANN_II_1983_1985
    N_ORG_DE_BAYLT_UA_LANGEMANN_II_1983_1985 -->|"Ausschuss beschloss Gegenvorstellung mit Angebot der Einsicht in Gerichtsräumen (S. 5, 3 l)"| N_ORG_DE_BAYOBLG_1983
    N_ORG_DE_BAYOBLG_1983 -->|"Erneute Ablehnung; berichtete Begründung: nicht aussonderbare nachrichtendienstliche Informationen und Schutz privater Aufzeichnungen (S. 5, 3 l)"| N_ORG_DE_BAYLT_UA_LANGEMANN_II_1983_1985
    N_ORG_DE_DDR_STAAT["Deutsche Demokratische Republik (1949–1990)"]
    N_ORG_DE_DDR_DEMOCRATIC_GERMAN_REPORT["Democratic German Report (1952–1975)"]
    N_ORG_DE_DDR_STAAT -->|"Howarth berichtet vollständige Finanzierung des DGR durch die DDR; konkrete zahlende Stelle, Haushaltsansätze und Beträge nicht nachgewiesen"| N_ORG_DE_DDR_DEMOCRATIC_GERMAN_REPORT
    N_PER_GB_JOHN_SCOTT_PEET["John Scott Peet"]
    N_PER_GB_JOHN_SCOTT_PEET -->|"Herausgeber und Chefredakteur des englischsprachigen DGR 1952–1975"| N_ORG_DE_DDR_DEMOCRATIC_GERMAN_REPORT
    N_ORG_DE_MFS -->|"Berger/LaPorte S. 65 Fn. 178 berichten Überwachung 1952–1956 und erneut nach 1959; Verdacht britischer Geheimdiensttätigkeit nicht belegt; Originalakte MfS 17752/62 nicht eingesehen"| N_PER_GB_JOHN_SCOTT_PEET
    N_ORG_DE_SED_POLITBUERO["Politbüro des ZK der SED"]
    N_ORG_DE_SED_POLITBUERO -->|"Laut biografischem Handbuch beschloss das Politbüro im Dezember 1975 die Einstellung wegen der nicht mehr gewährleisteten politischen Linie; Originalbeschluss ausstehend"| N_ORG_DE_DDR_DEMOCRATIC_GERMAN_REPORT
    N_ORG_GB_NOTLEYS_ADVERTISING["Notley's Advertising Ltd"]
    N_ORG_DE_DDR_STAAT -->|"Howarth berichtet Londoner DDR-PR-Mandat von Notley im Umfeld der Pressebriefe Dezember 1960; Berger/LaPorte S. 116 nennen berichtete Vergütung bis zu 20.000 GBP jährlich ab 1960; tatsächliche Höhe, Laufzeit und Zahlungsbelege offen"| N_ORG_GB_NOTLEYS_ADVERTISING
    N_PER_GB_BURNABY_DRAYSON["George Burnaby Drayson"]
    N_ORG_GB_NOTLEYS_ADVERTISING -->|"Howarth berichtet im Kontext der Pressebriefe vom Dezember 1960 Drayson als einen von zwei konservativen Abgeordneten mit Beratungsverhältnis zu Notley; Honorare, Vertragsbeginn und zweiter Name nicht direkt belegt"| N_PER_GB_BURNABY_DRAYSON
    N_ORG_GB_NOTLEYS_ADVERTISING -->|"Howarth berichtet Formulierung von Draysons Pressebriefen zum Fall Franz Krahl im Dezember 1960 durch Notley; keine ursprünglichen Entwürfe eingesehen"| N_PER_GB_BURNABY_DRAYSON
    N_ORG_GB_DOMINION_EXPORT["Dominion Export Ltd"]
    N_PER_GB_BURNABY_DRAYSON -->|"Berger/LaPorte S. 72 beschreiben Drayson als Direktor der Dominion Export Ltd im Zusammenhang mit dem Handelsgeschäft 1953; genaue Amtsdauer offen"| N_ORG_GB_DOMINION_EXPORT
    N_ORG_GB_DOMINION_EXPORT -->|"Berger/LaPorte S. 72: Handelsvereinbarung im Herbst 1953 über rund 3 Mio. GBP, Kalieinfuhr und Lebensmittelexport; Vertragswert, keine tatsächliche Zahlung oder persönliche Vergütung nachgewiesen"| N_ORG_DE_DDR_STAAT
    N_ORG_GB_HOUSE_OF_COMMONS["House of Commons (britisches Unterhaus)"]
    N_PER_GB_BURNABY_DRAYSON -->|"Drayson erklärt am 21.03.1962 öffentlich sein Interesse: eine mit ihm verbundene, im Beitrag nicht namentlich genannte Firma importiere DDR-Ammoniumsulfat und Kali"| N_ORG_GB_HOUSE_OF_COMMONS
    N_PER_DE_JULIUS_MADER -->|"Engelmann/Joestel S. 50 Fn. 189: Mader 1962–1989 Offizier im besonderen Einsatz im MfS-Agitationsbereich, unter Verweis auf Kaderakte KS 25335/90; Originalakte ausstehend"| N_ORG_DE_MFS
    N_PRG_DE_MFS_STURM_1971["MfS-Konzeption Sturm (Bezug April 1971)"]
    N_ORG_DE_MFS -->|"K 1/21 Abschnitt 3.3 d: Plan zur Vortäuschung konspirativer Aktivität; Verweis auf Konzeption Sturm; keine konkret ausgeführte Maßnahme oder Wirkung damit belegt"| N_PRG_DE_MFS_STURM_1971
    N_PER_US_JOHN_HOWARD_LAWSON["John Howard Lawson"]
    N_PER_US_JOHN_HOWARD_LAWSON -->|"Briefkopie vom 18.12.1971: Lawson bittet DGR um Änderung seiner Anschrift; tatsächlicher Empfang und politische Zusammenarbeit nicht belegt"| N_ORG_DE_DDR_DEMOCRATIC_GERMAN_REPORT
    N_PRG_US_FBI_BUREAU_SOURCE_300["Bureau Source 300 (FBI-Quellenbezeichnung)"]
    N_ORG_US_FBI_LEGAT_BONN["FBI Legal Attaché Bonn (1956–1975 belegt)"]
    N_PRG_US_FBI_BUREAU_SOURCE_300 -->|"Legat Bonn berichtet 13.01.1972 Erhalt der Lawson-Adressänderung über Bureau Source 300; Zeitpunkt des vorherigen Erhalts und Beschaffungsmethode offen"| N_ORG_US_FBI_LEGAT_BONN
    N_ORG_US_FBI_LEGAT_BONN -->|"Dienstlicher FBI-Vermerk vom 13.01.1972 an Director, FBI: Lawson-DGR-Korrespondenz mit DGR-Aktenhinweis 105-18093"| N_ORG_US_FBI
    N_PER_US_BERNARD_FENSTERWALD["Bernard Fensterwald Jr."]
    N_PER_DE_JULIUS_MADER -->|"FBI-Vermerk 13.11.1972 berichtet Formularbrief Maders mit Angebot seines Buchs Yellow List: Where is the CIA? und Bestellformular; keine operative Anwerbung belegt"| N_PER_US_BERNARD_FENSTERWALD
    N_PER_US_BERNARD_FENSTERWALD -->|"FBI-Vermerk berichtet Bestellung eines englischen Exemplars mit einem 2-Dollar-Scheck; Einlösung, Lieferung oder weitere Zusammenarbeit nicht nachgewiesen"| N_PER_DE_JULIUS_MADER
    N_PRG_US_FBI_BUREAU_SOURCE_300 -->|"Legat Bonn berichtet 13.11.1972 Erhalt des Materials zur Mader-Fensterwald-Bestellung über Bureau Source 300; keine konkret benannte Beschaffungsstelle"| N_ORG_US_FBI_LEGAT_BONN
    N_ORG_US_FBI_LEGAT_BONN -->|"Dienstlicher FBI-Vermerk vom 13.11.1972 an Acting Director zur Mader-Buchbestellung; Anlage erläutert Quellenschutz und bedingte Weitergabe"| N_ORG_US_FBI
    N_ORG_US_ARMY_66TH_CIC["66th CIC Group (Region VIII, Berlin, 1956)"]
    N_ORG_US_ARMY_66TH_CIC -->|"FBI-Vermerk 19.03.1956: Kopie eines Lawson-Briefs an Schlichting aus technischer Erfassung der 66th CIC Group über G-2 US Army Europe; DGR-Feld unmarkiert"| N_ORG_US_FBI_LEGAT_BONN
    N_ORG_US_HOUSE_SELECT_COMMITTEE_INTELLIGENCE_1975["U.S. House Select Committee on Intelligence Activities (1975)"]
    N_ORG_US_HOUSE_SELECT_COMMITTEE_INTELLIGENCE_1975 -->|"Aktenanforderung vom 26.09.1975 zu drei Organisationen einschließlich AFSC; später präzisierter Zeitraum laut FBI-Antwort"| N_ORG_US_FBI
    N_ORG_US_ARMY -->|"FBI NOTE in der Antwort von 1975, S.197, identifiziert vier im AFSC-Zusammenhang erhaltene Source-300-Berichte als Material der US Army in Deutschland; keine pauschale Zuordnung aller Source-300-Fälle"| N_PRG_US_FBI_BUREAU_SOURCE_300
    N_ORG_US_ARMY -->|"FBI NOTE S.197: Colonel John Heiss, Security Division ACSI, bat laut Liaison Section am 03.11.1975 um Nichtfreigabe der vier AFSC-Berichte an HSC"| N_ORG_US_FBI
    N_ORG_US_FBI -->|"FBI-Antwortunterlagen vom 06.11.1975 nennen vier Source-300-Serien zum AFSC-Besuchsaustausch als nicht zur Ausschusseinsicht vorbereitet; spätere Freigabe und Rechtsgrundlage ungeklärt"| N_ORG_US_HOUSE_SELECT_COMMITTEE_INTELLIGENCE_1975
    N_ORG_US_AMERICAN_FRIENDS_SERVICE_COMMITTEE["American Friends Service Committee (AFSC)"]
    N_ORG_US_FBI_LEGAT_BONN -->|"FBI NOTE S.197: vier über Legat Bonn erhaltene Source-300-Serien behandeln Besuche zwischen AFSC-Mitgliedern und Personen in einem anderen Land; kein Erfassungsdatum, keine Straftat festgestellt"| N_ORG_US_AMERICAN_FRIENDS_SERVICE_COMMITTEE
    N_PER_GB_RUDI_STERNBERG_PLURENDEN["Rudi Sternberg (später Lord Plurenden)"]
    N_PER_GB_RUDI_STERNBERG_PLURENDEN -->|"Berger/LaPorte S. 72 Fn. 201: Dominion Export Ltd im Kontext des Vertrags von 1953 im Eigentum Lord Plurendens; genaue Beteiligung und Dauer nicht nachgewiesen"| N_ORG_GB_DOMINION_EXPORT
    N_PER_GB_ARTHUR_LEWIS["Arthur Lewis (West Ham North)"]
    N_PER_GB_ARTHUR_LEWIS -->|"Lewis berichtet im Unterhaus 24.04.1961 von gemeinsamer früherer Intervention mit Drayson zu Reisebeschränkungen eines DDR-Geschäftskontakts; Zeitpunkt, Mandat und Vergütung offen"| N_PER_GB_BURNABY_DRAYSON
    N_PER_GB_ARTHUR_LEWIS -->|"Lewis erklärt am 24.04.1961 seine Verbindung zur Halbleiterindustrie und fordert Lockerung von Exportbeschränkungen; kein Firmenname oder persönlicher Zahlungsbetrag genannt"| N_ORG_GB_HOUSE_OF_COMMONS
    N_PER_GB_G_B_H_CURRIE["G. B. H. Currie (Down North)"]
    N_PER_DE_WALTER_ULBRICHT["Walter Ulbricht"]
    N_PER_GB_G_B_H_CURRIE -->|"Currie berichtet 24.04.1961 über persönliches Treffen mit Ulbricht auf der Leipziger Frühjahrsmesse 1961 als privater Parlamentarier, ohne Regierungsmandat; eigene finanzielle Interessen an der Motion verneint"| N_PER_DE_WALTER_ULBRICHT
    N_PER_GB_ROBERT_BOOTHBY["Lord Robert Boothby"]
    N_PER_GB_ROBERT_BOOTHBY -->|"Laut Curries eigener Parlamentsaussage 24.04.1961 nahm auch Lord Boothby am Treffen mit Ulbricht und zwei Ministern teil; keine staatliche britische Delegation oder Vergütung nachgewiesen"| N_PER_DE_WALTER_ULBRICHT
    N_ORG_GB_FEDERATION_BRITISH_INDUSTRIES["Federation of British Industries (F.B.I.)"]
    N_ORG_DE_DDR_KAMMER_AUSSENHANDEL["Kammer für Außenhandel der DDR"]
    N_ORG_GB_FEDERATION_BRITISH_INDUSTRIES -->|"Currie und Rodgers benennen am 24.04.1961 die Handelsvereinbarung zwischen britischem Industrieverband und DDR-Außenhandelskammer als Alternative zu diplomatischem Abkommen; Originalvertrag nicht eingesehen"| N_ORG_DE_DDR_KAMMER_AUSSENHANDEL
    N_PER_GB_GEORGE_JEGER["George Jeger (Goole)"]
    N_PER_GB_GEORGE_JEGER -->|"Jeger legt am 12.03.1962 einen Sunday-Telegraph-Bericht vom Vortag zur Leipziger Messe vor und erhebt Privilegienbeschwerde; Pressevorwürfe nicht als Tatsachen bestätigt"| N_ORG_GB_HOUSE_OF_COMMONS
    N_ORG_GB_SUNDAY_TELEGRAPH["Sunday Telegraph"]
    N_ORG_GB_HOUSE_OF_COMMONS -->|"Speaker entscheidet am 13.03.1962, Artikel begründe prima facie keine Verletzung parlamentarischer Privilegien; kein Vorrang der Beschwerde, Sachantrag weiterhin möglich; kein Urteil über den Wahrheitsgehalt"| N_ORG_GB_SUNDAY_TELEGRAPH
    N_ORG_US_DOJ -->|"Brief 18.04.2005: US Attorney D.C. erklärt damalige Untersuchung des geplanten Gulfstream-Verkaufs für abgeschlossen und sieht zu diesem Zeitpunkt keine Grundlage für Sperre/Beschlagnahme oder AML-Verstoß. Keine allgemeine Herkunftsbescheinigung."| N_ORG_US_SIDLEY_AUSTIN_2006
    N_PER_US_JOHN_ROTH_2005["John Roth (U.S. Attorney's Office D.C., 2005)"]
    N_PER_US_JOHN_ROTH_2005 -->|"Unterzeichnet DOJ-Schreiben 18.04.2005 als AUSA und Chief Fraud & Public Corruption Section, District of Columbia."| N_ORG_US_DOJ
    N_PER_US_KENNETH_WAINSTEIN_2005["Kenneth L. Wainstein (U.S. Attorney D.C., 2005)"]
    N_PER_US_KENNETH_WAINSTEIN_2005 -->|"Im selben Schreiben als U.S. Attorney District of Columbia genannt; Roth unterzeichnet. Keine persönliche Entscheidung Wainsteins daraus abgeleitet."| N_ORG_US_DOJ
    N_PER_US_THOMAS_C_GREEN_2005["Thomas C. Green (Sidley Austin, 2005)"]
    N_PER_US_THOMAS_C_GREEN_2005 -->|"Im DOJ-Schreiben als Anwalt bei Sidley Austin Brown & Wood LLP adressiert."| N_ORG_US_SIDLEY_AUSTIN_2006
    N_ORG_GQ_REPUBLIC_2005["Republik Äquatorialguinea (Mandantenbezeichnung 2005)"]
    N_ORG_GQ_REPUBLIC_2005 -->|"Sidley Trust Transaction Detail Report, S.1434–1435, führt die Republik als Mandantin der Gulfstream-Angelegenheit; keine Feststellung wirtschaftlichen Eigentums am konkreten Vermögen."| N_ORG_US_SIDLEY_AUSTIN_2006
    N_ORG_US_GENERAL_DYNAMICS_CORPORATE_2005["General Dynamics Corporate (Buchungsbezeichnung 2005)"]
    N_ORG_US_GENERAL_DYNAMICS_CORPORATE_2005 -->|"Treuhandbericht S.1435: Eingang 01.07.2005 21.086.523,97 USD mit Buchungstext General Dynamics Corporate, am 28.07. interne Weiterbuchung. Kein Beweis ursprünglicher Finanzierung durch den Konzern; nicht additiv zu den Folgebuchungen."| N_ORG_US_SIDLEY_AUSTIN_2006
    N_ORG_US_GULFSTREAM_AEROSPACE_2005["Gulfstream Aerospace Corporation (2005)"]
    N_ORG_US_SIDLEY_AUSTIN_2006 -->|"Treuhandbericht bezeichnet Gulfstream Aerospace Corporation als Angelegenheit; Kanzleibrief dokumentiert gescheiterten Flugzeugkauf für Obiang."| N_ORG_US_GULFSTREAM_AEROSPACE_2005
    N_ORG_INT_AERO_RECORDS_TITLE_2005["Aero Records & Title Co. Escrow (2005)"]
    N_ORG_US_SIDLEY_AUSTIN_2006 -->|"250.000 USD am 08.12.2005 an Aero Records & Title Co. Escrow laut Buchungsbericht und Kanzleibrief; Teil der 21.086.523,97 USD, nicht additiv."| N_ORG_INT_AERO_RECORDS_TITLE_2005
    N_ORG_FR_MLAT_CENTRAL_AUTHORITY_2007["Französische Zentralbehörde für Strafrechtshilfe (2007)"]
    N_ORG_US_DOJ -->|"Rechtshilfeersuchen 04.09.2007 an französische Zentralbehörde; Informationsaustausch zu mutmaßlichen Geldwäsche-/Korruptionsvortaten, keine Anklage oder Verurteilung aus Ersuchen ableiten."| N_ORG_FR_MLAT_CENTRAL_AUTHORITY_2007
    N_ORG_US_ICE_2007["U.S. Immigration and Customs Enforcement (ICE, 2007)"]
    N_ORG_US_DOJ -->|"MLAT 04.09.2007 bezeichnet DOJ Fraud/Asset Forfeiture and Money Laundering Sections und ICE als ermittelnde Behörden im Obiang-Komplex."| N_ORG_US_ICE_2007
    N_ORG_US_ICE_2007 -->|"DHS/ICE 16.01.2007 fragt zu Herkunftsinstitution dreier Zahlungen über Wachovia; 17.01. interne Fallanlage hoher Priorität erbeten. Keine abgeschlossene Prüfung belegt."| N_ORG_US_WACHOVIA_BANK_2006
    N_ORG_FR_FORTIS_BANQUE_2006_2007["Fortis Banque France (2006–2007)"]
    N_ORG_FR_FORTIS_BANQUE_2006_2007 -->|"MLAT S.607 nennt zwei Transfers über Fortis Banque France am 24.11.2006 und 10.05.2007 je 199.943 USD an Berger-Treuhandkonto bei UBOC. Teil der bereits untersuchten acht Eingänge, keine Addition. Originalbankbelege offen."| N_ORG_US_BERGER_LAW_OFFICE_2004_2007
    N_ORG_FR_NATIXIS_2007["Natixis (ex Natexis Banques Populaires, 2007)"]
    N_ORG_FR_NATIXIS_2007 -->|"MLAT S.607–608 nennt zwei Transfers über Natixis 2007 (199.906,21 und 199.906,10 USD) an Berger-Treuhandkonto bei UBOC. Überlappung mit bisherigen Eingängen; keine Addition oder Deliktkenntnis."| N_ORG_US_BERGER_LAW_OFFICE_2004_2007
    N_ORG_US_GENERAL_DYNAMICS_CORPORATION_2005["General Dynamics Corporation (2005–2006)"]
    N_ORG_US_GENERAL_DYNAMICS_CORPORATION_2005 -->|"SEC-Listen 31.01.2005 und 31.01.2006: mehrere Gulfstream Aerospace Corporations jeweils 100 % Stimmrechte. Konzernzugehörigkeit, konkrete Vertragsgesellschaft nicht bestimmt; keine Deliktkenntnis abgeleitet."| N_ORG_US_GULFSTREAM_AEROSPACE_2005
    N_ORG_US_LEHMAN_PARTNERSHIP_1997["Lehman Partnership (Capital Partners III LP und verbundene Gesellschaften)"]
    N_ORG_US_L3_HOLDINGS_1997["L-3 Communications Holdings, Inc. (1997–2006)"]
    N_ORG_US_LEHMAN_PARTNERSHIP_1997 -->|"50,1 % Gründungsanteil der Lehman Partnership; zeitgebundene Beteiligung, nicht laufende Kontrolle"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_LOCKHEED_MARTIN_1997["Lockheed Martin Corporation (1997–2004)"]
    N_ORG_US_LOCKHEED_MARTIN_1997 -->|"34,9 % Gründungsanteil; keine Fortdauer unterstellt"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_L3_COMMUNICATIONS_1997["L-3 Communications Corporation (1997–2006)"]
    N_ORG_US_L3_HOLDINGS_1997 -->|"Operative Tochtergesellschaft der Holding bei Gründung"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_LEHMAN_PARTNERSHIP_1997 -->|"4,4 % Aktienbesitz am 31.12.2001; nicht mit 50,1 % von 1997 addieren"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_RAYTHEON_1994 -->|"Raytheon veräußerte 2002 die AIS-Sparte an L-3; kein Erwerb des gesamten Raytheon-Konzerns"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_L3_COMMUNICATIONS_1997 -->|"SIVAM unter den beim AIS-Erwerb übernommenen laufenden Verträgen; keine Übertragung des gesamten Hauptvertrags"| N_PRG_BR_SIVAM
    N_ORG_US_LEHMAN_BROTHERS_INC["Lehman Brothers Inc. (1997–2006)"]
    N_ORG_US_LEHMAN_BROTHERS_INC -->|"AIS-Erwerbsberatung und Organisation der Zwischenfinanzierung; keine SIVAM-Einzelzahlung"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_TITAN_CORPORATION_2005["The Titan Corporation (1999–2006)"]
    N_PER_BJ_TITAN_AGENT_2001["Benin-Vermittler im Titan-Schuldeingeständnis (nicht namentlich zugeordnet)"]
    N_ORG_US_TITAN_CORPORATION_2005 -->|"Laut Schuldeingeständnis ca.2,1 Mio. USD Zahlungen mit bekanntem Wahlkampfzweck; kein Nachweis Wissen des Präsidenten"| N_PER_BJ_TITAN_AGENT_2001
    N_ORG_BJ_OPT_2001["Office des Postes et Télécommunications (OPT), Benin"]
    N_ORG_BJ_OPT_2001 -->|"Laut Plea §24–29 Managementvergütung rückwirkend 5 auf 20 %; beanspruchter Mehrwert nicht tatsächliche Auszahlung"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_DOJ -->|"Schuldeingeständnis Bestechung, falsche Bücher und Beihilfe falsche Steuererklärung; 13 Mio. USD Strafzahlung"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_SEC_2005["U.S. Securities and Exchange Commission (Titan 2005)"]
    N_ORG_US_SEC_2005 -->|"15,479 Mio. USD Abschöpfung/Zinsen plus durch Strafzahlung erfüllte 13 Mio.; Vergleich ohne Eingeständnis oder Bestreiten SEC-Vorwürfe"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_NAVY_2005["U.S. Department of the Navy (Titan-Vereinbarung 2005)"]
    N_DOC_US_TITAN_NAVY_20050302["Titan–Navy Administrative Settlement Agreement (02.03.2005)"]
    N_ORG_US_NAVY_2005 -->|"Vereinbarung auf Grundlage der FCPA-Verfahren; Navy im Namen des DoD"| N_DOC_US_TITAN_NAVY_20050302
    N_DOC_US_TITAN_NAVY_20050302 -->|"Kein Ausschlussverfahren zu bezeichneten Taten bei Überwachung, Pflichten und vorbehaltenen weiteren Sanktionen"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_L3_COMMUNICATIONS_1997 -->|"Übernahmebedingungen sehen Bemühen um Änderungen vor; unterzeichnete Änderung nicht belegt"| N_DOC_US_TITAN_NAVY_20050302
    N_ORG_US_LEHMAN_BROTHERS_INC -->|"Verkäuferberatung: 1 Mio. USD Opinion bezahlt; 8,7 Mio. USD abschlussabhängig vereinbart, 250.000 USD bei Mandatierung darauf anrechenbar; eigener Vertrag neben Relational"| N_ORG_US_TITAN_CORPORATION_2005
    N_PER_US_ALAN_WASHKOWITZ["Alan H. Washkowitz"]
    N_PER_US_ALAN_WASHKOWITZ -->|"Managing Director laut Übernahmeprospekt"| N_ORG_US_LEHMAN_BROTHERS_INC
    N_PER_US_ALAN_WASHKOWITZ -->|"Mitglied im L-3-Verwaltungsrat persönlich laut Proxy"| N_ORG_US_L3_HOLDINGS_1997
    N_PER_US_ROBERT_MILLARD["Robert B. Millard"]
    N_PER_US_ROBERT_MILLARD -->|"Managing Director laut Übernahmeprospekt"| N_ORG_US_LEHMAN_BROTHERS_INC
    N_PER_US_ROBERT_MILLARD -->|"Mitglied im L-3-Verwaltungsrat persönlich laut Proxy"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_L3_COMMUNICATIONS_1997 -->|"Übernahme 29.07.2005 für 23,10 USD je Aktie; 2005 berichteter Transaktionswert rund 2,754 Mrd. USD netto erworbener Liquidität"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_BOFA_NA_2005["Bank of America, N.A. (L-3-Kredit 2005–2006)"]
    N_ORG_US_BOFA_NA_2005 -->|"Administrative Agent/Swing Line/LC issuer; 750 Mio. Term Loan zusätzlich zu 1 Mrd. Revolver; kein individueller Kreditanteil"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_LEHMAN_COMMERCIAL_PAPER["Lehman Commercial Paper Inc. (2002–2006)"]
    N_ORG_US_LEHMAN_COMMERCIAL_PAPER -->|"Syndizierungsagent der ergänzten Kreditfazilität; individueller Anteil offen"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_LEHMAN_BROTHERS_INC -->|"Gemeinsamer Lead Arranger und Book Manager der Kreditfazilität"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_BANC_OF_AMERICA_SECURITIES["Banc of America Securities LLC (2005)"]
    N_ORG_US_BANC_OF_AMERICA_SECURITIES -->|"Gemeinsamer Lead Arranger und Book Manager der Kreditfazilität"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_LEHMAN_BROTHERS_INC -->|"Vertreter der Erstkäufer der CODES (600 Mio. USD plus 100 Mio. Option); kein eigener Zeichnungsbetrag"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_LEHMAN_BROTHERS_INC -->|"Vertreter der Erstkäufer der 1 Mrd. USD nachrangigen Notes; kein eigener Zeichnungsbetrag"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_BANC_OF_AMERICA_SECURITIES -->|"Vertreter der Erstkäufer der CODES (600 Mio. USD plus 100 Mio. Option); kein eigener Zeichnungsbetrag"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_BANC_OF_AMERICA_SECURITIES -->|"Vertreter der Erstkäufer der 1 Mrd. USD nachrangigen Notes; kein eigener Zeichnungsbetrag"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_BEAR_STEARNS_CO["Bear, Stearns & Co. Inc. (2005)"]
    N_ORG_US_BEAR_STEARNS_CO -->|"Vertreter der Erstkäufer der CODES (600 Mio. USD plus 100 Mio. Option); kein eigener Zeichnungsbetrag"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_BEAR_STEARNS_CO -->|"Vertreter der Erstkäufer der 1 Mrd. USD nachrangigen Notes; kein eigener Zeichnungsbetrag"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_CSFB_LLC_2005["Credit Suisse First Boston LLC (2005)"]
    N_ORG_US_CSFB_LLC_2005 -->|"Vertreter der Erstkäufer der CODES (600 Mio. USD plus 100 Mio. Option); kein eigener Zeichnungsbetrag"| N_ORG_US_L3_HOLDINGS_1997
    N_ORG_US_CSFB_LLC_2005 -->|"Vertreter der Erstkäufer der 1 Mrd. USD nachrangigen Notes; kein eigener Zeichnungsbetrag"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_INSCOM_2006["U.S. Army Intelligence and Security Command (INSCOM) (2006)"]
    N_ORG_US_INSCOM_2006 -->|"Übernommener Sprachdienstleistungsvertrag; 456,5 Mio. USD berichteter Umsatz Jan–Sep 2006, Verlängerung bis 09.12.2006; kein Bankzahlungspfad"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_DDTC["Directorate of Defense Trade Controls (DDTC)"]
    N_ORG_US_DDTC -->|"Undatierter Anklageentwurf nach Titan-Erwerb: L-3 als Rechtsnachfolger für vorherige ITAR-Vorwürfe benannt; keine gerichtliche Schuldfeststellung"| N_ORG_US_L3_COMMUNICATIONS_1997
    N_ORG_US_STATE_DEPARTMENT -->|"L-3 10-Q berichtet Titan-Vereinbarung mit State Department: 1,5 Mio. USD vorgesehene Sanktionen und erneute Exportlizenzfähigkeit Titans; DDTC-Entwurf gegen L-3 separat, keine Original-Vergleichsurkunde eingesehen"| N_ORG_US_TITAN_CORPORATION_2005
    N_PER_US_STEVEN_LYNWOOD_HEAD["Steven Lynwood Head"]
    N_ORG_US_DOJ -->|"Buchführungsdelikt, Urteil 2007: sechs Monate Haft, drei Jahre supervised release, 5000 USD Geldstrafe; keine Schuld Dritter"| N_PER_US_STEVEN_LYNWOOD_HEAD
    N_ORG_XX_AFRONETWORK_LTD_1999["Afronetwork Ltd. (BCT-Vorverträge)"]
    N_ORG_XX_AFRONETWORK_LTD_1999 -->|"Partnerschaft 01.02.1996 laut späterem Rahmenprotokoll"| N_ORG_BJ_OPT_2001
    N_ORG_FR_ALCATEL_1999["Alcatel (BCT 1999–2005)"]
    N_ORG_XX_AFRONETWORK_LTD_1999 -->|"Liefer-/Dienstleistungsvertrag 31.05.1999 laut Protokoll"| N_ORG_FR_ALCATEL_1999
    N_ORG_XX_AFRONETWORK_LTD_1999 -->|"Übertragung der AFN-Vertragsposition am 28.07.1999 mit OPTB-Zustimmung"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_TITAN_CORPORATION_2005 -->|"BCT-Vertrag 17.08.1999"| N_ORG_BJ_OPT_2001
    N_ORG_US_TITAN_AFRICA_INC["Titan Africa Inc. (Benin 1999–2005)"]
    N_ORG_US_TITAN_CORPORATION_2005 -->|"100%-Tochter und Übernahme der BCT-Vertragsposition laut Protokoll/10-K"| N_ORG_US_TITAN_AFRICA_INC
    N_DOC_BJ_BCT_LOAN_1999["BCT Loan Facility Agreement (10.12.1999)"]
    N_DOC_BJ_BCT_LOAN_1999 -->|"Non-Recourse-Fazilität 30 Mrd. FCFA, später 36 Mrd.; Zins 9,5%; kein Einzelabruf als Bestechungsgeld belegt"| N_ORG_US_TITAN_AFRICA_INC
    N_ORG_BJ_OPT_2001 -->|"Garantie und Besicherung durch projektbezogene Anlagen/Einnahmen; nicht Garantie der gesamten Republik"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_FR_AFRICA_MERCHANT_BANK_1999["Africa Merchant Bank (Paris, 1999)"]
    N_ORG_FR_AFRICA_MERCHANT_BANK_1999 -->|"Arrangeur der syndizierten Projektfazilität"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_BE_BELGOLAISE_1999["Banque Belgolaise (BCT 1999–2003)"]
    N_ORG_BE_BELGOLAISE_1999 -->|"In SEC-Anlagenliste zum Vertrag 10.12.1999 benannt; keine individuelle Auszahlung oder Anteilsgröße belegt"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_BJ_BOA_BENIN_1999["Bank of Africa Benin (BCT 1999)"]
    N_ORG_BJ_BOA_BENIN_1999 -->|"In SEC-Anlagenliste zum Vertrag 10.12.1999 benannt; keine individuelle Auszahlung oder Anteilsgröße belegt"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_BJ_ECOBANK_BENIN_1999["Eco Bank Benin (BCT 1999)"]
    N_ORG_BJ_ECOBANK_BENIN_1999 -->|"In SEC-Anlagenliste zum Vertrag 10.12.1999 benannt; keine individuelle Auszahlung oder Anteilsgröße belegt"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_INT_BOAD_1999["Banque Ouest Africaine de Développement (BOAD, BCT 1999)"]
    N_ORG_INT_BOAD_1999 -->|"In SEC-Anlagenliste zum Vertrag 10.12.1999 benannt; keine individuelle Auszahlung oder Anteilsgröße belegt"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_BJ_BIB_1999["Banque Internationale du Bénin (BCT 1999)"]
    N_ORG_BJ_BIB_1999 -->|"In SEC-Anlagenliste zum Vertrag 10.12.1999 benannt; keine individuelle Auszahlung oder Anteilsgröße belegt"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_BJ_CONTINENTAL_BANK_1999["Continental Bank Benin (BCT 1999)"]
    N_ORG_BJ_CONTINENTAL_BANK_1999 -->|"In SEC-Anlagenliste zum Vertrag 10.12.1999 benannt; keine individuelle Auszahlung oder Anteilsgröße belegt"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_BE_BELGOLAISE_1999 -->|"International Agent laut indexierter Vertragswiedergabe; Originalvolltext noch offen"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_BJ_BOA_BENIN_1999 -->|"Local Agent und Bank laut Vertragswiedergabe; keine Einzelzahlung belegt"| N_DOC_BJ_BCT_LOAN_1999
    N_ORG_FR_ALCATEL_CONTRACTING_1999["Alcatel Contracting S.A. (BCT 1999)"]
    N_ORG_FR_ALCATEL_1999 -->|"95%-Tochter laut Präambel der indexierten Kreditvertragswiedergabe"| N_ORG_FR_ALCATEL_CONTRACTING_1999
    N_ORG_US_TITAN_AFRICA_INC -->|"Liefer-/Servicevertrag Phasen 2–5 abhängig von Kreditabschluss laut Vertragswiedergabe"| N_ORG_FR_ALCATEL_CONTRACTING_1999
    N_DOC_BJ_BCT_LOAN_1999 -->|"Kreditmittel dienten laut Emittent insbesondere Ausrüstung/Subunternehmerkosten Alcatels; Einzelzahlungen nicht belegt"| N_ORG_FR_ALCATEL_1999
    N_ORG_XX_AFRICAN_INVESTOR_GROUP_BCT_2000["Nicht benannte afrikanische Investorengruppe (BCT 2000)"]
    N_ORG_XX_AFRICAN_INVESTOR_GROUP_BCT_2000 -->|"18 Mio. USD tatsächlich eingegangen Oktober 2000 für Teil wirtschaftlicher Ertragsbeteiligung; Identität offen"| N_ORG_US_TITAN_CORPORATION_2005
    N_DOC_BJ_BCT_PROTOCOL_2003["BCT Protocole d'accord cadre (2003)"]
    N_ORG_BJ_OPT_2001 -->|"Vertragspartei; bedingte Übertragung und Anspruchsverzicht, keine pauschale Übernahme von Titan-Altlasten"| N_DOC_BJ_BCT_PROTOCOL_2003
    N_ORG_US_TITAN_CORPORATION_2005 -->|"Vertragspartei mit bedingtem Verzicht und 40% definierter Nettoerlöse nach Kreditrückzahlung; Wirksamkeit/Zahlungen getrennt"| N_DOC_BJ_BCT_PROTOCOL_2003
    N_ORG_US_TITAN_AFRICA_INC -->|"Mitunterzeichner der bedingten Vertragsänderung"| N_DOC_BJ_BCT_PROTOCOL_2003
    N_ORG_BE_BELGOLAISE_1999 -->|"Art. 7 des Rahmenprotokolls nennt Belgolaise-Überbrückungskredit an OPTB und dessen Abzug vom Projekterlös; Kreditdatum, Betrag und Abrufe nicht belegt"| N_ORG_BJ_OPT_2001
    N_ORG_FR_ALCATEL_1999 -->|"Alcatel-Lieferantenkredit in Art.7 als Abzug von Projektumsätzen; keine Einzelzahlung belegt"| N_DOC_BJ_BCT_PROTOCOL_2003
    N_ORG_BJ_OPT_2001 -->|"11 Mio. USD laut FY2004 10-K am 31.12.2003 erhalten; keine identische Bestechungszahlung"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_BJ_OPT_2001 -->|"Weitere 3,4 Mio. USD im Juli 2005 laut Q2-Filing tatsächlich erhalten; Vergleichsrest 10,9 Mio."| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_RELATIONAL_ADVISORS_2005["Relational Advisors LLC (Titan 2003–2005)"]
    N_ORG_US_RELATIONAL_ADVISORS_2005 -->|"Exklusiver Verkäuferberater im gescheiterten Lockheed-Deal; 750.000 und 500.000 USD Opinion-Gebühren bezahlt"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_RELATIONAL_ADVISORS_2005 -->|"Co-Berater: 500.000 USD Opinion nach Anrechnung des jährlichen Retainers bezahlt; weitere ca. 8,7 Mio. USD separat vereinbart (0,325 % des Transaktionswerts)"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_TITAN_RELATIONAL_FUND_2005["Nicht namentlich bestimmter Fonds (Titan/Relational, 2005)"]
    N_ORG_US_TITAN_CORPORATION_2005 -->|"Ca.40% LP-Anteil laut Proxy; keine Beteiligungsidentität mit Fondsmanager"| N_ORG_US_TITAN_RELATIONAL_FUND_2005
    N_ORG_US_TITAN_INVESTMENT_PARTNERS_LLC["Titan Investment Partners LLC (2003–2005)"]
    N_ORG_US_TITAN_INVESTMENT_PARTNERS_LLC -->|"Verwaltet den nicht namentlich identifizierten Fonds laut Proxy"| N_ORG_US_TITAN_RELATIONAL_FUND_2005
    N_PER_US_GENE_W_RAY["Gene W. Ray"]
    N_PER_US_GENE_W_RAY -->|"CEO laut Proxy 2005"| N_ORG_US_TITAN_CORPORATION_2005
    N_ORG_US_RELATIONAL_INVESTORS_LLC["Relational Investors LLC (2005)"]
    N_PER_US_GENE_W_RAY -->|"LP-Investment in von Relational Investors verwalteter Anlage; weniger als 0,01% der gesamten verwalteten Gelder laut Proxy"| N_ORG_US_RELATIONAL_INVESTORS_LLC
    N_ORG_DE_AUSWAERTIGES_AMT_2018_2019["Auswärtiges Amt (ECFR 2018/19)"]
    N_ORG_INT_ECFR_GROUP_2018_2019["European Council on Foreign Relations (ECFR, Förder- und Bilanzkontext 2018/19)"]
    N_ORG_DE_AUSWAERTIGES_AMT_2018_2019 -->|"AA-Förderung 2019 laut BT: Russia Strategy Group 51.753,60 EUR, Russia’s Next Generation 14.998,20 EUR, EU Strategic Autonomy 30.384 EUR. UK-Audit: 51.754, 20.131 (New European security architecture), 30.384 (European Sovereignty Phase II). Überlappende Angaben, keine Addition; Zuordnung der abweichenden Positionen und juristischer Bescheidempfänger offen."| N_ORG_INT_ECFR_GROUP_2018_2019
    N_ORG_DE_AUSWAERTIGES_AMT_2018_2019 -->|"Note 14: India Strategy Group 40.000 EUR und Russia Strategy Group 41.733 EUR zweckgebundene Einnahmen/Aufwendungen 2018; nicht Teil der 2019er Beträge."| N_ORG_INT_ECFR_GROUP_2018_2019
    N_ORG_FR_MFA_2019["Französisches Außenministerium (ECFR 2019)"]
    N_ORG_FR_MFA_2019 -->|"Note 13: Russia Strategy Group 2019, 30.000 EUR; derselbe Projektname wie beim AA. Kein gemeinsamer Weisungsvertrag belegt."| N_ORG_INT_ECFR_GROUP_2018_2019
    N_ORG_US_MICROSOFT_2019["Microsoft (ECFR 2019)"]
    N_ORG_US_MICROSOFT_2019 -->|"Note 13: Trust and Security in Cyberspace, 28.982 EUR; keine Feststellung eines gemeinsamen Projekts mit den Außenministerien."| N_ORG_INT_ECFR_GROUP_2018_2019
    N_ORG_DE_KAS_2019["Konrad-Adenauer-Stiftung (ECFR 2019)"]
    N_ORG_DE_KAS_2019 -->|"Note 13: AI & autonomy in warfare, 27.216 EUR; keine konkrete politische Wirkung belegt."| N_ORG_INT_ECFR_GROUP_2018_2019
    N_ORG_UK_ECFR_CHARITY_1143536["European Council on Foreign Relations (UK Charity 1143536)"]
    N_ORG_UK_ECFR_CHARITY_1143536 -->|"Britischer Charity-Abschluss 2019 dokumentiert die ECFR-Gruppenstruktur und zweckgebundene Förderkonten; kein Nachweis, welcher Rechtsträger einen bestimmten deutschen Förderbescheid erhielt."| N_ORG_INT_ECFR_GROUP_2018_2019
    N_ORG_DE_ECFR_GMBH_128119B["ECFR Deutschland GmbH (128119B)"]
    N_ORG_UK_ECFR_CHARITY_1143536 -->|"Note 9 klassifiziert die GmbH als subsidiary by virtue of common control; keine unmittelbare Aussage über die Eigentumsquote oder Steuerung durch externe Förderer."| N_ORG_DE_ECFR_GMBH_128119B
    N_ORG_DE_ECFR_EV_37797B["European Council on Foreign Relations (ECFR) e.V. (VR 37797 B)"]
    N_ORG_UK_ECFR_CHARITY_1143536 -->|"Note 9 klassifiziert den deutschen Verein als connected association, VR 37797 B; keine rechtliche Gleichsetzung mit der GmbH."| N_ORG_DE_ECFR_EV_37797B
    N_ORG_DE_ECFR_EV_37797B -->|"Note 9: Die von zwei Direktoren der britischen Charity für ECFR gehaltenen Anteile an der GmbH wurden Ende 2019 auf den deutschen Verein übertragen; Anzahl und Quote im Text nicht angegeben."| N_ORG_DE_ECFR_GMBH_128119B
```

[Zur Relationstabelle](network.md)
