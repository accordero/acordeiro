# -*- coding: utf-8 -*-
"""All site copy, per language. Edit text here, then run build.py."""

CFG = {
    "domain": "https://acordeiro.ch",      # change once, everything follows
    "brand": "GC Cordeiro",
    "phone_display": "+41 76 290 40 28",
    "phone_tel": "+41762904028",
    "wa": "41762904028",
    "email": "info@acordeiro.ch",
    "year": "2026",
    "country": "Switzerland",
    "country_code": "CH",
}

LANGS = ["fr", "en", "es"]
HREFLANG = {"fr": "fr-CH", "en": "en-CH", "es": "es-CH"}
OG_LOCALE = {"fr": "fr_CH", "en": "en_GB", "es": "es_ES"}
LANG_LABEL = {"fr": "FR", "en": "EN", "es": "ES"}
LANG_NAME = {"fr": "Français", "en": "English", "es": "Español"}

SERVICES = ["moving", "cleaning", "renovation", "clearout"]
SLUGS = {
    "moving":     {"fr": "demenagement", "en": "moving",     "es": "mudanzas"},
    "cleaning":   {"fr": "nettoyage",    "en": "cleaning",   "es": "limpieza"},
    "renovation": {"fr": "renovation",   "en": "renovation", "es": "renovacion"},
    "clearout":   {"fr": "debarras",     "en": "clearance",  "es": "vaciado"},
}
ICON = {"moving": "truck", "cleaning": "bucket", "renovation": "roller", "clearout": "boxout"}

# image key -> used across pages
SVC_IMG = {
    "moving":     {"card": "moving-boxes-room",     "hero": "moving-wrapped-furniture", "strip": ["moving-truck-loaded", "moving-boxes-room", "moving-boxes-stacked"]},
    "cleaning":   {"card": "tile-floor-marble",     "hero": "tile-floor-marble",        "strip": ["cleaning-floor-machine", "kitchen-clean", "oak-floor-empty-room"]},
    "renovation": {"card": "living-room-renovated", "hero": "living-room-renovated",    "strip": ["parquet-after", "wall-tiling", "patio-tiles"]},
    "clearout":   {"card": "clearout-apartment",    "hero": "clearout-apartment",       "strip": ["moving-truck-loaded-2", "moving-boxes-stacked", "oak-floor-empty-room"]},
}

T = {}

# ---------------------------------------------------------------- FRANÇAIS (Suisse)
T["fr"] = {
    "brand_sub": "Déménagement · Nettoyage · Rénovation",
    "skip": "Aller au contenu",
    "menu": "Menu",
    "nav": [("services", "Services"), ("realisations", "Réalisations"), ("regions", "Régions"), ("faq", "FAQ"), ("contact", "Contact")],
    "ids": {"services": "services", "realisations": "realisations", "regions": "regions", "faq": "faq", "contact": "contact"},
    "cta": "Devis gratuit",
    "cta_long": "Demander un devis",
    "wa_btn": "Écrire sur WhatsApp",
    "see_service": "Voir le service",
    "home": "Accueil",
    "home_title": "Déménagement, nettoyage et rénovation en Suisse | GC Cordeiro",
    "home_desc": "Déménageurs, nettoyage de fin de bail, rénovation et débarras partout en Suisse. Une seule équipe et un prix fixe écrit. Devis gratuit.",
    "hero_h1": 'Déménagement, nettoyage et rénovation <span class="hl">partout en Suisse</span>',
    "hero_lead": "Une seule équipe emballe, transporte, nettoie et remet à neuf. Vous avez un seul contact et un prix fixe, écrit avant de commencer.",
    "proof": ["Meubles emballés et étiquetés pièce par pièce", "Prix fixe écrit, sans frais cachés", "Appartement rendu propre, prêt pour l'état des lieux"],
    "hero_note_b": "Étiqueté par pièce",
    "hero_note": "Chaque meuble est emballé et marqué selon la pièce où il va.",
    "hero_alt": "Meubles emballés sous film et étiquetés par pièce avant un déménagement",
    "hero_inset_alt": "Camion de déménagement chargé de cartons identifiés",

    "svc_h2": "Quatre services, un seul interlocuteur",
    "svc_lead": "Prenez un service ou combinez-les. Vous gérez un seul rendez-vous au lieu de quatre.",

    "band_h2": "Vous déménagez ? On s'occupe des deux logements.",
    "band_lead": "Un seul calendrier pour tout, sans coordonner quatre entreprises.",
    "flow": [
        ("Avant", "Débarras", "On trie et on évacue ce que vous ne gardez pas."),
        ("Le jour J", "Déménagement", "Emballage, chargement, transport et installation."),
        ("Après le départ", "Nettoyage", "L'ancien logement est nettoyé pour l'état des lieux."),
        ("Dans le nouveau", "Rénovation", "Peinture, sols ou carrelage avant d'emménager."),
    ],
    "band_foot": "Un seul devis pour tout le projet.",

    "steps_h2": "Comment ça se passe",
    "steps": [
        ("Vous nous écrivez", "Envoyez quelques photos ou une courte vidéo sur WhatsApp. Une visite est aussi possible."),
        ("Vous recevez un prix fixe", "Devis écrit et détaillé : ce qui est inclus, la date et le prix total."),
        ("On fait le travail", "L'équipe arrive à l'heure prévue. Vous vérifiez tout avant notre départ."),
    ],

    "work_h2": "Nos chantiers récents",
    "work_lead": "Photos réelles de nos équipes, sans retouche.",
    "before": "Avant", "after": "Après",
    "ba_alt_before": "Parquet usé avant ponçage", "ba_alt_after": "Parquet poncé et vitrifié, fini brillant",
    "work": [
        ("tile-floor-marble", "Carrelage grand format, effet marbre"),
        ("living-room-renovated", "Séjour rénové, parquet de chêne"),
        ("wall-tiling", "Mur de douche carrelé"),
        ("patio-tiles", "Terrasse en dalles de grès cérame"),
        ("moving-truck-loaded", "Camion chargé, chaque carton identifié"),
        ("groundwork-team", "Préparation du sol sous un couvert à voiture"),
        ("painting-protection", "Sols protégés avant la peinture"),
        ("moving-boxes-room", "Pièce emballée, prête au départ"),
    ],

    "areas_h2": "On intervient partout en Suisse",
    "areas_lead": "Déménagements dans la même ville, d'une ville à l'autre et entre cantons. Nettoyage, rénovation et débarras sur place.",
    "areas_note": "Votre localité n'est pas dans la liste ? Écrivez-nous pour confirmer la date.",
    "provinces": [
        ("Genève", "Genève, Carouge, Vernier, Lancy, Meyrin, Onex"),
        ("Vaud", "Lausanne, Nyon, Morges, Vevey, Montreux, Yverdon-les-Bains"),
        ("Valais", "Sion, Martigny, Monthey, Sierre"),
        ("Fribourg, Neuchâtel, Jura", "Fribourg, Bulle, Neuchâtel, La Chaux-de-Fonds, Delémont"),
        ("Berne et Nord-Ouest", "Berne, Bienne, Bâle, Soleure, Aarau"),
        ("Zurich, Centre et Tessin", "Zurich, Lucerne, Zoug, Saint-Gall, Lugano"),
    ],

    "faq_h2": "Questions fréquentes",
    "faq_lead": "Une autre question ? Écrivez-nous sur WhatsApp.",
    "faq": [
        ("Combien coûte un déménagement ?", "Le prix dépend du volume, de la distance, des étages et de l'accès. Envoyez-nous des photos des pièces : vous recevez un devis écrit avec le prix total avant de confirmer."),
        ("Fournissez-vous les cartons et le matériel d'emballage ?", "Oui. Cartons, couvertures, film, ruban et protection des sols sont fournis. Vous pouvez aussi emballer vous-même et nous confier le transport."),
        ("Pouvez-vous faire le nettoyage le jour même du déménagement ?", "Oui. Dès que le logement est vide, l'équipe de nettoyage prend le relais. Vous rendez l'appartement à la régie le jour même."),
        ("Déménagez-vous d'un canton à l'autre ?", "Oui, partout en Suisse. On planifie le trajet, la date de livraison et l'installation à l'arrivée."),
        ("Combien de temps à l'avance faut-il réserver ?", "Deux à trois semaines en général. Pour les fins de mois et les termes officiels de déménagement, réservez le plus tôt possible."),
        ("Dans quelles langues pouvez-vous nous servir ?", "En français, en anglais et en espagnol."),
    ],

    "contact_h2": "Parlez-nous de votre projet",
    "contact_lead": "Quelques photos suffisent pour un devis précis. Le plus rapide : WhatsApp.",
    "ch_wa": ("WhatsApp", "Photos, vidéos et réponses rapides"),
    "ch_tel": "Téléphone",
    "ch_mail": "E-mail",
    "f_name": "Nom", "f_contact": "Téléphone ou e-mail", "f_service": "Service", "f_city": "Localité",
    "f_date": "Date souhaitée", "f_msg": "Détails", "f_choose": "Choisir…", "f_multi": "Plusieurs services",
    "f_msg_ph": "Ex. : 3,5 pièces au 2e étage, de Lausanne à Genève, environ 30 cartons",
    "f_city_ph": "Ex. : Lausanne",
    "f_send": "Envoyer la demande", "f_wa": "WhatsApp",
    "f_hint": "Votre demande arrive directement dans notre boîte e-mail. Nous vous répondons par téléphone ou par e-mail.",
    "f_sending": "Envoi…", "f_ok": "Merci ! Votre demande est envoyée. Nous vous répondons rapidement.",
    "f_err": "L'envoi a échoué. Réessayez ou écrivez-nous sur WhatsApp.",
    "f_greet": "Bonjour, je souhaite un devis.",
    "f_subject": "Demande de devis",
    "f_service_err": "Choisissez un service",

    "ftr_blurb": "Déménagement, nettoyage, rénovation et débarras partout en Suisse. Une seule équipe, du premier carton à la remise des clés.",
    "ftr_services": "Services", "ftr_company": "Entreprise", "ftr_contact": "Contact",
    "rights": "Tous droits réservés.",

    # service pages
    "incl_h2": "Ce qui est inclus",
    "where_h2": "Où on intervient",
    "where_txt": "Partout en Suisse, notamment à Genève, Lausanne, Nyon, Montreux, Sion, Fribourg, Neuchâtel, Berne, Bâle et Zurich.",
    "where_link": "Voir toutes les régions",
    "related_h2": "Combinez avec",
    "cta_h2": "Recevez votre prix fixe",
    "cta_p": "Envoyez quelques photos, on vous répond avec un devis écrit.",

    "svc": {
        "moving": {
            "name": "Déménagement",
            "short": "Privé et entreprise, en Suisse et à l'international.",
            "ticks": ["Emballage et matériel fournis", "Démontage et remontage des meubles", "Cartons identifiés par pièce"],
            "title": "Déménageurs en Suisse, local et intercantonal | GC Cordeiro",
            "desc": "Déménagement privé et d'entreprise partout en Suisse : emballage, démontage, transport et installation. Prix fixe écrit. Devis gratuit.",
            "h1": "Déménagement privé et d'entreprise partout en Suisse",
            "lead": "On emballe, on démonte, on transporte et on réinstalle. Chaque carton est identifié selon la pièce d'arrivée.",
            "hero_alt": "Meubles emballés et étiquetés, prêts pour le déménagement",
            "incl": [
                ("Emballage complet", "Cartons, couvertures, film et ruban fournis. Vaisselle et objets fragiles emballés à part."),
                ("Démontage et remontage", "Lits, tables, armoires et étagères démontés puis réinstallés chez vous."),
                ("Étiquetage par pièce", "Chaque carton et chaque meuble sont marqués selon la pièce d'arrivée."),
                ("Protection des lieux", "Sols, cadres de porte et cages d'escalier protégés dans les deux logements."),
                ("Local et intercantonal", "Dans la même ville, d'une ville à l'autre ou d'un canton à l'autre."),
                ("Bureaux et commerces", "Déménagement en soirée ou le week-end pour limiter l'arrêt de vos activités."),
            ],
            "strip_alt": ["Camion chargé de cartons et de meubles emballés", "Pièce emballée avant le départ", "Cartons empilés et meubles protégés"],
            "faq": [
                ("Combien de déménageurs viennent le jour J ?", "Ça dépend du volume. Le devis précise le nombre de personnes, le camion et la durée prévue."),
                ("Déménagez-vous les objets lourds ou fragiles ?", "Oui : électroménager, miroirs, œuvres et meubles massifs. Signalez-les dans votre demande pour qu'on prévoie le bon matériel."),
                ("Une fin de mois, c'est possible ?", "Oui, mais les places partent vite. Réservez dès que vous connaissez votre date."),
            ],
        },
        "cleaning": {
            "name": "Nettoyage",
            "short": "Fin de bail, nettoyage complet et après travaux.",
            "ticks": ["Prêt pour l'état des lieux", "Poussière de chantier retirée", "Produits et équipement fournis"],
            "title": "Nettoyage de fin de bail et après travaux | GC Cordeiro",
            "desc": "Nettoyage de fin de bail, nettoyage complet et après travaux partout en Suisse. Appartement rendu prêt pour l'état des lieux. Devis gratuit.",
            "h1": "Nettoyage de fin de bail, nettoyage complet et après travaux",
            "lead": "On rend le logement prêt pour l'état des lieux ou l'emménagement. Cuisine, salle de bain, vitres et sols inclus.",
            "hero_alt": "Sol en carrelage effet marbre propre et brillant",
            "incl": [
                ("Fin de bail", "Appartement nettoyé à fond avant l'état des lieux avec la régie."),
                ("Après travaux", "Poussière fine, résidus de peinture et de joints retirés de toutes les surfaces."),
                ("Cuisine", "Armoires, four, hotte, frigo et crédence dégraissés, dedans comme dehors."),
                ("Salle de bain", "Calcaire, joints, robinetterie et miroirs traités."),
                ("Sols", "Aspiration, lavage et entretien adaptés au revêtement : parquet, carrelage, vinyle."),
                ("Vitres et détails", "Fenêtres, stores, rebords, plinthes et portes nettoyés."),
            ],
            "strip_alt": ["Nettoyage d'un sol à la machine", "Cuisine nettoyée et dégraissée", "Pièce vide et propre, parquet en bois"],
            "faq": [
                ("Apportez-vous les produits et l'équipement ?", "Oui. Produits, aspirateurs et machines à sol sont fournis."),
                ("Combien de temps dure un nettoyage de fin de bail ?", "De quelques heures à une journée selon la taille et l'état du logement. Le devis indique la durée prévue."),
                ("Faut-il être sur place ?", "Non. Laissez-nous les clés et vérifiez à la fin, en personne ou par photos."),
            ],
        },
        "renovation": {
            "name": "Rénovation",
            "short": "Sols, peinture, carrelage et aménagement extérieur.",
            "ticks": ["Ponçage et vitrification de parquets", "Peinture intérieure soignée", "Carrelage, murs et terrasses"],
            "title": "Rénovation : parquet, peinture, carrelage | GC Cordeiro",
            "desc": "Ponçage de parquet, peinture, pose de carrelage et aménagement extérieur partout en Suisse. Prix fixe écrit et chantier laissé propre.",
            "h1": "Rénovation : sols, peinture, carrelage et extérieur",
            "lead": "Des travaux bien finis, dans les délais annoncés, avec un chantier propre à la fin.",
            "hero_alt": "Séjour rénové avec parquet de chêne clair et grande baie vitrée",
            "incl": [
                ("Parquets", "Ponçage, teinte et vitrification de parquets existants. Pose de parquet massif et flottant."),
                ("Peinture intérieure", "Murs, plafonds et boiseries, avec protection complète des sols et des meubles."),
                ("Carrelage", "Sols, murs de douche et crédences, du petit au grand format."),
                ("Terrasses et dallages", "Préparation et nivellement du sol, pose de dalles en grès cérame."),
                ("Remise en état", "Logement remis à neuf entre deux locataires ou avant une vente."),
                ("Nettoyage inclus", "Le chantier est nettoyé à la fin. Vous retrouvez un espace prêt à vivre."),
            ],
            "strip_alt": ["Parquet poncé et vitrifié", "Pose de carrelage sur un mur de douche", "Terrasse en dalles de grès cérame"],
            "faq": [
                ("Faites-vous une visite avant le devis ?", "Pour la rénovation, oui : on mesure et on vérifie les surfaces. Des photos suffisent pour une première estimation."),
                ("Fournissez-vous les matériaux ?", "Au choix. On fournit les matériaux ou on pose ceux que vous avez achetés."),
            ],
        },
        "clearout": {
            "name": "Débarras",
            "short": "Appartements, maisons, caves, galetas et garages vidés.",
            "ticks": ["Tri : garder, donner, recycler", "Évacuation et transport", "Lieux laissés propres"],
            "title": "Débarras d'appartement, cave et galetas en Suisse | GC Cordeiro",
            "desc": "Débarras complet d'appartements, maisons, caves, galetas et garages partout en Suisse. Tri, dons, recyclage et lieux laissés propres. Devis gratuit.",
            "h1": "Débarras d'appartement, de maison, de cave et de galetas",
            "lead": "On vide, on trie et on évacue. Ce qui peut servir est donné, le reste est recyclé ou amené en déchetterie.",
            "hero_alt": "Débarras en cours : meubles, cartons et sacs regroupés près de la porte",
            "incl": [
                ("Vidage complet", "Meubles, électroménager, cartons et objets accumulés, du galetas à la cave."),
                ("Tri sur place", "À garder, à donner, à recycler : vous décidez, on s'occupe du reste."),
                ("Dons et recyclage", "Les objets en bon état vont aux associations. Métal, bois et électronique sont recyclés."),
                ("Succession et vente", "Logement vidé rapidement après un décès ou avant une mise en vente."),
                ("Démontage", "Meubles, étagères et petits aménagements démontés pour l'évacuation."),
                ("Nettoyage final", "On enchaîne avec le nettoyage pour rendre les lieux prêts à visiter."),
            ],
            "strip_alt": ["Camion rempli de cartons et de meubles emballés", "Cartons et meubles prêts à être évacués", "Pièce vide et propre après le débarras"],
            "faq": [
                ("Que faites-vous des objets récupérés ?", "On les trie : dons aux associations, recyclage, puis élimination en déchetterie autorisée."),
                ("Pouvez-vous vider un logement en une journée ?", "Pour un appartement ou une petite maison, c'est souvent possible. Le devis indique le délai."),
                ("Dois-je trier avant votre arrivée ?", "Non. Indiquez ce que vous gardez, on s'occupe du reste."),
            ],
        },
    },
    "root_title": "Choisissez votre langue",
}

# ---------------------------------------------------------------- ENGLISH (Switzerland)
T["en"] = {
    "brand_sub": "Moving · Cleaning · Renovation",
    "skip": "Skip to content",
    "menu": "Menu",
    "nav": [("services", "Services"), ("realisations", "Our work"), ("regions", "Areas"), ("faq", "FAQ"), ("contact", "Contact")],
    "ids": {"services": "services", "realisations": "our-work", "regions": "areas", "faq": "faq", "contact": "contact"},
    "cta": "Free quote",
    "cta_long": "Get a free quote",
    "wa_btn": "Message us on WhatsApp",
    "see_service": "See the service",
    "home": "Home",
    "home_title": "Movers, Cleaning & Renovation in Switzerland | GC Cordeiro",
    "home_desc": "Movers, end-of-tenancy cleaning, renovation and house clearance across Switzerland. One team, one fixed written price. Free quote on WhatsApp.",
    "hero_h1": 'Moving, cleaning and renovation <span class="hl">across Switzerland</span>',
    "hero_lead": "One team packs, moves, cleans and refreshes your space. You deal with one contact and get a fixed price in writing before we start.",
    "proof": ["Furniture wrapped and labelled room by room", "Fixed written price, no hidden fees", "Flat left clean and ready for the handover"],
    "hero_note_b": "Labelled by room",
    "hero_note": "Every piece is wrapped and marked for the room it's going to.",
    "hero_alt": "Furniture wrapped in protective film and labelled by room before a move",
    "hero_inset_alt": "Moving truck loaded with labelled boxes",

    "svc_h2": "Four services, one point of contact",
    "svc_lead": "Book one service or combine them. You manage one appointment instead of four.",

    "band_h2": "Moving? We take care of both places.",
    "band_lead": "One schedule for everything, without coordinating four companies.",
    "flow": [
        ("Before", "Clearance", "We sort and take away what you're not keeping."),
        ("Moving day", "Moving", "Packing, loading, transport and setup."),
        ("After you leave", "Cleaning", "Your old flat is cleaned for the handover inspection."),
        ("At the new place", "Renovation", "Paint, floors or tiles before you move in."),
    ],
    "band_foot": "One quote for the whole project.",

    "steps_h2": "How it works",
    "steps": [
        ("You message us", "Send a few photos or a short video on WhatsApp. An on-site visit is also possible."),
        ("You get a fixed price", "A detailed written quote: what's included, the date and the total price."),
        ("We do the job", "The team arrives on time. You check everything before we leave."),
    ],

    "work_h2": "Recent projects",
    "work_lead": "Real photos from our crews, no retouching.",
    "before": "Before", "after": "After",
    "ba_alt_before": "Worn parquet before sanding", "ba_alt_after": "Sanded and sealed parquet with a glossy finish",
    "work": [
        ("tile-floor-marble", "Large-format marble-look tiles"),
        ("living-room-renovated", "Renovated living room, oak floor"),
        ("wall-tiling", "Tiled shower wall"),
        ("patio-tiles", "Porcelain paver patio"),
        ("moving-truck-loaded", "Truck loaded, every box labelled"),
        ("groundwork-team", "Groundwork under a carport"),
        ("painting-protection", "Floors protected before painting"),
        ("moving-boxes-room", "Room packed and ready to go"),
    ],

    "areas_h2": "We work across Switzerland",
    "areas_lead": "Moves within your town, city to city and between cantons. Cleaning, renovation and clearance on site.",
    "areas_note": "Don't see your town? Message us to confirm the date.",
    "provinces": [
        ("Geneva", "Geneva, Carouge, Vernier, Lancy, Meyrin, Onex"),
        ("Vaud", "Lausanne, Nyon, Morges, Vevey, Montreux, Yverdon-les-Bains"),
        ("Valais", "Sion, Martigny, Monthey, Sierre"),
        ("Fribourg, Neuchâtel, Jura", "Fribourg, Bulle, Neuchâtel, La Chaux-de-Fonds, Delémont"),
        ("Bern and North-West", "Bern, Biel, Basel, Solothurn, Aarau"),
        ("Zurich, Central and Ticino", "Zurich, Lucerne, Zug, St. Gallen, Lugano"),
    ],

    "faq_h2": "Frequently asked questions",
    "faq_lead": "Something else? Message us on WhatsApp.",
    "faq": [
        ("How much does a move cost?", "It depends on volume, distance, stairs and access. Send us photos of each room and you'll get a written quote with the total price before you confirm."),
        ("Do you supply boxes and packing materials?", "Yes. Boxes, blankets, wrap, tape and floor protection are included. You can also pack yourself and leave the transport to us."),
        ("Can you clean on the same day as the move?", "Yes. As soon as the place is empty, the cleaning crew takes over. You hand the flat back to the agency the same day."),
        ("Do you move between cantons?", "Yes, anywhere in Switzerland. We plan the route, the delivery date and the setup at your new home."),
        ("How far ahead should I book?", "Two to three weeks is usually enough. For month-ends and the official moving dates, book as early as you can."),
        ("Which languages do you speak?", "English, French and Spanish."),
    ],

    "contact_h2": "Tell us about your project",
    "contact_lead": "A few photos are enough for an accurate quote. Fastest option: WhatsApp.",
    "ch_wa": ("WhatsApp", "Photos, videos and quick replies"),
    "ch_tel": "Phone",
    "ch_mail": "Email",
    "f_name": "Name", "f_contact": "Phone or email", "f_service": "Service", "f_city": "Town",
    "f_date": "Preferred date", "f_msg": "Details", "f_choose": "Choose…", "f_multi": "Several services",
    "f_msg_ph": "E.g. 3.5-room flat on the 2nd floor, Lausanne to Geneva, about 30 boxes",
    "f_city_ph": "E.g. Geneva",
    "f_send": "Send request", "f_wa": "WhatsApp",
    "f_hint": "Your request goes straight to our inbox. We reply by phone or email.",
    "f_sending": "Sending…", "f_ok": "Thank you! Your request has been sent. We'll get back to you shortly.",
    "f_err": "Sending failed. Please try again or message us on WhatsApp.",
    "f_greet": "Hello, I'd like a quote.",
    "f_subject": "Quote request",
    "f_service_err": "Choose a service",

    "ftr_blurb": "Moving, cleaning, renovation and house clearance across Switzerland. One team, from the first box to the key handover.",
    "ftr_services": "Services", "ftr_company": "Company", "ftr_contact": "Contact",
    "rights": "All rights reserved.",

    "incl_h2": "What's included",
    "where_h2": "Where we work",
    "where_txt": "Across Switzerland, including Geneva, Lausanne, Nyon, Montreux, Sion, Fribourg, Neuchâtel, Bern, Basel and Zurich.",
    "where_link": "See all areas",
    "related_h2": "Combine with",
    "cta_h2": "Get your fixed price",
    "cta_p": "Send a few photos and we'll reply with a written quote.",

    "svc": {
        "moving": {
            "name": "Moving",
            "short": "Home and office moves, in Switzerland and abroad.",
            "ticks": ["Packing and materials included", "Furniture taken apart and reassembled", "Boxes labelled by room"],
            "title": "Movers in Switzerland, Local & Between Cantons | GC Cordeiro",
            "desc": "Home and office movers across Switzerland: packing, disassembly, transport and setup. Fixed written price. Free quote.",
            "h1": "Home and office movers across Switzerland",
            "lead": "We pack, take apart, move and set up again. Every box is labelled for the room it's going to.",
            "hero_alt": "Wrapped and labelled furniture ready for a move",
            "incl": [
                ("Full packing", "Boxes, blankets, wrap and tape supplied. Dishes and fragile items packed separately."),
                ("Disassembly and reassembly", "Beds, tables, wardrobes and shelving taken apart and set up again."),
                ("Room-by-room labels", "Every box and piece of furniture is marked for its destination room."),
                ("Property protection", "Floors, door frames and stairwells protected at both addresses."),
                ("Local and between cantons", "Within your town, city to city or canton to canton."),
                ("Offices and shops", "Evening or weekend moves to keep your downtime short."),
            ],
            "strip_alt": ["Truck loaded with boxes and wrapped furniture", "Room packed before the move", "Stacked boxes and protected furniture"],
            "faq": [
                ("How many movers come on moving day?", "It depends on the volume. Your quote states the crew size, the truck and the expected duration."),
                ("Do you move heavy or fragile items?", "Yes: appliances, mirrors, artwork and solid furniture. Mention them in your request so we bring the right equipment."),
                ("Can you move me at the end of the month?", "Yes, but slots go fast. Book as soon as you know your date."),
            ],
        },
        "cleaning": {
            "name": "Cleaning",
            "short": "End-of-tenancy, deep and post-construction cleaning.",
            "ticks": ["Ready for the handover inspection", "Construction dust removed", "Products and equipment supplied"],
            "title": "End-of-Tenancy & Post-Construction Cleaning | GC Cordeiro",
            "desc": "End-of-tenancy, deep and post-construction cleaning across Switzerland. Your flat handed back ready for the inspection. Free quote.",
            "h1": "End-of-tenancy, deep and post-construction cleaning",
            "lead": "We get your place ready for the handover inspection or move-in. Kitchen, bathroom, windows and floors included.",
            "hero_alt": "Clean, glossy marble-look tile floor",
            "incl": [
                ("End of tenancy", "A thorough clean before the handover inspection with the agency."),
                ("Post-renovation", "Fine dust, paint and grout residue removed from every surface."),
                ("Kitchen", "Cabinets, oven, hood, fridge and splashback degreased inside and out."),
                ("Bathroom", "Limescale, grout, fixtures and mirrors treated."),
                ("Floors", "Vacuumed, washed and cared for according to the surface: wood, tiles, vinyl."),
                ("Windows and details", "Windows, blinds, sills, skirting boards and doors cleaned."),
            ],
            "strip_alt": ["Floor cleaning with a scrubbing machine", "Clean, degreased kitchen", "Empty, clean room with wood floor"],
            "faq": [
                ("Do you bring products and equipment?", "Yes. Products, vacuums and floor machines are supplied."),
                ("How long does an end-of-tenancy clean take?", "From a few hours to a full day depending on size and condition. Your quote states the expected time."),
                ("Do I need to be there?", "No. Leave us the keys and check at the end, in person or by photos."),
            ],
        },
        "renovation": {
            "name": "Renovation",
            "short": "Floors, painting, tiling and outdoor work.",
            "ticks": ["Parquet sanding and sealing", "Clean interior painting", "Tiles, walls and patios"],
            "title": "Renovation in Switzerland: Floors, Painting, Tiling | GC Cordeiro",
            "desc": "Parquet sanding, painting, tiling and outdoor work across Switzerland. Fixed written price and a clean site when we're done.",
            "h1": "Renovation: floors, painting, tiling and outdoor work",
            "lead": "Well-finished work, on the dates we agree, with a clean site at the end.",
            "hero_alt": "Renovated living room with light oak floor and large windows",
            "incl": [
                ("Wood floors", "Sanding, staining and sealing existing parquet. Solid and floating floor installation."),
                ("Interior painting", "Walls, ceilings and trim, with full protection of floors and furniture."),
                ("Tiling", "Floors, shower walls and splashbacks, from small to large format."),
                ("Patios and paving", "Ground preparation and levelling, porcelain paver installation."),
                ("Flat refurbishment", "Flats refreshed between tenants or before a sale."),
                ("Cleanup included", "The site is cleaned at the end. You get a space ready to live in."),
            ],
            "strip_alt": ["Sanded and sealed parquet", "Tiling a shower wall", "Porcelain paver patio"],
            "faq": [
                ("Do you visit before quoting?", "For renovation, yes: we measure and check the surfaces. Photos are enough for a first estimate."),
                ("Do you supply the materials?", "Your choice. We supply materials or install the ones you bought."),
            ],
        },
        "clearout": {
            "name": "Clearance",
            "short": "Flats, houses, cellars, attics and garages cleared.",
            "ticks": ["Sorting: keep, donate, recycle", "Removal and transport", "Space left clean"],
            "title": "House & Flat Clearance in Switzerland | GC Cordeiro",
            "desc": "Full clearance of flats, houses, cellars, attics and garages across Switzerland. Sorting, donation, recycling and a clean space at the end. Free quote.",
            "h1": "Flat, house, cellar and attic clearance",
            "lead": "We empty, sort and take away. Usable items are donated, the rest is recycled or taken to an approved waste centre.",
            "hero_alt": "Clearance in progress: furniture, boxes and bags gathered by the door",
            "incl": [
                ("Full clearance", "Furniture, appliances, boxes and clutter, from attic to cellar."),
                ("On-site sorting", "Keep, donate, recycle: you decide, we handle the rest."),
                ("Donation and recycling", "Items in good shape go to charities. Metal, wood and electronics are recycled."),
                ("Estates and sales", "Homes emptied quickly after a death or before a sale."),
                ("Disassembly", "Furniture, shelving and small fixtures taken apart for removal."),
                ("Final cleaning", "We follow up with cleaning so the place is ready for viewings."),
            ],
            "strip_alt": ["Truck filled with boxes and wrapped furniture", "Boxes and furniture ready for removal", "Empty, clean room after the clearance"],
            "faq": [
                ("What do you do with the items?", "We sort them: donations to charities, recycling, then disposal at approved waste centres."),
                ("Can you clear a home in one day?", "For a flat or a small house, it's often possible. Your quote states the timeline."),
                ("Do I need to sort before you arrive?", "No. Just tell us what you're keeping, we take care of the rest."),
            ],
        },
    },
    "root_title": "Choose your language",
}

# ---------------------------------------------------------------- ESPAÑOL (Suiza)
T["es"] = {
    "brand_sub": "Mudanzas · Limpieza · Renovación",
    "skip": "Ir al contenido",
    "menu": "Menú",
    "nav": [("services", "Servicios"), ("realisations", "Trabajos"), ("regions", "Zonas"), ("faq", "Preguntas"), ("contact", "Contacto")],
    "ids": {"services": "servicios", "realisations": "trabajos", "regions": "zonas", "faq": "preguntas", "contact": "contacto"},
    "cta": "Presupuesto gratis",
    "cta_long": "Pedir presupuesto",
    "wa_btn": "Escribir por WhatsApp",
    "see_service": "Ver el servicio",
    "home": "Inicio",
    "home_title": "Mudanzas, limpieza y renovación en Suiza | GC Cordeiro",
    "home_desc": "Mudanzas, limpieza de fin de contrato, renovación y vaciado de viviendas en toda Suiza. Un solo equipo y un precio fijo por escrito.",
    "hero_h1": 'Mudanzas, limpieza y renovación <span class="hl">en toda Suiza</span>',
    "hero_lead": "Un solo equipo embala, transporta, limpia y renueva. Usted trata con un solo contacto y recibe un precio fijo por escrito antes de empezar.",
    "proof": ["Muebles embalados y etiquetados por habitación", "Precio fijo por escrito, sin cargos ocultos", "Vivienda limpia y lista para la entrega"],
    "hero_note_b": "Etiquetado por habitación",
    "hero_note": "Cada mueble se embala y se marca según la habitación de destino.",
    "hero_alt": "Muebles embalados con film y etiquetados por habitación antes de una mudanza",
    "hero_inset_alt": "Camión de mudanza cargado con cajas identificadas",

    "svc_h2": "Cuatro servicios, un solo contacto",
    "svc_lead": "Contrate un servicio o combínelos. Coordina una sola cita en lugar de cuatro.",

    "band_h2": "¿Se muda? Nos ocupamos de las dos viviendas.",
    "band_lead": "Un solo calendario para todo, sin coordinar cuatro empresas.",
    "flow": [
        ("Antes", "Vaciado", "Clasificamos y retiramos lo que no se queda."),
        ("El día de la mudanza", "Mudanza", "Embalaje, carga, transporte e instalación."),
        ("Al salir", "Limpieza", "La vivienda anterior queda limpia para la entrega."),
        ("En la nueva", "Renovación", "Pintura, suelos o azulejos antes de instalarse."),
    ],
    "band_foot": "Un solo presupuesto para todo el proyecto.",

    "steps_h2": "Cómo funciona",
    "steps": [
        ("Nos escribe", "Envíe algunas fotos o un vídeo corto por WhatsApp. También podemos visitar el lugar."),
        ("Recibe un precio fijo", "Presupuesto escrito y detallado: qué incluye, la fecha y el precio total."),
        ("Hacemos el trabajo", "El equipo llega a la hora acordada. Usted revisa todo antes de que nos vayamos."),
    ],

    "work_h2": "Trabajos recientes",
    "work_lead": "Fotos reales de nuestros equipos, sin retoques.",
    "before": "Antes", "after": "Después",
    "ba_alt_before": "Parqué desgastado antes del lijado", "ba_alt_after": "Parqué lijado y barnizado con acabado brillante",
    "work": [
        ("tile-floor-marble", "Baldosas de gran formato, efecto mármol"),
        ("living-room-renovated", "Salón renovado con suelo de roble"),
        ("wall-tiling", "Pared de ducha alicatada"),
        ("patio-tiles", "Terraza con losas de porcelánico"),
        ("moving-truck-loaded", "Camión cargado, cada caja identificada"),
        ("groundwork-team", "Preparación del suelo bajo una cochera"),
        ("painting-protection", "Suelos protegidos antes de pintar"),
        ("moving-boxes-room", "Habitación embalada, lista para salir"),
    ],

    "areas_h2": "Trabajamos en toda Suiza",
    "areas_lead": "Mudanzas en la misma ciudad, entre ciudades y entre cantones. Limpieza, renovación y vaciado en el lugar.",
    "areas_note": "¿No ve su localidad? Escríbanos para confirmar la fecha.",
    "provinces": [
        ("Ginebra", "Ginebra, Carouge, Vernier, Lancy, Meyrin, Onex"),
        ("Vaud", "Lausana, Nyon, Morges, Vevey, Montreux, Yverdon-les-Bains"),
        ("Valais", "Sion, Martigny, Monthey, Sierre"),
        ("Friburgo, Neuchâtel, Jura", "Friburgo, Bulle, Neuchâtel, La Chaux-de-Fonds, Delémont"),
        ("Berna y Noroeste", "Berna, Biel, Basilea, Soleura, Aarau"),
        ("Zúrich, Centro y Tesino", "Zúrich, Lucerna, Zug, San Galo, Lugano"),
    ],

    "faq_h2": "Preguntas frecuentes",
    "faq_lead": "¿Otra duda? Escríbanos por WhatsApp.",
    "faq": [
        ("¿Cuánto cuesta una mudanza?", "Depende del volumen, la distancia, las plantas y el acceso. Envíenos fotos de cada habitación y recibirá un presupuesto escrito con el precio total antes de confirmar."),
        ("¿Ponen las cajas y el material de embalaje?", "Sí. Cajas, mantas, film, cinta y protección de suelos están incluidos. También puede embalar usted y dejarnos el transporte."),
        ("¿Pueden limpiar el mismo día de la mudanza?", "Sí. En cuanto la vivienda queda vacía, entra el equipo de limpieza. Entrega la vivienda a la inmobiliaria el mismo día."),
        ("¿Hacen mudanzas entre cantones?", "Sí, en toda Suiza. Planificamos el trayecto, la fecha de entrega y la instalación al llegar."),
        ("¿Con cuánta antelación debo reservar?", "En general, dos o tres semanas. Para los fines de mes y las fechas oficiales de mudanza, reserve lo antes posible."),
        ("¿En qué idiomas atienden?", "En español, francés e inglés."),
    ],

    "contact_h2": "Cuéntenos su proyecto",
    "contact_lead": "Unas fotos bastan para un presupuesto preciso. Lo más rápido: WhatsApp.",
    "ch_wa": ("WhatsApp", "Fotos, vídeos y respuestas rápidas"),
    "ch_tel": "Teléfono",
    "ch_mail": "Correo",
    "f_name": "Nombre", "f_contact": "Teléfono o correo", "f_service": "Servicio", "f_city": "Localidad",
    "f_date": "Fecha deseada", "f_msg": "Detalles", "f_choose": "Elegir…", "f_multi": "Varios servicios",
    "f_msg_ph": "Ej.: piso de 3,5 habitaciones en una 2.ª planta, de Lausana a Ginebra, unas 30 cajas",
    "f_city_ph": "Ej.: Ginebra",
    "f_send": "Enviar solicitud", "f_wa": "WhatsApp",
    "f_hint": "Su solicitud llega directo a nuestro correo. Le respondemos por teléfono o correo.",
    "f_sending": "Enviando…", "f_ok": "¡Gracias! Su solicitud fue enviada. Le respondemos pronto.",
    "f_err": "No se pudo enviar. Inténtelo de nuevo o escríbanos por WhatsApp.",
    "f_greet": "Hola, quisiera un presupuesto.",
    "f_subject": "Solicitud de presupuesto",
    "f_service_err": "Elija un servicio",

    "ftr_blurb": "Mudanzas, limpieza, renovación y vaciado de viviendas en toda Suiza. Un solo equipo, de la primera caja a la entrega de llaves.",
    "ftr_services": "Servicios", "ftr_company": "Empresa", "ftr_contact": "Contacto",
    "rights": "Todos los derechos reservados.",

    "incl_h2": "Qué incluye",
    "where_h2": "Dónde trabajamos",
    "where_txt": "En toda Suiza, incluidas Ginebra, Lausana, Nyon, Montreux, Sion, Friburgo, Neuchâtel, Berna, Basilea y Zúrich.",
    "where_link": "Ver todas las zonas",
    "related_h2": "Combínelo con",
    "cta_h2": "Reciba su precio fijo",
    "cta_p": "Envíe algunas fotos y le respondemos con un presupuesto por escrito.",

    "svc": {
        "moving": {
            "name": "Mudanzas",
            "short": "Particulares y empresas, en Suiza y al extranjero.",
            "ticks": ["Embalaje y material incluidos", "Desmontaje y montaje de muebles", "Cajas identificadas por habitación"],
            "title": "Mudanzas en Suiza, locales y entre cantones | GC Cordeiro",
            "desc": "Mudanzas de particulares y empresas en toda Suiza: embalaje, desmontaje, transporte e instalación. Precio fijo por escrito. Presupuesto gratis.",
            "h1": "Mudanzas de particulares y empresas en toda Suiza",
            "lead": "Embalamos, desmontamos, transportamos y volvemos a instalar. Cada caja va identificada con su habitación de destino.",
            "hero_alt": "Muebles embalados y etiquetados, listos para la mudanza",
            "incl": [
                ("Embalaje completo", "Cajas, mantas, film y cinta incluidos. Vajilla y objetos frágiles embalados aparte."),
                ("Desmontaje y montaje", "Camas, mesas, armarios y estanterías desmontados y vueltos a montar."),
                ("Etiquetas por habitación", "Cada caja y cada mueble se marca según la habitación de llegada."),
                ("Protección del lugar", "Suelos, marcos de puerta y escaleras protegidos en ambas viviendas."),
                ("Local y entre cantones", "En la misma ciudad, entre ciudades o de un cantón a otro."),
                ("Oficinas y comercios", "Mudanza por la tarde-noche o en fin de semana para no frenar su actividad."),
            ],
            "strip_alt": ["Camión cargado con cajas y muebles embalados", "Habitación embalada antes de salir", "Cajas apiladas y muebles protegidos"],
            "faq": [
                ("¿Cuántas personas vienen el día de la mudanza?", "Depende del volumen. El presupuesto indica el número de personas, el camión y la duración prevista."),
                ("¿Mudan objetos pesados o frágiles?", "Sí: electrodomésticos, espejos, obras de arte y muebles macizos. Indíquelos en su solicitud para traer el equipo adecuado."),
                ("¿Es posible mudarse a fin de mes?", "Sí, pero las fechas se agotan rápido. Reserve en cuanto sepa su fecha."),
            ],
        },
        "cleaning": {
            "name": "Limpieza",
            "short": "Fin de contrato, limpieza a fondo y después de obra.",
            "ticks": ["Lista para la entrega", "Polvo de obra eliminado", "Productos y equipo incluidos"],
            "title": "Limpieza de fin de contrato y post obra en Suiza | GC Cordeiro",
            "desc": "Limpieza de fin de contrato, a fondo y después de obra en toda Suiza. Vivienda entregada lista para la inspección. Presupuesto gratis.",
            "h1": "Limpieza de fin de contrato, a fondo y después de obra",
            "lead": "Dejamos la vivienda lista para la entrega o para mudarse. Cocina, baño, ventanas y suelos incluidos.",
            "hero_alt": "Suelo de baldosas efecto mármol limpio y brillante",
            "incl": [
                ("Fin de contrato", "Limpieza a fondo antes de la entrega con la inmobiliaria."),
                ("Después de obra", "Polvo fino y restos de pintura y juntas retirados de todas las superficies."),
                ("Cocina", "Muebles, horno, campana, nevera y frontal desengrasados por dentro y por fuera."),
                ("Baño", "Cal, juntas, grifería y espejos tratados."),
                ("Suelos", "Aspirado, fregado y cuidado según el material: madera, baldosa, vinilo."),
                ("Ventanas y detalles", "Ventanas, persianas, alféizares, rodapiés y puertas limpios."),
            ],
            "strip_alt": ["Limpieza de suelo con máquina", "Cocina limpia y desengrasada", "Habitación vacía y limpia con suelo de madera"],
            "faq": [
                ("¿Traen los productos y el equipo?", "Sí. Productos, aspiradoras y máquinas para suelos están incluidos."),
                ("¿Cuánto dura una limpieza de fin de contrato?", "De unas horas a un día, según el tamaño y el estado de la vivienda. El presupuesto indica la duración prevista."),
                ("¿Tengo que estar presente?", "No. Déjenos las llaves y revise al final, en persona o por fotos."),
            ],
        },
        "renovation": {
            "name": "Renovación",
            "short": "Suelos, pintura, azulejos y exteriores.",
            "ticks": ["Lijado y barnizado de parqué", "Pintura interior cuidada", "Azulejos, paredes y terrazas"],
            "title": "Renovación en Suiza: suelos, pintura y azulejos | GC Cordeiro",
            "desc": "Lijado de parqué, pintura, alicatado y exteriores en toda Suiza. Precio fijo por escrito y obra entregada limpia.",
            "h1": "Renovación: suelos, pintura, azulejos y exteriores",
            "lead": "Trabajos bien terminados, en los plazos acordados, con la obra limpia al final.",
            "hero_alt": "Salón renovado con suelo de roble claro y ventanales",
            "incl": [
                ("Suelos de madera", "Lijado, tinte y barniz de parqué existente. Colocación de parqué macizo y flotante."),
                ("Pintura interior", "Paredes, techos y molduras, con protección completa de suelos y muebles."),
                ("Azulejos y baldosas", "Suelos, paredes de ducha y frontales de cocina, de pequeño a gran formato."),
                ("Terrazas y losas", "Preparación y nivelación del suelo, colocación de losas de porcelánico."),
                ("Puesta a punto", "Viviendas renovadas entre inquilinos o antes de una venta."),
                ("Limpieza incluida", "La obra se limpia al final. Recibe un espacio listo para vivir."),
            ],
            "strip_alt": ["Parqué lijado y barnizado", "Alicatado de una pared de ducha", "Terraza con losas de porcelánico"],
            "faq": [
                ("¿Visitan antes de dar el presupuesto?", "Para renovación, sí: medimos y revisamos las superficies. Con fotos basta para una primera estimación."),
                ("¿Ponen los materiales?", "Como prefiera. Ponemos los materiales o instalamos los que usted compró."),
            ],
        },
        "clearout": {
            "name": "Vaciado",
            "short": "Pisos, casas, sótanos, desvanes y garajes vaciados.",
            "ticks": ["Clasificación: guardar, donar, reciclar", "Retirada y transporte", "Espacio limpio al final"],
            "title": "Vaciado de pisos, sótanos y desvanes en Suiza | GC Cordeiro",
            "desc": "Vaciado completo de pisos, casas, sótanos, desvanes y garajes en toda Suiza. Clasificación, donación, reciclaje y espacio limpio al final.",
            "h1": "Vaciado de pisos, casas, sótanos y desvanes",
            "lead": "Vaciamos, clasificamos y retiramos. Lo que sirve se dona y el resto se recicla o se lleva a un punto limpio autorizado.",
            "hero_alt": "Vaciado en curso: muebles, cajas y bolsas reunidos junto a la puerta",
            "incl": [
                ("Vaciado completo", "Muebles, electrodomésticos, cajas y objetos acumulados, del desván al sótano."),
                ("Clasificación en el lugar", "Guardar, donar, reciclar: usted decide y nosotros nos encargamos del resto."),
                ("Donación y reciclaje", "Lo que está en buen estado va a asociaciones. Metal, madera y electrónica se reciclan."),
                ("Herencias y ventas", "Viviendas vaciadas rápido tras un fallecimiento o antes de vender."),
                ("Desmontaje", "Muebles, estanterías y pequeñas instalaciones desmontados para retirarlos."),
                ("Limpieza final", "Seguimos con la limpieza para dejar el lugar listo para visitas."),
            ],
            "strip_alt": ["Camión lleno de cajas y muebles embalados", "Cajas y muebles listos para retirar", "Habitación vacía y limpia tras el vaciado"],
            "faq": [
                ("¿Qué hacen con los objetos?", "Los clasificamos: donación a asociaciones, reciclaje y eliminación en puntos limpios autorizados."),
                ("¿Pueden vaciar una vivienda en un día?", "Para un piso o una casa pequeña, muchas veces sí. El presupuesto indica el plazo."),
                ("¿Tengo que clasificar antes de que lleguen?", "No. Díganos qué se queda y nosotros nos ocupamos del resto."),
            ],
        },
    },
    "root_title": "Elija su idioma",
}

# ---------------------------------------------------------------- home: chips, badges, features, facts
T["fr"].update({
    "chip": "Service partout en Suisse",
    "served_in": "On vous sert en",
    "badge_dark": ("4 services", "une seule équipe"),
    "badge_light": ("Devis gratuit", "Réponse sur WhatsApp"),
    "feats": [("doc", "Prix fixe écrit", "Le total connu avant de commencer."),
              ("tag", "Étiqueté par pièce", "Chaque carton arrive au bon endroit."),
              ("team", "Une seule équipe", "Du premier carton à la remise des clés."),
              ("home", "Lieux laissés propres", "Prêts pour l'état des lieux.")],
    "facts": [("grid", "4", "services, un seul contact"), ("pin", "26", "cantons desservis"),
              ("chat", "3", "langues : FR, EN, ES"), ("doc", "1", "prix fixe, écrit d'avance")],
    "work_all": "Photos réelles, sans retouche",
    "map_alt": "Carte de la Suisse : les 26 cantons desservis", "map_legend_on": "Toute la Suisse, 26 cantons",
})
T["en"].update({
    "chip": "Serving all of Switzerland",
    "served_in": "We serve you in",
    "badge_dark": ("4 services", "one single team"),
    "badge_light": ("Free quote", "Reply on WhatsApp"),
    "feats": [("doc", "Fixed written price", "You know the total before we start."),
              ("tag", "Labelled by room", "Every box lands in the right place."),
              ("team", "One single team", "From the first box to the key handover."),
              ("home", "Left spotless", "Ready for the handover inspection.")],
    "facts": [("grid", "4", "services, one contact"), ("pin", "26", "cantons served"),
              ("chat", "3", "languages: EN, FR, ES"), ("doc", "1", "fixed price, in writing")],
    "work_all": "Real photos, no retouching",
    "map_alt": "Map of Switzerland showing the 26 cantons we serve", "map_legend_on": "All of Switzerland, 26 cantons",
})
T["es"].update({
    "chip": "Servicio en toda Suiza",
    "served_in": "Le atendemos en",
    "badge_dark": ("4 servicios", "un solo equipo"),
    "badge_light": ("Presupuesto gratis", "Respuesta por WhatsApp"),
    "feats": [("doc", "Precio fijo por escrito", "Conoce el total antes de empezar."),
              ("tag", "Etiquetado por habitación", "Cada caja llega a su lugar."),
              ("team", "Un solo equipo", "De la primera caja a la entrega de llaves."),
              ("home", "Todo queda limpio", "Listo para la entrega.")],
    "facts": [("grid", "4", "servicios, un solo contacto"), ("pin", "26", "cantones atendidos"),
              ("chat", "3", "idiomas: ES, FR, EN"), ("doc", "1", "precio fijo, por escrito")],
    "work_all": "Fotos reales, sin retoques",
    "map_alt": "Mapa de Suiza con los 26 cantones atendidos", "map_legend_on": "Toda Suiza, 26 cantones",
})

# ---------------------------------------------------------------- map: canton groups (same order as "provinces") + city pins
PROV_CODES = [
    ["GE"], ["VD"], ["VS"], ["FR", "NE", "JU"],
    ["BE", "BS", "BL", "SO", "AG"],
    ["ZH", "LU", "UR", "SZ", "OW", "NW", "GL", "ZG", "SH", "AR", "AI", "SG", "GR", "TG", "TI"],
]
CITIES = [  # name per lang, lon, lat, label (dx, dy, text-anchor) or None
    ({"fr": "Genève", "en": "Geneva", "es": "Ginebra"}, 6.143, 46.204, (-4, 34, "start")),
    ({"fr": "Nyon", "en": "Nyon", "es": "Nyon"}, 6.239, 46.383, None),
    ({"fr": "Lausanne", "en": "Lausanne", "es": "Lausana"}, 6.633, 46.520, (-14, -14, "end")),
    ({"fr": "Montreux", "en": "Montreux", "es": "Montreux"}, 6.911, 46.431, None),
    ({"fr": "Sion", "en": "Sion", "es": "Sion"}, 7.359, 46.233, (0, 34, "middle")),
    ({"fr": "Fribourg", "en": "Fribourg", "es": "Friburgo"}, 7.161, 46.806, (14, 8, "start")),
    ({"fr": "Neuchâtel", "en": "Neuchâtel", "es": "Neuchâtel"}, 6.931, 46.990, (-14, -10, "end")),
    ({"fr": "Delémont", "en": "Delémont", "es": "Delémont"}, 7.344, 47.365, None),
    ({"fr": "Berne", "en": "Bern", "es": "Berna"}, 7.447, 46.948, (14, -8, "start")),
    ({"fr": "Bâle", "en": "Basel", "es": "Basilea"}, 7.588, 47.560, (0, -16, "middle")),
    ({"fr": "Lucerne", "en": "Lucerne", "es": "Lucerna"}, 8.309, 47.050, (0, 34, "middle")),
    ({"fr": "Zurich", "en": "Zurich", "es": "Zúrich"}, 8.541, 47.377, (0, -16, "middle")),
    ({"fr": "Saint-Gall", "en": "St. Gallen", "es": "San Galo"}, 9.376, 47.424, None),
    ({"fr": "Lugano", "en": "Lugano", "es": "Lugano"}, 8.952, 46.004, (16, 8, "start")),
]

# Extra photos for the service-page carousel: (image, {lang: alt})
STRIP_EXTRA = {
    "moving": [("moving-truck-loaded-2", {"fr": "Camion chargé, prêt à partir", "en": "Loaded truck, ready to go", "es": "Camión cargado, listo para salir"})],
    "cleaning": [],
    "renovation": [
        ("parquet-before", {"fr": "Parquet avant le ponçage", "en": "Parquet before sanding", "es": "Parqué antes del lijado"}),
        ("painting-prep-kitchen", {"fr": "Cuisine protégée avant la peinture", "en": "Kitchen protected before painting", "es": "Cocina protegida antes de pintar"}),
        ("painting-protection", {"fr": "Protection des surfaces avant les travaux", "en": "Surfaces protected before the work", "es": "Superficies protegidas antes de la obra"}),
        ("groundwork-team", {"fr": "Équipe en préparation de terrain", "en": "Crew preparing the ground", "es": "Equipo preparando el terreno"}),
    ],
    "clearout": [("moving-boxes-room", {"fr": "Pièce préparée pour l'évacuation", "en": "Room prepared for removal", "es": "Habitación preparada para el vaciado"})],
}

# ---------------------------------------------------------------- extra FAQ entries
_FAQ_MORE = {
    "fr": {
        "home": [
            ("Peut-on combiner plusieurs services ?", "Oui. Déménagement, nettoyage, rénovation et débarras dans un seul devis, avec la même équipe."),
            ("Le prix peut-il changer le jour J ?", "Non, le prix du devis est fixe. Il ne change que si vous ajoutez du volume ou des travaux, et toujours avec votre accord avant."),
            ("Que faut-il envoyer pour un devis ?", "Des photos des pièces, les adresses, l'étage ou l'ascenseur, et la date souhaitée. Une courte vidéo suffit aussi."),
            ("Travaillez-vous le soir ou le week-end ?", "Oui, sur demande et selon les disponibilités. Précisez-le dans votre demande."),
        ],
        "moving": [
            ("Démontez-vous et remontez-vous les meubles ?", "Oui. Lits, tables et armoires sont démontés, emballés et remontés à l'arrivée."),
            ("Protégez-vous les sols et les escaliers ?", "Oui. Sols, cadres de porte et rampes sont protégés aux deux adresses."),
            ("Faites-vous les petits déménagements ?", "Oui, même pour quelques meubles ou un studio. Le prix suit le volume réel."),
        ],
        "cleaning": [
            ("Que comprend le nettoyage de fin de bail ?", "Cuisine, électroménager dedans et dehors, armoires, salle de bain, sols, plinthes, fenêtres et stores."),
            ("Faites-vous le nettoyage après des travaux ?", "Oui. On retire la poussière de chantier sur toutes les surfaces, sols compris."),
            ("Et si un détail n'est pas propre ?", "On fait le tour avec vous avant de partir et on corrige sur place."),
        ],
        "renovation": [
            ("Quels travaux faites-vous ?", "Sols, peinture, carrelage, terrasses et remise en état complète d'un logement."),
            ("Combien de temps durent les travaux ?", "Selon l'ampleur. Le devis indique les dates de début et de fin."),
            ("Le chantier reste-t-il propre ?", "Oui. On protège les surfaces pendant les travaux et on nettoie à la fin."),
        ],
        "clearout": [
            ("Videz-vous les caves, galetas et garages ?", "Oui, ainsi que les locaux commerciaux et les logements complets."),
            ("Intervenez-vous après une succession ?", "Oui, avec discrétion. On met de côté ce que la famille veut garder."),
            ("Pouvez-vous faire le nettoyage après le débarras ?", "Oui. L'équipe de nettoyage enchaîne et le logement est prêt à rendre."),
        ],
    },
    "en": {
        "home": [
            ("Can I combine several services?", "Yes. Moving, cleaning, renovation and clearance in a single quote, with the same crew."),
            ("Can the price change on moving day?", "No, the quoted price is fixed. It only changes if you add items or work, and always with your approval first."),
            ("What do you need for a quote?", "Photos of the rooms, the addresses, floor or lift, and your preferred date. A short video works too."),
            ("Do you work evenings or weekends?", "Yes, on request and subject to availability. Mention it in your request."),
        ],
        "moving": [
            ("Do you take apart and reassemble furniture?", "Yes. Beds, tables and wardrobes are taken apart, wrapped and put back together on arrival."),
            ("Do you protect floors and stairs?", "Yes. Floors, door frames and railings are protected at both addresses."),
            ("Do you take small moves?", "Yes, even a few pieces of furniture or a studio. The price follows the actual volume."),
        ],
        "cleaning": [
            ("What does an end-of-tenancy clean include?", "Kitchen, appliances inside and out, cabinets, bathroom, floors, skirting boards, windows and blinds."),
            ("Do you clean after renovation work?", "Yes. We remove construction dust from every surface, floors included."),
            ("What if something isn't clean?", "We walk through with you before leaving and fix it on the spot."),
        ],
        "renovation": [
            ("What work do you do?", "Floors, painting, tiling, patios and full refurbishment of a home."),
            ("How long does the work take?", "It depends on the scope. The quote gives the start and end dates."),
            ("Is the site kept clean?", "Yes. Surfaces are protected during the work and cleaned at the end."),
        ],
        "clearout": [
            ("Do you clear cellars, attics and garages?", "Yes, as well as commercial spaces and entire homes."),
            ("Do you handle estate clearances?", "Yes, discreetly. We set aside anything the family wants to keep."),
            ("Can you clean after the clearance?", "Yes. The cleaning crew follows and the place is ready to hand back."),
        ],
    },
    "es": {
        "home": [
            ("¿Puedo combinar varios servicios?", "Sí. Mudanza, limpieza, renovación y vaciado en un solo presupuesto, con el mismo equipo."),
            ("¿Puede cambiar el precio el día de la mudanza?", "No, el precio del presupuesto es fijo. Solo cambia si añade volumen o trabajos, y siempre con su aprobación antes."),
            ("¿Qué necesitan para el presupuesto?", "Fotos de las habitaciones, las direcciones, la planta o el ascensor y la fecha deseada. Un vídeo corto también sirve."),
            ("¿Trabajan por la tarde o los fines de semana?", "Sí, a petición y según disponibilidad. Indíquelo en su solicitud."),
        ],
        "moving": [
            ("¿Desmontan y montan los muebles?", "Sí. Camas, mesas y armarios se desmontan, se embalan y se montan al llegar."),
            ("¿Protegen suelos y escaleras?", "Sí. Suelos, marcos de puertas y barandillas quedan protegidos en ambas direcciones."),
            ("¿Hacen mudanzas pequeñas?", "Sí, incluso pocos muebles o un estudio. El precio sigue el volumen real."),
        ],
        "cleaning": [
            ("¿Qué incluye la limpieza de fin de contrato?", "Cocina, electrodomésticos por dentro y por fuera, armarios, baño, suelos, rodapiés, ventanas y persianas."),
            ("¿Limpian después de una obra?", "Sí. Quitamos el polvo de obra de todas las superficies, suelos incluidos."),
            ("¿Y si algo no queda limpio?", "Lo revisamos con usted antes de irnos y lo corregimos en el momento."),
        ],
        "renovation": [
            ("¿Qué trabajos hacen?", "Suelos, pintura, azulejos, terrazas y puesta a punto completa de una vivienda."),
            ("¿Cuánto dura la obra?", "Depende del alcance. El presupuesto indica las fechas de inicio y fin."),
            ("¿La obra se mantiene limpia?", "Sí. Protegemos las superficies durante la obra y limpiamos al final."),
        ],
        "clearout": [
            ("¿Vacían sótanos, desvanes y garajes?", "Sí, y también locales comerciales y viviendas completas."),
            ("¿Trabajan en vaciados por herencia?", "Sí, con discreción. Apartamos lo que la familia quiere conservar."),
            ("¿Pueden limpiar después del vaciado?", "Sí. El equipo de limpieza sigue y la vivienda queda lista para entregar."),
        ],
    },
}
for _l, _d in _FAQ_MORE.items():
    T[_l]["faq"] = list(T[_l]["faq"]) + _d["home"]
    for _s in SERVICES:
        T[_l]["svc"][_s]["faq"] = list(T[_l]["svc"][_s]["faq"]) + _d[_s]

# ---------------------------------------------------------------- international moving (callout + FAQ)
INTL = {
    "fr": {"tag": "International", "h": "Déménagement international",
           "p": "Vous quittez la Suisse ou vous vous y installez ? On organise aussi les déménagements vers et depuis l'étranger, porte à porte, avec la même équipe et un prix fixe écrit.",
           "btn": "Demander un devis international",
           "faq": ("Faites-vous les déménagements internationaux ?", "Oui. On organise les déménagements depuis la Suisse vers l'étranger et depuis l'étranger vers la Suisse, porte à porte. Indiquez les deux adresses dans votre demande.")},
    "en": {"tag": "International", "h": "International moves",
           "p": "Leaving Switzerland or moving here? We also handle moves to and from abroad, door to door, with the same team and a fixed written price.",
           "btn": "Get an international quote",
           "faq": ("Do you handle international moves?", "Yes. We organise moves from Switzerland to other countries and from abroad to Switzerland, door to door. Give us both addresses in your request.")},
    "es": {"tag": "Internacional", "h": "Mudanzas internacionales",
           "p": "¿Se va de Suiza o llega desde otro país? También organizamos mudanzas hacia y desde el extranjero, puerta a puerta, con el mismo equipo y un precio fijo por escrito.",
           "btn": "Pedir presupuesto internacional",
           "faq": ("¿Hacen mudanzas internacionales?", "Sí. Organizamos mudanzas desde Suiza al extranjero y desde el extranjero a Suiza, puerta a puerta. Indique las dos direcciones en su solicitud.")},
}
for _l in LANGS:
    T[_l]["faq"].insert(4, INTL[_l]["faq"])
    T[_l]["svc"]["moving"]["faq"].insert(0, INTL[_l]["faq"])
