while IFS= read -r -d '' f; do
    if [[ "$(basename "$f")" == "junk_logs" ]]; then
        find "$f" -mindepth 1 -delete
    else
        rm -rf "$f"
    fi
done < <(find . -type d \( -name '__pycache__' -o -name 'junk_logs' \) -prune -print0)
