#!/bin/bash
# Use one Mac-local signing identity so macOS can recognize future helper updates.
set -euo pipefail
umask 077
bundle="${1:?expected an application bundle}"
label='Brando Miranda Assistant Shortcuts Local Signing'
keychain="$HOME/Library/Keychains/login.keychain-db"
if ! security find-certificate -c "$label" "$keychain" >/dev/null 2>&1; then
    work="$(mktemp -d)"
    trap 'rm -rf "$work"' EXIT
    /usr/bin/openssl req -x509 -newkey rsa:3072 -nodes -sha256 -days 3650 \
        -subj "/CN=$label" -addext 'basicConstraints=critical,CA:FALSE' \
        -addext 'keyUsage=critical,digitalSignature' -addext 'extendedKeyUsage=critical,codeSigning' \
        -keyout "$work/key" -out "$work/cert" 2>"$work/generate.log"
    # Import the generated key without a passphrase argument or an exportable copy.
    /usr/bin/openssl rsa -in "$work/key" -out "$work/private-rsa" 2>>"$work/generate.log"
    security import "$work/private-rsa" -k "$keychain" -f openssl -t priv -x -T /usr/bin/codesign
    security add-certificates -k "$keychain" "$work/cert"
fi
fingerprint="$(security find-certificate -c "$label" -p "$keychain" |
    /usr/bin/openssl x509 -noout -fingerprint -sha1 | cut -d= -f2 | tr -d :)"
[[ "$fingerprint" =~ ^[[:xdigit:]]{40}$ ]]
codesign --keychain "$keychain" --sign "$fingerprint" --identifier com.brando.assistant-shortcuts \
    --force --timestamp=none "$bundle"
codesign --verify --strict --test-requirement \
    "=identifier \"com.brando.assistant-shortcuts\" and certificate leaf = H\"$fingerprint\"" "$bundle"
