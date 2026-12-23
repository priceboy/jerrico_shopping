from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import re

from django import template
from django.utils.translation import get_language

register = template.Library()

FR_TRANSLATIONS = {
    "Home": "Accueil", "Browse": "Catalogue", "Categories": "Catégories", "Search": "Rechercher",
    "Owner": "Gestion", "Browse collection": "Voir la collection", "Explore categories": "Explorer les catégories",
    "Owner sign in": "Connexion propriétaire", "THE JERRICO COLLECTION": "LA COLLECTION JERRICO",
    "Good finds.": "De belles trouvailles.", "Great feeling.": "Le plaisir de bien choisir.",
    "Discover something worth bringing home.": "Découvrez des articles qui valent le détour.",
    "Explore products": "Découvrir les articles", "Explore categories": "Explorer les catégories",
    "FIND YOUR KIND OF GOOD": "TROUVEZ VOTRE BONHEUR", "Shop by category": "Acheter par catégorie",
    "See everything": "Tout voir", "collections": "collections", "A FEW STANDOUTS": "NOS COUPS DE CŒUR",
    "Picked for you": "Choix pour vous", "View all": "Tout voir", "ONE GOOD FIND LEADS TO ANOTHER": "UNE BELLE TROUVAILLE EN MÈNE À UNE AUTRE",
    "Take a look around.": "Faites un petit tour.", "Your next favourite is here.": "Votre prochain coup de cœur est ici.",
    "Browse the collection": "Parcourir la collection", "FRESH TO THE COLLECTION": "NOUVEAUTÉS",
    "Just added": "Tout juste ajouté", "A LITTLE INSPIRATION": "UN PEU D’INSPIRATION", "Keep exploring": "Continuer à explorer",
    "View item": "Voir l’article", "Featured": "À la une", "Demo listing": "Exemple", "Unavailable": "Indisponible",
    "Something good is on its way": "De belles trouvailles arrivent", "There are no published items in this collection yet.": "Aucun article publié dans cette collection pour le moment.",
    "The collection.": "La collection.", "CURATED FOR EVERYDAY": "CHOISI POUR LE QUOTIDIEN", "YOUR SEARCH": "VOTRE RECHERCHE",
    "Search results": "Résultats de recherche", "Good finds, gathered in one place.": "De belles trouvailles réunies au même endroit.",
    "Explore the latest finds across JERRICO SHOPPING.": "Découvrez les nouveautés de JERRICO SHOPPING.",
    "Previous": "Précédent", "Next": "Suivant", "Page": "Page", "of": "sur",
    "Home": "Accueil", "Ask about this item": "Se renseigner sur cet article", "DEMO · SAMPLE LISTING": "EXEMPLE · ARTICLE DÉMO",
    "MORE GOOD FINDS": "ENCORE DE BELLES TROUVAILLES", "All products": "Tous les articles",
    "OWNER WORKSPACE": "ESPACE PROPRIÉTAIRE", "Your store,": "Votre boutique,", "at a glance.": "en un coup d’œil.",
    "Keep your catalogue looking its best.": "Gardez votre catalogue à son meilleur.", "Add a product": "Ajouter un article",
    "ALL PRODUCTS": "TOUS LES ARTICLES", "Across your catalogue": "Dans votre catalogue", "CATEGORIES": "CATÉGORIES",
    "Browse your collections": "Parcourir vos collections", "AVAILABLE NOW": "DISPONIBLES", "Ready for an enquiry": "Prêts pour une demande",
    "Manage products": "Gérer les articles", "Edit listings, pricing and availability": "Modifier les annonces, prix et disponibilités",
    "Organize your catalogue": "Organiser votre catalogue", "Store settings": "Paramètres boutique",
    "Contact details and identity": "Coordonnées et identité", "YOUR LATEST LISTINGS": "VOS DERNIÈRES ANNONCES",
    "Recently added": "Ajoutés récemment", "Manage all": "Tout gérer", "PRODUCT": "ARTICLE", "PRICE": "PRIX",
    "STATUS": "STATUT", "ADDED": "AJOUTÉ", "Published": "Publié", "Draft": "Brouillon", "Edit": "Modifier",
    "No products yet. Add your first listing to get started.": "Aucun article pour le moment. Ajoutez votre première annonce pour commencer.",
    "Availability": "Disponibilité", "Available": "Disponible", "Owner sign in": "Connexion propriétaire",
    "Search products": "Rechercher des articles", "A little bit of everything": "Un peu de tout",
    "The": "La", "collection.": "collection.", "THE CATEGORY EDIT": "LA SÉLECTION CATÉGORIE",
    "Showing products matching": "Articles correspondant à", "Explore the latest finds across JERRICO SHOPPING.": "Découvrez les nouveautés de JERRICO SHOPPING.",
    "Available": "Disponible", "Demo": "Démo", "DASHBOARD": "TABLEAU DE BORD", "CATALOGUE": "CATALOGUE",
    "Your products.": "Vos articles.", "AVAILABILITY": "DISPONIBILITÉ", "VISIBILITY": "VISIBILITÉ", "ACTIONS": "ACTIONS",
    "Delete": "Supprimer", "Owner dashboard": "Tableau de bord", "This is a temporary sample listing for the storefront preview.": "Cet article est un exemple temporaire pour l’aperçu de la boutique.",
    "Contact details and identity": "Coordonnées et identité", "Contact details are being updated.": "Les coordonnées sont en cours de mise à jour.",
    "Start exploring": "Commencer à explorer", "Sign in": "Se connecter", "Welcome back.": "Ravi de vous revoir.",
    "Sign in to manage your store and catalogue.": "Connectez-vous pour gérer votre boutique et votre catalogue.",
    "Username": "Nom d’utilisateur", "Password": "Mot de passe", "Log in": "Connexion", "Log out": "Déconnexion",
    "Save": "Enregistrer", "Cancel": "Annuler", "Name": "Nom", "Description": "Description", "Price": "Prix",
    "Category": "Catégorie", "Subcategory": "Sous-catégorie", "Images": "Images", "Primary image": "Image principale",
    "Store name": "Nom de la boutique", "Tagline": "Slogan", "WhatsApp number": "Numéro WhatsApp", "Business phone": "Téléphone professionnel",
    "Contact email": "Adresse e-mail", "Address": "Adresse", "English": "Anglais", "French": "Français",
    "AVAILABLE": "DISPONIBLE", "UNAVAILABLE": "INDISPONIBLE", "FEATURED": "À LA UNE", "PUBLISHED": "PUBLIÉ", "DRAFT": "BROUILLON",
    "Bikes": "Vélos", "Cars": "Voitures", "Clothing": "Vêtements", "Electronic Gadgets": "Gadgets électroniques", "Land": "Terrains",
    "Men's Clothing": "Vêtements pour hommes", "Women's Clothing": "Vêtements pour femmes", "Accessories": "Accessoires",
    "Phones": "Téléphones", "Laptops": "Ordinateurs portables", "Other Gadgets": "Autres gadgets",
    "Residential Land": "Terrain résidentiel", "Commercial Land": "Terrain commercial", "Agricultural Land": "Terrain agricole",
    "The collection.": "La collection.", "Explore the latest finds across JERRICO SHOPPING.": "Découvrez les nouveautés de JERRICO SHOPPING.",
    "Showing products matching": "Articles correspondant à", "Available": "Disponible", "Owner dashboard": "Tableau de bord",
    "DASHBOARD": "TABLEAU DE BORD", "CATALOGUE": "CATALOGUE", "Your products.": "Vos articles.",
    "AVAILABILITY": "DISPONIBILITÉ", "VISIBILITY": "VISIBILITÉ", "ACTIONS": "ACTIONS", "Delete": "Supprimer",
    "THE CATEGORY EDIT": "LA SÉLECTION CATÉGORIE", "This is a temporary sample listing for the storefront preview.": "Cet article est un exemple temporaire pour l’aperçu de la boutique.",
    "Contact details are being updated.": "Les coordonnées sont en cours de mise à jour.", "Edit": "Modifier", "Save": "Enregistrer", "Cancel": "Annuler",
    "Name": "Nom", "Description": "Description", "Price": "Prix", "Category": "Catégorie", "Subcategory": "Sous-catégorie",
    "Availability": "Disponibilité", "Is featured": "À la une", "Is published": "Publié", "Is demo": "Article de démonstration",
    "Images": "Images", "Parent": "Catégorie parente", "Icon": "Icône", "Is active": "Actif", "Sort order": "Ordre d’affichage",
    "Store name": "Nom de la boutique", "Tagline": "Slogan", "Logo": "Logo", "Whatsapp number": "Numéro WhatsApp",
    "Business phone": "Téléphone professionnel", "Contact email": "Adresse e-mail", "Address": "Adresse",
    "Edit your listing.": "Modifier votre annonce.", "Add something good.": "Ajouter une belle trouvaille.",
    "Fill in the details customers need to know.": "Renseignez les informations utiles aux clients.", "Current photos": "Photos actuelles",
    "Primary photo": "Photo principale", "Make primary": "Définir comme principale", "Remove photo": "Supprimer la photo",
    "Save product": "Enregistrer l’article", "Save category": "Enregistrer la catégorie", "Save settings": "Enregistrer les paramètres",
    "Back to products": "Retour aux articles", "Back to categories": "Retour aux catégories", "Back to dashboard": "Retour au tableau de bord",
    "PRODUCT CATALOGUE": "CATALOGUE D’ARTICLES", "CATALOGUE ORGANIZATION": "ORGANISATION DU CATALOGUE",
    "YOUR STORE": "VOTRE BOUTIQUE", "Set the details.": "Définir les informations.", "This information appears across your public storefront.": "Ces informations apparaissent sur votre boutique publique.",
    "Edit a category.": "Modifier une catégorie.", "Add a category.": "Ajouter une catégorie.", "PLEASE CONFIRM": "CONFIRMATION",
    "Make room for more.": "Faites de la place aux nouveautés.", "Keep your catalogue tidy and easy to explore.": "Gardez votre catalogue clair et facile à parcourir.",
    "Add category": "Ajouter une catégorie", "Active": "Actif", "Hidden": "Masqué", "subcategories": "sous-catégories",
    "No categories yet. Add one to organize products.": "Aucune catégorie. Ajoutez-en une pour organiser vos articles.",
    "Current photos": "Photos actuelles", "Choose JPG, PNG, or WebP images.": "Choisissez des images JPG, PNG ou WebP.",
    "Your username or password wasn't recognized.": "Nom d’utilisateur ou mot de passe non reconnu.", "OWNER ACCESS": "ACCÈS PROPRIÉTAIRE",
    "Welcome": "Bienvenue", "back.": "de retour.", "Sign in to manage your store and catalogue.": "Connectez-vous pour gérer votre boutique et votre catalogue.",
    "Sign in": "Se connecter", "Keep it": "Conserver", "Remove this": "Supprimer cet élément", "You're about to delete": "Vous êtes sur le point de supprimer",
    "Choose language": "Choisir la langue", "LEAVE PARENT BLANK TO CREATE A MAIN CATEGORY": "LAISSEZ LA CATÉGORIE PARENTE VIDE POUR CRÉER UNE CATÉGORIE PRINCIPALE",
    "Leave parent blank to create a main category. Choose one to add a subcategory.": "Laissez la catégorie parente vide pour créer une catégorie principale. Choisissez-en une pour ajouter une sous-catégorie.",
    "Contact details and identity": "Coordonnées et identité", "Demo": "Démo", "ORGANIZATION": "ORGANISATION",
    "Remove this item?": "Supprimer cet article ?", "This action can't be undone.": "Cette action est irréversible.", "Delete product": "Supprimer l’article", "Delete category": "Supprimer la catégorie",
    "Add a product": "Ajouter un article", "There are no published items in this collection yet.": "Aucun article publié dans cette collection pour le moment.",
    "Good finds. Great feeling.": "De belles trouvailles. Le plaisir de bien choisir.", "The category edit": "La sélection catégorie",
    "Product saved.": "Article enregistré.", "Product deleted.": "Article supprimé.", "Primary photo updated.": "Photo principale mise à jour.",
    "Category saved.": "Catégorie enregistrée.", "Category deleted.": "Catégorie supprimée.",
    "This category contains products. Move or delete them before removing it.": "Cette catégorie contient des articles. Déplacez-les ou supprimez-les avant de retirer la catégorie.",
    "Store settings updated.": "Paramètres de la boutique mis à jour.",
    "Connect on social media": "Retrouvez-nous sur les réseaux sociaux",
    "WhatsApp details coming soon": "Informations WhatsApp à venir",
    "Facebook link coming soon": "Lien Facebook à venir", "Telegram link coming soon": "Lien Telegram à venir",
    "Facebook url": "Lien Facebook", "Telegram url": "Lien Telegram",
    "This field is required.": "Ce champ est obligatoire.", "Enter a valid email address.": "Saisissez une adresse e-mail valide.",
    "Enter a valid phone number.": "Saisissez un numéro de téléphone valide.", "This field must be unique.": "Cette valeur doit être unique.",
}


@register.simple_tag(takes_context=True)
def ui(context, text):
    language = context.get("LANGUAGE_CODE") or get_language() or "en"
    if str(language).lower().startswith("fr"):
        return FR_TRANSLATIONS.get(str(text), str(text))
    return text


ONES_EN = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS_EN = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
ONES_FR = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize"]
TENS_FR = {20: "vingt", 30: "trente", 40: "quarante", 50: "cinquante", 60: "soixante"}


def _under_thousand_en(number):
    words = []
    if number >= 100:
        words.extend([ONES_EN[number // 100], "hundred"])
        number %= 100
    if number >= 20:
        tail = number % 10
        words.append(TENS_EN[number // 10] + (f"-{ONES_EN[tail]}" if tail else ""))
    elif number:
        words.append(ONES_EN[number])
    return " ".join(words)


def _under_thousand_fr(number):
    if number < 17:
        return ONES_FR[number]
    if number < 20:
        return "dix-" + ONES_FR[number - 10]
    if number < 70:
        ten = (number // 10) * 10
        unit = number % 10
        return TENS_FR[ten] + (" et un" if unit == 1 else ("-" + ONES_FR[unit] if unit else ""))
    if number < 80:
        unit = number - 60
        return "soixante" + (" et onze" if unit == 11 else ("-" + _under_thousand_fr(unit) if unit else ""))
    if number < 100:
        unit = number - 80
        return "quatre-vingts" if unit == 0 else "quatre-vingt-" + _under_thousand_fr(unit)
    hundreds, remainder = divmod(number, 100)
    head = "cent" if hundreds == 1 else ONES_FR[hundreds] + " cent"
    if remainder == 0 and hundreds > 1:
        head += "s"
    return head + (" " + _under_thousand_fr(remainder) if remainder else "")


def _number_words(number, french=False):
    if number == 0:
        return "zéro" if french else "zero"
    scales = [(1_000_000_000, "milliard" if french else "billion"), (1_000_000, "million"), (1_000, "thousand" if not french else "mille")]
    parts = []
    for scale, label in scales:
        count, number = divmod(number, scale)
        if count:
            if french and label == "mille":
                word = _under_thousand_fr(count)
                if word.endswith("cents"):
                    word = word[:-1]
                elif word.endswith("vingts"):
                    word = word[:-1]
                parts.append(("" if count == 1 else word + " ") + "mille")
            else:
                word = _under_thousand_fr(count) if french else _under_thousand_en(count)
                plural = "s" if french and label in {"million", "milliard"} and count > 1 else ""
                parts.append(f"{word} {label}{plural}")
    if number:
        parts.append(_under_thousand_fr(number) if french else _under_thousand_en(number))
    return " ".join(parts)


@register.filter
def price_figures(value):
    try:
        amount = int(Decimal(str(value)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    except (InvalidOperation, TypeError, ValueError):
        return value
    separator = "\u202f" if str(get_language() or "en").lower().startswith("fr") else ","
    return f"{amount:,}".replace(",", separator)


@register.filter
def price_words(value):
    try:
        amount = int(Decimal(str(value)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    except (InvalidOperation, TypeError, ValueError):
        return ""
    french = str(get_language() or "en").lower().startswith("fr")
    words = _number_words(amount, french=french)
    if french:
        return words + (" franc CFA" if amount == 1 else " francs CFA")
    return words + (" CFA franc" if amount == 1 else " CFA francs")


@register.filter
def whatsapp_url(value):
    digits = re.sub(r"\D", "", str(value or ""))
    return f"https://wa.me/{digits}" if digits else ""
