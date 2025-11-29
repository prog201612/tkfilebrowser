
# Prompt
Vull que em generis un programa en Python utilitzant la llibreria tkinter i el màxim de controls possibles amb ttk. El programa ha de ser un navegador de fitxers amb les següents funcionalitats:

- Un menú per seleccionar el directori d'inici de la navegació.
- L'arbre de directoris no es carrega completament d'inici, sinó que es va carregant a mesura que s'expandeixen els nodes.
- Detecta canvis al sistema de fitxers i actualitza l'arbre de directoris en conseqüència.
- La interfície ha de tenir:
    - A l'esquerra: un panell amb l'arbre de directoris (només directoris).
    - A la dreta: un panell amb els fitxers del directori seleccionat, mostrats en una taula (grid) amb les columnes: nom, mida, tipus i data de modificació.
    - A la part inferior: un panell que mostra la quantitat de fitxers seleccionats.
- Permet selecció múltiple de fitxers i manté la selecció en canviar de directori.
- Opcions de menú:
    - Seleccionar tots els fitxers del directori actual.
    - Afegir tots els fitxers del directori actual a la selecció.
    - Deseleccionar tots els fitxers seleccionats.
- Menú d'accions sobre la selecció de fitxers:
    - Eliminar, copiar, moure a una destinació seleccionada.
    - Acció per obrir un diàleg modal que permeti buscar i substituir text en els noms dels fitxers seleccionats.

El codi ha de ser modular, ben comentat i fàcil d'entendre.