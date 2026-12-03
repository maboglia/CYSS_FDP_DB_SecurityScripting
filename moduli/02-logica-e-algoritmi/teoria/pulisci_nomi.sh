
#!/usr/bin/env bash

# Pulizia nomi file Markdown e PDF
# Rimuove la sequenza " (numero)" prima dell'estensione.

CARTELLA="${1:-.}"

if [[ ! -d "$CARTELLA" ]]; then
    echo "Errore: cartella non trovata: $CARTELLA"
    exit 1
fi

TROVATI=0
RINOMINATI=0
SALTATI=0

while IFS= read -r -d '' FILE; do
    TROVATI=$((TROVATI + 1))

    DIR=$(dirname "$FILE")
    NOME=$(basename "$FILE")

    NUOVO_NOME=$(printf '%s\n' "$NOME" |
        sed -E 's/ \([0-9]+\)(\.(md|pdf))$/\1/I')

    if [[ "$NOME" == "$NUOVO_NOME" ]]; then
        continue
    fi

    DESTINAZIONE="$DIR/$NUOVO_NOME"

    if [[ -e "$DESTINAZIONE" ]]; then
        echo "Saltato (destinazione esistente): $FILE"
        SALTATI=$((SALTATI + 1))
        continue
    fi

    mv -- "$FILE" "$DESTINAZIONE"

    echo "Rinominato: $NOME -> $NUOVO_NOME"
    RINOMINATI=$((RINOMINATI + 1))

done < <(find "$CARTELLA" -type f \( -iname "*.md" -o -iname "*.pdf" \) -print0)

echo
echo "----- RIEPILOGO -----"
echo "File esaminati: $TROVATI"
echo "File rinominati: $RINOMINATI"
echo "File saltati: $SALTATI"
