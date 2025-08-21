#!/usr/bin/env bash
set -euo pipefail

APP_NAME="raccla"
APP_ID="raccla"
APP_DIR="${HOME}/.local/share/${APP_ID}"
UNIT_DIR="${HOME}/.config/systemd/user"
UNIT_FILE="${UNIT_DIR}/${APP_ID}.service"
PY="${APP_DIR}/.venv/bin/python"
PIP="${APP_DIR}/.venv/bin/pip"

echo "==> Installation de ${APP_NAME} dans ${APP_DIR}"

# 0) Pré-check : fichiers sources présents
for f in "raccla.py" "hotkeys.txt"; do
  if [[ ! -f "$f" ]]; then
    echo "ERREUR: fichier '${f}' introuvable dans le répertoire courant."
    echo "Place ce script à côté de raccla.py et hotkeys.txt puis relance."
    exit 1
  fi
done

# 1) Crée les dossiers
mkdir -p "${APP_DIR}"
mkdir -p "${UNIT_DIR}"

# 2) Copie l'app et la config
cp -f "raccla.py" "${APP_DIR}/raccla.py"
cp -f "hotkeys.txt" "${APP_DIR}/hotkeys.txt"

# 3) Crée le venv et installe les dépendances
echo "==> Création de l'environnement virtuel"
python3 -m venv "${APP_DIR}/.venv"
source "${APP_DIR}/.venv/bin/activate"

echo "==> Installation des dépendances"
${PIP} install --upgrade pip
${PIP} install keyboard
# Dé-commente la ligne suivante si tu veux psutil :
# ${PIP} install psutil

deactivate

# 4) Service systemd utilisateur
echo "==> Création du service systemd utilisateur"
cat > "${UNIT_FILE}" <<EOF
[Unit]
Description=${APP_NAME} (Text Expander) - user service
After=graphical-session.target

[Service]
Type=simple
WorkingDirectory=${APP_DIR}
ExecStart=${PY} ${APP_DIR}/raccla.py
Restart=on-failure
RestartSec=2

# Pour que les variables d'environnement utilisateur soient chargées
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=default.target
EOF

# 5) (Optionnel) permettre au service user de tourner au boot sans session (linger)
# nécessite sudo. On tente, sinon on continue sans.
if loginctl show-user "$USER" -p Linger 2>/dev/null | grep -qi "yes"; then
  echo "==> Linger déjà activé pour l'utilisateur ${USER}"
else
  echo "==> Tentative d'activation du linger (peut demander le mot de passe sudo)…"
  if command -v loginctl >/dev/null 2>&1; then
    if sudo loginctl enable-linger "$USER"; then
      echo "==> Linger activé pour ${USER}"
    else
      echo "!! Impossible d'activer le linger. Le service démarrera à la connexion utilisateur."
    fi
  fi
fi

# 6) Démarrage et activation
echo "==> Activation et démarrage du service"
systemctl --user daemon-reload
systemctl --user enable --now "${APP_ID}.service"

echo
echo "✅ Installation terminée."
echo "— Fichiers : ${APP_DIR}"
echo "— Service : ${APP_ID}.service (systemd utilisateur)"
echo
echo "Commandes utiles :"
echo "  • Voir l'état    : systemctl --user status ${APP_ID}.service"
echo "  • Redémarrer     : systemctl --user restart ${APP_ID}.service"
echo "  • Logs en direct : journalctl --user -u ${APP_ID}.service -f"
echo
echo "Au prochain redémarrage, le service se lancera automatiquement."
