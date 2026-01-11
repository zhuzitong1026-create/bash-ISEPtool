#!/bin/bash
if [ -z "$1" ]; then
       echo "Tache 1: Saisir le répertoire:"
    read REPERTOIRE 
else
    REPERTOIRE="$1"
fi

if [ -z "$REPERTOIRE" ]; then
    REPERTOIRE="."
fi

if [ ! -d "$REPERTOIRE" ]; then
    echo "ERREUR：Répertoire '$REPERTOIRE' n'existe pas"
    exit 1
fi

ACTION="$2"
VALUE="$3"
if [ -z "$ACTION" ]; then
    echo ""
    echo "Tache 2: Action(prefixe, suffixe, minuscule):"
    read ACTION 
fi

if [ "$ACTION" != "minuscule" ]; then
    
    if [ -z "$VALUE" ]; then
        echo "Valeur à ajouter:"
        read VALUE
    fi
fi

echo ""
echo "Préparation: '$ACTION'"
echo "Démarrage: '$REPERTOIRE'"

for f in "$REPERTOIRE"/*; do
    
    if [ -f "$f" ]; then
        
        FILENAME=$(basename "$f")
        NEW_FILENAME=""

        case "$ACTION" in
            "prefixe")
                NEW_FILENAME="${VALUE}${FILENAME}"
                ;;
            
            "suffixe")
                
                BASENAME="${FILENAME%.*}"
                EXTENSION="${FILENAME##*.}"
                
                if [ "$BASENAME" = "$FILENAME" ]; then
                    NEW_FILENAME="${FILENAME}${VALUE}"
                else
                    NEW_FILENAME="${BASENAME}${VALUE}.${EXTENSION}" 
                fi
                ;;
            
            "minuscule")
                NEW_FILENAME=$(echo "$FILENAME" | tr '[:upper:]' '[:lower:]')
                ;;
            
            *)
                continue
                ;;
        esac

        if [ -n "$NEW_FILENAME" ] && [ "$NEW_FILENAME" != "$FILENAME" ]; then
            mv "$f" "$REPERTOIRE/$NEW_FILENAME"
            echo "Renommé: $FILENAME -> $NEW_FILENAME"
        fi
    fi
done

echo "Renommage Terminé"

echo ""
echo "Tache 4: Répertoire Renommé:"
ls -l "$REPERTOIRE"