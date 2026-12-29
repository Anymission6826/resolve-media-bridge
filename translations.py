"""UI texts. To add a language, copy the "en" block and translate the values.

Keep the {placeholders} unchanged.
"""

KEYS = (
    "name no_project_title no_project drop project pick_title videos open_folder usage "
    "connected disconnected remove retry cancel queued preparing converting estimate "
    "note_10bit note_hdr waiting_resolve waiting_project importing done cancelled error "
    "e_source_missing e_start e_unreadable e_space e_decoder e_convert e_rejected "
    "running quit_title quit missing_title missing").split()

_TEXTS = {}

_TEXTS["en"] = [
    "English", "No project",
    "In Resolve, run Workspace → Scripts → Resolve Media Bridge to load the project list.",
    "Drop video or audio files here, or click to choose them", "Project", "Choose files", "Video and audio",
    "Open folder", "Converted files: {used} GB · free space: {free} GB",
    "● Resolve connected · open project: {project}",
    "○ Not connected · in Resolve, run Workspace → Scripts → Resolve Media Bridge",
    "Remove", "Try again", "Cancel", "Queued", "Preparing conversion…",
    "Converting {percent}% · speed {speed}× · {left} left · {info}",
    "estimated {size} GB", "10-bit source, 8-bit output (choose HQX to keep 10-bit)",
    "HDR source, check the colours in Resolve",
    "Converted · waiting for Resolve to connect",
    "Converted · waiting until you open project “{project}” in Resolve",
    "Importing into Resolve…", "Done · in project “{project}”", "Cancelled",
    "Error: {message}", "The original file no longer exists.", "Cannot start {program}.",
    "The file cannot be read. {detail}",
    "Not enough space: about {size} GB plus a 1 GB reserve is needed.",
    "Decoder missing, install the full FFmpeg (RPM Fusion). {detail}",
    "Conversion failed. {detail}", "Resolve rejected the file.",
    "The application is already running.", "Conversion in progress",
    "Quit? The unfinished conversion will start over next time.",
    "FFmpeg is missing", "Not found: {names}"]

_TEXTS["cs"] = [
    "Čeština", "Chybí projekt",
    "V Resolve spusť Workspace → Scripts → Resolve Media Bridge, aby se načetl seznam projektů.",
    "Přetáhni sem videa nebo zvuk, nebo klikni a vyber je", "Projekt", "Vyber soubory", "Video a zvuk",
    "Otevřít složku", "Převedené soubory: {used} GB · volné místo: {free} GB",
    "● Resolve připojen · otevřený projekt: {project}",
    "○ Nepřipojeno · v Resolve spusť Workspace → Scripts → Resolve Media Bridge",
    "Odebrat", "Zkusit znovu", "Zrušit", "Ve frontě", "Připravuji převod…",
    "Převádím {percent} % · rychlost {speed}× · zbývá {left} · {info}",
    "odhad {size} GB", "zdroj je 10bit, výstup 8bit (pro 10bit zvol HQX)",
    "HDR zdroj, barvy v Resolve zkontroluj",
    "Převedeno · čeká na připojení Resolve",
    "Převedeno · čeká, až v Resolve otevřeš projekt „{project}“",
    "Importuji do Resolve…", "Hotovo · v projektu „{project}“", "Zrušeno",
    "Chyba: {message}", "Původní soubor už neexistuje.", "Nejde spustit {program}.",
    "Soubor nejde přečíst. {detail}",
    "Málo místa, potřeba je asi {size} GB a 1 GB rezerva.",
    "Chybí dekodér, nainstaluj plný FFmpeg (RPM Fusion). {detail}",
    "Převod selhal. {detail}", "Resolve soubor odmítl.",
    "Aplikace už běží.", "Probíhá převod",
    "Ukončit? Rozdělaný převod začne příště od začátku.",
    "Chybí FFmpeg", "Nenalezeno: {names}"]

_TEXTS["sk"] = [
    "Slovenčina", "Chýba projekt",
    "V Resolve spusti Workspace → Scripts → Resolve Media Bridge, aby sa načítal zoznam projektov.",
    "Pretiahni sem videá alebo zvuk, alebo klikni a vyber ich", "Projekt", "Vyber súbory", "Video a zvuk",
    "Otvoriť priečinok", "Prevedené súbory: {used} GB · voľné miesto: {free} GB",
    "● Resolve pripojený · otvorený projekt: {project}",
    "○ Nepripojené · v Resolve spusti Workspace → Scripts → Resolve Media Bridge",
    "Odobrať", "Skúsiť znova", "Zrušiť", "V rade", "Pripravujem prevod…",
    "Prevádzam {percent} % · rýchlosť {speed}× · zostáva {left} · {info}",
    "odhad {size} GB", "zdroj je 10bit, výstup 8bit (pre 10bit zvoľ HQX)",
    "HDR zdroj, farby v Resolve skontroluj",
    "Prevedené · čaká na pripojenie Resolve",
    "Prevedené · čaká, kým v Resolve otvoríš projekt „{project}“",
    "Importujem do Resolve…", "Hotovo · v projekte „{project}“", "Zrušené",
    "Chyba: {message}", "Pôvodný súbor už neexistuje.", "Nedá sa spustiť {program}.",
    "Súbor sa nedá prečítať. {detail}",
    "Málo miesta, potrebných je asi {size} GB a 1 GB rezerva.",
    "Chýba dekodér, nainštaluj plný FFmpeg (RPM Fusion). {detail}",
    "Prevod zlyhal. {detail}", "Resolve súbor odmietol.",
    "Aplikácia už beží.", "Prebieha prevod",
    "Ukončiť? Rozpracovaný prevod začne nabudúce od začiatku.",
    "Chýba FFmpeg", "Nenájdené: {names}"]

_TEXTS["de"] = [
    "Deutsch", "Kein Projekt",
    "Starte in Resolve Workspace → Scripts → Resolve Media Bridge, um die Projektliste zu laden.",
    "Video- oder Audiodateien hierher ziehen oder zum Auswählen klicken", "Projekt", "Dateien auswählen", "Video und Audio", "Ordner öffnen", "Konvertierte Dateien: {used} GB · frei: {free} GB",
    "● Resolve verbunden · geöffnetes Projekt: {project}",
    "○ Nicht verbunden · starte in Resolve Workspace → Scripts → Resolve Media Bridge",
    "Entfernen", "Erneut versuchen", "Abbrechen", "In der Warteschlange",
    "Konvertierung wird vorbereitet…",
    "Konvertiere {percent} % · Tempo {speed}× · noch {left} · {info}",
    "geschätzt {size} GB", "10-Bit-Quelle, 8-Bit-Ausgabe (für 10 Bit HQX wählen)",
    "HDR-Quelle, Farben in Resolve prüfen",
    "Konvertiert · wartet auf die Verbindung mit Resolve",
    "Konvertiert · wartet, bis du das Projekt „{project}“ in Resolve öffnest",
    "Import in Resolve…", "Fertig · im Projekt „{project}“", "Abgebrochen",
    "Fehler: {message}", "Die Originaldatei existiert nicht mehr.",
    "{program} kann nicht gestartet werden.", "Die Datei kann nicht gelesen werden. {detail}",
    "Zu wenig Speicher: etwa {size} GB plus 1 GB Reserve nötig.",
    "Decoder fehlt, installiere das vollständige FFmpeg (RPM Fusion). {detail}",
    "Konvertierung fehlgeschlagen. {detail}", "Resolve hat die Datei abgelehnt.",
    "Die Anwendung läuft bereits.", "Konvertierung läuft",
    "Beenden? Die laufende Konvertierung beginnt beim nächsten Mal von vorn.",
    "FFmpeg fehlt", "Nicht gefunden: {names}"]

_TEXTS["pl"] = [
    "Polski", "Brak projektu",
    "W Resolve uruchom Workspace → Scripts → Resolve Media Bridge, aby wczytać listę projektów.",
    "Przeciągnij tu filmy lub dźwięk albo kliknij, aby wybrać", "Projekt", "Wybierz pliki", "Wideo i dźwięk",
    "Otwórz folder", "Przekonwertowane pliki: {used} GB · wolne miejsce: {free} GB",
    "● Resolve połączony · otwarty projekt: {project}",
    "○ Brak połączenia · w Resolve uruchom Workspace → Scripts → Resolve Media Bridge",
    "Usuń", "Spróbuj ponownie", "Anuluj", "W kolejce", "Przygotowuję konwersję…",
    "Konwertuję {percent}% · szybkość {speed}× · pozostało {left} · {info}",
    "szacunkowo {size} GB", "źródło 10-bit, wynik 8-bit (dla 10-bit wybierz HQX)",
    "źródło HDR, sprawdź kolory w Resolve",
    "Przekonwertowano · czeka na połączenie z Resolve",
    "Przekonwertowano · czeka, aż otworzysz w Resolve projekt „{project}”",
    "Importuję do Resolve…", "Gotowe · w projekcie „{project}”", "Anulowano",
    "Błąd: {message}", "Oryginalny plik już nie istnieje.",
    "Nie można uruchomić {program}.", "Nie można odczytać pliku. {detail}",
    "Za mało miejsca: potrzeba około {size} GB i 1 GB rezerwy.",
    "Brak dekodera, zainstaluj pełny FFmpeg (RPM Fusion). {detail}",
    "Konwersja nie powiodła się. {detail}", "Resolve odrzucił plik.",
    "Aplikacja już działa.", "Trwa konwersja",
    "Zakończyć? Niedokończona konwersja zacznie się następnym razem od nowa.",
    "Brak FFmpeg", "Nie znaleziono: {names}"]

_TEXTS["es"] = [
    "Español", "Sin proyecto",
    "En Resolve, ejecuta Workspace → Scripts → Resolve Media Bridge para cargar los proyectos.",
    "Arrastra vídeo o audio aquí o haz clic para elegirlos", "Proyecto", "Elegir archivos", "Vídeo y audio",
    "Abrir carpeta", "Archivos convertidos: {used} GB · espacio libre: {free} GB",
    "● Resolve conectado · proyecto abierto: {project}",
    "○ Sin conexión · en Resolve, ejecuta Workspace → Scripts → Resolve Media Bridge",
    "Quitar", "Reintentar", "Cancelar", "En cola", "Preparando la conversión…",
    "Convirtiendo {percent} % · velocidad {speed}× · quedan {left} · {info}",
    "estimado {size} GB", "origen de 10 bits, salida de 8 bits (elige HQX para 10 bits)",
    "origen HDR, revisa los colores en Resolve",
    "Convertido · esperando la conexión con Resolve",
    "Convertido · esperando a que abras el proyecto «{project}» en Resolve",
    "Importando en Resolve…", "Listo · en el proyecto «{project}»", "Cancelado",
    "Error: {message}", "El archivo original ya no existe.", "No se puede iniciar {program}.",
    "No se puede leer el archivo. {detail}",
    "Espacio insuficiente: se necesitan unos {size} GB más 1 GB de reserva.",
    "Falta el decodificador, instala FFmpeg completo (RPM Fusion). {detail}",
    "La conversión ha fallado. {detail}", "Resolve ha rechazado el archivo.",
    "La aplicación ya está abierta.", "Conversión en curso",
    "¿Salir? La conversión sin terminar empezará de nuevo la próxima vez.",
    "Falta FFmpeg", "No encontrado: {names}"]

_TEXTS["fr"] = [
    "Français", "Aucun projet",
    "Dans Resolve, lancez Workspace → Scripts → Resolve Media Bridge pour charger les projets.",
    "Déposez des vidéos ou de l’audio ici, ou cliquez pour choisir", "Projet", "Choisir des fichiers", "Vidéo et audio", "Ouvrir le dossier", "Fichiers convertis : {used} Go · espace libre : {free} Go",
    "● Resolve connecté · projet ouvert : {project}",
    "○ Non connecté · dans Resolve, lancez Workspace → Scripts → Resolve Media Bridge",
    "Retirer", "Réessayer", "Annuler", "En attente", "Préparation de la conversion…",
    "Conversion {percent} % · vitesse {speed}× · reste {left} · {info}",
    "estimation {size} Go", "source 10 bits, sortie 8 bits (choisissez HQX pour 10 bits)",
    "source HDR, vérifiez les couleurs dans Resolve",
    "Converti · en attente de la connexion à Resolve",
    "Converti · en attente de l’ouverture du projet « {project} » dans Resolve",
    "Importation dans Resolve…", "Terminé · dans le projet « {project} »", "Annulé",
    "Erreur : {message}", "Le fichier original n’existe plus.",
    "Impossible de lancer {program}.", "Impossible de lire le fichier. {detail}",
    "Espace insuffisant : il faut environ {size} Go plus 1 Go de réserve.",
    "Décodeur manquant, installez FFmpeg complet (RPM Fusion). {detail}",
    "La conversion a échoué. {detail}", "Resolve a refusé le fichier.",
    "L’application est déjà ouverte.", "Conversion en cours",
    "Quitter ? La conversion inachevée recommencera la prochaine fois.",
    "FFmpeg est absent", "Introuvable : {names}"]

_TEXTS["uk"] = [
    "Українська", "Немає проєкту",
    "У Resolve запустіть Workspace → Scripts → Resolve Media Bridge, щоб завантажити проєкти.",
    "Перетягніть сюди відео чи аудіо або натисніть, щоб вибрати", "Проєкт", "Виберіть файли", "Відео та аудіо",
    "Відкрити теку", "Перетворені файли: {used} ГБ · вільно: {free} ГБ",
    "● Resolve під’єднано · відкритий проєкт: {project}",
    "○ Не під’єднано · у Resolve запустіть Workspace → Scripts → Resolve Media Bridge",
    "Прибрати", "Спробувати знову", "Скасувати", "У черзі", "Готую перетворення…",
    "Перетворення {percent}% · швидкість {speed}× · залишилось {left} · {info}",
    "приблизно {size} ГБ", "джерело 10 біт, результат 8 біт (для 10 біт виберіть HQX)",
    "джерело HDR, перевірте кольори в Resolve",
    "Перетворено · очікує під’єднання Resolve",
    "Перетворено · очікує, доки ви відкриєте в Resolve проєкт «{project}»",
    "Імпорт у Resolve…", "Готово · у проєкті «{project}»", "Скасовано",
    "Помилка: {message}", "Оригінального файлу більше немає.",
    "Не вдається запустити {program}.", "Не вдається прочитати файл. {detail}",
    "Замало місця: потрібно близько {size} ГБ і 1 ГБ резерву.",
    "Бракує декодера, встановіть повний FFmpeg (RPM Fusion). {detail}",
    "Перетворення не вдалося. {detail}", "Resolve відхилив файл.",
    "Застосунок уже запущено.", "Триває перетворення",
    "Вийти? Незавершене перетворення наступного разу почнеться спочатку.",
    "Бракує FFmpeg", "Не знайдено: {names}"]

LANGUAGES = {code: dict(zip(KEYS, values, strict=True)) for code, values in _TEXTS.items()}
