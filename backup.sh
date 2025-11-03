aws s3 sync /Users/srmes/ "s3://aarch-backup-bucket/" --no-follow-symlinks \
                --exclude ".Trash/*" --exclude ".cache/*" --exclude "**/node_modules/*" \
                --exclude "**/vendor/" --exclude ".devenv/*" --exclude "Library/Application Support"
