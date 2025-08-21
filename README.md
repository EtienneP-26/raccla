# raccla

raccla est un outil pour être plus efficase dans votre travail, à l'écriture d'emails, pour des devellopeurs, etc... en utilisant une liste de clés et de texte predefinis fait par vous, vous pouvez maintenant l'utilisez n'importe ou et n'importe quand ecrivez simplement la clé et votre texte apparait ! (comme dans l'exemple en dessous)
raccla is a tool to be more efficient in your work, writting emails, coding, etc... using a list of predefined keys and text made by you, you can now use no matter where or when just write the key and it gives you a full text! (like the exemple bellow)

*Pour clavier français
*For french Keyboard

## Exemples / Exemples

img

## Installation / Install

### Pour les utilisateurs Linux / For Linux users

Pour Installer:
To Install:
```
bash
chmod +x install_raccla.sh
./install_raccla.sh
```

Pour voir le status du programme
For the status of the program
```
bash
systemctl --user status raccla.service
```

Pour les logs en direct
For the live logs
```
bash
journalctl --user -u raccla.service -f
```

Après avoir modifier le fichier hotkeys.txt
After Modifying the file hotkeys.txt
```
bash
systemctl --user restart raccla.service
```

Et le fichier hotkeys.txt ce trouve dans ~/.local/share/raccla/
And the hotkeys.txt file is in ~/.local/share/raccla/
You can access it using
```
bash
editor ~/.local/share/raccla/hotkeys.txt
code ~/.local/share/raccla/hotkeys.txt // if you have VScode
```

### Pour les utilisateurs Windows / For Windows users

En cours de devellopement

## Utilisation au sein d'une entreprise

Attention ce produit et soumis a des restrictions données dans la licence inscrite dans le fichier LICENCE.
L'utilisation est gratuite pour une utilisation personnel mais elle n'eccesite l'achat d'une authorisation
donné par le proprietaire de ce logiciel pour une utilisation au sein d'une entreprise. Merci de votre comprehention.

Pour toute information sur ce produit n'hesitez pas a me contacter
email: etiennepouille@outlook.com
