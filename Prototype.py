#!/bin/bash
#Déclare que ce fichier doit être exécuté avec l'interpréteur Bash
#Tache 0 & 1: Obtenir un dossier à traiter (Répertoire)
#Vérifier si l'utilisateur a entré le premier argument sur la ligne de commande ($1)
if [ -z "$1" ]; alors
    #Si non ($1 est vide), l'utilisateur est invité à entrer le chemin du dossier
    echo "Tache 1: Veuillez entrer le chemin d'accès au dossier que vous souhaitez traiter (par exemple: entrer. pour le dossier actuel) :"
    Lire la suite de Repertoire 
else
    #Si l'utilisateur entre 1 $, nous l'utilisons directement
    REPERTOIRE="1 $" 
fi
#Si l'utilisateur entre et reste vide (appuyez sur Entrée), nous utilisons par défaut le dossier actuel (.)
if [ -z "$REPERTOIRE" ]; alors
    REPERTOIRE=". "
fi
#Vérifiez si ce dossier existe
if [ ! -d "$REPERTOIRE" ]; alors
    echo "Erreur: Le dossier '$REPERTOIRE' n'existe pas. "
    exit 1
fi
#Tache 0 & 2: sélectionnez l'action (Action) et la valeur (Valeur)
ACTION="$2" # $2 est le type d'action (prefixe/suffixe/minuscule)
VALEUR ="$3" # $3 est la valeur à ajouter
#Vérifier si le type d'action est manquant
if [ -z "$ACTION" ]; alors
    écho »
    echo "Tache 2: Veuillez sélectionner l'action à effectuer (entrez prefixe, suffixe ou minuscule) :"
    Lire l'action 
fi
#Si l'opération n'est pas 'minuscule' (par exemple 'prefixe' ou 'suffixe'), nous avons besoin d'une valeur
if [ "$ACTION" != minuscule]; alors
    #Vérifier si une valeur est manquante
    if [ -z "$VALUE" ]; alors
        echo "Veuillez entrer le préfixe ou le suffixe que vous souhaitez ajouter:"
        Lire la valeur
    fi
fi
écho »
echo "---Prêt à commencer l'opération de renommage: '$ACTION' --"
echo "---traitement du dossier: '$REPERTOIRE' --"
#Tache 3: effectuer un renommage (Logique de renommage)
#Boucle à travers tous les fichiers et dossiers dans le dossier spécifié
pour f dans "$REPERTOIRE"/*; do
    #Vérifiez si l'élément courant $f est un fichier normal (pas un dossier)
    if [ -f "$f" ]; alors
        #Extraire le nom du fichier (sans le chemin d'accès)
        FILENAME=$(nom de base "$f")
        NEW_FILENAME=""
        #Décider comment créer un nouveau nom en fonction du type d'action
        Case "$ACTION" dans
            "préfixe")
                #Action 1: Ajouter un préfixe. Nouveau nom = valeur + ancien nom
                NEW_FILENAME="${VALEUR}${FILENAME}"
                ;;
            "Suffixe")
                #Action 2: Ajouter un suffixe. C'est la méthode standard de gestion des extensions dans Bash, gardez-la à l'esprit!
                BASENAME="${FILENAME%.*} "   #Obtenir le nom du fichier (supprimer l'extension)
                EXTENSION="${FILENAME#*.} #Obtenir une extension 
                #Si le nom du fichier est identique au nom de base, cela signifie qu 'il n'a pas d'extension (ex: README)
                if [ "$BASENAME" = "$FILENAME" ]; alors
                    NEW_FILENAME="${FILENAME}${VALEUR}" #suffixe immédiatement après
                else
                    #Sinon, ajoutez un suffixe avant l'extension
                    NEW_FILENAME="${BASENAME}${VALEUR}.$" {EXTENSION}" 
                fi
                ;;
            "Minuscule")
                #Action 3: Convertir en minuscules
                #Convertir toutes les lettres majuscules en minuscules avec la commande tr
                NEW_FILENAME=$(echo "$FILENAME")| tr '[:upper:]'[:lower: ]')
                ;;
            *)
                #Ignorer ce fichier si le type d'action n'est pas correct
                continue à
                ;;
        esac
        #Renommer uniquement si le nouveau nom n'est pas vide et différent de l'ancien
        if [ -n "$NEW_FILENAME" ] && [ "$NEW_FILENAME" != $FILENAME]; alors
            #Renommer avec la commande mv (le noyau de Tache 3)
            mv "$f"$REPERTOIRE/$NEW_FILENAME
            echo "Faire renommer avec succès:$FILENAME -> $NEW_FILENAME"
        fi
    fi
Done
echo "---tous les fichiers ont été renommés---"
#Tache 4: Afficher les résultats
écho »
echo "Tache 4: voici la structure du dossier après le renommage: "
#Afficher la liste des fichiers avec ls -l pour une visualisation facile
ls -l "$REPERTOIRE"